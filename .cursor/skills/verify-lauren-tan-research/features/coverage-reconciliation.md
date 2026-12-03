# 網羅表と台帳の照合

`check_x_coverage.py` は、手書きで更新される `docs/x-coverage.md` の月別件数と、`data/x-ledger.jsonl` の実測値を照合する。ユーザーはこれを走らせて、統合のたびに手で転記される月表に更新漏れや転記ずれがないかを確認する。

## Sub-features

- `coverage-default` — 引数なしで台帳と網羅表を照合する。
- `coverage-explicit-paths` — 台帳と網羅表のパスを明示して照合する。
- `coverage-count-drift` — 月表の件数を台帳とずらし、月名つきの FAIL を出す。
- `coverage-substantive-drift` — 「実質的な投稿」列のずれも FAIL として検出する。
- `coverage-extra-month-row` — 台帳に無い月が月表にある場合は既知の許容として扱い、PASS する。

## How to get to it (user POV)

- `python3 scripts/check_x_coverage.py` を引数なしで走らせる。
- `python3 scripts/check_x_coverage.py <台帳> <網羅表>` とパスを明示して走らせる。
- 網羅表の月表を1行書き換えた後に再走させ、その月が FAIL で名指しされるかを確認する。
- 網羅表から `| 2026-01 |` の行を消した後に再走させ、台帳側の月が取り残されないかを確認する。

## Driving it with verify_ltr.py

Preconditions:

- `verify_ltr.py doctor` が READY（件数 `(1051, 3909, 983)`）。
- `docs/x-coverage.md` と `data/x-ledger.jsonl` が clean である。
- 仮ファイルは `.scratch/bad-x-coverage.md` に作る。

- **既定経路。** 引数なしで走らせる。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id coverage-default -- .venv/bin/python scripts/check_x_coverage.py`。`照合した月: 24 件（台帳の月 23 件）`、`OK: 網羅表の月別件数は台帳と一致している`、exit `0`。
- **明示パス。** 同じ2ファイルを渡す。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id coverage-explicit-paths -- .venv/bin/python scripts/check_x_coverage.py data/x-ledger.jsonl docs/x-coverage.md`。出力と exit は既定経路と同じ。
- **件数ずれの FAIL 注入。** `docs/x-coverage.md` を読み、`| 2026-01 |` で始まる行の **3番目のフィールド**（`|` 分割の `parts[3]`、現在 `10（全日）`）を `999` に置き換えて `.scratch/bad-x-coverage.md` へ書く。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id coverage-count-drift -- .venv/bin/python scripts/check_x_coverage.py data/x-ledger.jsonl .scratch/bad-x-coverage.md`。`FAIL 1 件:` と `- 2026-01: 総数が一致しない（網羅表 999 件 / 台帳 10 件）`、exit `1`。
- **実質的列の FAIL 注入。** 同じ行の `parts[4]`（現在 `5`）を `9999` に置き換えた別ファイルで走らせる。`- 2026-01: 実質的な投稿の数が一致しない（網羅表 9999 件 / 台帳 5 件）` が出て exit `1`。総数と実質列が別々に検査されていることを証明する。
- **余分な月行の確認。** 既定経路の出力は `照合した月: 24 件（台帳の月 23 件）` なのに PASS する。これは既知の挙動で、月表の余分な行は 0 件月として扱われる。この数値の差をもって FAIL と報告しない。逆に、台帳にある月が月表から消えた場合は `- 2026-01: 台帳に 10 件あるが月表に行が無い` が出て exit `1` になる（この経路も `$A` に証跡を残してよい）。
- **証跡。** `$A/coverage-*.stdout` に `照合した月` の行と FAIL 一覧を残す。FAIL 注入では「どの月が・どちらの列で・いくつ対いくつだったか」が読み取れること。

## Gotchas

- 月表の件数の列は `1355（10月1〜31日分…）` のように数値の後ろに注記が続く。スクリプトは先頭の数値だけを読むため、注記を書き換えても FAIL にならない。
- `|` で分割したとき、`parts[2]` は「完了／進行中」の状態列、`parts[3]` が総数、`parts[4]` が実質列である。状態列を書き換えても何も起きない。注入した行を出力（`coverage new row:` 相当）で目視してから走らせること。実際、この列違いで注入が無効だったことがある。
- 網羅表は `23 行`、台帳は `22 月` で、この差は既知の PASS ケース。数だけを見て「不一致」と決めつけない。
- 両方の経路が同じ既定ファイルを指すため、片方だけを「別チャンネルの検証」と報告しない。明示パス経路はパス解釈の確認に使う。
- 仮ファイルは Cleanup で消す。正本の `docs/x-coverage.md` は書き換えない。
