# ローレン・タンが使用しているサービス・ツール・モデルの総覧

- 目的: ローレン・タン（Lauren Tan、@poteto）の AI 環境の全体像――どのハーネス／エディタで、どのモデルを、自分のどのプロダクトと組み合わせて使っているか――を、一次情報ベースの調査記録（時系列・主張監査・情報源台帳）だけから把握するための総覧である。推測は書かない。本人が選択理由を述べていないものは、その旨を明記する。
<!-- 生成ブロック開始: scripts/generate_toolstack_header.py が正本データから生成する。手で編集しないこと -->
- 最終更新日: 2026-11-03（このブロックの宣言値は正本データからの生成値であり、手書きの宣言ではない）
- 網羅範囲: X 遡行調査は「X 調査 第2弾（2025年分を新しい日付から遡る）」が status = complete で、X 台帳には 2025-01-03〜2026-11-03 の投稿 3,597件（実質的な投稿 891件。年別: 2025年 224件、2026年 3,373件）が統合済みである。前方キャッチアップは status = active で、2026-11-03 02:42 以降の新規投稿を継続的に統合している。この宣言は台帳と状態ファイルの状態を示すものであり、本文の叙述への反映は総覧の更新作業の対象である。
- 件数（正本データの実測）: 情報源台帳 全904件（grade 1 = 896件、grade 3 = 8件）、X 台帳 全3,597件（実質的な投稿 891件）。
<!-- 生成ブロック終了 -->
- 網羅範囲（X 以外）: 本人のブログ no.lol（2014〜2020年）、GitHub の公開リポジトリ、講演・ポッドキャスト出演、Galaxy 公式リプレイ、ユーザー提供の写し群（2026-06-25 のエッセイ、ガイド Part 1／Part 2、2026-10-07 の投稿等）が統合済みである。
- 根拠の示し方: 各行の「根拠」には、時系列（docs/timeline.md）の日付見出しと情報源 id（data/sources.json）を対応づけた。主張の裏付け状態（本人申告のみ等）の詳細は主張監査（docs/claims-audit.md）が正であり、ここでは複写しない。
- この文書は総覧ビューであり、正本ではない。正本は引き続きリポジトリの記録（時系列・台帳・主張監査）である。X 遡行調査の進展と月次確認のたびに更新する。一部の行の根拠は時系列の項目参照の形で書かれており、情報源 id への展開は今後の更新で行う。

## 1. 一覧表

### 1-1. ハーネス／エディタ・IDE と実行基盤

| 名称 | 分類 | 彼女の役割・使い方 | なぜそれを選んだか | 根拠となる記録 |
| --- | --- | --- | --- | --- |
| Cursor | ハーネス／エディタ・IDE | 主力のコーディング環境。モデルが増えても使い手の環境は Cursor という一つのハーネスに集約されるという位置づけを表明。調整を多く要する大きなプロジェクトや、大規模プロジェクトで数百の subagent を管理する作業は Cursor で行う。Cursor 在籍時は Agents Window（glass）の性能問題も担当した | 理由の表明は未確認（「最も楽しい職場」という仕事観の表明はあるが、ツール選択の理由としての表明ではない） | 2026-07-28「one harness to rule them all」（x-one-harness-direct）／2026-08-12「Grok Bot と Cursor の使い分け」（x-grokbot-vs-cursor-split-direct）／2026-08-27「Cursor と @bot の使い分け」（x-big-projects-cursor-direct） |
| Cursor Cloud Agents（クラウドエージェント） | ハーネス | 実際のコード記述を担う実行層。「かなり多く使っている」と自己申告。worktrees ではなく cloud agents が未来だと主張し、主に /in-cloud でクラウドの subagent を起動して coordinator に管理させる。自分のマシンでしかできない作業のときだけローカルを使う（ごくまれ） | 各エージェントが独自のコンピュータを持ち、コード実行・動画やスクリーンショットの撮影・UI 操作ができるため信頼できる、と本人が理由を述べている | 2026-08-04「cloud agents の利用実態」（x-use-cloud-agents-a-lot-direct）／2026-08-14「worktrees は終わり、cloud agents が未来」（x-worktrees-dead-cloud-agents-direct、x-in-cloud-coordinator-direct）／2026-08-11「クラウドのサブエージェントを推奨」（x-cloud-subagents-recommend-direct） |
| Cursor Projects | ハーネス | 仕事の整理単位。通常チャットは 0 件で全部 Project 化し、Project はリポジトリ単位ではなく問題領域（目的）単位で分ける。運用規模は 10 件以上の並行稼働（2026-09-25）、16 並行（2026-10-11）、27 個運用（2026-10-24）と時点ごとに自己申告。文脈は Grok Bot 経由で Projects へ送る | 理由の表明は未確認 | 2026-09-11「Cursor Projects の公開への反応と全面 Project 化の運用」（x-projects-launch-quote-direct、x-clean-up-sidebar-direct）／2026-09-25「10件以上のプロジェクトを並行稼働」（x-projects-parallel-10-direct、x-project-per-problem-space-direct）／2026-10-24「Cursor Projects を27個運用」（x-cursor-projects-27-direct） |
| Cursor Automations | ハーネス | 自律ループの実行基盤。Slack を制御室とする triage→再現→修正の自律ループ（各段階が「ラインを止められる」）を組んだ。/maintain-verification-skill も Cloud Agents の日次自動化として走る | 理由の表明は未確認 | 2026-06-25 エッセイ「Loops You Can Trust」（x-loops-essay-user-copy）／2026-07-31「verification skill 2件の発表」（x-verification-skills-launch-direct） |
| Cursor Router | ハーネス | Cursor のモデルルーターの発表への反応として言及。ルーターを使ってもモデル選択は利用者に残る点を支持し、手頃さを強調した。本人が日常的に Router 経由で使っているかは記録からは断定しない | 選択の理由ではなく製品への評価であり、理由の表明は未確認 | 2026-07-23「Cursor Router の発表への反応」（x-cursor-router-launch-direct、x-cursor-router-cost-direct、x-router-still-choose-direct） |
| Cursor SDK | ハーネス | エージェントが他のエージェントを生成する文脈で、SDK を使えば容易に実現でき、subagents は任意のモデルを使えると他者へ案内した | 理由の表明は未確認 | 2026-08-06「SDK と subagents の案内」（x-mattpocock-cursor-sdk-direct） |
| Cursor Origin | その他（コードホスティング） | Cursor のコードホスティング。GitHub 障害の日に乗り換え先として告知を引用。GitHub 側に何の変更もなく使えるようリポジトリをミラーする仕組みで、ミラーは @bot に頼んでもできると説明した | GitHub が落ちているときに使える代替であること、GitHub 側の変更が不要であることが、本人の説明として示されている | 2026-08-18「Origin の開始」（x-github-down-origin-direct、x-origin-mirror-no-gh-change-direct） |
| Chrome DevTools Protocol（CDP）／ /control-glass | その他（検証・操作基盤） | エージェントに実アプリを操作・計測させるための経路。Agents Window（glass）の性能問題に対して /control-glass スキルで CDP 経由で操作・計測させた。検証スキルも、エージェントに dev build の実行と CDP 経由の操作を教える形で使う。/control-glass は公開リポジトリには無く Cursor 内部のスキルとみられる | 理由の表明は未確認（「エージェントは人間と同じシグナルを見るべきだ」という仮説は MCP 試作の文脈で別途述べている。下記の MCP の行を参照） | 2026-06-25 エッセイ「Loops You Can Trust」（x-loops-essay-user-copy）／2026-08-05「coordinator ワークフローの表明」（x-verification-skill-cdp-direct） |
| Mac mini（self-hosted worker） | その他（実行基盤） | クラウドエージェントの self-hosted 先。Mac Mini を private worker として設定する方法を案内し、自分のマシンで cloud agent を worker として動かし iOS シミュレータで検証する使い方を紹介した | 理由の表明は未確認 | 2026-08-14「クラウドエージェントの self-hosted と高速化」（x-mac-minis-private-workers-direct、x-run-cloud-agents-own-machines-direct）／2026-08-29「Dr Eggbot v0.1.0 を公開」（x-cloud-agents-own-machines-direct） |
| Claude Code | ハーネス | 自作の永続メモリ brainmaxxing の対象ハーネス（下記の自分のプロダクトの行を参照）。Claude Code 自体の常用の実態や、Cursor／Grok Bot との使い分けは記録からは特定できない | 理由の表明は未確認 | 2026-02-27「brainmaxxing を公開」（github-poteto-brainmaxxing） |

### 1-2. 自分のプロダクト（スキル・bot・フレームワーク）

| 名称 | 分類 | 彼女の役割・使い方 | なぜそれを選んだか | 根拠となる記録 |
| --- | --- | --- | --- | --- |
| pstack | 自分のプロダクト | 自作のスキル集。Cursor 公式プラグインリポジトリ cursor/plugins で公開し、Cursor Marketplace の掲載も彼女自身が運用する（週次利用上限のリセットを告知）。繰り返す失敗モードをスキル化していった結果として生まれたもので、原則は前身の noodle に由来する。全スキルに disable-model-invocation: true を付けて自動発動を抑える。複数モデルと subagent に依存するため使用量は大きい。evals を定期的に回して改善する。版は 0.15.0（2026-09-09）、0.15.9、0.15.23、0.15.27、0.15.36 等の告知が続く | 作った理由として、過度に具体的でない durable な skills で第一原理から自分の考え方を教えたかった、と本人が述べている | 2026-06-25 エッセイ（x-loops-essay-user-copy）／2026-09-12「pstack の質問募集と集中回答」（x-pstack-origin-noodle-direct、x-skill-evals-periodically-direct）／2026-07-16「pstack のマーケットプレイス掲載を運用している」（x-pstack-usage-reset-direct）／2026-08-29「Dr Eggbot v0.1.0 を公開」（x-disable-model-invocation-direct） |
| /poteto-mode（旧称の系統: lstack、内部名 /lauren-mode） | 自分のプロダクト | pstack の中核の mode スキル。原則スキルは直接使わず、たいてい /poteto-mode だけで済ませる。厳密さが要る作業では何にでも使う。リポジトリにインストールしてクラウドエージェントに使わせる運用や、skill の更新・eval・hillclimb にも使う | 理由の表明は未確認（「あとはエージェントが判断する」という運用の表明はある） | 2026-07-12「pstack の始め方」（x-pstack-getting-started-direct）／2026-07-19「原則スキルは直接使わず、/poteto-mode に任せる」（x-poteto-mode-everything-direct）／2026-07-27「pstack の所在と、旧名 lstack」（x-lstack-name-direct）／2026-08-27「Cursor と @bot の使い分け」（x-lauren-mode-installed-direct） |
| /setup-pstack | 自分のプロダクト | pstack の初期設定スキル。使うモデルを選ぶ入口であり、予算やコストの相談への回答（推論の強さを下げる、高価な Fable を外す、coordinator と作業馬でモデルを分ける）もこのスキルの設定として案内される | 理由の表明は未確認 | 2026-07-12「pstack の始め方」（x-pstack-getting-started-direct）／2026-08-16「pstack のコスト助言」（x-setup-pstack-budget-aug16-direct）／2026-08-24「モデル効率の使い分け」（x-setup-pstack-coordinator-models-direct、x-setup-pstack-token-efficient-direct） |
| /create-verification-skill、/maintain-verification-skill、feature map | 自分のプロダクト | 検証スキルの生成と維持。生成側は、エージェントにアプリの実行・操作・デバッグ方法を教えるスキルと、アプリの全機能と到達方法を記した feature map を作る。維持側は日次自動化で feature map を最新に保つ。強い検証スキルは「チームの重要なインフラ」という位置づけ | 理由の表明は未確認（検証が律速であるという方法論自体はエッセイ等で繰り返し述べている） | 2026-07-31「verification skill 2件の発表」（x-verification-skills-launch-direct、x-verification-skill-per-product-direct）／2026-09-01「pstack ガイド Part 1」（ガイド Part 1 の記録。情報源は時系列の当該項目を参照） |
| verification-skill-example | 自分のプロダクト | 検証スキルと機能マップの公開実例リポジトリ（架空の題材でフィクション化されている旨を本人が明記） | Wiki ではなくスキル＋機能マップの形式を採る理由として、エージェントは再読のたびにトークンを消費する点を本人が挙げている | 2026-07-31「verification-skill-example を公開」（github-poteto-verification-skill-example） |
| /create-formal-verification-skill | 自分のプロダクト | 検証したい性質の特徴から形式検証スイート自体を生成するメタスキル（pstack v0.15.27）。状態機械や並行システムのモデル化には TLA+、Rust の未定義動作の検査には kani を使う例を挙げている | 意図どおりに動くことを形式的に確かめられれば、エージェントが正しいソフトウェアを書く力が大きく伸びる、という見立てを本人が述べている | 2026-10-19「/create-formal-verification-skill を発表」（x-create-fv-skill-direct、github-cursor-plugins-pstack） |
| /statechart | 自分のプロダクト | /create-formal-verification-skill と組み合わせ、状態機械や分散システムを抽象的にモデル化してバグを探すスキル（pstack v0.15.36 で安定版）。小さな TLC コンパイラを含み、mermaid 記法へ出力するバックエンドを持つ。本人はこのスキルで実際のバグを2件見つけたと述べている | 理由の表明は未確認 | 2026-10-30「/statechart スキルが安定版になったと告知」（x-statechart-direct、github-cursor-plugins-pstack）／2026-10-31「/statechart の共有を呼びかけ」（x-statechart-share-call-direct） |
| no-comments スキル（/no-comments、Comment Sicko） | 自分のプロダクト | コードコメントを禁止・削除するスキル群。Grok Bot のコードベースでもコメントを禁止している。コメントを消すエージェントを spawn する形の発表もある | agent はコメントを回避策の正当化に使うから、というのが本人の表明した理由の一つ。ほかに陳腐化・強制できないこと・トークンの浪費が応答群で挙げられている | 2026-08-03「dark factory と full autopilot への3段階」（x-no-comments-skill-aug03-direct）／2026-10-14「コメント禁止の元投稿を公開」および「コメント論への大量の応答」（時系列の当該項目を参照）／2026-08-28「Grok Bot のコードベースでもコメントを禁止」（時系列の当該項目を参照） |
| /how、/why、/teach、/recall、/technical-writing、/architect | 自分のプロダクト | pstack の個別スキルのうち、メンタルモデル構築と設計を担う群。/how はコードベースの仕組みを説明するスキルで単独リポジトリでも公開（複数モデルの批評者を走らせる批評モード、探索 subagent の並列起動と統合の設計）。/technical-writing は Dune の文書のために作った。/architect は設計ループ（土台固め→並列候補と相互審査→スケッチに沿った実装→誤りなら破棄）を回す | 理由の表明は未確認 | 2026-04-15「how を公開」（github-poteto-how）／2026-09-10「pstack ガイド Part 2」（x-pstack-guide-2-user-copy）／2026-08-25「学び方と StyleX」（teach スキルの記録。時系列の当該項目を参照） |
| /show-me-your-work、/in-your-own-words、/poteto-help、/correct、unslop ほか | 自分のプロダクト | pstack の個別スキルのうち、証跡提示・言い直し・導入支援・是正・文体ノイズ除去を担う群。/show-me-your-work は決定ログと別モデル系統のレビューに使う（エッセイ）。最も使うプロンプトは「自分の言葉で言い直させる」趣旨だと述べている（2026-09-29、/in-your-own-words は 2026-10-14 に pstack 0.15.23 で発表）。unslop は自動呼び出しを無効化している | 理由の表明は未確認（unslop の自動呼び出し無効化はトークン効率のための設計判断だと本人が説明している） | 2026-06-25 エッセイ（x-loops-essay-user-copy）／2026-10-06「新スキル /poteto-help を発表」（時系列の当該項目を参照）／2026-10-04「pstack 0.15.9 の告知（/correct 新設）」（時系列の当該項目を参照）／2026-09-15「unslop の自動呼び出し無効化の理由」（時系列の当該項目を参照） |
| /swarm、/in-cloud、/goal、/loop、full autopilot playbook | 自分のプロダクト | 実行系のスキルとプレイブック。/swarm は安価で高速な subagent を多数 spawn する。Full Autopilot はタスクを最初から最後までエージェントが所有・検証・出荷する進め方で、/goal・/loop・/swarm を多用する。積み重ねた PR 向けの autopilot stack playbook も案内している | 理由の表明は未確認 | 2026-08-05「coordinator ワークフローの表明」（x-coordinator-workflow-direct）／2026-08-06「/swarm」（x-swarm-things-direct）／2026-08-20「Full Autopilot の運用像」（x-1000prs-autopilot-direct）／2026-08-15「autopilot playbook の案内」（x-autopilot-stack-playbook-direct） |
| Dune | 自分のプロダクト | Grok Bot クライアントを載せた自作のエージェント向けフレームワーク（コードネーム、仮称）。文脈の少ないエージェントでも既定で高品質なコードが書けるよう設計され、設計原則は最初のプロトタイプと Cursor のコードベースの反省から導き、/technical-writing を用いた readme 駆動設計で作った。@bot は Dune 上に構築され 100% React という説明がある。公開範囲は未確認 | 理由の表明は未確認（設計意図の表明はあるが、選定の理由という形ではない） | 2026-08-12「Grok Bot のローンチを告知（クライアントを Dune へリファクタリング）」（x-grok-bot-launch-direct）／2026-08-17「Solid から React への移行の総括」（x-much-love-solid-migration-direct）／2026-08-26「Dune の設計」（x-still-read-code-dune-direct）／日付不明「スタジオセッションで Dune の設計原則と信頼を解説」（x-ecommartinez-session-user-copy） |
| Grok Bot（@bot） | 自分のプロダクト／ハーネス | SpaceXAI で彼女が従事する製品であり、自身の仕事の外側ループの担い手。カレンダー管理とコードの出荷に使い、私生活の補助（チケット探し、昼食の注文、Slack 用絵文字探し）にも使う。クイックフィックスの多くは Grok Bot で処理する。重要なものは bot の VM の外に保管するよう勧めている。コストの主因は routines だと返信している | 理由の表明は未確認（製品としての利点の表明は OpenClaw との比較の文脈であり、下記の未確認事項も参照） | 2026-08-12「Grok Bot のローンチを告知」（x-grok-bot-launch-direct）／2026-08-24「重要なものは bot の VM の外に保管する」（x-store-outside-bot-vm-direct）／2026-10-23「Grok Bot のコストの主因は routines」（時系列の当該項目を参照） |
| Grok Bot routines | 自分のプロダクト | Grok Bot の定時実行・出来事反応の仕組み。Slack や X からの入力を外側ループへ供給し、毎朝のダイジェスト送信のような定時処理にも使う。コスト管理（未使用・高コストな routines の検出）の方法論も本人が原投稿で示している | 理由の表明は未確認 | 2026-08-23「routines のコスト管理の方法論」（時系列の当該項目を参照）／2026-08-20「Full Autopilot の運用像」（x-1000prs-autopilot-direct）／2026-10-07「First mile and last mile」（x-first-mile-user-copy） |
| Grok Bot Team Bots／bot factory | 自分のプロダクト | チームで共有する bot を作る仕組み。応募殺到時に自分の bot 群で「小さな bot factory」ができたと実況し、個別の利用者向けに小さな bot を作って配ることも日常的に行っている。Team Bot は Slack にも追加できる | 理由の表明は未確認 | 2026-08-18「SpaceXAI での初日と bot factory」（x-little-bot-factory-direct）／2026-10-07「Team Bots のローンチ」（x-team-bots-launch-direct） |
| Dr Eggbot | 自分のプロダクト | bot を作る bot。v0.1.0 を 2026-08-29 に公開（コーディング用 bot は pstack を使う）。v0.2.0 では routines のヘルスチェック（週次が既定）と、最近のチャットの摩擦を日次で拾って skills・bots・routines の改善提案を行う routine が加わった。ボット群の定期レビュー（微調整や引退の判断）を行う routines もあると述べている | 理由の表明は未確認 | 2026-08-29「Dr Eggbot v0.1.0 を公開」（x-dr-eggbot-v010-direct）／2026-09-02「Dr Eggbot v0.2.0 と tinkabot の公開」（x-dr-eggbot-v020-direct、x-eggbot-tinkabot-roles-direct）／2026-09-25「Dr Eggbot の review routines」（x-dr-eggbot-review-routines-direct） |
| tinkabot | 自分のプロダクト | API を見て MCP や skills を作り、プラグインとして提出できる形に包む bot（v0.1.0、2026-09-02）。役割は「Dr Eggbot は bot を作り、tinkabot はプラグインを作る」と本人が区別している | 理由の表明は未確認 | 2026-09-02「Dr Eggbot v0.2.0 と tinkabot の公開」（x-tinkabot-v010-direct、x-eggbot-tinkabot-roles-direct） |
| tibot | 自分のプロダクト | 自分の X アカウントの運用を補助する Team Bot（2026-10-28 公開）。言及投稿を集めて日次（または時間単位）のダイジェストを出し、スパム除去、外国語の翻訳、荒らしの自動ブロックを行う。投稿の代行はしない。前史として、自分のボットから tibot 宛てにメールさせてバグ報告する使い方の案内がある（2026-10-14） | 理由の表明は未確認 | 2026-10-28「X アカウント管理ボット tibot を公開」（x-tibot-direct）／2026-10-14「バグ報告用ボット tibot の案内」（x-tibot-bugreport-direct、x-bot-mail-direct） |
| Sandcastle と engineer bot「poteto」 | 自分のプロダクト | リリース・QA 自動化のための Team Bot の組（2026-10-07）。release manager の Sandcastle がリリースの切り出し、寄稿者への DM、ビルド監視、fuzz swarm の実行を担い、問題が見つかれば engineer bot の poteto が Cursor Project を起こして切り分け・修正し、深刻度に応じてパッチリリースか次回リリースへ振り分ける。Slack のリリース管理チャンネルに追加して使う | 高品質な検証スキルがあったから可能だった、と本人が自己返信で述べている（仕組み側の成立条件の表明） | 2026-10-07「Team Bot Sandcastle によるリリース・QA 自動化」（x-sandcastle-direct） |
| Benny（Benny Reviews Your PR） | 自分のプロダクト | エージェント型レビュアー。Slack チャンネルに接続し、依頼に応じて PR をレビューする運用がある。Grok Bot 以前に作った最初のボットの名前は Benny だったと本人が訂正している。通常のレビューは、良い bugbot.md があれば Bugbot で十分だという位置づけと対で語られる | 理由の表明は未確認 | 2026-08-10「レビュー運用（Benny と bugbot.md）」（x-benny-reviews-pr-direct）／2026-10-18「最初のボットの名前は Benny だったと訂正」（x-first-bot-benny-direct） |
| noodle | 自分のプロダクト | スキルベースのエージェント・オーケストレーションの試作（Go 製、2026-02-22 公開）。Cursor 入社前に1か月休んで作ったサイドプロジェクトで、pstack の原則の由来であり原型と位置づけられる。統合レポートによれば6回ゼロから書き直して単純化したという本人の説明がある | 理由の表明は未確認 | 2026-02-22「noodle を公開」（github-poteto-noodle）／2026-09-12「pstack の起源は noodle」（x-pstack-origin-noodle-direct） |
| brainmaxxing | 自分のプロダクト | Claude Code 向けの永続メモリの仕組み（2026-02-27 公開）。Markdown の保管庫（Obsidian としても閲覧可能）をエージェントがセッション開始時に読み、学んだことを書き戻す。工学原則16件とスキル6件（reflect、ruminate、meditate、plan、review 等）を含む | 理由の表明は未確認 | 2026-02-27「brainmaxxing を公開」（github-poteto-brainmaxxing） |
| Bugbot と bugbot.md | その他（レビュー基盤） | Cursor 側のエージェント型レビュー。Bugbot と agentic review によりエージェントが本物のバグに対処して自分でマージする運用が語られ、良い bugbot.md があれば通常は Bugbot で十分で、bugbot.md からレビューに使うスキルを指し示せると述べている。信頼の階層の手書きリストにも「ルール・bugbot」が層の一つとして現れる | 理由の表明は未確認 | 2026-08-08「Bugbot と agentic review」（x-agentic-review-automerge-direct）／2026-08-10「レビュー運用（Benny と bugbot.md）」（時系列の当該項目を参照）／日付不明「スタジオセッションで Dune の設計原則と信頼を解説」（x-ecommartinez-session-user-copy） |

### 1-3. モデル

| 名称 | 分類 | 彼女の役割・使い方 | なぜそれを選んだか | 根拠となる記録 |
| --- | --- | --- | --- | --- |
| Composer | モデル | 自明で単純なタスク向け、という使い分けを本人が勧めている | 自明・単純なタスクに向くという本人の使い分けの表明が根拠である（それ以上の理由の表明は未確認） | 2026-09-12「pstack についての質問に回答（モデル選択と eval の実践）」（x-evals-qa-user-copy） |
| Grok（総称） | モデル | それ以外全般の作業と、コード記述の作業馬（workhorse）。coordinator に監督される subagent 側のモデルとして多く使う。パネルごとに異なるモデルを使う方が一般に良い、コストを気にするなら推論レベルを下げられる、という案内もある | 理由の表明は未確認（作業全般を担うという使い分けの表明のみ） | 2026-09-12「モデル選択と eval の実践」（x-evals-qa-user-copy）／2026-08-25「モデル使い分けの具体例」（x-fable-planning-grok-coding-direct、x-panel-models-reasoning-direct）／2026-09-11「Fable をメイン coordinator とし Grok subagents を workhorse に」（x-fable-coordinator-workhorse-direct） |
| Grok 4.5（fast mode） | モデル | 速く安く良質なモデルの例として言及され、verification swarms を可能にする経済性の根拠に挙げられた。fast mode はモデルセレクターから切り替えられるが使用量の消費が増えるという製品情報にも触れている | 品質を犠牲にしないコストと速度が大規模並列のエージェント群を可能にする、と本人が理由を述べている | 2026-07-30「verification swarms の経済学」（x-verification-swarms-economics-direct、x-fast-mode-toggle-direct） |
| Grok 4.6（非 fast 版を含む） | モデル | 手頃でトークン効率の良いモデルとして推奨。既定のモデルは高くつくので Grok 4.6 のような効率の良いモデルを選ばせるという運用案内がある。検証 swarm で fuzz するエージェントのモデルとしても言及される。Sandcastle の fuzz swarm では Grok 4.7 xhigh が使われたと記録されている（版の使い分けの理由は未確認） | 価格あたりの知能の大きな前進だという本人の評価と、トークン効率の良さが、推す理由として表明されている | 2026-08-13「Grok 4.6 の登場」（x-grok-46-is-here-direct）／2026-08-14「Grok 4.6 エージェントの検証 swarm」（x-worktrees-dead-cloud-agents-direct）／2026-08-24「モデル効率の使い分け」（x-setup-pstack-token-efficient-direct）／2026-10-07「Sandcastle」（x-sandcastle-direct、Grok 4.7 xhigh の記録） |
| Fable | モデル | 最も難しいタスク向け。計画と統括（planning/orchestrating）、project coordinator、メイン coordinator を担う。「計画は Fable、実行は Grok」が簡潔な方針として示された。高価なモデルという位置づけで、予算の相談では外す候補にも挙げられる。実体は未確認事項を参照 | 理由の表明は未確認（役割の使い分けの表明のみ） | 2026-08-08「計画は Fable、実行は Grok」（x-fable-plan-grok-exec-direct）／2026-08-25「モデル使い分けの具体例」（x-fable-planning-grok-coding-direct）／2026-09-12「モデル選択と eval の実践」（x-evals-qa-user-copy）および「Fable を project coordinator に」（x-fable-coordinator-grok-subagents-direct）／2026-08-16「Fable は高価なモデル」（x-setup-pstack-budget-aug16-direct） |
| GPT | モデル | エッセイの返信欄で、正確さが要る作業は GPT、という趣旨のモデル選択に触れた記録がある。ただしスクリーンショットでは文が途切れており、全容は未確認である | 理由の表明は未確認（途切れた記録の範囲では「正確さが要る作業」という対応づけのみ） | 2026-06-25 エッセイ「Loops You Can Trust」のメモ（x-loops-essay-user-copy） |
| Opus | モデル | 同じくエッセイの返信欄で、曖昧なものの推論は Opus、という趣旨に触れた記録がある。文が途切れており全容は未確認である | 理由の表明は未確認（途切れた記録の範囲では「曖昧なものの推論」という対応づけのみ） | 2026-06-25 エッセイ「Loops You Can Trust」のメモ（x-loops-essay-user-copy） |
| Auto | モデル | /setup-pstack の運用案内で、コードを書く作業馬に選ぶ効率的なモデルの例として、Grok の非 fast 版と並べて挙げられた | 理由の表明は未確認（効率的なモデルという位置づけの表明のみ） | 2026-08-24「モデル効率の使い分け」（x-setup-pstack-coordinator-models-direct） |

### 1-4. コミュニケーション／連携先

| 名称 | 分類 | 彼女の役割・使い方 | なぜそれを選んだか | 根拠となる記録 |
| --- | --- | --- | --- | --- |
| Slack | コミュニケーション | 制御室であり、外側ループの入力源。Cursor Automations で Slack を制御室とする自律ループを組み、Benny を Slack チャンネルに接続して PR レビューをさせ、Sandcastle と engineer bot をリリース管理チャンネルに追加し、ボット同士を Slack で協働させる。Grok Bot の毎朝のダイジェスト送信先や、メンション監視によるトリアージの起点でもある | 理由の表明は未確認 | 2026-06-25 エッセイ（x-loops-essay-user-copy）／2026-08-10「Benny と bugbot.md」（x-benny-reviews-pr-direct）／2026-10-07「Sandcastle」（x-sandcastle-direct）／2026-10-25「ボット同士を協働させる使い方」（時系列の当該項目を参照） |
| Linear | コミュニケーション（issue tracker） | 毎日のループのチケット化先。Slack チャンネルのフィードバックを監視して Linear にチケットを作成し、Cursor クラウドエージェントが切り分けと再現を行う流れが開示されている。対談でも外側ループの入力源（Slack・Linear・X 等）の一つとして挙げられた | 理由の表明は未確認 | 2026-10-07「First mile and last mile」（x-first-mile-user-copy）／2026-10-03「Matt Pocock とのライブ対談」（yt-matt-pocock-live） |
| X | コミュニケーション | 発信と入力の基盤。キャリアは X への投稿から作られたと本人が総括し、X のユーザー苦情は routines 経由で外側ループへ供給される。固定投稿で講演動画を公開し、tibot で自アカウントの運用を補助する。返信は bot ではなく本人が書く | 理由の表明は未確認 | 2026-08-24「キャリアは X に負っている」（時系列の当該項目を参照）／2026-08-20「Full Autopilot の運用像」（x-1000prs-autopilot-direct）／2026-10-28「tibot を公開」（x-tibot-direct）／2026-09-01「返信は本人が行い bot は通知のみ」（ガイド公開日の返信群。時系列の当該項目を参照） |
| GitHub | コミュニケーション／その他（コード基盤） | 自作物の公開基盤であり、仕事の基盤。個人リポジトリで noodle、brainmaxxing、/how、verification-skill-example、hiring-without-whiteboards 等を公開し、pstack は cursor/plugins に置く。プラグインをリポジトリに入れれば全クラウドエージェントから使えるという運用も説明している。Origin は GitHub のミラーとして併用される | 理由の表明は未確認 | 2026-02-22「noodle を公開」（github-poteto-noodle）／2026-07-31「verification-skill-example を公開」（github-poteto-verification-skill-example）／2026-08-14「プラグインをリポジトリに入れれば全クラウドエージェントから使える」（x-plugin-accessible-cloud-agents-direct）／2026-08-18「Origin の開始」（x-origin-mirror-no-gh-change-direct） |
| Microsoft Teams、Atlassian、Xero のプラグイン | コミュニケーション（Grok Bot の連携先） | Grok Bot に追加できる連携先として本人が発表したもの。Teams を Grok Bot に追加できることを単独投稿で発表し、Atlassian と Xero のプラグインへのリンクも示した。彼女自身の日常的な利用の実態は記録からは特定できない | 理由の表明は未確認 | 2026-10-07「Team Bots のローンチとプラグインの展開」（x-team-bots-launch-direct、x-teams-plugin-direct） |
| メール（bot 同士の通信） | コミュニケーション | 「have your bot talk to my bot」が当たり前になるという見通しのもと、メール越しの bot の用途（デバッグ、カスタマーサポート、会議やイベントの予約、共同購入等）が挙げられた。バグ報告は自分のボットから tibot 宛てにメールさせるよう案内している | 日は近いという見通しの表明はあるが、彼女自身の選択理由の表明は未確認 | 2026-10-14「ボット同士がメールで話す時代と tibot の案内」（x-bot-mail-direct、x-tibot-bugreport-direct） |
| カレンダー、CRM、メール等の日常アプリ（Grok Bot の連携先） | コミュニケーション／その他 | Grok Bot の「最初の1マイル」のために接続して文脈を与える対象。本人は Grok Bot をカレンダー管理に使うと述べ、初回利用者には日常使うアプリをまず接続するよう勧めている。具体的な製品名（どのカレンダー／CRM か）は記録では特定されていない | 細かく指示する代わりに文脈を与えるため、という本人の説明がある | 2026-10-07「First mile and last mile」（x-first-mile-user-copy）／2026-08-12「Grok Bot のローンチを告知」（x-grok-bot-launch-direct）／2026-10-07「Grok Bot 初回利用の案内」（時系列の当該項目を参照） |

### 1-5. その他（言語・フレームワーク・検証手法・基盤概念）

| 名称 | 分類 | 彼女の役割・使い方 | なぜそれを選んだか | 根拠となる記録 |
| --- | --- | --- | --- | --- |
| React | その他（フレームワーク） | 現在の主軸の UI フレームワーク。新しい agents window は 99% React、@bot は Dune 上で 100% React と説明される。Solid からの移行先でもある | 移行の動機として性能と保守性を本人が挙げている（下記の Solid の行と対） | 2026-08-17「Solid から React への移行の総括」（x-much-love-solid-migration-direct） |
| React Compiler | その他 | Meta 在籍時にコアチームとして関わり、React Conf 2025 のキーノートで v1.0 を発表した。Solid 移行の応酬では、React Compiler と少数の lint ルールが助けたと述べている。2025年4月には React Compiler 用の試作 MCP を作った | 理由の表明は未確認（担当製品としての関与が中心） | 2025-10-07「React Conf 2025 のキーノートで React Compiler v1.0 を発表」（reactconf-2025-day1）／2026-08-18「Cursor は Solid をまだ使っているという主張への訂正の応酬」（x-install-react-compiler-direct）／2026-06-25 エッセイ（x-loops-essay-user-copy、試作 MCP の記録） |
| StyleX | その他（CSS 基盤） | scss と Tailwind からの移行先。大規模な移行（約400K行の PR）をエッセイで教訓として語り、Cursor と @bot の両方で StyleX へ変換された | 大規模対応（数千人のエンジニア、転じて数千のエージェント）が選定理由だと本人が述べ、scss と比べて保守性が高いとも述べている | 2026-06-25 エッセイ（x-loops-essay-user-copy）／2026-08-17「Solid から React への移行の総括」（時系列の当該項目を参照）／2026-08-18「StyleX の選定理由」（x-stylex-at-scale-direct、x-stylex-vs-scss-direct） |
| Solid | その他（フレームワーク） | かつて Cursor で使われ、React へ移行された側。移行はほぼ完了したと総括されている | 移行した理由として、シグナル方式では大規模・複雑なアプリで意図しない fan-out が起きやすいこと、チームに良い Solid コードを書く馴染みがなかったこと、エージェント側の技能の問題が大きかったことを本人が挙げている | 2026-08-17「Solid から React への移行の総括」（x-much-love-solid-migration-direct）／2026-08-18「訂正の応酬」（x-came-down-to-familiarity-direct） |
| Bend | その他（言語） | 強気だと表明した言語。コードがすべて Bend になれば理論上 pstack は不要になるという見解も返信で述べている。Bend2 は Cursor Projects で並行稼働させている実験対象の一つとしても挙げられた | 弱い型システムと lint では限界があり、コードベース自体が形式的に検証できるようになれば信じられない速さで出荷でき、コードレビューという問題は解ける、と本人が理由を述べている | 2026-09-20「Bend への強気」（x-bullish-on-bend-direct、x-bend-no-pstack-direct）／2026-09-25「10件以上のプロジェクトを並行稼働」（x-projects-parallel-10-direct） |
| TLA+、kani、TLC | その他（形式検証の道具） | 形式検証の実装手段。状態機械や並行システムのモデル化には TLA+、Rust の未定義動作の検査には kani を使う例が /create-formal-verification-skill で挙げられ、/statechart には小さな TLC コンパイラが含まれる。自分のコードを TLA+ でモデル化する実験で複数のバグを見つけたと述べている。インフラ作業の検証の難しさの文脈でも TLA+ に言及した | 理由の表明は未確認（形式検証そのものへの傾斜の理由は Bend の行や /create-formal-verification-skill の行を参照） | 2026-10-19「/create-formal-verification-skill を発表」（x-create-fv-skill-direct）／2026-10-30「/statechart が安定版に」（x-statechart-direct）／2026-08-27「TLA+ への言及」（x-verify-infra-tla-direct） |
| MCP（試作と生成） | その他（連携規格） | 2025年4月に React Compiler 用の試作 MCP を作り、「エージェントは人間と同じシグナル（コンパイラ診断、lint、静的解析）を見るべきだ」という仮説を持っていた。tinkabot は API を見て MCP を作る bot である | 試作の仮説は本人が述べている（上記のとおり）。恒常的な利用の実態は未確認事項を参照 | 2026-06-25 エッセイ（x-loops-essay-user-copy）／2026-09-02「tinkabot の公開」（x-tinkabot-v010-direct） |
| Go、Rust、TypeScript | その他（言語） | 実装言語としての使用例。noodle は Go 製。自作プログラミング言語は TypeScript でインタプリタとコンパイラを実装した（2019年）。Rust は Bend2 と並ぶ実験対象の一つであり、kani の検査対象でもある | 理由の表明は未確認 | 2026-02-22「noodle を公開」（github-poteto-noodle）／2019-12-28「自作プログラミング言語の開発を報告」（blog-no-lol）／2026-09-25「10件以上のプロジェクトを並行稼働」（x-projects-parallel-10-direct） |
| Ember.js | その他（フレームワーク、歴史的） | 初期の専門領域。ブログ最古の記事（2014-09-25）は Ember.js 記事であり、Hanselminutes で Ember と Ambitious UX について対談した（当時は DockYard） | 理由の表明は未確認 | 2016-02-26「Hanselminutes #516 に出演」（hanselminutes-516）／2019-03-17「ブログを Medium から自前サイトへ移行」（blog-no-lol） |
| Gatsby、Netlify、Medium | その他（発信基盤、歴史的） | ブログ no.lol の基盤の変遷。Medium から、Gatsby で構築し Netlify へ配信する自前サイトへ移行した（2019年） | 理由の表明は未確認（移行の事実の表明のみ） | 2019-03-17「ブログを Medium から自前サイト（Gatsby）へ移行」（blog-no-lol） |
| Factorio | その他（ゲーム） | エージェント管理の学びの源泉として本人が挙げたゲーム。「エージェントの管理について知っていることはすべて Factorio で学んだ」という趣旨の発言がある | 理由の表明は未確認（学びの出所としての表明のみ） | 2026-08-05「coordinator ワークフローの表明と、Factorio」（x-factorio-agents-direct） |

## 2. 使い分けの構造

### 2-1. 二重ループ（外側と内側）

記録に基づく彼女の働き方は、入力を受ける外側と、コードを書く内側の二重ループで整理できる。

- 外側ループの担い手は Grok Bot である。Slack・Linear・X 等からの入力（フィードバック、バグ報告、ユーザー苦情）を受け、文脈を集め、routines で定時実行や出来事への反応を行い、仕事の「最初の1マイル」（何をすべきかを決める）と「最後の1マイル」（実行の締めと出荷）を担う（2026-10-07「First mile and last mile」x-first-mile-user-copy、2026-10-03 の対談 yt-matt-pocock-live）。
- 内側ループの担い手は Cursor 側である。工学作業は Cursor のクラウドエージェントへ引き継がれ、coordinator が全体を管理し、subagent が実際にコードを書く。coordinator 自身はコードを書かない。
- 毎日のループの具体例として、Slack のフィードバック監視→Linear にチケット作成→Cursor クラウドエージェントが pstack を使って切り分けと再現→小さなエージェントの群れで PR を fuzz→問題がなければ Slack で本人に知らせ、1時間後に自動マージ、という流れが一次資料で開示されている（2026-10-07、x-first-mile-user-copy）。
- リリース工程では、この構造が Team Bot 化されている。Sandcastle（外側の進行管理）が受け付けと監視を行い、問題が出れば engineer bot の poteto が Cursor Project を起こして内側の修正を行う（2026-10-07、x-sandcastle-direct）。

### 2-2. coordinator と subagent の分担（内側の構造）

- 標準ワークフローとして、1つの coordinator agent が cloud subagents を spawn して全作業を行わせ、coordinator が全体を管理し subagent の動作を確認する（2026-08-05、x-coordinator-workflow-direct）。当時は cloud agents がローカル subagent を spawn できない制約があり、できるようになれば cloud へ全面移行するという方針も示された。
- Grok Bot 自身もクラウドエージェントを起動・統括できる（2026-08-14、x-bot-orchestrate-cloud-agents-direct。2026-08-25、x-bot-spins-cloud-agents-direct）とされ、外側と内側は固定的に分断されているわけではない。
- ツール間の使い分けとしては、Grok Bot は多くのクイックフィックスに、Cursor は調整を多く要する大きなプロジェクトに使う（2026-08-12、x-grokbot-vs-cursor-split-direct）。別の表明では、大規模プロジェクトは Cursor で数百の subagent を管理し、@bot では小〜中規模のタスクを行う（2026-08-27、x-big-projects-cursor-direct）。Projects の文脈では、コーディングは Cursor（Grok Bot がクラウドエージェントを起動）、それ以外は Grok Bot、という切り分けも述べられた（2026-09-25、x-cursor-grokbot-split-direct）。
- agent と bot の区別も本人が表明している。コーディングエージェントは用が済めば捨てる一過性の道具であり、bot は identity と自分のコンピュータを持ち続ける恒常的なチームメイトである、という区別である（2026-08-30、時系列の当該項目を参照。統合レポート第3節にも整理がある）。

### 2-3. モデルの使い分け

- 役割による対応づけが繰り返し表明されている。計画と統括は Fable、コード記述は Grok という傾向（2026-08-25、x-fable-planning-grok-coding-direct）。簡潔な形では「計画は Fable、実行は Grok」である（2026-08-08、x-fable-plan-grok-exec-direct）。
- 作業の難易度による対応づけは、2026-09-12 の一次資料が最も具体的である。自明で単純なタスクは Composer、それ以外全般は Grok、最も難しいタスクは Fable、という勧めである（x-evals-qa-user-copy）。
- coordinator の構成としては、Fable を project coordinator／メイン coordinator に置き、Grok の subagent 群を作業馬として監督させる形が 2026-09-11 と 2026-09-12 に連日表明された（x-fable-coordinator-workhorse-direct、x-fable-coordinator-grok-subagents-direct）。
- コスト側の調整も使い分けの一部である。coordinator には大きなモデル、作業馬には Auto や Grok の非 fast 版のような効率的なモデルを選ぶ。既定のモデルは高くつくので、Grok 4.6 のようなトークン効率の良いモデルを選ばせる。パネルごとにモデルを変える、推論レベルを low や medium に下げる、といった案内もある（2026-08-24、x-setup-pstack-coordinator-models-direct、x-setup-pstack-token-efficient-direct。2026-08-25、x-panel-models-reasoning-direct）。
- 検証の並列化はモデルの経済性に依存する。速く安く良質なモデル（Grok 4.5 の fast mode の例）があることで、PR ごとに検証者を1人だけ立てる方式から verification swarms へ移れた、というのが本人の説明である（2026-07-30、x-verification-swarms-economics-direct）。
- モデルは入れ替わるもの、ハーネスは一つ、という環境観も表明されている。Kimi K3 の Cursor 搭載への反応「すべてを統べる一つのハーネス」がその表明であり、Cursor Router についても「モデル選択は利用者に残る」点を支持している（2026-07-28、x-one-harness-direct。2026-07-23、x-router-still-choose-direct）。

## 3. 未確認事項

本節は、記録に対応づけられなかった、または実体が特定できていない事項である。一覧表には入れず、ここに分離した。

1. Fable の実体: 最難タスク用・計画と統括用・coordinator 用とされるモデル「Fable」が、どの提供元のどのモデルを指すかは、使い分けを述べた本文（2026-09-12 等）では特定できない。主張監査には「Fable 5.1」という表記を含む分担例（2026-09-07 分、Grok 4.6 xhigh が実装、Fable 5.1 が計画を支援）も記録されているが、実体の特定には至っていない。また 2026-09-09 には、pstack 0.15.0 の文体ノイズ除去が依拠した Anthropic の Fable プロンプトガイドを彼女が共有した記録がある（x-fable-guide-share-direct）が、これも Fable の実体の特定とは別問題として扱う。
2. GPT と Opus の使い分けの全容: 2026-06-25 のエッセイの返信欄でモデル選択に触れた部分はスクリーンショットで文が途切れており、「正確さが要る作業は GPT」「曖昧なものの推論は Opus」「Composer は…」以降の対応づけの全体は未確認である。
3. OpenClaw の位置づけ: Grok Bot の利点を問われた返信で、Mac mini で OpenClaw を動かしている場合にマシンを空けられることが Grok Bot の利点として挙げられた（2026-08-25、x-openclaw-mac-mini-direct）。彼女自身が OpenClaw を常用しているのか、利用者一般の乗り換え文脈で述べたのかは、この記録だけでは断定できないため一覧表には入れていない。
4. Kimi K3 の利用実態: Cursor 搭載の発表への引用と位置づけの表明はあるが（2026-07-28、x-one-harness-direct）、彼女自身が Kimi K3 をどの作業に使ったかは未確認である。
5. 理由が表明されていない選択（総括）: 一覧表の「理由の表明は未確認」の行は、選択理由が記録に無いものである。特に Cursor そのもの、Grok Bot そのもの、Slack、Linear、GitHub、Projects、Automations をなぜその製品にしたのかという製品選定の理由は、本人の表明としては確認できていない（使い分けや設計意図の表明とは区別する）。
6. Dune の公開範囲と実体: Dune はコードネーム（仮称）とされ、公開範囲は未確認である。内部設計の5原則は第三者の再編集コピー経由のフレーム確認に基づく記録であり、音声の全編確認は未実施である（日付不明のスタジオセッションの項目、x-ecommartinez-session-user-copy）。
7. /control-glass の実体: 公開リポジトリには無く Cursor 内部のスキルとみられる、というのが現時点の記録である。公開されるかどうか、pstack へ収録されるかどうかは未確認である。
8. MCP の恒常的な利用実態: 試作（2025年4月、React Compiler 用）と tinkabot による生成の記録はあるが、彼女の日常の環境で MCP をどの範囲で恒常的に使っているかは未確認である。
9. Grok の版の使い分け: Grok 4.5（fast mode）、4.6、4.7 xhigh（Sandcastle の fuzz swarm）など版と実行形態の記録はあるが、版ごとの使い分けの基準を本人が体系立てて述べた記録は未確認である。
10. 日常アプリ連携の具体名: Grok Bot に接続するカレンダー、CRM、メール等の具体的な製品名は、記録では特定されていない（「カレンダー管理に使う」という表明の範囲に限られる）。
11. Figma の利用実態: デザインシステムと Figma モックへの言及はある（2026-08-20、x-design-system-figma-direct）が、彼女自身の道具立てとして Figma をどう使っているかは、この言及だけでは特定できないため一覧表には入れていない。
12. 網羅範囲の限界: X 遡行調査は 2026-07-11 以前が未走査であり、それ以前の時期に使われていたツールや、現在の道具立ての原型に関する表明が今後の走査で追加される可能性がある。本総覧は 2026-10-31 時点の統合済み記録に基づくドラフトである。
