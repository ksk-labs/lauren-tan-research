# lauren-tan-research 検証マップ

このディレクトリは、CLI・台帳データ・生成ビューのユーザー-facing な挙動を検証するための管理された正本である。Drive する前にこの索引を読み、該当する feature ファイルをレシピとして使う。このリポジトリは Web アプリではないため、ブラウザ操作は存在しない。主面は `scripts/` の CLI と、それらが読み書きする `data/` の JSONL/JSON、`docs/` の生成ブロックである。

## Baseline preconditions

- 対象は `/Users/yoshi_dai/repos/lauren-tan-research` の専用 checkout。共有中の作業コピーでは起動しない。
- `sh scripts/setup-env.sh` を先に一度実行し、`.venv/bin/python` を用意する（依存は標準ライブラリのみ）。
- `.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py seed` が `.scratch/x-sweep-state.json` と `.scratch/x-catchup-state.json` を用意する。`generate_toolstack_header.py` の入力に必要な検証用の足場で、既にあるファイルは上書きせず無いものだけを埋める。`x-catchup-state.json` は 2026-12-03 以降 main で tracked のため、クリーンな clone でも存在する。
- `verify_ltr.py doctor` が `READY: ... 件数=(1051, 3909, 983) ...` を返すこと。件数が違う checkout では、このマップの期待値を書き換えずに理由を報告する。
- X / GitHub / Google Drive へのアクセス、対象者（@poteto）への書き込み、リモートへの push はこのマップの範囲外。すべてローカルの読み取りとローカルの一時ファイルで完結する。
- `docs/tool-stack.md` は tracked ファイル。`toolstack-freshness` の再生成経路はこれを書き換えるため、Cleanup で必ず戻す。

## Driving conventions

- 全コマンドを repo root で実行し、`verify_ltr.py capture --artifact-dir "$A" --id <feature-id> -- <command...>` で包む。cmd / stdout / stderr / exit が `$A` に残る。
- 引数、パス、フラグは字面どおりに書く。引用符や `--check` の有無を勝手に変えない。
- 各レシピは Baseline 状態から始める。直前の feature が残した変更を引き継がない。
- FAIL ケースの仮ファイルは `.scratch/` にだけ作る。正本の `data/*.jsonl`、`data/sources.json`、`docs/*.md` は書き換えない（生成ブロックの再生成だけが例外で、Cleanup で戻す）。
- 読み取り-only のゲートと、ファイルを書く再生成を混ぜない。混ぜた場合は `git status --short` でどちらが書いたかを切り分ける。

## Proof and skip reporting

- ユーザーが実際に走らせるコマンド（引数なし／明示パス／範囲指定／フラグ）を叩く。内部関数を直接呼んで通さない。
- アクションとその結果の状態の両方を残す。exit code だけ、最終行だけでは不十分。
- 副次効果を見る。ゲートなら FAIL 一覧、再生成なら `git diff`、dry-run なら「ファイルが無変更であること」を観測する。
- 証跡ファイル名に feature id と entry point を対応させる（例: `ledger-fail-unlinked.stdout`）。
- 到達できなかった経路は、試したコマンドと満たせなかった前提をそのまま記録する。別経路で通ったことを「検証済み」と報告しない。
- モックは使わない。外部サービスの境界を偽造しない。

## Feature entry contract

各 feature ファイルは H1 タイトルと、ユーザーから見た挙動を一文で書いた段落で始まる。その後、次の4つの H2 をこの順でだけ使う。

1. `Sub-features` — 短い id と、各挙動を1行で列挙する。
2. `How to get to it (user POV)` — ユーザーが取りうるすべての入口を列挙する。
3. `Driving it with verify_ltr.py` — `Preconditions:` で始まり、各ユーザー操作を正確なコマンドと観測できる結果に対応づけたラベル付き箇条書きを使う。
4. `Gotchas` — 検証を無駄にする、または無効にする落とし穴を列挙する。

実装の詳細はマップに書かない。ユーザー経路、安定したハンドル（コマンド名・パス・フラグ）、必要な状態、観測できる証明だけを書く。

## Features

- [台帳スキーマのゲート](./ledger-schema-gate.md) — 引数なし／明示パス／`--id-any`、実質的行のリンク未確認 FAIL、非実質的行の警告だけの PASS。
- [網羅表と台帳の照合](./coverage-reconciliation.md) — 月別件数の一致、明示パス、転記ずれの FAIL、想定外の月行。
- [ツール総覧の鮮度](./toolstack-freshness.md) — `--check` のドライラン、状態ファイル変化からの再生成、差分の閉じ込めと冪等性。
- [行数ラチェットと恒常テスト](./line-count-ratchet.md) — 警告つき合格と、故障ケース18件のテストスイート。
- [抑制指定の走査](./suppression-scan.md) — git 範囲指定、範囲なしの既知違反、到達不能な範囲の exit 2。
