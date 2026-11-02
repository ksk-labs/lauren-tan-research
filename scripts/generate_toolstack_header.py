#!/usr/bin/env python3
"""ツール総覧（docs/tool-stack.md）の冒頭ブロックの宣言値を正本データから生成する。

背景: 冒頭ブロックの手書き宣言（最終更新日・網羅範囲・件数）は実態と逆に
古くなることが実測された（2026-11-02 の棚卸し: 「未走査」と宣言された範囲が
走査済みだった）。宣言値のうち正本データから決定的に導ける部分は機械生成に
置き換え、古くならない形にする。本文の叙述は生成の対象外（手保守のまま）。

生成対象（冒頭ブロックの生成マーカーの内側のみ）:
- 最終更新日: 状態ファイル2件と情報源台帳の updated のうち最も新しい日付
- 網羅範囲: X 遡行の状態（状態ファイル）、台帳に統合済みの日付範囲と年別件数、
  前方キャッチアップの状態
- 件数: 情報源台帳の総数と格付け別内訳、X 台帳の総数と実質的な投稿の件数

入力（すべて読み取りのみ）: data/sources.json、data/x-ledger.jsonl、
.scratch/x-sweep-state.json、.scratch/x-catchup-state.json。
壁時計は使わない。同じ入力からは常に同じ出力になる（決定的）。

使い方:
  python3 scripts/generate_toolstack_header.py           冒頭ブロックを再生成して docs/tool-stack.md を更新
  python3 scripts/generate_toolstack_header.py --check   ファイル内のブロックが生成値と一致するか照合（ずれれば終了コード 1）
  python3 scripts/generate_toolstack_header.py --print   生成ブロックを標準出力へ出すだけ（ファイルは変更しない）

マーカーが無いファイル（初回の正式化前）では、従来の「最終更新日」と
「網羅範囲」の宣言行を生成ブロックへ置き換え、旧・網羅範囲に含まれていた
X 以外の統合済み資料の叙述は、手保守の別行として生成ブロックの直後に残す。
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLSTACK = ROOT / "docs" / "tool-stack.md"
START = "<!-- 生成ブロック開始: scripts/generate_toolstack_header.py が正本データから生成する。手で編集しないこと -->"
END = "<!-- 生成ブロック終了 -->"
NON_X_LINE = (
    "- 網羅範囲（X 以外）: 本人のブログ no.lol（2014〜2020年）、GitHub の公開リポジトリ、"
    "講演・ポッドキャスト出演、Galaxy 公式リプレイ、ユーザー提供の写し群"
    "（2026-06-25 のエッセイ、ガイド Part 1／Part 2、2026-10-07 の投稿等）が統合済みである。"
)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def build_block():
    src = load_json(ROOT / "data" / "sources.json")
    sources = src["sources"]
    grade_counts = Counter(s.get("grade") for s in sources)

    total = 0
    substantive = 0
    by_year = Counter()
    dates = []
    for line in (ROOT / "data" / "x-ledger.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        total += 1
        date = str(d.get("date", ""))
        dates.append(date)
        by_year[date[:4]] += 1
        if d.get("substantive"):
            substantive += 1

    sweep = load_json(ROOT / ".scratch" / "x-sweep-state.json")
    catchup = load_json(ROOT / ".scratch" / "x-catchup-state.json")

    updated_candidates = [
        str(src.get("updated", ""))[:10],
        str(sweep.get("updated_at", ""))[:10],
        str(catchup.get("updated_at", ""))[:10],
    ]
    latest = max(d for d in updated_candidates if d)

    year_part = "、".join(f"{y}年 {c:,}件" for y, c in sorted(by_year.items()))
    grade_part = "、".join(
        f"grade {g} = {grade_counts.get(g, 0):,}件" for g in sorted(grade_counts)
    )
    watermark = str(catchup.get("watermark_from", ""))[:16].replace("T", " ")

    lines = [
        START,
        f"- 最終更新日: {latest}（このブロックの宣言値は正本データからの生成値であり、手書きの宣言ではない）",
        (
            f"- 網羅範囲: X 遡行調査は「{sweep.get('goal')}」が status = {sweep.get('status')} で、"
            f"X 台帳には {min(dates)}〜{max(dates)} の投稿 {total:,}件"
            f"（実質的な投稿 {substantive:,}件。年別: {year_part}）が統合済みである。"
            f"前方キャッチアップは status = {catchup.get('status')} で、{watermark} 以降の新規投稿を継続的に統合している。"
            "この宣言は台帳と状態ファイルの状態を示すものであり、本文の叙述への反映は総覧の更新作業の対象である。"
        ),
        (
            f"- 件数（正本データの実測）: 情報源台帳 全{len(sources):,}件（{grade_part}）、"
            f"X 台帳 全{total:,}件（実質的な投稿 {substantive:,}件）。"
        ),
        END,
    ]
    return lines


def apply_block(text, block):
    lines = text.splitlines()
    head_end = next(
        (i for i, ln in enumerate(lines) if ln.startswith("## ")), len(lines)
    )
    start_idx = next(
        (i for i in range(head_end) if lines[i].startswith("<!-- 生成ブロック開始")),
        None,
    )
    if start_idx is not None:
        end_idx = next(
            (i for i in range(start_idx, head_end) if lines[i].startswith("<!-- 生成ブロック終了")),
            None,
        )
        if end_idx is None:
            raise SystemExit("生成ブロックの終了マーカーが見つからない")
        return "\n".join(lines[:start_idx] + block + lines[end_idx + 1:]) + "\n"
    upd_idx = next(
        (i for i in range(head_end) if lines[i].startswith("- 最終更新日:")),
        None,
    )
    cov_idx = next(
        (i for i in range(head_end) if lines[i].startswith("- 網羅範囲:")),
        None,
    )
    if upd_idx is None or cov_idx is None:
        raise SystemExit("生成ブロックも従来の宣言行も見つからない")
    insert = list(block) + [NON_X_LINE]
    out = []
    for i, ln in enumerate(lines):
        if i == upd_idx:
            out.extend(insert)
        elif i == cov_idx:
            continue
        else:
            out.append(ln)
    return "\n".join(out) + "\n"


def current_block(text):
    lines = text.splitlines()
    start_idx = next(
        (i for i, ln in enumerate(lines) if ln.startswith("<!-- 生成ブロック開始")),
        None,
    )
    if start_idx is None:
        return None
    end_idx = next(
        (i for i in range(start_idx, len(lines)) if lines[i].startswith("<!-- 生成ブロック終了")),
        None,
    )
    if end_idx is None:
        return None
    return lines[start_idx:end_idx + 1]


def main():
    args = sys.argv[1:]
    block = build_block()
    if "--print" in args:
        print("\n".join(block))
        return 0
    text = TOOLSTACK.read_text(encoding="utf-8")
    if "--check" in args:
        cur = current_block(text)
        if cur == block:
            print("OK: 冒頭ブロックは生成値と一致")
            return 0
        print("NG: 冒頭ブロックが生成値と異なる（再生成が必要）")
        return 1
    new_text = apply_block(text, block)
    if new_text == text:
        print("変更なし（生成ブロックは既に最新）")
    else:
        TOOLSTACK.write_text(new_text, encoding="utf-8")
        print(f"更新した: {TOOLSTACK}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
