# feature map（機能地図）

このファイルは生成物である。生成は `scripts/generate_feature_map.py` がリポジトリの構造と README・docs から機械的に行う。手で編集しない。
再生成: `python3 scripts/generate_feature_map.py`、照合のみ: 同スクリプトに `--check`。
生成が決定的であるため、コードベースが変化したら再生成して差分を確認する（変化駆動）。あわせて日次確認（lauren-tan-toolstack-freshness-daily）が`--check` で鮮度を点検する。

- 対象リポジトリ: lauren-tan-research
- 収録ファイル数: 64

## 主要機能（README の節見出し）

- 正本（source of truth）（所在: README.md）
- 構成（所在: README.md）
- 信頼性の格付け（定義の正はこの節）（所在: README.md）
- 月次追跡（所在: README.md）
- 復元方法（所在: README.md）

## 機能の一覧（所在別）

### .cursor

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| SKILL.md | `.cursor/skills/verify-lauren-tan-research/SKILL.md` | verify-lauren-tan-research |
| README.md | `.cursor/skills/verify-lauren-tan-research/features/README.md` | lauren-tan-research 検証マップ |
| coverage-reconciliation.md | `.cursor/skills/verify-lauren-tan-research/features/coverage-reconciliation.md` | 網羅表と台帳の照合 |
| ledger-schema-gate.md | `.cursor/skills/verify-lauren-tan-research/features/ledger-schema-gate.md` | 台帳スキーマのゲート |
| line-count-ratchet.md | `.cursor/skills/verify-lauren-tan-research/features/line-count-ratchet.md` | 行数ラチェットと恒常テスト |
| suppression-scan.md | `.cursor/skills/verify-lauren-tan-research/features/suppression-scan.md` | 抑制指定の走査 |
| toolstack-freshness.md | `.cursor/skills/verify-lauren-tan-research/features/toolstack-freshness.md` | ツール総覧の鮮度 |
| verify_ltr.py | `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py` | lauren-tan-research 検証用の小型ハーネス。 |

### .github

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| actionlint.yaml | `.github/actionlint.yaml` | actionlint の設定。 |
| dependabot.yml | `.github/dependabot.yml` | Dependabot の設定 |
| checks.yml | `.github/workflows/checks.yml` | 検査ワークフロー |
| gate.yml | `.github/workflows/gate.yml` | マージ関門（merge-gate） |

### .pysa-models

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| models.pysa | `.pysa-models/models.pysa` | （説明の抽出対象外） |

### .scratch

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| x-catchup-state.json | `.scratch/x-catchup-state.json` | キー: follow, goal, last_digest_at, last_integration, last_run_at, note |

### data

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| blog-ledger.jsonl | `data/blog-ledger.jsonl` | （説明の抽出対象外） |
| decks-ledger.jsonl | `data/decks-ledger.jsonl` | （説明の抽出対象外） |
| episodes-ledger.jsonl | `data/episodes-ledger.jsonl` | （説明の抽出対象外） |
| github-ledger.jsonl | `data/github-ledger.jsonl` | （説明の抽出対象外） |
| sources.json | `data/sources.json` | ローレン・タン調査の情報源一覧。このファイルが単一の正であり、時系列記録（docs/timeline.md）からは id で参照する。格付け（grade）の定義の正は README.md の「信頼性の格付け」。各エントリは実在を確認できたも |
| vault-manifest.jsonl | `data/vault-manifest.jsonl` | （説明の抽出対象外） |
| videos-ledger.jsonl | `data/videos-ledger.jsonl` | （説明の抽出対象外） |
| x-ledger.jsonl | `data/x-ledger.jsonl` | （説明の抽出対象外） |

### docs

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| adoption-candidates.md | `docs/adoption-candidates.md` | 採用候補台帳：ローレン・タンの手法を私たちの環境へ |
| capture-conventions.md | `docs/capture-conventions.md` | 取得の共通規約（正本） |
| claims-audit.md | `docs/claims-audit.md` | 主張の監査：ローレン・タン調査 |
| decision-record-template.md | `docs/decision-record-template.md` | 決定記録テンプレート |
| merge-gate-design.md | `docs/merge-gate-design.md` | マージ関門（merge-gate）の設計 |
| open-questions.md | `docs/open-questions.md` | 未解決の問い：ローレン・タン調査 |
| 2027-01-02-toolstack-freshness.md | `docs/pr-gate-evidence/2027-01-02-toolstack-freshness.md` | PR ready ゲート証跡（2027-01-02、ツール総覧ヘッダ日次確認） |
| project-record-template.md | `docs/project-record-template.md` | プロジェクト記録テンプレート |
| project-record.md | `docs/project-record.md` | プロジェクト記録：ローレン・タン調査 |
| readme-template.md | `docs/readme-template.md` | <プロジェクト名> |
| research-capture-template.md | `docs/research-capture-template.md` | 調査取得の雛形（research-capture-template） |
| research-report-template.md | `docs/research-report-template.md` | 調査レポートテンプレート |
| timeline.md | `docs/timeline.md` | 時系列記録：ローレン・タン |
| tool-stack.md | `docs/tool-stack.md` | ローレン・タンが使用しているサービス・ツール・モデルの総覧 |
| x-coverage.md | `docs/x-coverage.md` | X 調査の網羅状態：ローレン・タン（@poteto） |
| x-sweep-procedure.md | `docs/x-sweep-procedure.md` | X 調査の手順（正本） |

### scripts

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| check-suppressions.sh | `scripts/check-suppressions.sh` | !/bin/sh |
| check_doc_accompaniment.py | `scripts/check_doc_accompaniment.py` | 差分連動の文書更新チェック（仕組みの変更に文書の同伴を求める機械検査）。 |
| check_line_counts.py | `scripts/check_line_counts.py` | ファイル行数の決定的チェック（読み手負荷の規約の機械検査）。 |
| check_x_coverage.py | `scripts/check_x_coverage.py` | 網羅表（docs/x-coverage.md）の月別件数と X 台帳の実測値の照合。 |
| check_x_ledger.py | `scripts/check_x_ledger.py` | 調査の台帳（JSONL）の検証。取得の共通規約（docs/capture-conventions.md）の |
| generate_feature_map.py | `scripts/generate_feature_map.py` | リポジトリの構造と README・docs から feature map（機能地図）を生成する。 |
| generate_toolstack_header.py | `scripts/generate_toolstack_header.py` | ツール総覧（docs/tool-stack.md）の冒頭ブロックの宣言値を正本データから生成する。 |
| commit-msg | `scripts/hooks/commit-msg` | （説明の抽出対象外） |
| pre-commit | `scripts/hooks/pre-commit` | （説明の抽出対象外） |
| pre-push | `scripts/hooks/pre-push` | （説明の抽出対象外） |
| install-hooks.sh | `scripts/install-hooks.sh` | !/bin/sh |
| line-count-baseline.json | `scripts/line-count-baseline.json` | キー: exceptions, excluded, hard_cap, over_cap, soft_target, version |
| merge_gate.py | `scripts/merge_gate.py` | merge-gate: fork PR の自動マージ関門。 |
| refresh_toolstack_header.py | `scripts/refresh_toolstack_header.py` | ツール総覧（docs/tool-stack.md）の冒頭ブロックの鮮度を回復する駆動スクリプト。 |
| setup-env.sh | `scripts/setup-env.sh` | !/usr/bin/env bash |
| test_line_counts.py | `scripts/test_line_counts.py` | 行数チェック（scripts/check_line_counts.py）の恒常テスト。 |

### （ルート）

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| .editorconfig | `.editorconfig` | （説明の抽出対象外） |
| .env.example | `.env.example` | （説明の抽出対象外） |
| .gitignore | `.gitignore` | （説明の抽出対象外） |
| .pyre_configuration | `.pyre_configuration` | （説明の抽出対象外） |
| .python-version | `.python-version` | （説明の抽出対象外） |
| AGENTS.md | `AGENTS.md` | AGENTS.md（常駐命令）：ローレン・タン調査 |
| CHANGELOG.md | `CHANGELOG.md` | 変更履歴 |
| README.md | `README.md` | lauren-tan-research |
| pyproject.toml | `pyproject.toml` | Python の標準ツール設定（ruff）。 |
| requirements.txt | `requirements.txt` | （説明の抽出対象外） |

## docs の見出し索引

- 採用候補台帳：ローレン・タンの手法を私たちの環境へ（所在: `docs/adoption-candidates.md`）
- 取得の共通規約（正本）（所在: `docs/capture-conventions.md`）
- 主張の監査：ローレン・タン調査（所在: `docs/claims-audit.md`）
- 決定記録テンプレート（所在: `docs/decision-record-template.md`）
- マージ関門（merge-gate）の設計（所在: `docs/merge-gate-design.md`）
- 未解決の問い：ローレン・タン調査（所在: `docs/open-questions.md`）
- PR ready ゲート証跡（2027-01-02、ツール総覧ヘッダ日次確認）（所在: `docs/pr-gate-evidence/2027-01-02-toolstack-freshness.md`）
- プロジェクト記録テンプレート（所在: `docs/project-record-template.md`）
- プロジェクト記録：ローレン・タン調査（所在: `docs/project-record.md`）
- <プロジェクト名>（所在: `docs/readme-template.md`）
- 調査取得の雛形（research-capture-template）（所在: `docs/research-capture-template.md`）
- 調査レポートテンプレート（所在: `docs/research-report-template.md`）
- 時系列記録：ローレン・タン（所在: `docs/timeline.md`）
- ローレン・タンが使用しているサービス・ツール・モデルの総覧（所在: `docs/tool-stack.md`）
- X 調査の網羅状態：ローレン・タン（@poteto）（所在: `docs/x-coverage.md`）
- X 調査の手順（正本）（所在: `docs/x-sweep-procedure.md`）
