#!/usr/bin/env python3
"""網羅表（docs/x-coverage.md）の月別件数と X 台帳の実測値の照合。

台帳（data/x-ledger.jsonl）を月別に集計した件数（総数と実質的な投稿の数）が、
網羅表の月表（第1弾・第2弾の各表）の「確認した投稿数」「実質的な投稿」の列と
一致するかを機械照合する。手書きの月表は統合のたびに手で更新するため、
件数の転記ずれ（更新漏れを含む）が起きうる。この照合がその再発検出である。

集計の定義（台帳と網羅表の既存の定義に従う）:
- 総数: 台帳の行のうち date の年月（YYYY-MM）がその月に当たる行の数
- 実質的な投稿: そのうち substantive が true の行の数
- 網羅表の総数の列は「1355（10月1〜31日分…）」のように件数の後に範囲の
  注記が続くことがあるため、先頭の数値だけを読む

検査する性質:
- 月表にあるすべての月について、総数と実質的な投稿の数が台帳の集計と一致する
- 台帳に現れる月は、月表に行がある（行の欠落も不一致として扱う）
- 月表の同じ月が複数行に現れない

使い方: python3 scripts/check_x_coverage.py [台帳パス] [網羅表パス]
省略時のパスはこのリポジトリの data/x-ledger.jsonl と docs/x-coverage.md。
終了コード: FAIL があれば 1、無ければ 0。
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

MONTH_ROW = re.compile(r"^\|\s*(\d{4}-\d{2})\s*\|")
LEADING_INT = re.compile(r"^([\d,]+)")


def aggregate_ledger(ledger_path: Path):
    total: Counter = Counter()
    substantive: Counter = Counter()
    for lineno, line in enumerate(ledger_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"台帳 L{lineno}: JSON として読めない ({e})") from e
        date = r.get("date")
        if not isinstance(date, str) or len(date) < 7:
            raise ValueError(f"台帳 L{lineno}: date が YYYY-MM-DD 形式でない: {date!r}")
        month = date[:7]
        total[month] += 1
        if r.get("substantive") is True:
            substantive[month] += 1
    return total, substantive


def parse_coverage(coverage_path: Path):
    rows: dict[str, tuple[int, int]] = {}
    duplicates: list[str] = []
    for line in coverage_path.read_text(encoding="utf-8").splitlines():
        m = MONTH_ROW.match(line)
        if not m:
            continue
        month = m.group(1)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # 列構成: 月 | 状態 | 確認した投稿数 | 実質的な投稿 | 確認日 | 備考
        if len(cells) < 4:
            raise ValueError(f"網羅表 {month}: 列が不足している行: {line[:80]}")
        total_m = LEADING_INT.match(cells[2])
        sub_m = LEADING_INT.match(cells[3])
        if not total_m or not sub_m:
            raise ValueError(
                f"網羅表 {month}: 件数の列が数値で始まっていない: {cells[2]!r} / {cells[3]!r}")
        if month in rows:
            duplicates.append(month)
        rows[month] = (int(total_m.group(1).replace(",", "")),
                       int(sub_m.group(1).replace(",", "")))
    return rows, duplicates


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ledger_path = Path(args[0]) if len(args) > 0 else root / "data" / "x-ledger.jsonl"
    coverage_path = Path(args[1]) if len(args) > 1 else root / "docs" / "x-coverage.md"

    fails: list[str] = []
    try:
        total, substantive = aggregate_ledger(ledger_path)
    except Exception as e:
        print(f"FAIL: {e}")
        return 1
    try:
        rows, duplicates = parse_coverage(coverage_path)
    except Exception as e:
        print(f"FAIL: {e}")
        return 1

    for month in duplicates:
        fails.append(f"{month}: 月表に同じ月の行が複数ある")
    for month, (doc_total, doc_sub) in sorted(rows.items()):
        if total.get(month, 0) != doc_total:
            fails.append(
                f"{month}: 総数が一致しない（網羅表 {doc_total} 件 / 台帳 {total.get(month, 0)} 件）")
        if substantive.get(month, 0) != doc_sub:
            fails.append(
                f"{month}: 実質的な投稿の数が一致しない"
                f"（網羅表 {doc_sub} 件 / 台帳 {substantive.get(month, 0)} 件）")
    for month in sorted(set(total) - set(rows)):
        fails.append(
            f"{month}: 台帳に {total[month]} 件あるが月表に行が無い")

    print(f"照合した月: {len(rows)} 件（台帳の月 {len(total)} 件）")
    if fails:
        print(f"FAIL {len(fails)} 件:")
        for f in fails:
            print(" -", f)
        return 1
    print("OK: 網羅表の月別件数は台帳と一致している")
    return 0


if __name__ == "__main__":
    sys.exit(main())
