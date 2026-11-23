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
- `HEAD~1` が到達可能であること。HEAD は特定のコミットに固定しない（2026-11-23 の実走では `76fcc47`）。範囲指定の期待値は直前コミットの差分に依存するため、実行前に `git log -1 --oneline` と `git diff --stat HEAD~1..HEAD` で対象を確認する。
- この feature は原則としてファイルを書かない。例外は警告／違反の分岐の試作で、専用 worktree 内に仮ファイルをローカル commit する場合だけ（後述）。

- **範囲指定。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-range -- sh scripts/check-suppressions.sh 'HEAD~1..HEAD'`。stdout が空で exit `0`。直前のコミットに抑制指定が無いことを確認する。
- **範囲なし（既知の違反）。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-tree -- sh scripts/check-suppressions.sh`。`違反（抑制指定）: scripts/hooks/pre-commit: ... # shellcheck disable=SC2086` と `違反（抑制指定）: scripts/setup-env.sh: ... # shellcheck disable=SC1091` の2件が出て、`check-suppressions: 抑制指定が 2 件見つかりました（警告 0 件）...`、exit `1`。これらは既知の既定値で、ここでは「範囲を省略すると検出対象が広がる」ことを示す。範囲指定の経路が PASS したからといって、ツリー全体がクリーンだと報告しない。
- **到達不能な範囲。** `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-unreachable-range -- sh scripts/check-suppressions.sh '0000000000000000000000000000000000000000..HEAD'`。`check-suppressions: 指定された範囲が使えません: 000...HEAD`、exit `2`。stdout が空でも「合格」と報告しない。範囲が使えない場合はツリー走査へ黙って切り替えないという契約を、この exit 2 で証明する。
- **警告と違反の分岐。** この経路は差分範囲を走査するため、専用 worktree で仮ファイルをローカル commit して範囲を作る（push しない）。`echo probe  # noqa: see https://example.com/issue-1` を1行持つ `suppression-warning-probe.sh` を commit し、`.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppression-warning-with-link -- sh scripts/check-suppressions.sh 'HEAD~1..HEAD'`。`警告（リンク付き抑制、レビューで判断）: ...` と `リンク付き抑制が 1 件あります` が出て exit `0`。次に URL を外した `suppression-violation-probe.sh` だけを別コミットし、同じ範囲で `--id suppression-warning-with-link-control` を走らせる。`違反（抑制指定）: ...` が出て exit `1`。URL の有無だけが警告／違反を分けることを、この対照で証明する（2026-11-23 の実走で確認）。
- **証跡。** `$A/suppression-*.stdout` / `.stderr` / `.exit` を残す。5経路の exit が `0`（範囲指定） / `1`（範囲なし） / `2`（到達不能） / `0`（警告付き） / `1`（対照の違反）と分かれることを対応表にして記録する。試作で作ったローカル commit は、記録しておいた元の HEAD へ `git reset --hard <元HEAD>` で戻す。専用 worktree 内だけで行い、リモートへ push しない。`$A` は gitignore 済みなので、reset 後も証跡は残る。

## Gotchas

- 範囲省略時の2件（`shellcheck disable`）は既知の違反で、この feature の失敗ではない。スクリプトは根拠リンクの有無を警告と違反に分けるが、この2件は違反側として数えられる。規約の例外に当たるかは muse-workspace README「コメント」の判断であり、このスキルは判定しない。
- 範囲指定 `HEAD~1..HEAD` の結果は HEAD に依存する。HEAD が変わったら期待値（stdout 空・exit 0）を再確認する。期待値を満たさない場合は、スクリプトの不具合ではなく対象コミットの差分を疑う。
- 空の stdout を「問題なし」と読まない。exit code とセットで読む。特に exit 2 は実行エラーで、黙って次へ進んではならない。
- Markdown と JSON（文書・データ）とスクリプト自身は走査対象外。範囲内に `.md` の変更だけがある場合、stdout が空になるのは正しい。
- このスクリプトは Git の範囲表記を解釈するため、リポジトリの外では実行できない。
- 警告／違反の分岐は差分範囲を走査するため、試作ファイルのローカル commit が必須（未 commit の作業ツリー変更は `git diff HEAD~1..HEAD` に載らない）。push はしない。
- 警告側と違反側は別コミットにして、各範囲に1ファイルだけ含める。両方を同じコミットに入れると両方の行が出て対照にならない。
- 試作ファイルは `*.md` / `*.json` / `scripts/check-suppressions.sh` / `data/evaluator-faults/*` では走査されない。`.sh` などを使うこと。
