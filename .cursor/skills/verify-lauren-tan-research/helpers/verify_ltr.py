#!/usr/bin/env python3
"""lauren-tan-research 検証用の小型ハーネス。

サブコマンド:
  seed                      .scratch の検証用状態ファイルのうち、無いものだけを作る（既存は上書きしない）
  doctor                    読み取り-only の健全性判定（READY / NOT READY）
  capture --artifact-dir D --id ID -- CMD...   コマンド実行と証跡の保存

リポジトリの正本や生成ビューは書き換えない。seed が作るファイルだけが検証用の足場で、
Cleanup で削除する。証跡は --artifact-dir に残す。
"""
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SCRATCH = ROOT / ".scratch"
STATE_FILES = ("x-sweep-state.json", "x-catchup-state.json")
REQUIRED = (
    "scripts/check_x_ledger.py",
    "scripts/check_x_coverage.py",
    "scripts/generate_toolstack_header.py",
    "scripts/refresh_toolstack_header.py",
    "scripts/check_line_counts.py",
    "scripts/test_line_counts.py",
    "scripts/check-suppressions.sh",
    "scripts/setup-env.sh",
    "data/x-ledger.jsonl",
    "data/sources.json",
    "docs/tool-stack.md",
    "docs/x-coverage.md",
)


def declared_watermark() -> str:
    """-check 対象の生成ブロックが宣言する前方キャッチアップの起点を借りる。

    状態ファイルはリポジトリに含まれないため、足場の watermark を固定すると
    正本データの更新後に doctor が必ず失敗する。生成ブロックの「〜 以降」を
    読み、足場をその時点の宣言へ合わせる。
    """
    text = (ROOT / "docs/tool-stack.md").read_text(encoding="utf-8")
    block = current_block(text) or ""
    m = re.search(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}) 以降", block)
    if not m:
        return "2026-11-21T15:20:00+09:00"
    return m.group(1).replace(" ", "T") + ":00+09:00"


def seed() -> int:
    if not (ROOT / ".python-version").is_file():
        print("seed: .python-version が無い（正しいリポジトリか確認）", file=sys.stderr)
        return 2
    SCRATCH.mkdir(exist_ok=True)
    watermark = declared_watermark()
    sweep = {
        "goal": "X 調査 第2弾（2025年分を新しい日付から遡る）",
        "status": "complete",
        "updated_at": "2026-11-21T15:20:00+09:00",
    }
    catchup = {
        "status": "active",
        "watermark_from": watermark,
        "updated_at": watermark,
    }
    created = []
    for name, data in (("x-sweep-state.json", sweep), ("x-catchup-state.json", catchup)):
        path = SCRATCH / name
        if path.exists():
            # x-catchup-state.json は 2026-12-03 以降 main で tracked。既存値は上書きしない。
            print(f"seed: 既存の状態ファイルをそのまま使います: .scratch/{name}")
            continue
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        created.append(name)
        print(f"seed: 検証用の足場を作成しました: .scratch/{name}")
    if not created:
        print("seed: 2件とも既にありました（新規作成なし）")
    return 0


def declared_counts(block_text: str):
    src = re.search(r"情報源台帳 全([\d,]+)件", block_text)
    xall = re.search(r"X 台帳 全([\d,]+)件", block_text)
    xsub = re.search(r"実質的な投稿 ([\d,]+)件", block_text)
    if not (src and xall and xsub):
        return None
    return tuple(int(m.group(1).replace(",", "")) for m in (src, xall, xsub))


def current_block(text: str):
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if ln.startswith("<!-- 生成ブロック開始")), None)
    end = next((i for i, ln in enumerate(lines) if ln.startswith("<!-- 生成ブロック終了")), None)
    if start is None or end is None or end < start:
        return None
    return "\n".join(lines[start:end + 1])


def watermark_mismatch() -> str | None:
    """生成ブロックの宣言 watermark と tracked の状態ファイルが食い違うなら、その説明を返す。

    2026-12-03 以降 `.scratch/x-catchup-state.json` は main で tracked。キャッチアップの
    実行が状態ファイルの更新を commit し忘れると、`--check` は「生成値と異なる」としか
    言わない。ここでは原因（どちらが古いか）まで特定して返す。
    """
    block = current_block((ROOT / "docs/tool-stack.md").read_text(encoding="utf-8")) or ""
    m = re.search(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}) 以降", block)
    state_path = SCRATCH / "x-catchup-state.json"
    if not m or not state_path.is_file():
        return None
    declared = m.group(1).replace(" ", "T") + ":00+09:00"
    try:
        state = json.loads(state_path.read_text(encoding="utf-8")).get("watermark_from")
    except (OSError, ValueError):
        return None
    if not state or state == declared:
        return None
    which = "生成ブロックの宣言" if declared > state else "状態ファイル"
    return (f"生成ブロックの宣言 watermark {declared} と .scratch/x-catchup-state.json の "
            f"{state} が食い違う（{which}が新しい）。正本データの不整合であり、"
            f"再生成で宣言を古い方へ下げず、キャッチアップ実行の記録でどちらが正しいか確かめる")


def doctor() -> int:
    problems = []
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=ROOT,
                          capture_output=True, text=True)
    if root.returncode != 0 or Path(root.stdout.strip()) != ROOT:
        problems.append("この checkout の git root がスキルの対象リポジトリと一致しない")
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    if missing:
        problems.append("必須ファイルが無い: " + ", ".join(missing))
    python = ROOT / ".venv/bin/python"
    if not python.is_file():
        problems.append(".venv/bin/python が無い（Launch を先に実行）")
    else:
        ver = subprocess.run([str(python), "--version"], capture_output=True, text=True)
        print(f"python: {ver.stdout.strip()}")
    for name in STATE_FILES:
        if not (SCRATCH / name).is_file():
            problems.append(f".scratch/{name} が無い（seed を先に実行）")
    if not problems:
        sources = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))["sources"]
        rows = [json.loads(ln) for ln in
                (ROOT / "data/x-ledger.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        declared = declared_counts(current_block(
            (ROOT / "docs/tool-stack.md").read_text(encoding="utf-8")) or "")
        actual = (len(sources), len(rows), sum(1 for r in rows if r.get("substantive") is True))
        if declared != actual:
            problems.append(f"生成ブロックの件数 {declared} と実測 {actual} が一致しない")
        check = subprocess.run([str(python), "scripts/generate_toolstack_header.py", "--check"],
                               cwd=ROOT, capture_output=True, text=True)
        if check.returncode != 0:
            mismatch = watermark_mismatch()
            if mismatch:
                problems.append(mismatch)
            else:
                problems.append("generate_toolstack_header.py --check が失敗: " + check.stdout.strip())
    for p in problems:
        print(f"NOT READY: {p}")
    if problems:
        return 1
    print(f"READY: root={ROOT} 件数={actual} 状態ファイル=2件 生成ブロック=一致")
    return 0


def capture(artifact_dir: str, case_id: str, command: list[str]) -> int:
    out = Path(artifact_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{case_id}.cmd").write_text(shlex.join(command) + "\n", encoding="utf-8")
    proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    (out / f"{case_id}.stdout").write_text(proc.stdout, encoding="utf-8")
    (out / f"{case_id}.stderr").write_text(proc.stderr, encoding="utf-8")
    (out / f"{case_id}.exit").write_text(f"{proc.returncode}\n", encoding="utf-8")
    print(f"capture: {case_id} exit={proc.returncode} -> {out}")
    return proc.returncode


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        return 2
    if args[0] == "seed":
        return seed()
    if args[0] == "doctor":
        return doctor()
    if args[0] == "capture":
        try:
            di = args.index("--artifact-dir")
            ii = args.index("--id")
            sep = args.index("--")
        except ValueError:
            print("capture の形式: verify_ltr.py capture --artifact-dir DIR --id ID -- CMD...",
                  file=sys.stderr)
            return 2
        return capture(args[di + 1], args[ii + 1], args[sep + 1:])
    print(f"未知のサブコマンド: {args[0]}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
