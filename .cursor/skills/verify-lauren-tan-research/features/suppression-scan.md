# 抑制指定の走査

`check-suppressions.sh` は、指定した git 差分範囲（または HEAD のツリー全体）の追加行を走査し、lint や型チェックの抑制指定（`noqa` や `eslint-disable` など）を報告する。「範囲が使えないときに黙って合格しない」ことが、このゲートの重要な性質である。

## Sub-features

- `suppression-range` — 到達可能な git 範囲を指定し、違反なしで exit 0 を返す。
- `suppression-tree` — 範囲を省略して HEAD ツリー全体を走査し、既知の違反を報告する。
- `suppression-unreachable-range` — 到達不能な範囲を指定し、ツリー走査へ切り替えずに exit 2 で止まる。
- `suppression-warning-with-link` — 抑制指定と同じ行に根拠リンクがある場合は警告として扱う。

## How to get to it (user POV)

- `sh scripts/check-suppressions.sh 'HEAD~1..HEAD'` と範囲を明示して走らせる（コミット前の検査）。
- `sh scripts/check-suppressions.sh` と範囲を省略して走らせる（ツリー全体の棚卸し）。
- force push で `before` が到達不能になった範囲を渡し、黙って合格しないことを確認する。
- 抑制指定の行に課題リンクを添えた場合に、違反ではなく警告になることを確認する。

## Driving it with verify_ltr.py

Preconditions:

- `git rev-parse --show-toplevel` がこのリポジトリの root を返す。
- HEAD が `e9554c7`（2026-11-21 の/docs 統合）で、`HEAD~1` が到達可能。
- この feature はファイルを書かない。

- **範囲指定。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-range -- sh scripts/check-suppressions.sh 'HEAD~1..HEAD'`。stdout が空で exit `0`。直前のコミットに抑制指定が無いことを確認する。
- **範囲なし（既知の違反）。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-tree -- sh scripts/check-suppressions.sh`。`違反（抑制指定）: scripts/hooks/pre-commit: ... # shellcheck disable=SC2086` と `違反（抑制指定）: scripts/setup-env.sh: ... # shellcheck disable=SC1091` の2件が出て、`check-suppressions: 抑制指定が 2 件見つかりました（警告 0 件）...`、exit `1`。これらは既知の既定値で、ここでは「範囲を省略すると検出対象が広がる」ことを示す。範囲指定の経路が PASS したからといって、ツリー全体がクリーンだと報告しない。
- **到達不能な範囲。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-unreachable-range -- sh scripts/check-suppressions.sh '0000000000000000000000000000000000000000..HEAD'`。`check-suppressions: 指定された範囲が使えません: 000...HEAD`、exit `2`。stdout が空でも「合格」と報告しない。範囲が使えない場合はツリー走査へ黙って切り替えないという契約を、この exit 2 で証明する。
- **証跡。** `$A/suppression-*.stdout` と `$A/suppression-*.exit` を残す。3経路の exit が `0` / `1` / `2` と異なることを対応表にして記録する。

## Gotchas

- 範囲省略時の2件（`shellcheck disable`）は既知の違反で、この feature の失敗ではない。スクリプトは根拠リンクの有無を警告と違反に分けるが、この2件は違反側として数えられる。規約の例外に当たるかは muse-workspace README「コメント」の判断であり、このスキルは判定しない。
- 範囲指定 `HEAD~1..HEAD` の結果は HEAD に依存する。HEAD が変わったら期待値（stdout 空・exit 0）を再確認する。期待値を満たさない場合は、スクリプトの不具合ではなく対象コミットの差分を疑う。
- 空の stdout を「問題なし」と読まない。exit code とセットで読む。特に exit 2 は実行エラーで、黙って次へ進んではならない。
- Markdown と JSON（文書・データ）とスクリプト自身は走査対象外。範囲内に `.md` の変更だけがある場合、stdout が空になるのは正しい。
- このスクリプトは Git の範囲表記を解釈するため、リポジトリの外では実行できない。
