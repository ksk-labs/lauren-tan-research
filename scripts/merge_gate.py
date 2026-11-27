#!/usr/bin/env python3
"""merge-gate: fork PR の自動マージ関門。

上流リポジトリの GitHub Actions（pull_request_target / issue_comment）から呼ばれ、
次の4点を決定的に検証し、すべて揃った場合にだけ PR をマージする。

1. PR 本文の様式: 目的・変更範囲・完了条件の3節と、フロー分岐の自己申告行
   `- フロー分岐: <分岐名>（補足）`（分岐名は登録済みの語彙から1つ）
2. 変更範囲の一致: 変更範囲の節に、実際の差分の全ファイルが列挙されていること
3. checks: ヘッドコミットの check runs（この関門自身の run を除く）がすべて
   completed かつ success であること
4. 独立レビューの合格記録: PR 上のコメントに「独立レビュー合格記録」の標題行と
   「判定: 合格」の行があり、対象ヘッドが現在のヘッドと一致すること。
   合格記録の投稿者は PR の作成者と別人であること。その後に差し戻しの記録が
   無いこと。

関門は fork からの PR だけを扱う（ヘッドが上流リポジトリ自身の PR は対象外）。
実質的な変更かどうかの線引き（規約・担保の仕組み・秘密情報など）は関門では
判定せず、Engineering Lead の振り分けと eggbot の監査に委ねる（現行の
gh_api.py ガードと同じ範囲）。

API 呼び出しは、一過性の通信障害（接続リセット、タイムアウト、HTTP 5xx）に
対して再試行する（最大4回、間隔は5秒から倍々に広げる。1回の制限時間は30秒）。
2026-11-27 の実測で、タイムアウト指定が無いために TLS ハンドシェイクの停滞が
約10分続き、接続リセットで関門が判定前に落ちたことが発端。4xx は決定的な
失敗として再試行しない。書き込み系（マージ、コメント）の再試行は、応答が
失われた場合に二重適用の可能性があるが、マージは「既にマージ済み」が 4xx で
返り fail-closed に倒れ、コメントの重複は実害がないため、一律の再試行とする。

設計の正本は orca-grok-reproduction/docs/design-record.md。
PR 本文の様式の正本は muse-workspace README「変更の出荷とレビューの関門」。
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BRANCHES = (
    "コード・複数セッション級",
    "コード・1セッション級",
    "調査",
    "文書",
    "運用",
    "例外",
)

SECTION_HEADINGS = ("目的", "変更範囲", "完了条件")


API_ATTEMPTS = 4
API_TIMEOUT_SECONDS = 30


def api(method, path, token, body=None):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "merge-gate",
        },
    )
    last_error = None
    for attempt in range(API_ATTEMPTS):
        try:
            with urllib.request.urlopen(req, timeout=API_TIMEOUT_SECONDS) as resp:
                return json.loads(resp.read() or b"{}")
        except urllib.error.HTTPError as e:
            detail = f"{method} {path} -> HTTP {e.code}: {e.read()[:500]!r}"
            if e.code < 500:
                raise RuntimeError(detail)
            last_error = RuntimeError(detail)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last_error = e
        if attempt + 1 < API_ATTEMPTS:
            time.sleep(5 * (2**attempt))
    raise RuntimeError(
        f"{method} {path} -> {API_ATTEMPTS} 回の試行すべてが一過性の障害で失敗: {last_error}"
    )


def api_paged(path, token):
    out = []
    page = 1
    while True:
        data = api("GET", f"{path}?per_page=100&page={page}", token)
        if not data:
            return out
        out.extend(data)
        page += 1


def section_text(body, name):
    """指定した節の本文を返す。節が無ければ None。"""
    lines = body.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s*" + re.escape(name) + r"\s*$", line):
            start = i
            break
    if start is None:
        return None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r"^#{1,6}\s+\S", lines[j]):
            end = j
            break
    return "\n".join(lines[start + 1 : end])


def main():
    token = os.environ["GITHUB_TOKEN"]
    repo = os.environ["GITHUB_REPOSITORY"]
    pr_number = int(os.environ["PR_NUMBER"])
    trigger = os.environ.get("TRIGGER", "")
    failures = []

    pr = api("GET", f"/repos/{repo}/pulls/{pr_number}", token)
    if pr.get("state") != "open":
        print(f"PR #{pr_number} は open ではない（{pr.get('state')}）。関門の対象外。")
        return 0
    if pr.get("merged"):
        print(f"PR #{pr_number} は既にマージ済み。")
        return 0
    if pr.get("draft"):
        print(f"PR #{pr_number} は draft。関門の対象外。")
        return 0
    head = pr["head"]
    base = pr["base"]
    if head["repo"]["full_name"] == base["repo"]["full_name"]:
        print("ヘッドが上流リポジトリ自身の PR。関門は fork からの PR だけを扱う。")
        return 0
    if base["ref"] != "main":
        print(f"ベースが main ではない（{base['ref']}）。関門の対象外。")
        return 0

    head_sha = head["sha"]
    author = pr["user"]["login"]
    body = pr.get("body") or ""

    # 1. PR 本文の様式
    for name in SECTION_HEADINGS:
        if section_text(body, name) is None:
            failures.append(f"PR 本文に「{name}」の節が無い")
    branch_match = re.search(
        r"^[ \t]*-[ \t]*フロー分岐:[ \t]*(.+?)（(.+?)）[ \t]*$",
        body,
        re.MULTILINE,
    )
    if not branch_match:
        failures.append("PR 本文にフロー分岐の自己申告行が無い")
    elif branch_match.group(1).strip() not in BRANCHES:
        failures.append(f"フロー分岐の分岐名が登録済みの語彙に無い: {branch_match.group(1)}")
    elif not branch_match.group(2).strip():
        failures.append("フロー分岐の自己申告行に補足が無い")

    # 2. 変更範囲の一致
    scope = section_text(body, "変更範囲")
    if scope is not None:
        files = api_paged(f"/repos/{repo}/pulls/{pr_number}/files", token)
        missing = [f["filename"] for f in files if f["filename"] not in scope]
        if missing:
            failures.append("変更範囲の節に列挙されていない変更ファイルがある: " + ", ".join(missing))

    # 3. checks
    runs = api("GET", f"/repos/{repo}/commits/{head_sha}/check-runs", token).get(
        "check_runs", []
    )
    relevant = [r for r in runs if r["name"] != "gate"]
    if not relevant:
        failures.append("ヘッドコミットに check run が無い")
    else:
        bad = [
            f"{r['name']} ({r['status']}/{r['conclusion']})"
            for r in relevant
            if r["status"] != "completed" or r["conclusion"] != "success"
        ]
        if bad:
            failures.append("checks が success ではない: " + ", ".join(bad))

    # 4. 独立レビューの合格記録
    comments = api_paged(f"/repos/{repo}/issues/{pr_number}/comments", token)
    approvals = []
    rejections = []
    for c in comments:
        text = c.get("body") or ""
        if "独立レビュー合格記録" in text and re.search(r"判定[：:][ \t]*合格", text):
            approvals.append(c)
        if re.search(r"判定[：:][ \t]*差し戻し", text):
            rejections.append(c)
    approval = None
    if not approvals:
        failures.append("独立レビューの合格記録が PR 上に無い")
    else:
        approval = max(approvals, key=lambda c: c["created_at"])
        if approval["user"]["login"] == author:
            failures.append("合格記録の投稿者が PR の作成者と同じ（判定者は作成者と別人であること）")
        if head_sha not in (approval.get("body") or ""):
            failures.append("合格記録の対象ヘッドが現在のヘッドと一致しない")
        later_reject = [
            c for c in rejections if c["created_at"] > approval["created_at"]
        ]
        if later_reject:
            failures.append("合格記録の後に差し戻しの記録がある")

    if failures:
        reason = "関門の判定: 未通過\n\n" + "\n".join(f"- {f}" for f in failures)
        print(reason)
        if trigger == "issue_comment":
            api(
                "POST",
                f"/repos/{repo}/issues/{pr_number}/comments",
                token,
                {"body": reason},
            )
        return 1

    merge = api(
        "PUT",
        f"/repos/{repo}/pulls/{pr_number}/merge",
        token,
        {
            "merge_method": "merge",
            "sha": head_sha,
            "commit_title": f"Merge pull request #{pr_number} from {head['label']}",
            "commit_message": f"{pr['title']}\n\nExecutor: integrator",
        },
    )
    if not merge.get("merged"):
        print(f"マージに失敗した: {merge}")
        return 2
    api(
        "POST",
        f"/repos/{repo}/issues/{pr_number}/comments",
        token,
        {
            "body": (
                "関門がマージしました。\n\n"
                "- PR 本文の様式（3節＋フロー分岐の自己申告行）: 確認済み\n"
                "- 変更範囲と差分のファイル集合: 一致\n"
                "- checks: ヘッドの check runs がすべて success\n"
                f"- 独立レビューの合格記録: {approval['html_url']}（対象ヘッド {head_sha[:7]} と一致）\n"
                f"- マージコミット: {merge.get('sha')}"
            )
        },
    )
    print(f"PR #{pr_number} をマージした: {merge.get('sha')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
