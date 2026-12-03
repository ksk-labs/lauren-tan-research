# ツール総覧の鮮度

`docs/tool-stack.md` の冒頭生成ブロックは、正本データ（情報源台帳、X 台帳、`.scratch/` の2つの状態ファイル）から決定的に生成される。ユーザーは `--check` で鮮度を確認し、ずれがあれば再生成して、差分がブロック内だけに閉じていることを確認する。この feature は「生成ビューが正本の変化に反応するか」を証明する。

## Sub-features

- `header-check` — `generate_toolstack_header.py --check` で生成値との一致を確認する。
- `refresh-check-fresh` — `refresh_toolstack_header.py --check` が FRESH を返し、ファイルを書かない。
- `refresh-check-stale` — 状態ファイルを変えて STALE を返させ、再生成を保留する。
- `refresh-apply` — フラグなしで再生成し、REGENERATED とブロック内の差分を出す。
- `refresh-idempotent` — 再生成をもう一度走らせ、変化が無いことを確認する。

## How to get to it (user POV)

- `python3 scripts/generate_toolstack_header.py --check` を走らせる（生成そのものはしない照合）。
- `python3 scripts/refresh_toolstack_header.py --check` を走らせる（鮮度確認だけ）。
- 状態ファイルを書き換えた後に `python3 scripts/refresh_toolstack_header.py` を走らせ、ブロックが更新されるのを見る。
- 再生成の前後で `git diff -- docs/tool-stack.md` を読み、生成マーカーの外側が1バイトも変わっていないことを確認する。

## Driving it with verify_ltr.py

Preconditions:

- `verify_ltr.py doctor` が READY。生成ブロックの宣言値 `(1051, 3909, 983)` が実測と一致している。
- `docs/tool-stack.md` が clean で、ユーザーの未コミット変更が無い。
- `verify_ltr.py seed` が用意した `.scratch/x-sweep-state.json` と `.scratch/x-catchup-state.json` が存在する（`x-catchup-state.json` は main で tracked）。

- **生成値との照合。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id header-check -- .venv/bin/python scripts/generate_toolstack_header.py --check`。`OK: 冒頭ブロックは生成値と一致`、exit `0`。
- **FRESH のドライラン。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id refresh-check-fresh -- .venv/bin/python scripts/refresh_toolstack_header.py --check`。`FRESH: 冒頭ブロックは生成値と一致している（再生成は不要）`、exit `0`。続けて `git status --short` と `git diff -- docs/tool-stack.md` を取り、差分が空であることを `$A/toolstack.fresh.gitdiff.txt` に残す。`--check` が何をスキップしたかは、この無変更の観測で証明する。
- **状態の変化を注入。** `.scratch/x-sweep-state.json` の `status` を `complete` から `running` へ書き換える（`.venv/bin/python -` で json を読み書きする。正本データは触らない）。変更前のブロックを `$A/tool-stack.before.md` に保存しておく。
- **STALE のドライラン。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id refresh-check-stale -- .venv/bin/python scripts/refresh_toolstack_header.py --check`。`STALE: 冒頭ブロックが生成値と異なる（--check のため再生成はしていない）`、exit `1`。ここでも `git diff -- docs/tool-stack.md` が空であることを確認する。
- **再生成。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id refresh-apply -- .venv/bin/python scripts/refresh_toolstack_header.py`。`REGENERATED: 冒頭ブロックを再生成した（差分はブロック内に閉じている）`、exit `0`。stdout の `-` / `+` 行に `status` の変化が反映されていること。変更後のブロックを `$A/tool-stack.after.md` に保存し、`git diff -- docs/tool-stack.md` を `$A/toolstack.gitdiff.txt` に残す。差分の `@@` 範囲が `<!-- 生成ブロック開始` と `<!-- 生成ブロック終了` の内側だけにあることを目視する。
- **冪等性。** 同じコマンドをもう一度走らせる（`--id refresh-idempotent`）。今度は `FRESH`、exit `0`、差分は増えない。`git diff -- docs/tool-stack.md` が先ほどとバイト単位で同じことを確認する。
- **証跡。** before / after / gitdiff の3点が揃って初めて「変化が生成ビューへ伝播し、かつ副次効果が閉じ込められた」と報告できる。exit code だけでは不十分。

## Gotchas

- `.scratch/x-sweep-state.json` はリポジトリに含まれず、クリーンな clone には無い。`seed` が生成ブロックから逆算した検証用の値で埋める（実行中のオリジナル状態ファイルではない）。`.scratch/x-catchup-state.json` は 2026-12-03 以降 tracked なので、clone 済みの値がそのまま入る。この差は報告に明記する。
- tracked の `x-catchup-state.json` の `watermark_from` が生成ブロックの宣言（「〜 以降」）より古いと、`--check` は NG になる。これはスキルではなく正本データの不整合（キャッチアップ実行が状態ファイルを commit し忘れた等）なので、**再生成で宣言を古い方へ下げず**、どちらが正しいかを data 側の記録で確かめてから報告する。
- `seed` は既存の状態ファイルを上書きせず、無いものだけを作る（exit `0`）。別ランの足場や tracked の `x-catchup-state.json` が残っていても消さない。Cleanup で消すのは `seed` が新規作成した `x-sweep-state.json` だけ。
- `refresh_toolstack_header.py` は `docs/tool-stack.md` という **tracked** ファイルを書く。`--check` を付けずに走らせたら、Cleanup で `git checkout -- docs/tool-stack.md` するのを忘れない。
- FRESH は「生成スクリプトの出力と現在のブロックが一致する」という意味であって、正本データが正しいという意味ではない。データ自体の妥当性は `ledger-schema-gate` と `coverage-reconciliation` が担う。
- 差分がブロック外へ出た場合、スクリプトは `ABNORMAL` と出して exit `2` になる。このとき `docs/tool-stack.md` をプッシュに含めてはならない。このスキルはそもそも push しない。
- 状態ファイルの `updated_at` を変えると「最終更新日」行も変わる。status だけを変えれば、変化する行を1つに絞れて証跡が読みやすくなる。
