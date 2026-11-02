#!/usr/bin/env python3
"""ツール総覧（docs/tool-stack.md）の冒頭ブロックの鮮度を回復する駆動スクリプト。

背景: 冒頭ブロックの宣言値は scripts/generate_toolstack_header.py が正本
データから決定的に生成する。生成そのものは既にあるが、「いつ再生成するか」
の駆動が月次点検だけでは、変更のあった日から最大で約1か月古いままになる。
彼女の形（feature map は日次自動化で最新に保ち、更新の駆動源はコードベース
の変化）へ戻すため、本スクリプトを「変化駆動＋日次確認」の共通の実行部品
とする。呼び出し側は次の2経路を想定する。

- 変化駆動: 正本データ（data/sources.json、data/x-ledger.jsonl、状態
  ファイル）を変える統合は、その統合のプッシュに本スクリプトの再生成を
  含める（前方キャッチアップと X 遡行の手順に配線済み）。
- 日次確認: 日次の定期実行が本スクリプトを1回実行し、ずれがあれば同日の
  うちに再生成して差分を確認する。月次確認は棚卸しに格下げする。

本スクリプトの責務は再生成と差分の安全確認までで、プッシュはしない
（プッシュは呼び出し側が手順5・手順6に従って行う）。

動作:
  1. generate_toolstack_header.py --check で現在のブロックを照合する。
  2. 一致すれば FRESH と表示して終了コード 0（ファイルは変更しない）。
  3. 不一致なら再生成し、(a) 再生成後に --check が一致すること、
     (b) 差分が生成ブロックの内側に閉じていること（ブロック外の本文が
     1バイトも変わっていないこと）、(c) 再生成をもう1回実行しても
     変更が無いこと（冪等性）をすべて確認する。全部通れば
     REGENERATED と表示して終了コード 0。
  4. 生成スクリプトの失敗、再生成後も不一致、ブロック外の変化のいずれか
     があれば ABNORMAL と表示して終了コード 2 で終わる。この場合、
     呼び出し側は docs/tool-stack.md をプッシュに含めてはならない。

使い方:
  python3 scripts/refresh_toolstack_header.py           鮮度確認と、必要な場合のみ再生成
  python3 scripts/refresh_toolstack_header.py --check   照合だけ（再生成しない。ずれれば終了コード 1）

壁時計は使わない。生成値の決定的な性質は生成スクリプト側が正であり、
ここには複写しない。
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLSTACK = ROOT / "docs" / "tool-stack.md"
GENERATOR = ROOT / "scripts" / "generate_toolstack_header.py"
START_PREFIX = "<!-- 生成ブロック開始"
END_PREFIX = "<!-- 生成ブロック終了"


def run_generator(*args):
    return subprocess.run(
        [sys.executable, str(GENERATOR), *args],
        capture_output=True,
        text=True,
    )


def outside_block(text):
    lines = text.splitlines()
    start = next(
        (i for i, ln in enumerate(lines) if ln.startswith(START_PREFIX)), None
    )
    end = next(
        (i for i, ln in enumerate(lines) if ln.startswith(END_PREFIX)), None
    )
    if start is None or end is None or end < start:
        return None
    return "\n".join(lines[:start] + lines[end + 1:])


def block_lines(text):
    lines = text.splitlines()
    start = next(
        (i for i, ln in enumerate(lines) if ln.startswith(START_PREFIX)), None
    )
    end = next(
        (i for i, ln in enumerate(lines) if ln.startswith(END_PREFIX)), None
    )
    if start is None or end is None or end < start:
        return None
    return lines[start:end + 1]


def main():
    check_only = "--check" in sys.argv[1:]

    proc = run_generator("--check")
    if proc.returncode == 0:
        print("FRESH: 冒頭ブロックは生成値と一致している（再生成は不要）")
        return 0
    if proc.returncode != 1:
        print("ABNORMAL: 生成スクリプトの照合が失敗した")
        print(proc.stdout.strip())
        print(proc.stderr.strip())
        return 2
    if check_only:
        print("STALE: 冒頭ブロックが生成値と異なる（--check のため再生成はしていない）")
        return 1

    before = TOOLSTACK.read_text(encoding="utf-8")
    before_outside = outside_block(before)
    if before_outside is None:
        print("ABNORMAL: 生成ブロックのマーカーが見つからない")
        return 2

    proc = run_generator()
    if proc.returncode != 0:
        print("ABNORMAL: 再生成が失敗した")
        print(proc.stdout.strip())
        print(proc.stderr.strip())
        return 2

    after = TOOLSTACK.read_text(encoding="utf-8")
    if outside_block(after) != before_outside:
        print("ABNORMAL: 再生成の差分が生成ブロックの外へ出ている")
        return 2

    proc = run_generator("--check")
    if proc.returncode != 0:
        print("ABNORMAL: 再生成後も生成値と一致しない")
        return 2

    proc = run_generator()
    if TOOLSTACK.read_text(encoding="utf-8") != after:
        print("ABNORMAL: 再生成が冪等でない（2回目でさらに変化した）")
        return 2

    old_block = block_lines(before) or []
    new_block = block_lines(after) or []
    print("REGENERATED: 冒頭ブロックを再生成した（差分はブロック内に閉じている）")
    for ln in old_block:
        if ln not in new_block:
            print(f"- {ln}")
    for ln in new_block:
        if ln not in old_block:
            print(f"+ {ln}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
