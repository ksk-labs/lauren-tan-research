---
name: verify-lauren-tan-research
description: "lauren-tan-research（一次情報の台帳＋時系列記録を維持する Python/JSONL/Markdown リポジトリ）の CLI 検証スキル。台帳ゲート、網羅表照合、ツール総覧の鮮度、行数ラチェット、抑制指定スキャンを実際のコマンドで走らせ、証跡を残すときに使う。"
---

# verify-lauren-tan-research

このリポジトリは Web アプリでもサービスでもない。ユーザーが触るのは `scripts/` の CLI、`data/` の JSONL/JSON、`docs/` の手書き文書と生成ビュー、そして Git フックと CI である。したがって検証の対象は「サーバの起動」ではなく、**正本データを変えたときにゲートと生成ビューが期待どおり反応するか**である。

- 主面: CLI（Python 3 / 標準ライブラリのみ）＋ JSONL/JSON/Markdown の正本データ
- 副面: Git フック（`scripts/hooks/`）、GitHub Actions（`.github/workflows/checks.yml`、self-hosted `muse-vm`）。CI そのものはこのスキルでは起動しない
- ハーネス: `helpers/verify_ltr.py`（seed / doctor / capture）
- 絶対に触らない: 対象者（@poteto）のアカウントへの書き込み、リモートへのプッシュ。`~/workspace/lauren_tan_research/` が存在しても、このスキルはそれをDriveしない

## Launch

専用の checkout を使う。複数ランが同じ checkout の `docs/tool-stack.md` や `.scratch/` を同時に触ると結果が壊れるため、共有中の作業コピーでの実行は拒否する。このスキルが対象とするのは `/Users/yoshi_dai/repos/lauren-tan-research`（ private、`main`）である。

```sh
cd /Users/yoshi_dai/repos/lauren-tan-research
RUN_ID=$(date -u +%Y%m%dT%H%M%SZ)
A="$PWD/.cursor/skills/verify-lauren-tan-research/artifacts/$RUN_ID"
chmod +x .cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py
sh scripts/setup-env.sh
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py seed
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py doctor
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id doctor -- .cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py doctor
```

`setup-env.sh` は `.python-version` を見て `.venv` を作る。依存は標準ライブラリのみなので pip install は走らない。`seed` は `.scratch/x-sweep-state.json` と `.scratch/x-catchup-state.json` を検証用の足場として作り、**既にある状態ファイルは上書きせず、無いものだけを埋める**。`x-catchup-state.json` は 2026-12-03 以降 main で tracked なので、クリーンな clone でも最初から存在する。どちらも `generate_toolstack_header.py` の入力に必要。

**健全（Ready）の判定**: `doctor` が `READY: root=... 件数=(1051, 3909, 983) 状態ファイル=2件 生成ブロック=一致` を出力し、終了コード 0 になること。プロセスが立ち上がっただけでは Ready ではない。台帳・情報源・状態ファイル・生成ブロックの4つが揃って初めて Ready である。

**Teardown**: Cleanup 節を必ず実行する。プロセスは常住しないため kill 対象はない。

## Doctor

何かおかしいと感じたら、まず次だけを実行する（読み取り専用で、ファイルを書かない）:

```sh
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py doctor
```

これは git root、必須ファイル、`.venv/bin/python`、2つの状態ファイル、`docs/tool-stack.md` 生成ブロックの宣言値と実データの一致、`generate_toolstack_header.py --check` をまとめて判定する。`NOT READY` が出たら Drive を始めず、理由をそのまま記録する。

## Drive

全コマンドは repo root で実行し、`capture` 経由で stdout / stderr / exit code を証跡に残す。`capture` はコマンドの終了コードをそのまま返す。

```sh
# ゲート（読み取りのみ、期待: すべて exit 0）
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id ledger-gate-ok -- .venv/bin/python scripts/check_x_ledger.py
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id coverage-ok -- .venv/bin/python scripts/check_x_coverage.py
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id linecount-ok -- .venv/bin/python scripts/check_line_counts.py
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id linecount-tests -- .venv/bin/python scripts/test_line_counts.py
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id suppressions-range -- sh scripts/check-suppressions.sh 'HEAD~1..HEAD'

# 生成ビューの鮮度（読み取りのみ）
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id toolstack-fresh -- .venv/bin/python scripts/refresh_toolstack_header.py --check
```

期待する実測値（2026-12-04 に `ec6e465` で再確認済み。件数は日次で増えるため、`check_x_ledger.py` の出力が下と違うときは数値だけを実測へ更新し、他の行は変えない）:

- `check_x_ledger.py`: `台帳 3909 件（実質的 983 件）` / `OK: 検証を通った` / exit 0
- `check_x_coverage.py`: `照合した月: 24 件（台帳の月 23 件）` / `OK: 網羅表の月別件数は台帳と一致している` / exit 0
- `check_line_counts.py`: 2 ファイル（`scripts/check-suppressions.sh` 355 行、`scripts/check_line_counts.py` 302 行）が目安 300 行超の警告になるが `行数チェック: 合格（警告 2 件）` / exit 0
- `test_line_counts.py`: `行数チェックのテスト: 18/18 通過` / exit 0
- `check-suppressions.sh HEAD~1..HEAD`: 出力なし / exit 0
- `refresh_toolstack_header.py --check`: `FRESH: 冒頭ブロックは生成値と一致している（再生成は不要）` / exit 0

変更駆動の経路（生成ビューが正本の変化に反応するか）は feature `toolstack-freshness` の手順どおりに Drive する。`--check` はドライランなので、**ファイルが変わらないことを `git status --short` と `git diff -- docs/tool-stack.md` で確認して初めて「何をスキップしたか」を証明できる**。名前を信じてはいけない。

各 feature の全経路・戻り値・落とし穴は `features/` を参照。都合の良い1経路だけを叩いて全機能を検証したとは報告しない。

## Evidence

証跡は `$A`（`.cursor/skills/verify-lauren-tan-research/artifacts/<RUN_ID>/`）に残す。`capture` が `<id>.cmd` / `<id>.stdout` / `<id>.stderr` / `<id>.exit` を書き、さらに必要なら次を保存する:

- `doctor.stdout` / `doctor.exit`: 起動後の ready 判定そのもの（`READY` と件数）
- `tool-stack.before.md` / `tool-stack.after.md`: 再生成前後の生成ブロックを含む冒頭（変更の「前」と「後」の両方）
- `toolstack.gitdiff.txt` / `toolstack.fresh.gitdiff.txt`: `git diff -- docs/tool-stack.md` の実物（差分が生成ブロック内に閉じていること、dry-run では無変更であることの証明）
- `git-status-after-cleanup.txt`: Cleanup 後の tracked ファイルの状態

証明の基準:

- ユーザーが実際に触る経路（CLI の引数、Git の範囲指定、生成ビューのファイル）を叩く。内部関数の直接呼び出しやテスト専用の改変で通さない
- アクションとその結果の状態を両方残す。最終画面だけ、最終行だけでは不十分
- 副次効果を見る。生成ビューの再生成ならファイル差分、検証ゲートなら終了コードと FAIL 一覧、状態ファイルなら実際の JSON の値を確認する
- モックは使わない。外部サービス（X / GitHub / Drive）へのアクセスはこのスキルの範囲外で、Production の境界がないところを偽造しない
- ドライラン（`--check`）が何をスキップしたかは、ファイルが無変更であることを観測して確かめる
- 証跡ファイル名には feature id と entry point を対応させる。到達できなかった経路は、試したコマンドと満たせなかった前提をそのまま書き、別経路で通ったことを「検証済み」と報告しない

## Cleanup

毎回の失敗イテレーション後も含め、必ず実行する。

```sh
cd /Users/yoshi_dai/repos/lauren-tan-research
git checkout -- docs/tool-stack.md
rm -f .scratch/x-sweep-state.json \
      .scratch/bad-ledger.jsonl .scratch/bad-x-coverage.md
git status --short > "$A/git-status-after-cleanup.txt"
test -d "$A" && test -n "$(ls -A "$A")" || { echo "Cleanup が証跡を消しました: $A" >&2; exit 1; }
echo "証跡は残っています: $A"
```

- tracked ファイルは `git checkout --` で元に戻す。`git checkout -- .` やブランチ切替はしない（ユーザーの作業を消すため）
- 消すのは `seed` が新規作成した `.scratch/x-sweep-state.json` と、feature の FAIL ケースが作った `.scratch/` の仮ファイルだけ。`.scratch/x-catchup-state.json` は tracked なので消さない（消すと差分が出る）。`$A` の証跡は絶対に消さない
- `.venv/` は `setup-env.sh` が作る gitignore 済みの依存キャッシュで、証跡ではない。このランで作った場合のみ削除してよい
- Cleanup の後、`$A` に証跡が残っていることを確認する。消えていたらそのランは失敗

## Helpers

`helpers/verify_ltr.py`（実行権限付き、repo root で実行）:

```sh
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py seed
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py doctor
.cursor/skills/verify-lauren-tan-research/helpers/verify_ltr.py capture --artifact-dir "$A" --id <feature-id> -- <command...>
```

- `seed`: 上記2つの状態ファイルのうち、無いものだけを作る。既存ファイルは上書きしない（終了コード 0）
- `doctor`: 読み取りのみの ready 判定。`READY` / `NOT READY` と理由を stdout に出す
- `capture`: コマンドを repo root で実行し、cmd / stdout / stderr / exit を `$A` へ保存する。終了コードは実行したコマンドのものを返す

`setup-env.sh` はリポジトリ自身のスクリプトであり、`sh scripts/setup-env.sh` で呼ぶ。補助スクリプトを逆向きに読ませないため、呼び出しはすべてこのファイルに書いてある。
