#!/usr/bin/env python3
"""調査の台帳（JSONL）の検証。取得の共通規約（docs/capture-conventions.md）の
スキーマを全チャンネルの台帳に適用する共通エンジン。

使い方: python3 scripts/check_x_ledger.py [台帳パス] [情報源パス] [--id-any]
省略時のパスはこのリポジトリの data/x-ledger.jsonl と data/sources.json。
id の形式はチャンネルごとに異なる：既定では数字の文字列（X の status ID）を
要求し、--id-any を付けると任意の文字列（URL やスラッグ）を許す。一意性は常に要求する。

検査する性質（docs/capture-conventions.md のスキーマが正）:
- 全行が JSON オブジェクトで、必須項目（id, date, kind, substantive,
  source_id, gist, links）を持つ
- id は数字の文字列で重複しない。date は実在する YYYY-MM-DD
- links は null（未確認）か、http(s) URL のリスト
- 実質的な投稿（substantive=true）は links が null であってはならず、
  source_id が情報源台帳に実在しなければならない
- 参照される source_id はすべて情報源台帳に実在する

終了コード: FAIL があれば 1、無ければ 0。実質的でない投稿の links=null は
未確認件数として数えて表示するが、FAIL にはしない。
"""
import json
import sys
from datetime import datetime
from pathlib import Path

REQUIRED = ["id", "date", "kind", "substantive", "source_id", "gist", "links"]


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    id_any = "--id-any" in sys.argv
    ledger_path = Path(args[0]) if len(args) > 0 else root / "data" / "x-ledger.jsonl"
    sources_path = Path(args[1]) if len(args) > 1 else root / "data" / "sources.json"

    fails: list[str] = []
    source_ids: set[str] = set()
    try:
        raw_sources = json.loads(sources_path.read_text(encoding="utf-8"))["sources"]
        source_ids = {s["id"] for s in raw_sources if isinstance(s, dict) and s.get("id")}
        if not source_ids:
            fails.append("情報源台帳が空です（source_id の照合ができない）")
    except Exception as e:
        fails.append(f"情報源台帳が読めません: {e}")

    seen_ids: set[str] = set()
    total = 0
    substantive = 0
    pending_minor = 0

    for lineno, line in enumerate(ledger_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        total += 1
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            fails.append(f"L{lineno}: JSON として読めない ({e})")
            continue
        if not isinstance(r, dict):
            fails.append(f"L{lineno}: オブジェクトでない")
            continue
        missing = [k for k in REQUIRED if k not in r]
        if missing:
            fails.append(f"L{lineno}: 必須項目が無い: {', '.join(missing)}")
            continue
        rid = r["id"]
        if not (isinstance(rid, str) and rid) or (not id_any and not (isinstance(rid, str) and rid.isdigit())):
            fails.append(f"L{lineno}: id が数字の文字列でない: {rid!r}" if not id_any else f"L{lineno}: id が空でない文字列でない: {rid!r}")
        elif rid in seen_ids:
            fails.append(f"L{lineno}: id が重複している: {rid}")
        else:
            seen_ids.add(rid)
        date_ok = isinstance(r["date"], str) and len(r["date"]) == 10 \
            and r["date"][4] == "-" and r["date"][7] == "-"
        if date_ok:
            try:
                datetime.strptime(r["date"], "%Y-%m-%d")
            except ValueError:
                date_ok = False
        if not date_ok:
            fails.append(f"L{lineno}: date が YYYY-MM-DD 形式の実在する日付でない: {r['date']!r}")
        links = r["links"]
        if links is not None:
            if not isinstance(links, list) or not all(
                isinstance(u, str) and u.startswith(("http://", "https://")) for u in links
            ):
                fails.append(f"L{lineno} (id={rid}): links が URL のリストでない: {links!r}")
        if not isinstance(r["substantive"], bool):
            fails.append(f"L{lineno} (id={rid}): substantive が真偽値でない: {r['substantive']!r}")
        sid = r["source_id"]
        if sid is not None and source_ids and sid not in source_ids:
            fails.append(f"L{lineno} (id={rid}): source_id が情報源台帳に無い: {sid}")
        if r["substantive"] is True:
            substantive += 1
            if links is None:
                fails.append(f"L{lineno} (id={rid}): 実質的な投稿のリンク先が未確認 (links=null)")
            if sid is None:
                fails.append(f"L{lineno} (id={rid}): 実質的な投稿に source_id が無い")
        elif links is None:
            pending_minor += 1

    print(f"台帳 {total} 件（実質的 {substantive} 件）")
    print(f"実質的でない投稿のリンク未確認: {pending_minor} 件")
    if fails:
        print(f"FAIL {len(fails)} 件:")
        for f in fails:
            print(" -", f)
        return 1
    print("OK: 検証を通った")
    return 0


if __name__ == "__main__":
    sys.exit(main())
