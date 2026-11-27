# マージ関門（merge-gate）の設計

## 目的

fork からの PR について、PR 本文の様式・変更範囲の一致・checks の success・
独立レビューの合格記録を決定的に検証し、すべて揃った場合にだけ上流の GitHub
Actions がマージする。判定とマージの Muse 依存（exec の回復待ち）を脱却する。
設計の正本（全体の経緯と型A／型Bの権利の渡し方を含む）は
orca-grok-reproduction/docs/design-record.md。

## 構成

- `.github/workflows/gate.yml`: 起動条件と権限。判定の本体は `scripts/merge_gate.py`。
- 権限: `contents: write`（マージ）、`pull-requests: write`（マージと PR の
  操作）、`checks: read`（判定の3点目でヘッドの check runs を読む。無いと
  API が 403 になり関門は判定前に落ちる）、`issues: write`（未通過の理由と
  マージ報告のコメント投稿。PR へのコメントは issues の経路を使うため）。
- `scripts/merge_gate.py`: 判定とマージを行うスクリプト。API 経由のメタデータのみで判定する。

## 判定の4点

1. PR 本文の様式: 目的・変更範囲・完了条件の3節と、フロー分岐の自己申告行
   `- フロー分岐: <分岐名>（補足）`（分岐名は登録済みの語彙から1つ）。
2. 変更範囲の一致: 変更範囲の節に、実際の差分の全ファイルが列挙されていること。
3. checks: ヘッドコミットの check runs（関門自身の run を除く）がすべて
   completed かつ success であること。
4. 独立レビューの合格記録: PR 上のコメントに「独立レビュー合格記録」の標題行と
   「判定: 合格」の行があり、対象ヘッドが現在のヘッドと一致すること。
   投稿者は PR の作成者と別人であること。その後に差し戻しの記録が無いこと。

4点が揃わない場合、関門はマージしない（fail-closed）。判定に失敗した場合は、
コメントで未通過の理由を PR 上に残す（レビュー投稿が起因のときのみ）。

## 安全性の要点

- 起動は `pull_request_target` と `issue_comment`。PR 側のコードはチェックアウト
  しない（base＝main のみ）。fork 側のコードが関門を動かすことはない。
- workflow 定義は main 側にあり、PR からは改変できない。
- 対象は fork からの PR のみ（ヘッドが上流リポジトリ自身・draft・main 以外は対象外）。
- マージはヘッド SHA でピン留めする（`sha` フィールド）。
- マージコミットのメッセージには `Executor: integrator` のトレーラを入れる。
- 実質的な変更かどうかの線引き（規約・担保の仕組み・秘密情報など）は関門では
  判定せず、Engineering Lead の振り分けと dr eggbot の監査に委ねる。

## 既知の性質

- ヘッドに重複 run が残る PR は、関門の「全 run success」規則では fail-closed に
  マージ拒否になる。人手の手順より厳しい側に倒れる。
- 関門が GITHUB_TOKEN でマージしたコミットは push の workflow を起動しない
  （GitHub の仕様）。マージコミットの checks 確認は監査側の扱いになる。

## ランナー

VM の self-hosted ランナー（muse-vm）。Mac のランナーは未登録のため、追加する
場合は `gate.yml` の `runs-on` のラベルを増やす。
