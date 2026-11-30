# 台帳スキーマのゲート

`check_x_ledger.py` は、取得の共通規約で定めた必須項目・日付・id 形式・リンク確認状態・情報源 id の実在を、JSONL 台帳の全行へ機械的に適用する。ユーザーはこれを走らせて「台帳が規約を守っているか」を確認し、壊れた行を特定する。

## Sub-features

- `ledger-default` — 引数なしで `data/x-ledger.jsonl` と `data/sources.json` を検証する。
- `ledger-explicit-paths` — 台帳と情報源のパスを明示して別チャンネルの台帳を検証する。
- `ledger-id-any` — 数字以外の id（URL・スラッグ）を使う台帳を `--id-any` で検証する。
- `ledger-fail-unlinked` — 実質的な行の `links: null` を FAIL として行番号つきで報告する。
- `ledger-warn-non-substantive` — 非実質的な行の `links: null` は件数として表示するだけで PASS する。

## How to get to it (user POV)

- `python3 scripts/check_x_ledger.py` を引数なしで走らせる（README と `docs/capture-conventions.md` の規約の機械検査）。
- `python3 scripts/check_x_ledger.py <台帳> <情報源>` とパスを明示して走らせる。
- X 以外のチャンネルの台帳（id が URL やスラッグ）では `--id-any` を付ける。
- 台帳へ1行追加した後に再走させ、壊れた行をゲートが拾うかを確認する。

## Driving it with verify_ltr.py

Preconditions:

- `verify_ltr.py doctor` が READY（件数 `(1032, 3850, 964)`）。
- `data/x-ledger.jsonl` と `data/sources.json` が clean で、変更されていない。
- FAIL ケース用の仮ファイルは `.scratch/bad-ledger.jsonl` に作る。

- **既定経路。** 引数なしで走らせる。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-default -- .venv/bin/python scripts/check_x_ledger.py`。`台帳 3850 件（実質的 964 件）`、`実質的でない投稿のリンク未確認: 586 件`、`OK: 検証を通った`、exit `0`。
- **明示パス。** 既定と同じ2ファイルをパスで渡す。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-explicit-paths -- .venv/bin/python scripts/check_x_ledger.py data/x-ledger.jsonl data/sources.json`。出力と exit は既定経路と同じ。既定経路と結果が違うなら、パス解釈を疑う。
- **他チャンネル形式（PASS）。** `id` を URL に、`source_id` を実在する情報源 id にした2行を用意する。`.venv/bin/python - <<'PY'` で `data/sources.json` の先頭 id を読み、先頭2行の `id` を `https://no.lol/post/<元id>` に置き換えて `.scratch/bad-ledger.jsonl` へ書く。その後 `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-id-any -- .venv/bin/python scripts/check_x_ledger.py .scratch/bad-ledger.jsonl data/sources.json --id-any`。`台帳 2 件（実質的 1 件）`、`OK: 検証を通った`、exit `0`。
- **他チャンネル形式（id 形式の FAIL）。** 同じファイルから `--id-any` を外す。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-id-numeric-fail -- .venv/bin/python scripts/check_x_ledger.py .scratch/bad-ledger.jsonl data/sources.json`。`FAIL 2 件:` と、URL 化した2行それぞれの `id が数字の文字列でない` が出て exit `1`。（source_id を実在 id にしていれば、この FAIL は id 形式のみで2件になる。2026-11-23 の実走で確認。）`--id-any` が実際に何を許しているかは、この差分で証明する。
- **FAIL 注入。** 実質的な行の `links` だけを `null` にした2行を作る（`.venv/bin/python -` で `substantive` が `true` の最初の行を選び、`links = None` にして `.scratch/bad-ledger.jsonl` へ書く）。`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-fail-unlinked -- .venv/bin/python scripts/check_x_ledger.py .scratch/bad-ledger.jsonl data/sources.json`。`FAIL 1 件:` と `- L2 (id=2073217593725407559): 実質的な投稿のリンク先が未確認 (links=null)`、exit `1`。行番号と id が出力に含まれることを確認する。
- **警告の確認。** 先頭の非実質的な行だけを残して `links: null` にしたファイルを `.scratch/bad-ledger.jsonl` へ書き、`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-warn-non-substantive -- .venv/bin/python scripts/check_x_ledger.py .scratch/bad-ledger.jsonl data/sources.json` を走らせる。出力に `実質的でない投稿のリンク未確認: 1 件` が出るが `FAIL` は出ず、exit `0`。
- **証跡。** `$A/ledger-*.cmd` / `.stdout` / `.stderr` / `.exit` を残す。FAIL ケースでは `.stdout` に FAIL 一覧が入っていることを確認する。Cleanup で `.scratch/bad-ledger.jsonl` は消すが、証跡は消さない。

## Gotchas

- 非実質的な行の `links: null` は FAIL にならない。実データにも常時 586 件ある。先頭の行を壊すだけでは FAIL を再現できないので、`substantive: true` の行を選ぶこと。
- id は既定で数字の文字列のみ。URL やスラッグの台帳に `--id-any` を付け忘れると、本来見たい FAIL の前に id 形式の FAIL が出る。
- `source_id` は `data/sources.json` に実在する id でなければならない。適当な文字列を入れると別の FAIL が増えて、リンク確認の検証が汚れる。
- `links: []` は「確認済みでリンクなし」、`links: null` は「未確認」。空配列に書き換えて FAIL を消すと、検査する性質そのものを壊している。
- 仮ファイルは `.scratch/` に置く。正本の `data/x-ledger.jsonl` を書き換えて FAIL を再現してはならない。
