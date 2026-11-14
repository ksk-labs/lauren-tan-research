# AGENTS.md（常駐命令）：ローレン・タン調査

このリポジトリで作業するすべてのエージェントへの常駐命令。状態と決定の正本はプロジェクト記録であり、ここには複写しない。

## 最初に読むもの

- `docs/project-record.md`: このプロジェクトの正本記録。作業前に必ず読むこと。
- 規約の正本: リポジトリ `ksk-muse-bot/muse-workspace` の README。

## 適用フローの指定

- 適用フロー: 調査（一次情報の台帳＋時系列記録のパイプライン）

この指定が固定するのは進め方の手順だけであり、判断の所在は従来どおり変わらない。

## 常駐命令

- 記録の根拠は一次情報を最優先する。格付け3（第三者の要約・解説）を主張の単独根拠にしない（格付けの定義は README.md が正）。
- 根拠にする情報源は、まず `data/sources.json`（単一の正）へ登録してから使う。時系列記録からは id で参照する。
- 分からないことは、分からないまま記録に残さない。`docs/open-questions.md` に問いとして追加し、調査の対象に含める。
- 対象者（ローレン・タン）のアカウントへは、原則として読み取りのみ。投稿・返信・いいね・リポスト・ブックマーク・DM はしない。例外として、@poteto のフォローと投稿通知の設定は許可する（ユーザー決定 2026-10-31：Muse が投稿するわけではないため可。決定の正本はプロジェクト記録の決定履歴）。
- Muse 専用アカウントの境界と、ユーザーに関する情報を外部へ投稿しないことの一般則は `~/AGENTS.md` の当該項目が正であり、ここには複写しない。
- 再開時にこの記録と実態のずれを見つけたら、`docs/project-record.md` の「課題・問題」へ記録する（配線先: repo-doc:lauren-tan-research/docs/project-record.md）。

## コマンド

- 使う: GitHub への読み書きは `~/workspace/custom-connectors/custom.github-ksk-bot/bin/gh_api.py` 経由のみ（使い方は同ディレクトリの CONNECTOR.md）。
- 使わない: git の直接操作（この作業コピーは API 経由で同期する）。

## 参照

- プロジェクト記録: `docs/project-record.md`
- ローカル作業コピー: ~/workspace/lauren_tan_research/
- 規約の正本: `ksk-muse-bot/muse-workspace` の README
