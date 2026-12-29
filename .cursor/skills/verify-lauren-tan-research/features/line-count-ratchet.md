# 行数ラチェットと恒常テスト

`check_line_counts.py` は、コードと手書き文書の行数を「目安・上限・ラチェット・例外」の4層で検査する。`test_line_counts.py` は、その検査器自体の故障ケースを合成ツリーで実行して測る。ユーザーは両方を走らせて、規約とその検査器がともに健全であることを確認する。

## Sub-features

- `linecount-tree` — リポジトリ全体の行数を検査し、警告つきで合格する。
- `linecount-self-warning` — 検査器自身が目安を超えていても警告だけで失敗しないことを確認する。
- `linecount-fault-suite` — 18件の故障ケースが期待どおりの終了コードを返すことを確認する。
- `linecount-exclusions` — `.scratch/` と `.venv/` が対象外として扱われることを確認する。

## How to get to it (user POV)

- `python3 scripts/check_line_counts.py` を走らせ、`行数チェック: 合格` を確認する。
- `python3 scripts/test_line_counts.py` を走らせ、全ケースの通過を確認する。
- 出力された警告を読み、それが「失敗」ではなく「分割を検討する目安」であることを区別する。

## Driving it with verify_ltr.py

Preconditions:

- `sh scripts/setup-env.sh` 済みで `.venv/bin/python` が使える（標準ライブラリのみ）。
- `scripts/line-count-baseline.json` が存在し、バージョン 2 の形式である。
- 検証用の仮ファイルは作らない。この feature は読み取りのみで完結する。

- **ツリー全体の検査。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id linecount-tree -- .venv/bin/python scripts/check_line_counts.py`。`警告: scripts/check-suppressions.sh: 355 行。目安 300 行（code）を超えています（分割を検討）` と `警告: scripts/check_line_counts.py: 302 行。目安 300 行（code）を超えています（分割を検討）`、続いて `行数チェック: 合格（警告 2 件）`、exit `0`。
- **警告の意味の確認。** 上の出力で exit が `0` であることを `$A/linecount-tree.exit` で確認する。警告が出ても FAIL ではない。ベースラインの `over_cap` に登録済みの既存ファイルも、登録値を超えたときだけ失敗する（減る方向は常に可）。
- **恒常テスト。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id linecount-fault-suite -- .venv/bin/python scripts/test_line_counts.py`。18行すべてが `OK ...` で、`行数チェックのテスト: 18/18 通過`、exit `0`。特に `ratchet-grown-by-one-fails`（期待 1）、`over-cap-entry-without-reason-errors`（期待 2）、`missing-baseline-errors`（期待 2）が含まれることを確認する。
- **証跡。** `$A/linecount-tree.stdout` と `$A/linecount-fault-suite.stdout` を残す。片方だけでは「規約が効いている」か「検査器が壊れていない」かのどちらかしか証明できない。

## Gotchas

- 目安（soft_target = 300）を超えるのは警告で、上限（hard_cap = 600）を超えるのが失敗。`check_suppressions.sh`（355 行）と `check_line_counts.py`（302 行）自身の警告をもって FAIL と報告しない。
- ベースラインの登録値を増やす変更は、行数と一緒に `reason` と `source` を付け替える意図的な変更として扱われる。理由のない増加はこのスクリプト自身がエラー（exit 2）にする。
- `.scratch/`、`.venv/`、`__pycache__/` などは `EXCLUDED_DIRS` に含まれ、対象外。検証用の仮ファイルを置いても件数は変わらないが、だからといって正本へ置いてよいわけではない。
- 標準ライブラリのみで動く。ここで pip install が走ったら、間違った Python を使っている。
- この feature はファイルを書かない。`--check` のようなドライランの証明は不要だが、Cleanup 後に `git status --short` が空であることは確認する。
