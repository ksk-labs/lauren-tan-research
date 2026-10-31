# 時系列記録：ローレン・タン

ローレン・タン（Lauren Tan）の AI に関する投稿・発言・出来事を、日付順（古いものから新しいものへ）に記録する台帳。本調査と月次追跡でここへ追記していく。

## 記録形式

各項目は次の形で書く。

```markdown
### YYYY-MM-DD: <出来事／発言の短い見出し>

- 要約: <何が起きたか・何を言ったかを日本語で簡潔に>
- 原文引用: "<本人の言葉の短い引用（原語のまま）>"（引用できない場合は「引用なし」とし、理由を書く）
- 情報源: <data/sources.json の id>（複数可）
- 出所の確かさ: 高／中／低（根拠を一言添える）
- 内容の裏付け: あり（裏付けの情報源 id）／なし／対象外（発言の存在自体が主題の場合など）
- 主張の状態: 新規／再確認された／改訂された／触れられていない（対象の主張が既出の場合に使う）
- メモ: <文脈、未確認点、関連する未解決の問い（docs/open-questions.md の id）など>
```

規則:

- 日付はユーザーの現地時間（Asia/Tokyo）の日付。時刻まで書く場合は ISO 8601 形式でタイムゾーンのオフセットを必ず付ける（日付・時刻規則の正は muse-workspace README「ファイル名と配置」であり、ここには複写しない）。
- 情報源は `data/sources.json` に登録済みのものだけを使う。新しい情報源が要るときは先に登録する。
- 格付け3の情報源だけを根拠に項目を作らない。手がかりとして使った場合は、一次情報で確認できるまで「内容の裏付け: なし」とし、その旨をメモに残す。
- 数字や固有名詞は情報源の表記のまま写し、食い違いがあれば両方を記録して未解決の問いに送る（勝手に丸めない）。

## 記録

### 2016-02-26: Hanselminutes #516 に出演（Ember と Ambitious UX）

- 要約: ポッドキャスト Hanselminutes の第516回に出演し、Scott Hanselman と Ember.js や自身の講演「Ambitious UX for Ambitious Apps」について対談した。当時は DockYard の Senior Developer。番組公式ページに書き起こしがあるが未精読であり、ここでは出演と主題のみを記録する。
- 原文引用: 引用なし（書き起こしは存在するが未精読であり、取得したのは番組側の説明文のみのため）
- 情報源: hanselminutes-516
- 出所の確かさ: 高（番組公式ページで出演を確認。本人のスピーカー紹介 Gist の出演一覧にも記載がある）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 公開日は番組公式ページの表記（Feb 26, 2016）による。

### 2017-03-15: hiring-without-whiteboards を GitHub で公開

- 要約: ホワイトボード面接（CS のトリビア質問型の面接）を行わない企業のリストを公開し、実務に近い面接（実課題のペアプログラミング、持ち帰り課題など）を推す立場を明示した。以後コミュニティの PR で更新が続いており、2026-10-29 時点でスター 52,965、コミット 2,176。本人の個人リポジトリで最大のスター数。
- 原文引用: "Whiteboards are not bad – CS trivia questions are."
- 情報源: github-poteto-hiring-without-whiteboards
- 出所の確かさ: 高（本人のリポジトリのメタデータと README 本人記述）
- 内容の裏付け: 対象外（リポジトリ自体のメタデータと記述）
- 主張の状態: 新規
- メモ: 作成日時は 2017-03-15T05:09:01Z（JST でも同日）。

### 2018-09-17: Front End Happy Hour Episode 066 に出演（型システム）

- 要約: ポッドキャスト Front End Happy Hour の Episode 066「Type systems - a static drink list」に Kunal Bohra と共同でゲスト出演し、JavaScript における静的型システムの利点を論じた。ショーノートのゲスト表記は Lauren Tan（@sugarpirate_）。発言の逐語記録は未取得であり、出演と主題のみを記録する。
- 原文引用: 引用なし（取得できたのは番組側のショーノートのみで、本人の逐語発言は未確認のため）
- 情報源: fehh-066
- 出所の確かさ: 中（番組フィードのショーノート転載で確認。本人のスピーカー紹介 Gist の出演一覧でも裏付けられるが、番組公式サイトのエピソードページは直接取得できていない）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 公開日はフィードの記録（2018-09-17 UTC）に基づく。米国表記で 2018-09-16 とされる場合がある。

### 2018-11-25: Front End Happy Hour Episode 070 に出演（シニアエンジニア論）

- 要約: Front End Happy Hour の Episode 070「Senior Engineer - Master Brewer」にゲスト出演し、ソフトウェアエンジニアとシニアエンジニアを分けるものについて論じた。発言の逐語記録は未取得であり、出演と主題のみを記録する。
- 原文引用: 引用なし（取得できたのは番組側のショーノートのみのため）
- 情報源: fehh-070
- 出所の確かさ: 中（ショーノート転載で確認。裏付けの事情は Episode 066 と同じ）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 公開日は第三者のエピソード一覧の表記に基づく。

### 2019-03-17: ブログを Medium から自前サイト（Gatsby）へ移行

- 要約: ブログを Medium から、Gatsby で構築し Netlify へ配信する自前サイトへ移行したと報告した。ブログ自体は 2014-09 に始まり、最古の記事は 2014-09-25 の Ember.js 記事。
- 原文引用: "I recently moved my blog from Medium to a self-managed blog built with Gatsby, then deployed on Netlify."
- 情報源: blog-no-lol
- 出所の確かさ: 高（本人のブログの記事一覧ページに掲載された本人の記事要旨）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 記事本文ではなく一覧ページの抜粋で確認した。oq-003 の手がかり。

### 2019-10-27: Front End Happy Hour Episode 089 に出演（Netflix Studio Engineering）

- 要約: Front End Happy Hour の Episode 089「Hollywood Martinis - Netflix Studio Engineering」に Priyankaa Vijayakumar と共同でゲスト出演し、Netflix が自社コンテンツ制作のために構築しているスタジオ向けのエンジニアリングについて語った。発言の逐語記録は未取得であり、出演と主題のみを記録する。
- 原文引用: 引用なし（取得できたのは番組側のショーノートのみのため）
- 情報源: fehh-089
- 出所の確かさ: 中（ショーノート転載と、番組の dev.to 公式プロフィールのエピソード一覧で確認）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 本人の Netflix 在籍は、本人のブログ等の一次情報とも矛盾しない。

### 2019-12-28: 自作プログラミング言語の開発を報告（Type Narrowing in TypeScript）

- 要約: 2020 年の目標として、自作プログラミング言語（インタプリタとコンパイラを TypeScript で実装し、将来は wasm 化、パターンマッチやパイプ演算子 `|>` の導入を構想）に取り組んでいると書いた。字句解析器と構文解析器がほぼ完成し、作業を Twitch で配信していた。この過程で得た TypeScript の型絞り込み（type narrowing）の技法が記事の主題。
- 原文引用: "One of my 2020 resolutions is to learn how to create my own programming language, along with an interpreter and compiler for it."
- 情報源: blog-no-lol
- 出所の確かさ: 高（本人のブログ記事本文）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 記事の表示日は 2019-12-28、URL スラッグは 2019-12-27 で 1 日ずれる。GitHub の boba-js（おもちゃのプログラミング言語。後に Rust で再実装中と説明されている）および monkers とこの言語が同一かどうかは、本記事では明言されていない。

### 2020-02-17: 「Does It Spark Joy?」Netflix のエンジニアリングマネージャーを辞任

- 要約: Netflix で約4年（うちエンジニアリングマネージャー約2年）勤務した後、マネージャーを辞してソフトウェアエンジニアに戻ると発表した。マネージャー就任時からの約束として毎年「今の役割が夢の役割か」を再評価してきたこと、自分が「作る人（maker）」であることへの渇望が理由であると述べ、キャリアの指針として "do things that scare you"（怖いと思うことをする）を挙げた。移籍先は翌月に発表すると予告。
- 原文引用: "This week, I'm resigning from Netflix to return to being a software engineer."
- 情報源: blog-no-lol
- 出所の確かさ: 高（本人のブログ記事本文）
- 内容の裏付け: なし（在籍年数などは本人の自己申告で、独立した裏付けは未取得）
- 主張の状態: 新規
- メモ: 記事の表示日は 2020-02-17、URL スラッグは 2020-01-17 で月がずれる（サイト側の日付表記の不整合として記録する）。この記事が Changelog #386 の題材になった。

### 2020-03-18: The Changelog #386 に出演（収録 2020-03-06）

- 要約: ポッドキャスト The Changelog #386「Engineer to manager and back again」に出演。「Does It Spark Joy?」を題材に、マネージャー転身と IC 復帰の意思決定を語った。可逆な「タイプ2の決定」として意思決定を捉える枠組み、上司からの問い「究極の喜び（ultimate joy）は何か」＝「何を最適化しているのか（What are you optimizing for?）」、マネージャーにならなくてもキャリアは伸ばせるという主張、恐怖に直面する原則 "do things that scare you" を展開し、番組内で Facebook へフロントエンドエンジニアとして移籍することを自ら公表した。
- 原文引用: "I will be joining Facebook as a front-end engineer."
- 情報源: changelog-interview-386
- 出所の確かさ: 高（Changelog 公式ページの全文書き起こしで本人の発言を確認）
- 内容の裏付け: なし（経歴の語りは本人の自己申告）
- 主張の状態: 再確認された（2020-02-17 のブログでの辞任表明とその理由を、本人が音声でも再述した）
- メモ: oq-002 の一次アンカー（Netflix 約4年、マネージャー約2年、2020 年に Facebook へ移籍）。書き起こしは公式ページ（changelog.com/podcast/386）で確認した。

### 2020-05-12: 「This Time Is Different」no.lol の最後の記事

- 要約: 「ベストプラクティス」への盲従を戒めるエッセイ。流行や著名人の言葉を根拠に技術を選ぶ姿勢を批判し、ソフトウェアを建物ではなく「生き物」として捉え、完成ではなく継続的な改善の過程として見る考え方を述べた。2026-10-29 の確認時点で、no.lol の記事一覧（全33件）の最新はこの記事であり、これ以降の新規記事は確認できない。トップページの自己紹介文も Facebook 在籍時点の記述（"Software Engineer at Facebook"、前職 Netflix のマネージャー）のまま更新されていない。
- 原文引用: "think of your software as a living thing."
- 情報源: blog-no-lol
- 出所の確かさ: 高（本人のブログ記事本文と記事一覧で確認）
- 内容の裏付け: 対象外（ブログの現況確認そのもの）
- 主張の状態: 新規
- メモ: 表示日は 2020-05-12、URL スラッグは 2020-05-11。oq-003 のブログ現況部分はこれで解消し、解決済みへ移した。

### 2021-02-01: Junior to Senior に出演（コアスキルと採用）

- 要約: ポッドキャスト Junior to Senior（David Guttman）に出演した。当時の肩書きは Facebook の React Data Team エンジニア。コードを超えて考えること、経験年数と「コアスキル」は相関しないこと、採用プロセスの設計について語った。番組公式ページに本人の発言の引用集（Quotable Quotes）がある。
- 原文引用: "I don't like calling certain skills 'soft' skills. I like calling them 'core' skills." / "The technical interview is a very artificial process."
- 情報源: juniortosenior-29
- 出所の確かさ: 高（番組公式ページで出演と発言引用を確認）
- 内容の裏付け: なし（キャリア論は本人の見解の表明）
- 主張の状態: 新規
- メモ: 公開日と長さ（39分）は番組公式ページの表記による。Facebook 在籍の一次アンカーの一つ（oq-002 に関連）。

### 2021-03-24: single-threaded に出演（マネージャーと IC）

- 要約: ポッドキャスト single-threaded（Jenn Creighton）の回「Lauren Tan on Manager vs. Individual Contributor」に出演し、IC からエンジニアリングマネージャーへの転身と IC への復帰について語った（番組説明文による）。書き起こしは未公開で、発言の逐語記録は未取得。
- 原文引用: 引用なし（取得できたのは番組側の説明文のみのため）
- 情報源: single-threaded-lauren-tan
- 出所の確かさ: 中（番組フィードの転載で確認。番組公式ページの直接取得は未了）
- 内容の裏付け: なし
- 主張の状態: 再確認された（マネージャー転身と IC 復帰という主題は、2020-02-17 のブログと 2020-03-18 の Changelog #386 で本人が既に語っている。ただし本回での再述は番組説明文からのものであり、音声そのものは未確認）
- メモ: 公開日（2021-03-24）と長さ（41分）は転載ページの表記による。

### 2021-07-11: The Young Professionals Podcast #70 に出演

- 要約: ADAPT Careers のポッドキャスト The Young Professionals Podcast の第70回に出演した（運営元の公式ゲスト一覧で確認）。番組説明では、Facebook のソフトウェアエンジニア（React Data Team）であり、Monash 大学で Bachelor of Commerce を取得し、メルボルンで UX デザイナーを経て渡米した経歴が紹介されている。発言内容そのものは未確認であり、出演のみを記録する。
- 原文引用: 引用なし（取得できたのは番組側の説明文のみのため）
- 情報源: typp-70
- 出所の確かさ: 高（運営元 ADAPT の公式ゲスト一覧で出演を確認）
- 内容の裏付け: なし
- 主張の状態: 新規
- メモ: 公開日はエピソード一覧サイトの表記（Jul 11, 2021）による。

### 2024-05-15: React Conf 2024 で State of React キーノートと「Forget About Memo」

- 要約: React Conf 2024（Henderson, Nevada）の Day 1 キーノートで State of React を担当し、単独講演「Forget About Memo」を行ったほか、React team Q&A にも登壇した。公式の Day 1 全編配信で、講演（3:20:20）と Q&A（7:38:38）のチャプターを確認した。発言の逐語引用は未取得であり、登壇の事実と主題のみを記録する。
- 原文引用: 引用なし（配信は確認したが、発言の逐語引用は取得していないため）
- 情報源: reactconf-2024-day1
- 出所の確かさ: 高（公式配信のチャプターと React 公式ブログの Recap で確認）
- 内容の裏付け: 対象外（登壇の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付は開催地の現地日付（Day 1 = 2024-05-15）。本人の Meta／React チーム所属を示す一次資料の一つ（oq-002 に関連）。

### 2025-10-07: React Conf 2025 のキーノートで React Compiler v1.0 を発表

- 要約: React Conf 2025（Henderson）の Day 1 キーノートで React Compiler v1.0 のリリースを発表した（React 公式ブログの Recap の記述による）。同日の React Team Q&A にも登壇した。公式配信ではキーノート開始点（0:17:47）への位置指定リンクで所在を確認した。発言の逐語引用は未取得。
- 原文引用: 引用なし（公式 Recap は発表の事実を伝えるが、本人の逐語発言は取得していないため）
- 情報源: reactconf-2025-day1
- 出所の確かさ: 高（React 公式ブログの Recap と公式配信で確認）
- 内容の裏付け: 対象外（発表の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付は開催地の現地日付（Day 1 = 2025-10-07）。

### 2026-02-22: noodle を公開（スキルベースのエージェント・オーケストレーション、Go）

- 要約: GitHub に noodle を公開した。説明は「Orchestrate agents using skills」で、README の要約は "Skill-based agent orchestration. Built in Go."。2026-10-29 時点でスター 564、フォーク 55、コミット 1,412、最終更新 2026-03-19。
- 原文引用: "Skill-based agent orchestration. Built in Go."
- 情報源: github-poteto-noodle
- 出所の確かさ: 高（本人のリポジトリのメタデータと README）
- 内容の裏付け: 対象外（リポジトリ自体の記述）
- 主張の状態: 新規
- メモ: 作成日時は 2026-02-22T03:30:41Z（JST でも同日）。pstack との関係（後継か、別系統か、併用か）は README から読み取れず、oq-009 として追加した。

### 2026-02-27: brainmaxxing を公開（Claude Code 向け永続メモリ）

- 要約: Claude Code 向けの永続メモリの仕組みを公開した。Markdown の保管庫（Obsidian としても閲覧可能）をエージェントがセッション開始時に読み、学んだことを書き戻す。工学原則 16 件を初期内容として含み、スキルは 6 件（セッション後の reflect、過去会話を掘る ruminate、監査・剪定する meditate、計画の plan、原則に基づく review など）。2026-10-29 時点でスター 347、コミット 3。
- 原文引用: "Stupid simple persistent memory for Claude Code."
- 情報源: github-poteto-brainmaxxing
- 出所の確かさ: 高（本人のリポジトリのメタデータと README）
- 内容の裏付け: 対象外（リポジトリ自体の記述）
- 主張の状態: 新規
- メモ: 作成日時は 2026-02-27T06:34:07Z（JST でも同日）。本人の AI 環境構築（メモリと自己改善のループ）の一次資料。

### 2026-02-26: ソフトウェアエンジニアリングは死んでいない、新しいメタだという見解

- 要約：ソフトウェアエンジニアリングは死んではおらず、単に新しい局面（メタ）に入ったのだという見解を述べた。本人は「妄想かもしれない」と留保しつつ、新しい技術の意味は前と同じものを速く出すことではなく、以前は不可能だったものを作れるようになることにあり、ソフトウェアは一段上のレイヤーへ移っていく、という見方を示した。
- 原文引用：「its just a new meta」
- 情報源：x-software-new-meta-feb26-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：見解の表明であり、裏付けの対象ではない
- 主張の状態：新規（AI 時代のソフトウェアの行き先についての見解）
- メモ：同日の他の投稿は冗談の返信のみ。純粋なリポスト2件。

### 2026-02-27: brainmaxxing を公開（より大きなプロジェクトからの抽出）

- 要約：brainmaxxing をオープンソース化した。より大きなプロジェクト（この数日後に Noodle として公開されるもの）から抽出したもので、エージェントのスキルを継続的に改善し、学びを記録するための、単純で効果的なスキルの集まりだという位置づけ。同日、エージェントが自分のコードベースと過去の会話・介入から抽出した原則の1つを画像で提示した（成果志向の実行：中間の安定を保つことより、意図した検証可能な最終状態へ直接収束することを優先する）。ほか、エージェント工場を回す利点は自分がその場に居なくてよいこと、面接では LeetCode の代わりにスキルを手で書かせてステップ数とコンテキスト量の計算量を議論させるべきだという提案、Opus を主の運転手として Codex にその仕事を確認させ Codex とは自分で話さないという使い分け（同日、一行の設定変更を Codex に頼んだらライブラリ全体をリファクタリングされたという経験も投稿）を表明した。
- 原文引用：「i don't have to be there」
- 情報源：x-brainmaxxing-launch-feb27-direct、x-principle-outcome-execution-feb27-direct、x-agent-factory-presence-feb27-direct、x-skill-interview-feb27-direct、x-opus-driver-codex-check-feb27-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：公開の事実は、知識源評価で確認したリポジトリの公開日（2026-02-27）と一致する。その他の表明は本人申告のみ（原則の画像は細部の読み取り未完の部分がある）
- 主張の状態：新規（brainmaxxing の公開日が一次情報で確定。原則抽出の表明は3月9日・4月13日の表明の起点）
- メモ：ツールの総覧への反映候補（brainmaxxing の公開日と位置づけ）。

### 2026-02-28: brainmaxxing の運用の具体像（/reflect・/ruminate・/meditate と構造的な強制）

- 要約：brainmaxxing の導入と運用の具体像を、利用者との質疑で述べた。導入はプロジェクトごとで、他のプロジェクトの brain の原則を見て移すようエージェントに頼める。用意自体は単純で、Claude を直したら /reflect、過去の会話から学びを入れたいときは /ruminate、原則をスキルへ戻すには /meditate を使う。同日、原則を適用して計画を作る /plan と、作業を原則に照らして見直す /review の2スキルを追加した。さらに、構造的な強制（lint・静的解析・フック）が大きく効くこと、自分も初期に苦労しその経験から原則（Encode Lessons in Structure）を抽出したことを、brainmaxxing 側の原則文書へのリンク付きで述べた。この上に何かを構築中だという表明もあった（3月3日の Noodle 公開へつながる）。
- 原文引用：「structural enforcement helps a ton」
- 情報源：x-brainmaxxing-usage-feb28-direct、x-brainmaxxing-skills-feb28-direct、x-encode-lessons-origin-feb28-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（原則文書のリンク先は開いて確認したが、現在の main の内容で対象日時点の版とは限らない。リポジトリ自体の要点はカード表示で確認）
- 主張の状態：新規（3月1日の表明の前段。原則の出所が「初期の苦労からの抽出」とされた点は初出）
- メモ：2月27日の brainmaxxing 公開投稿が上流にあり、次チャンクで確認する。ツールの総覧への反映候補。

### 2026-03-01: Noodle 公開直前の前提（他人のコンピュータ、最適なモデル、管理はスケジューラへ）

- 要約：Noodle 公開の2日前に、その前提となる考え方を自己スレッドで連投した。十分に賢いスケジューラ役のエージェントがいるならエージェントの管理を自分でやる必要はないこと、エージェントをローカルで動かすことに限る理由はなく他人のコンピュータも使えること、仕事ごとに最適なモデルを使うべきで、その土台は brainmaxxing であり brain はループごとに賢く自律的になる助けになること。添付画像からは、当時すでにスケジューラが process と sprites のランタイムで作業オーダーを作っていた様子が読み取れた。同日、会話から抽出した学びと原則を保存するスキルとフックを brainmaxxing として作ったこと、その置き場が Obsidian の保管庫であること、構築中のフレームワークは保存方法に意見を持たず柔軟に設計し近々公開したいことも述べた。
- 原文引用：「other people's computers」
- 情報源：x-noodle-premise-thread-mar01-direct、x-brainmaxxing-learnings-mar01-direct、x-brainmaxxing-framework-mar01-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（添付画像の細部は読み取り未完の部分がある。リンク先リポジトリの要点はカード表示で確認）
- 主張の状態：新規（3月3日の Noodle 公開の前提表明。後の二重ループやクラウド実行の表明と通底する）
- メモ：クラウド実行への志向が、製品の利用以前の設計前提としてこの時点で明示されている。ツールの総覧への反映候補。

### 2026-03-03: Noodle を公開（スキルが自分で動く枠組み）

- 要約：サイドプロジェクト Noodle を公開した。エージェントのスキルが自分で動く OSS フレームワークで、同日に GitHub リリース v0.1.0 が出た。特徴の自己スレッドでは、スケジューラ自体がエージェントであること、スキルだけで自分の「AI コーディング工場」を作れること、状態はすべてプロジェクト内の .noodle ディレクトリにディスクへ書かれ改造可能であること、カスタムランタイム（現状はローカルか Sprites、将来はプライベートクラウドや Mac mini 等どこでも）、外部イベントの投入へのスケジューラの反応、GitHub Issues・Linear・Jira 等からのバックログ同期、行き詰まりを監視して修正オーダーを作る自己回復を挙げた。スキルの発火はスキル自身ではなくスケジューラ・エージェントが schedule フィールドと説明文で判断し、クラウド／ローカルやモデルへの振り分けも担う。最もよく使うスキルは adversarial-review（反対側のモデルのレビュアーに攻撃させる）で、レビュアーと受け手は原則で統制し、別モデルを使う理由の一つは文脈使用量の分散（Claude の週間枠を定期的に100%使い切る）だと述べた。同日朝には、Codex はバグ修正が速く優れスキル起動も安定しているという評価と、Codex とは自分で話さず几帳面なエージェントに任せるという方法も表明した。
- 原文引用：「skills that run themselves」
- 情報源：x-noodle-launch-mar03-direct、x-noodle-cool-thread-mar03-direct、x-noodle-scheduler-mar03-direct、x-adversarial-review-skill-mar03-direct、x-codex-bugfixes-mar03-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：一部独立裏付けあり（GitHub リリース v0.1.0 の同日公開と skills.sh 上の adversarial-review ページの存在はリンク先で直接確認）。設計や運用に関する表明は本人申告のみで、リンク先ドキュメントの内容は閲覧時点の版のもの。
- 主張の状態：新規（Noodle の公開日と設計の初期表明。以後の Noodle 関連の表明の起点）
- メモ：ランタイムの選択肢としてクラウドエージェントや他人のコンピュータを使う発想は、3月1日の自己スレッド（この日の引用で再確認）にも現れている。ツールの総覧への反映候補。

### 2026-03-04: Noodle の原則と使い方（教訓は構造に符号化する）

- 要約：自分のリポジトリ Noodle をめぐる投稿群で、方法論の核を複数表明した。第一に、教訓は構造に符号化するのが有用な原則であり、エージェントに何かを覚えるよう求めても確実には動かないので、可能ならコードや静的 lint・フックのような構造にする必要があると述べた（原則文書へのリンク付き）。第二に、次版の Noodle はエージェントにプロンプトを貼るだけで導入とループのセットアップができ、過去の会話から学んでそのリポジトリに合わせたワークフローを作ると案内した。第三に、全体を引き締めるために Noodle の meditate を週に1回ほど回していると利用実態を述べた。第四に、計画とバックログはすべてコミットして公開していると実践を述べた。
- 原文引用：「encoding lessons in structure」
- 情報源：x-encode-lessons-structure-mar04-direct、x-noodle-prompt-install-mar04-direct、x-noodle-meditate-weekly-mar04-direct、x-noodle-plans-committed-mar04-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（リンク先の文書の内容は閲覧時点の main のもので、投稿時点の版とは異なる可能性がある）
- 主張の状態：新規（「構造に符号化する」原則は、3月9日の「原則はスキルに符号化する」表明や後の方法論と通底する）
- メモ：Noodle は brainmaxxing と並ぶ彼女の個人プロジェクトで、スキルによるエージェント・オーケストレーションの枠組み。ツールの総覧への反映候補。

### 2026-03-09: 原則は会話から抽出し、スキルに符号化する

- 要約：ソフトウェア工学の原則をエージェントスキルの形にする方法を問う投稿への返信で、原則はエージェントとの過去の会話から抽出したものであり、その原則はスキルに符号化される必要があると述べた。自分の brainmaxxing リポジトリへのリンクを添えた。
- 原文引用：「i extracted these from past conversations with agents」
- 情報源：x-brainmaxxing-principles-mar09-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（方法論の表明。リポジトリの存在自体は別途一次確認済み）
- 主張の状態：新規（4月13・14日の brainmaxxing 関連の表明より早い初期の表明）
- メモ：「繰り返す修正は指示文でなく機構に符号化する」という彼女の原則の、初期の形の一次記録。

### 2026-03-14: 文化はトップから流れる

- 要約：文化はトップから流れるものであり、買収やレイオフでは直らない、という見解を投稿した。同日には Meta が大規模なレイオフを計画しているという報道があり、それへの反応とみられる文脈で出ている。同じ日に、その報道への返信として短い反応も残している。
- 原文引用：「culture flows from the top. no amount of acquisition or layoffs will fix it.」
- 情報源：x-culture-top-mar14-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（見解の表明）
- 主張の状態：新規（2026-06-15 に本人がこの投稿を引用して再提示しており、そのときに再確認された形になっている）
- メモ：第86チャンク（2026-06-15）での引用再提示の原投稿を今回直接確認した。文化を重視する見解は 2026-06-20 の「culture is truly the only moat left」とも通じる。

### 2026-03-18: Claude for Open Source Program への採択

- 要約：Anthropic への謝意を述べ、Claude for Open Source Program への採択メールのスクリーンショットを添えた。メール文面によれば、Claude Max 20x が6か月間無料で提供される。
- 原文引用：「thanks @AnthropicAI!」
- 情報源：x-claude-oss-acceptance-mar18-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認。添付画像で Anthropic のメール文面も確認）
- 内容の裏付け：独立裏付けあり（Anthropic からの採択メールの文面を画像で直接確認）
- 主張の状態：新規
- メモ：2026-04-22 の「承認されたのに請求された」という投稿の前提となる採択であり、あちらの投稿で画像から読めた「3月17日に6か月無料で承認」という内容とも整合する。彼女が Claude（Max）を OSS 活動の文脈で使っていることを示す一次記録。

### 2026-03-25: Cursor へ入社

- 要約：今週 Cursor（@cursor_ai）に入社したと投稿した。小さいが強いチームの一員として、AI ソフトウェア開発の第3の時代の到来を担うことに意欲を示した。過去6年 React に携わった @reactjs チームと @meta への感謝を述べ、React Conf で React Compiler を出荷したことはキャリアの大きなハイライトだとした。同じ朝の自己返信では、今週はクライアントの性能問題を見ているので、フィードバックやトレース、悪い体験があれば知らせてほしいと募った。
- 原文引用：「This week I joined @cursor_ai!」
- 情報源：x-joined-cursor-mar25-direct、x-client-perf-role-mar25-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（入社の事実は、その後の Cursor チームとしての活動の記録と整合する）
- 主張の状態：新規
- メモ：入社時期は「今週」という表明で、2026-03-25 の週に入社したことが一次情報で特定できた（oq-002 の前後関係の手がかり）。2026-04-03 の投稿では「入社2日目から Cursor 3 の性能に取り組んできた」と述べており、入社直後から性能担当だったことがうかがえる。なお同日、彼女は2025年3月の「Meta 在籍5年、外の世界に興味が出てきた」という自分の投稿のスレッドに、この入社投稿を引用して付けている（台帳のみ）。

### 2026-04-03: Cursor 3 の発表（入社2日目から性能に取り組み、日常の道具に）

- 要約：Cursor 3 の発表投稿への引用で、入社2日目からこの製品の性能問題に取り組んできたこと、Cursor 3 が日常の道具（daily driver）になったこと、TUI よりはるかに強力で、眠っている間にクラウドで複数のエージェントを走らせることでストレスなく生産性が大きく上がったと述べた。同じスレッドの自己返信では、出荷すること（shipping）が自分の燃え尽きの治療になったとも述べた。この日は発表への対応として、バグ報告や性能の問い合わせへの返信を多数行っている（台帳のみ）。
- 原文引用：「Cursor 3 has become my daily driver, it's much more powerful than TUIs」
- 情報源：x-cursor3-launch-apr03-direct、x-shipping-burnout-apr03-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（生産性の向上や TUI との比較についての独立した測定はない）
- 主張の状態：新規
- メモ：入社の時期そのものはこの投稿では日付が特定できない（「入社2日目から取り組んできた」という表明のみ）。クラウドエージェントを眠っている間に走らせる使い方は、後の二重ループの実践（Grok Bot と Cursor クラウドエージェント）の先行形として読める。

### 2026-04-04: Composer 2 への評価（UI に強く、速度は比類ない）

- 要約：Cursor に戻ったという @thekitze の投稿への引用で、週末は利用量が2倍になることに触れつつ、Composer 2 は UI に強く、速度は比類ないと評価した。関連する返信では、Composer 2 の全プランの上限が週末は2倍になることを確認している。
- 原文引用：「it's really good with ui and the speed is unmatched」
- 情報源：x-composer2-endorsement-apr04-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（速度や UI の優位についての独立した測定はない）
- 主張の状態：新規
- メモ：Composer への評価は後の表明（2026-05-19 の Composer 2.5 の評価など）へつながる。彼女は当時 Cursor のエンジニアであり、評価は利害関係のある立場からの表明として読む。

### 2026-04-05: 搭乗前に異なるモデルのエージェント3件を同じ計画で走らせ、飛行中は遊ぶ

- 要約：搭乗前に、異なるモデルを使うクラウドエージェント3件を、同じ計画（plan）で走らせ始めた。飛行中は自分はゲーム（pokopia）をしていたと述べた。同じ朝、ノートPCの熱対策を求める投稿への返信では cursor.com/agents へのリンクだけを提示した。
- 原文引用：「kicked off 3 cursor.com/agents with different models grinding on the same plan before boarding」
- 情報源：x-flight-agents-apr05-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（エージェント3件の実行結果や計画の内容は未確認）
- 主張の状態：新規
- メモ：同じ計画に異なるモデルを並行投入する使い方は、後のモデル使い分けの表明（2026-04-17）や並行オーケストレーションの議論（2026-04-26）の具体例として先行する。リンク先 cursor.com/agents は閲覧時点でサインイン画面へ転送され、内容は未確認。

### 2026-04-13: 良いエンジニアリングの重要性と、brainmaxxing の利用者への呼びかけ

- 要約：Bryan Cantrill の記事への引用で、コードを書くことが簡単な部分になると良いエンジニアリングがこれまで以上に大事になると述べた。同じ朝、brainmaxxing の利用者がいるかを募り、自分のコードベースでどれだけ規模に耐えたかと感想を尋ねた。あわせて、これは Karpathy の「LLM Knowledge Bases」への自分の試みだが、その投稿（2026-04-03）より前からあったものだと述べた。
- 原文引用：「when code becomes the easy part, good engineering matters more than ever」
- 情報源：x-good-engineering-apr13-direct、x-brainmaxxing-users-apr13-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（brainmaxxing が Karpathy の投稿に先行するという時系列の主張は本人の表明。リポジトリの公開日（2026-02-27）の記録とは矛盾しない）
- 主張の状態：未言及（厳密さの重視は後の「rigor is the new meta」へつながる。brainmaxxing の位置づけは翌14日の返信でも述べられる）
- メモ：brainmaxxing のリポジトリページ自体は今回も直接開けていない（リンクカードの説明文で確認）。

### 2026-04-14: Slack トリアージ自動化のプロンプト共有と brainmaxxing への言及

- 要約：ユーザー入力を聞いて追随する自動化の仕組みとして、開始時にバックグラウンドのシェルコマンドで Slack スレッドを10秒ごとにポーリングし、新着メッセージを定期的に確認するプロンプトと、Slack MCP の有効化を明かした。同日、バグ報告トリアージ自動化のプロンプト全文（内部情報を除いたもの）を gist で共有し、複数の相手へ案内した。別の返信では、brainmaxxing で Obsidian の保管庫とスキルを使い、過去の会話から学び、エンジニアリング原則をスキルへ符号化しようとしていたと述べた。
- 原文引用：「run a background shell command polling the thread」
- 情報源：x-slack-polling-automation-apr14-direct、x-bug-triage-gist-apr14-direct、x-brainmaxxing-obsidian-apr14-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（自動化の仕組みとプロンプトの共有は本人の投稿と gist の存在で確認できる。効果の測定はない）
- 主張の状態：未言及（自動化が人間の入力へ追随する仕組みの具体形。後の Benny の仕組みや Automations の議論につながる初期の共有）
- メモ：gist は Secret（リンクを知る人のみ閲覧可）。brainmaxxing のリポジトリページ自体の内容は、この確認ではリンクカードのタイトル以上には直接確認できていない。

### 2026-04-15: how を公開（コードベース説明スキルの単独公開）

- 要約: Cursor プラグインとして、サブシステムやフローの仕組みを「シニアエンジニアのオンボーディング水準」で説明する /how スキルを単独リポジトリで公開した。説明モードと、複数モデルの批評者を走らせる批評モードがあり、複雑な質問では探索サブエージェントを並列起動して統合エージェントがまとめる設計。2026-10-29 時点でスター 931、コミット 1。pstack にも同名スキルが収録されている。
- 原文引用: "A Cursor plugin that adds the /how skill"
- 情報源: github-poteto-how、x-how-opensource-apr15-direct（2026-04-15の本人のX投稿でも直接確認済み）
- 出所の確かさ: 高（本人のリポジトリのメタデータと README）
- 内容の裏付け: 対象外（リポジトリ自体の記述）
- 主張の状態: 新規
- メモ: 作成日時は 2026-04-14T19:37:58Z で、JST では 2026-04-15 にあたるため見出し日付は JST 基準とした。

### 2026-04-16: 「potetostack を作るべきか」という問いかけ

- 要約：後に pstack となるスキル集について、その名前の原型である「potetostack」を作るべきかと問いかける投稿をした。前日には /how スキルを単独公開しており、スキル集としての構想がこの時期に形を取り始めたことを示す記録。
- 原文引用：「should i make potetostack?」
- 情報源：x-potetostack-question-apr16-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（問いかけの形の投稿。実現したかどうかは後の pstack 公開の記録が示す）
- 主張の状態：未言及（名前は後に pstack へ短縮された。改名の経緯は2026-07-27の「Lauren mode／poteto mode」の記録とは別の、名前そのものの初期形）
- メモ：同日は Canvas の紹介、エージェントの作業中に遊ぶクリッカーゲームや Subway Surfers の画像の冗談など、投稿の多くは軽い内容だった（台帳のみ）。

### 2026-04-17: モデルはチームであり、タスクに性質を合わせる

- 要約：Cursor の良さは全モデルを使えることだとして、自分のスキルと automations の多くがタスク種別ごとに特定のモデルを指定していると述べた。具体例は /how スキルで Opus が統合と説明を担い、GPT がコードの精査を担う分担である。別の返信では、異なるモデルは人のチームのように異なるタスクに長けており、タスクとワークロードを合わせるのがよいとして、Opus は人間を理解する、GPT はシステムを理解する、Composer は中間にいて速い、という性質の割り当てを示した。
- 原文引用：「different models excel at different tasks just like a team of people」
- 情報源：x-model-teams-how-skill-apr17-direct、x-model-natures-apr17-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（自分のスキルと自動化の設定についての表明。モデルの性質の評価は本人の見解）
- 主張の状態：未言及（モデル使い分けの表明としては初期の形。性質軸は2026-06-26に再び表明され、難易度軸は2026-09-12に表明される。軸の違いは使い分け表明の統合の節を参照）
- メモ：同日、「Zen of Agentic Software」への是認の引用投稿がある（原則の内容は第三者の文のため台帳のみ）。

### 2026-04-18: 「the factory is the product」という格言

- 要約：「Stop coding, start automating」という投稿への返信で、工場（自動化の仕組み）そのものが製品だと述べた。後の software factory をめぐる発言につながる、彼女の自動化観の初期の格言的な表明。
- 原文引用：「the factory is the product」
- 情報源：x-factory-is-product-apr18-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：対象外（意見・格言の表明であり、検証可能な事実の主張ではない）
- 主張の状態：未言及（4月29日には「software factory」への「working on this」という応答が続く）
- メモ：同日、Amplitude の顧客事例の引用投稿や、自分の4月16日の投稿の引用のみの返信がある（いずれも台帳のみ）。4月16日の原投稿は同日分の走査で確認する。

### 2026-04-22: Claude for OSS に承認されたのに請求されたという投稿

- 要約：Claude for Open Source Program に承認されたにもかかわらず請求されたと投稿し、サポート（Fin AI Agent）の返信のスクリーンショットを添付した。画像から読めた範囲では、3月17日に6か月無料で承認されたのに4月8日に請求されたこと、返金は通常は請求から14日以内に限られるとして最終的に返金対象外と判断されたことが示されていた。自己返信では、その日数計算への冗談を添えている。
- 原文引用：「got accepted to Claude for OSS but still got charged」
- 情報源：x-claude-oss-charged-apr22-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（承認と請求の事実関係は本人の投稿と添付スクリーンショットのみが根拠。スクリーンショットの細部の小さい文字までは読み取れていない）
- 主張の状態：未言及（彼女が Claude のプログラムを利用していたことを示す初期の記録。利用の目的や範囲はこの投稿からは分からない）
- メモ：Claude 製品の利用実態を示す記録として残す。私たちの基盤の評価における Claude 言及とは無関係の、彼女自身の利用の記録である。

### 2026-04-23: トークン消費の多くは検証のためだという説明

- 要約：今月のトークン使用量が20B（200億）を超えたと投稿し（同日中に23.4Bまで増えたと続報）、使い方を尋ねる問いへの返信で、大規模なクラウドエージェントのオーケストレーションをしており、消費の多くは検証のためだと説明した。エージェントが実際に問題を直しているかをアプリを実行して確認する用途であり、性能作業ではエージェントが再現と修正の検証を行えることを見たいと述べた。
- 原文引用：「a lot of the tokens spent are on verification」
- 情報源：x-verification-token-spend-apr23-direct、x-20b-tokens-apr23-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（使用量の数値と内訳はいずれも本人の自己申告）
- 主張の状態：未言及（「律速は検証である」という方法論の初期の表明。4月26日には使用量が36Bへ更新され、無駄の多くは引き継ぎで生じたという認めが続く）
- メモ：同日の @Cursor（Slack 連携）の引用投稿では、スレッドの文脈ごとクラウドで大量のエージェントを起動する使い方を「いつも使っている」と述べている（台帳のみ）。

### 2026-04-26: 並行オーケストレーションの価値は広さではなく深さにある

- 要約：多数のエージェントを並行に操ることの価値は、広さではなく深さにあるという確信を長文で述べた。単一または少数の問題を深く掘ることで良い結果の確率を最大化する。具体形は、best of N 方式の競争、敵対的レビュー、複数のエージェントによる報告済み不具合の再現試行、ワークロードの種別ごとのモデルの使い分け。10個の異なる問題にコンテキストスイッチしながら取り組む形より優れるとし、律速は自分自身がエージェントの作業を自分のコンテキストウィンドウに保持し続けることにあるが、より良い UI で解消し得るとした。併せて信頼の要素を論じ、信頼が高いほど視点の梯子（perspective ladder）を上がれ、手放せるほど委任できる量が増えることを「人を管理するのとまったく同じだ」と結んだ。同日の別の返信では、月間トークン使用量について、正直なところ多くはエージェント間の引き継ぎで無駄になったと認めている。
- 原文引用：「the value of orchestrating many agents in parallel comes from going deep, not broad」
- 情報源：x-orchestration-deep-apr26-direct、x-token-waste-handoffs-apr26-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（方法論の表明。トークン使用量の数値自体も本人の自己申告）
- 主張の状態：未言及（2026-05-28 の「オーケストレーションは深さに適用すると良い」という表明の先行形であり、信頼の4層の議論とも通じる）
- メモ：同日、自分の4月23日の投稿（今月の使用量が20Bトークンを超えた）へ「36B」と使用量の更新を自己返信している（数値はいずれも自己申告）。

### 2026-04-30: Cursor SDK は「エージェントを自由にする」ものだという位置づけ

- 要約：@cursor_ai の Cursor SDK 発表を引用し、「set your agents free」と切り出した。最高のハーネスの上に構築すること、任意の frontier モデルを選べること、クラウドで本物のコンピュータをエージェントに使わせられることを自分の言葉で SDK の価値として位置づけ、近く自分が作っている例を共有すると予告した。
- 原文引用：「set your agents free」
- 情報源：x-sdk-set-agents-free-apr30-direct
- 出所の確かさ：1（本人の X 原投稿を直接確認）
- 内容の裏付け：本人申告のみ（製品の位置づけの表明であり、引用元の @cursor_ai の発表文は彼女の主張に数えない）
- 主張の状態：未言及（2026-07-28 の「すべてを統べる一つのハーネス」という位置づけや、クラウドエージェントが独自のコンピュータを持つことへの信頼の表明と同方向の先行形。後の表明がこの位置づけを再確認したものとして読める）
- メモ：同日の残りはサポート対応の返信3件のみ（感想の聞き取り、バージョン確認方法の案内、SDK のモードは未実装で backlog にあるという回答）。

### 2026-05-06: エージェントに CI の直し方を教えれば一生役に立つという格言

- 要約: @cursor_ai の CI 自動修正エージェントの発表への引用投稿で、「エージェントに魚を与えれば一日食えるが、CI の直し方を教えれば一生食える」という格言の形で、一度きりの作業ではなくエージェントにやり方を教えることの価値を述べた。
- 原文引用: “teach an agent to fix ci and you feed him for a lifetime”
- 情報源: x-teach-agent-fix-ci-may06-direct（2026-05-06）
- 出所の確かさ: 高（本人の X 引用投稿を直接確認）
- 内容の裏付け: 本人申告のみ（方法論の表明）
- 主張の状態: 新規（5月25日の「teach agents how to do it!」に先立つ形。繰り返す修正は機構に符号化するという彼女の原則と同方向）
- メモ: 格言形式だが、彼女の仕組み化の考え方を端的に表す表明として記録する。

### 2026-05-07: 「Top Committers」の画像で自分のコミット数9,980を提示

- 要約: 本人投稿で「just a casual wednesday」という一文とともに、「Top Committers」という棒グラフの画像を投稿した。画像の中央には「9980 commits authored by poteto」と表示され、彼女の棒が他を大きく上回っていた。
- 原文引用: （本文は一文のみのため、画像内の表示「9980 commits authored by poteto」を記録する）
- 情報源: x-top-committers-may07-direct（2026-05-07）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（画像による自己提示。集計の対象期間と出所のツールは特定できない）
- 主張の状態: 新規（作業量の自己提示。6月17日の「Year in code」画像と同種）
- メモ: 数字は彼女の規模感の自己申告として扱い、独立した測定は無い。

### 2026-05-08: /orchestrate スキルを自分が作ったことと、モデル割り当て・swarm の使い分けの説明

- 要約: @cursor_ai の /orchestrate 発表への引用投稿で、このスキルは自分が作ったと述べた。特徴はタスクの種類に frontier モデルを対応させることで、スキルの書き直しでは文章と評価に Opus、バックエンドのコールドスタート改善では Opus をサブプランナーに、GPT に性能の hillclimb を行わせた。別の返信では、大規模な swarm は高くつくため最も野心的なタスクのために取っておくとし、コードベース全体のリファクタで各変更がアプリを壊さないことを確認する場合を例に挙げた。
- 原文引用: “i would reserve massive swarms for the most ambitious tasks, because yeah it does get expensive”
- 情報源: x-orchestrate-skill-may08-direct、x-swarms-ambitious-may08-direct（いずれも2026-05-08）
- 出所の確かさ: 高（本人の X 投稿・返信を直接確認）
- 内容の裏付け: 本人申告のみ（作者性と方法論）。引用元の数値（トークン20%削減等）は @cursor_ai の発表文であり、彼女の主張として数えていない
- 主張の状態: 新規（オーケストレーションの深さとコストの使い分けは、5月28日の「オーケストレーションは深さに適用すると良い」という表明へつながる）
- メモ: 同日に Cursor SDK はローカルエージェントも spawn できること、マルチルートワークスペース対応済みであることも短い返信で表明している（x-sdk-local-agents-may08-direct、x-multiroot-support-may08-direct）。

### 2026-05-10: 次のモデルでは後方互換を無くしてほしいという選好の表明

- 要約: @sama（Sam Altman）の「次のモデルで最も改善してほしいことは何か」という問いへの返信で、「no more backwards compatibility」と答え、次のモデルでは後方互換を無くしてほしいという選好を表明した。
- 原文引用: “no more backwards compatibility”
- 情報源: x-no-backwards-compat-may10-direct（2026-05-10）
- 出所の確かさ: 高（本人の X 返信を直接確認）
- 内容の裏付け: 本人申告のみ（選好の表明）
- 主張の状態: 新規
- メモ: 短い返信だが、モデルの望ましい性質についての立場の表明として実質的に数えた（第84チャンクの前例に倣い、判定理由を残す）。

### 2026-05-13: Cursor のデバッグモードと CDP 等によるアプリ操作があれば何でも直せるという表明

- 要約: 本人投稿で、Cursor のデバッグモードと、CDP（Chrome DevTools Protocol）や同等の手段でアプリを操作できることがあれば、文字どおり何でも直せると述べた。
- 原文引用: “you can literally fix anything with cursor debug mode and a way to control your app via CDP or equivalent”
- 情報源: x-debug-mode-cdp-may13-direct（2026-05-13）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（実務上の見解の表明）
- 主張の状態: 新規
- メモ: エージェントがアプリを直接操作・観察できる手段を重視する、彼女の検証中心の姿勢の表れ。

### 2026-05-14: エージェント時代には書き直しの禁忌が通用せず、十分なテストと検証があれば大規模な書き直しは可能だという見解

- 要約: 本人投稿で、エージェントと一緒ではもはや通用しなくなった古いベストプラクティスや通念は何かと問いかけ、例として書き直しを挙げた。かつては書き直しを考えるだけで怒られたが、エージェントにより労働コストが非常に小さくなったため、野心的なプロジェクトにも取り組めるようになった。自己返信では Bun と React Compiler の Rust 移植を例に、十分に良いテストスイートと検証プロセスがあれば、確かにやり遂げられると述べた。
- 原文引用: “if you have a good enough test suite and verification process, you can certainly pull it off”
- 情報源: x-rewrites-agents-may14-direct、x-verification-rewrites-may14-direct（2026-05-14）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（見解・方法論の表明）
- 主張の状態: 新規（2026-06-12 の「rewrites are good actually」に先立つ詳しい形。検証を条件に掲げる点が彼女の中核の考え方と一致する）
- メモ: 投稿のリンク先は Joel Spolsky の2000年の記事（書き直しは最悪の戦略的ミスだという古典的主張）で、彼女はそれが通用しなくなった側に立っている。

### 2026-05-19: Composer 2.5 は速い・安い・良いの3つを同時に得られるという是認（発表当日）

- 要約: @cursor_ai の Composer 2.5 発表投稿への引用投稿で「you can have all three」と述べ、Fast・Cheap・Good の3つが交わる中心に Composer 2.5 と表示したベン図の画像を添えた。
- 原文引用: “you can have all three”
- 情報源: x-all-three-composer25-may19-direct（2026-05-19）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（モデルへの評価の表明。引用元のベンチマーク数値は未読取）
- 主張の状態: 新規（発表当日の評価。5月26日のコスト注意の自己返信と併せて読む）
- メモ: 特になし。

### 2026-05-19: どのプランも無制限ではなく、Cursor のプランでは他の frontier モデルも併用できるという料金の表明

- 要約: @promptacisi への返信で、$20 の Codex プランとの比較の文脈で、どのプランも無制限ではないこと、Cursor のプランでは Composer 2.5 と並行して他の frontier モデルも使えることを述べた。
- 原文引用: “no plan is unlimited! and cursor plans do let you use other frontier models alongside composer 2.5”
- 情報源: x-no-plan-unlimited-may19-direct（2026-05-19）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（料金プランについての事実の表明）
- 主張の状態: 新規
- メモ: 特になし。

### 2026-05-20: React Compiler の Rust 移植は健在で、Meta と Cursor のモノレポでテスト中だという進行状況

- 要約: @boshen_c の「公式の Rust 移植の進捗は止まっているように見える」という投稿への引用投稿と同スレッドの返信で、Rust 移植は健在であり、@mvitousek と @zmofei が Meta のモノレポでテストして問題を直しており、自分も Cursor の TypeScript モノレポでテストして見つけたものを直すと述べた。外部コントリビューションについては、React Foundation の調整が終わっていないため受け方は固まっていないとしつつ、移植 PR からビルドして試し、問題があれば issue や失敗するテスト付きの PR を歓迎すると述べた。
- 原文引用: “the rust port for react compiler is alive and well”
- 情報源: x-rust-port-alive-may20-direct、x-rust-port-contributions-may20-direct（2026-05-20）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（進行状況と自分の関与の表明）
- 主張の状態: 新規（React Compiler の保守への彼女の継続的な関与。2026-06-10 のコンパイラ保守への Fable 投入の表明に先立つ）
- メモ: 移植 PR（facebook/react#36173）は閲覧時点では2026-06-09にマージ済みと表示されており、対象日時点の状態とは異なる。翌5月21日の自己返信はこの投稿へのフォローリンクである。

### 2026-05-21: Composer は SDK と ACP で利用可能だという提供形態の表明

- 要約: @1_missthesun への返信で、Composer 2.5 を API として提供すべきだという要望に対し、私たちの SDK と ACP で利用可能だと述べた。
- 原文引用: “it's available via our SDK and ACP!”
- 情報源: x-composer-sdk-acp-may21-direct（2026-05-21）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（当時の提供状況についての一次証言）
- 主張の状態: 新規（Composer のプログラムからの利用経路の表明）
- メモ: 特になし。

### 2026-05-24: 「rigor is the new meta」――厳密さこそが新たな主流だという表明

- 要約: 本人投稿で「rigor is the new meta」（厳密さこそが新たな主流だ）とだけ述べた。記事「How I Use Cursor」の公開（5月26日）の2日前にあたる。
- 原文引用: “rigor is the new meta”
- 情報源: x-rigor-new-meta-may24-direct（2026-05-24）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（姿勢の表明）
- 主張の状態: 新規（検証と厳密さを重んじる彼女の方法論の標語的な表明）
- メモ: 5月25日の @Senpai_Gideon への返信はこの投稿への反応に対するものである。

### 2026-05-25: 存在して1年にもならないものにベストプラクティスを処方するのは慎重でありたいという姿勢

- 要約: @mattpocockuk がスキルのあるべき姿（簡潔、単一責任、構成可能、段階的開示、ハーネス非依存）を列挙して意見を求めたのに対し、存在して1年にもならないものにベストプラクティスを処方することには慎重でありたいと答えた。
- 原文引用: “i'd be wary of prescribing best practices for something that has only existed for less than a year”
- 情報源: x-skills-best-practices-caution-may25-direct（2026-05-25）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（方法論への姿勢の表明）
- 主張の状態: 新規（未成熟な領域での規範化への留保）
- メモ: 特になし。

### 2026-05-25: エージェントが判断でワークフローを決めることこそ要点であり、決定的なものはスクリプトに、判断を要するものには todo リストを

- 要約: 同じスキル論のスレッドで、スキルに制御フローを散文で表すべきでないという主張に対し、エージェントが判断を使ってワークフローを決められることこそが見落とされている要点だと反論した。決定的である必要があるものはスクリプトとして書くべきだが、判断を要するワークフローもあり、todo リスト／タスクリストがその助けになると述べた。
- 原文引用: “the fact that agents can use judgment to decide on a workflow is the point that is being missed”
- 情報源: x-judgment-vs-deterministic-may25-direct（2026-05-25）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（設計思想の表明）
- 主張の状態: 新規（決定的処理とエージェントの判断の切り分け。私たちの仕組み化の層の考え方と独立に同方向の区分）
- メモ: 特になし。

### 2026-05-26: X長文記事「How I Use Cursor」を公開（pstack の公開を含む）

- 要約: X 長文記事「How I Use Cursor」の原投稿を直接確認した。面接まで Cursor を実際に使ったことがなかったという告白と面接時の体験（モデル切替、高速な compaction、GUI の利点）から始まり、「Building Cursor with Cursor」（エージェントを新人エンジニアになぞらえた信頼構築の考え方）、「If you want to go fast, go deep first」（pstack の公開）、「Zen and the Art of Software Maintenance」（自動化ボット Benny によるトリアージ〜再現〜修正〜PR作成）を述べる。後の多数の投稿が引用してきた記事の原投稿である。
- 原文引用: “Before my interview, I had never actually used Cursor”
- 情報源: x-how-i-use-cursor-article-may26-direct（2026-05-26）
- 出所の確かさ: 高（本人の X 記事の原投稿を直接確認）
- 内容の裏付け: 本人申告のみ（記事内の主張はすべて本人の自己申告・考え方の表明）
- 主張の状態: 新規（彼女の方法論をまとまった形で述べた基礎資料。以後の表明群の起点）
- メモ: 記事本文内のリンクは pstack のマーケットプレイスページ。記事内に埋め込まれた本人の4月26日投稿と @cursor_ai の5月8日投稿は、別投稿として計上しない。

### 2026-05-26: Composer 2.5 は価値が高く、難しいことには Opus/GPT、それ以外は C2.5 という使い分け

- 要約: @bikbrar、@davidgomes への返信で、Cursor の価格への疑問の文脈で、Composer 2.5 はとても価値が高い、本当に難しいことには Opus/GPT を使い、それ以外は C2.5 に任せると述べた。
- 原文引用: “have you tried composer 2.5? it's really good value. you can still use Opus/GPT for really hard things while letting C2.5 take care of everything else”
- 情報源: x-composer25-value-may26-direct（2026-05-26）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（モデル評価と使い分けの表明）
- 主張の状態: 新規（翌5月27日の同趣旨の返信で再確認される）
- メモ: 特になし。

### 2026-05-26: Opus をメインエージェントとし、C2.5 や GPT のサブエージェントにコードを書かせるという役割分担

- 要約: @Kannav02 への返信で、Composer 2.5 の日常利用の割合を聞かれ、自分は Opus をメインエージェントとして使うのが好きだが、コードを書くために C2.5 や GPT のサブエージェントを spawn させると述べた。
- 原文引用: “i still really like using Opus as my main agent, but i make it spawn C2.5 or GPT subagents for writing code”
- 情報源: x-opus-main-agent-subagents-may26-direct（2026-05-26）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（役割軸の表明）
- 主張の状態: 新規（役割軸の初期の明示。5月27日のメインエージェントの表明、5月28日の「Opus が管理者」の表明と地続き）
- メモ: 特になし。

### 2026-05-26: 複数のエージェント、特に frontier のものは高価なトークンを大量に使うという注意

- 要約: 自分の記事投稿への自己返信で、価格を気にする人への注意として、複数のエージェント、特に frontier のものは高価なトークンを大量に使うと述べた。将来の Composer が速く・安く・優れたものになってそれを変えることへの期待も示した。
- 原文引用: “using multiple agents, especially frontier ones, use a lot of expensive tokens”
- 情報源: x-token-cost-caution-may26-direct（2026-05-26）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（コストについての見解）
- 主張の状態: 新規（マルチエージェント運用のコスト面の留保）
- メモ: 特になし。

### 2026-05-26: TypeScript の型システムは芸術作品だという表明

- 要約: @teej_dv への返信で、プログラミング言語の好きな型システムの機能を聞かれ、TypeScript の型システムは芸術作品だと述べた。
- 原文引用: “typescript's type system is a work of art”
- 情報源: x-typescript-type-system-may26-direct（2026-05-26）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（好みの表明）
- 主張の状態: 新規
- メモ: 特になし。

### 2026-05-27: Composer 2.5 は価値が高く、複雑なことには frontier モデルを使うという使い分け

- 要約: @jleechan2015 への返信で、課金枠への懸念の文脈で、Composer 2.5 は違いを生みとても価値が高い、複雑なことには frontier モデルを使い、速度と効率のために Composer を使うのが両方の良いとこ取りだと述べた。
- 原文引用: “composer 2.5 does make a difference, it’s very good value. you can still use all frontier models for more complex things while using composer for speed and efficiency”
- 情報源: x-composer25-value-may27-direct（2026-05-27）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（モデル評価と使い分けの表明）
- 主張の状態: 新規（費用対効果の軸でのモデル使い分け。後の難易度軸・役割軸の表明とは別個の軸として併記する）
- メモ: 返信はいずれも5月26日の投稿へのもので、表示日は5月27日未明である。

### 2026-05-27: brainmaxxing は置き換えではなく併用できるという位置づけ

- 要約: @dimitriskourg への返信で、brainmaxxing のスキルについて「これは置き換えとして使われるのか」という問いに対し、置き換えではなく、うまく一緒に機能するはずだと述べた。
- 原文引用: “not a replacement, i think they’d work well together”
- 情報源: x-brainmaxxing-not-replacement-may27-direct（2026-05-27）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（自分の道具同士の位置づけの表明）
- 主張の状態: 新規（brainmaxxing と pstack の併用関係の表明）
- メモ: 「これ」が指す対象はスレッドの文脈（pstack）による解釈である。

### 2026-05-27: brainmaxxing は長期メモリの vault であり、メインエージェントが異なるモデルのサブエージェントを spawn するという運用

- 要約: @lukaivanovic、@vasuman への返信で、メモリストアについては別のプラグイン brainmaxxing（リポジトリに Obsidian 互換の vault を置いて長期メモリを保存するもの）があると答え、統括については、自分は1つのメインエージェントに異なるモデルのサブエージェントを spawn させており、それは Cursor が極めて得意なことだと述べた。
- 原文引用: “i have one main agent which spawns subagents of different models”
- 情報源: x-brainmaxxing-main-agent-may27-direct（2026-05-27）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（運用の表明。brainmaxxing の存在自体は公開リンク先で確認できる）
- 主張の状態: 新規（coordinator 型運用の初期の明示。後の 2026-08-05 の coordinator ワークフローの表明に先立つ）
- メモ: リンク先は brainmaxxing の公開リポジトリ（永続メモリとスキル改善の仕組み）。

### 2026-05-28: pstack はマルチモデルワークフローで、Opus が他のモデルを統括する管理者だという表明

- 要約: 引用投稿で、pstack にマルチモデルワークフローを使わせたのはこのためだとし、Opus はエージェントの優れた管理者で、Cursor の中で他のすべてのモデルを統括させることができると述べた。
- 原文引用: “if you like opus (i think it’s a great manager of agents), you can use it to orchestrate all your other models for you in cursor”
- 情報源: x-multimodel-opus-manager-may28-direct（2026-05-28）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（モデル役割の表明）
- 主張の状態: 新規（2026-06-19 の Benny の構成（管理者は Opus、作業は Composer）の表明に先立つ、同じ役割分担の初期の形）
- メモ: 引用元の投稿の全文は表示範囲で途切れており断定しない。

### 2026-05-28: オーケストレーションは深さに適用すると良いもので、pstack を作って毎日使っているという表明

- 要約: @addyosmani の記事「The Orchestration Tax」への返信で、オーケストレーションは深さに適用したときに良いもので、それが pstack を作って毎日使っている理由だと述べ、今まさにそれでスタイリング全体の野心的なリファクタを進めている最中だと述べた。
- 原文引用: “orchestration is great when it's applied for depth. it's why i made and use [pstack] every day”
- 情報源: x-pstack-daily-orchestration-depth-may28-direct（2026-05-28）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（考え方と利用実態の表明）
- 主張の状態: 新規（オーケストレーションの適用条件についての表明）
- メモ: リンク先は pstack の GitHub ディレクトリ。返信先記事の全文は表示範囲で途切れており断定しない。

### 2026-05-28: pstack の新原則「Build the Lever」――エージェントが自分のための道具を作る振る舞いを原則化

- 要約: 本人投稿で pstack の新原則スキル「Build the Lever」を告知した。StyleX への大規模リファクタの最中に、/poteto-mode を使うエージェントがコンポーネント移行の並列化のために codemod やサブエージェント用のカスタムスキルを自ら書き始めたという創発的な振る舞いに気づき、それを原則化したため、十分大きなタスクで /poteto-mode を呼べばエージェントは自分のための道具を作るようになる、と述べた。
- 原文引用: “my agent using /poteto-mode started writing codemods and custom skills for its subagents as it tried parallelizing moving components over”
- 情報源: x-build-the-lever-principle-may28-direct（2026-05-28）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（原則化の経緯の表明。原則スキルの存在そのものは公開リンク先で確認できる）
- 主張の状態: 新規（観察した創発的な振る舞いを原則として符号化するという、彼女の是正・成文化のやり方の具体例）
- メモ: リンク先は原則スキルの公開 SKILL.md（手作業ではなく作業を行うツールを作ることを説く内容）。

### 2026-05-28: プラグインは自動で更新されるはずだという表明

- 要約: @tomcoustols への返信で、プラグインの更新がどう管理されるかという問いに対し、自動で更新されるはずだと述べた。
- 原文引用: “it should be auto updated”
- 情報源: x-plugin-auto-update-may28-direct（2026-05-28）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（製品の振る舞いについての短い表明）
- 主張の状態: 新規
- メモ: 「はずだ」という留保の言い方である点も含めて記録する。

### 2026-05-28: 生成された codemod は使い捨てで、大規模 PR の rebase と再移行に使っているという表明

- 要約: @JustJerry121 への返信で、生成された codemod が実行後も再利用可能かという問いに対し、使い捨てだが、大規模な PR なのでブランチの rebase と変更の再移行のために使っていると述べた。
- 原文引用: “they’re one off, but since it’s such a large PR I’ve been using them to keep my branch rebased and to remigrate the changes”
- 情報源: x-codemods-oneoff-may28-direct（2026-05-28）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（作業のやり方の表明）
- 主張の状態: 新規（同日の新原則「Build the Lever」の codemod の文脈と地続きの、運用の細部）
- メモ: 特になし。

### 2026-05-29: Claude Opus 4.8 を Cursor のメインエージェントとして pstack スキルと併用するよう勧める表明

- 要約: @cursor_ai の「Claude Opus 4.8 が Cursor で利用可能に」という投稿の引用で、このモデルが気に入っているとし、Cursor のメインエージェントとして pstack スキルと一緒に試すよう勧めた。
- 原文引用: “really like this model! try it out as your main agent in cursor along with pstack skills”
- 情報源: x-opus48-main-agent-may29-direct（2026-05-29）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（モデルへの評価と推奨の表明）
- 主張の状態: 新規（モデル推奨の表明。後のモデル使い分けの表明とは軸の異なる、単一モデルの推奨）
- メモ: モデル名は引用元の @cursor_ai 投稿が示すもの。性能数値等は引用元の主張であり、彼女の主張として数えない。

### 2026-05-29: 進行中の作業が StyleX 移行であることを肯定し、完了後に共有すると述べた返信

- 要約: @henryqdineen の、返信群は StyleX 移行を示唆しているようだという趣旨の投稿への返信で、肯定し、終わったらもっと共有すると述べた。
- 原文引用: “yup! i'll share more when its done”
- 情報源: x-stylex-migration-affirm-may29-direct（2026-05-29）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（作業実態の表明）
- 主張の状態: 新規（2026-06-04 の「巨大な SCSS から StyleX への移行に取り組んでいる」という表明に先立つ、移行作業の存在の肯定）
- メモ: 質問文の命題を肯定する短い返信を実質的に数える前例（第84チャンク）に従った。同一の移行作業かどうかは断定しない。

### 2026-05-30: /setup-pstack の原型となる、タスク種別ごとにモデルを選ぶスキル構想

- 要約: @nathanclement への返信で、pstack のモデルルーティングに関して、/setup-pstack スキルを実行してタスクの種別（frontend code、backend code、systems code、prose、judgment 等）ごとに使いたいモデルを選び、.cursor ファイルへ書き込んでスキル側がそれを読む、という同様の考えを持っていたと述べた。スキル単体でも同じくらい機能するとも付け加えた。
- 原文引用: “a /setup-pstack skill you can run that lets you pick which models you want for specific types of tasks”
- 情報源: x-setup-pstack-idea-may30-direct（2026-05-30）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（構想の表明）
- 主張の状態: 新規（2026-06-06 の /setup-pstack（v0.8.0）の告知に先立つ、構想段階の表明）
- メモ: 同じスレッドで先立つ返信（12:45）では「考えがある」とだけ述べていた。返信先投稿の全文は表示範囲で途切れており断定しない。

### 2026-06-02: 全スキルに disable-model-invocation を付け、スラッシュコマンドで手動で呼び出すという運用

- 要約: @kentcdodds への返信で、自分の全スキルに disable-model-invocation: true を付け、スラッシュコマンドで手動で呼び出すのが自分のやり方だと説明した。
- 原文引用: “what i do is add disable-model-invocation: true to all my skills, then i manually invoke them with a slash command”
- 情報源: x-disable-model-invocation-jun02-direct（2026-06-02）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（運用の表明）
- 主張の状態: 新規（2026-09-15 の、pstack の全スキルに同じ設定を付けるという表明に先立つ初期の明示。後に再確認される）
- メモ: 返信先投稿の全文は表示範囲から断定できないため、文脈は返信先アカウントのみで記録した。

### 2026-06-04: 巨大な SCSS から StyleX への移行を一人で取り組んでいるという表明

- 要約: @ThePrimeagen の、AI で出力が100倍になるという人を嘘つきか狂人だとする趣旨の投稿への返信で、巨大な SCSS から StyleX への移行を一人で取り組んでおり、エージェントがなければ試みもしなかったと述べた。
- 原文引用: “i am tackling a giant scss to stylex migration right now by myself, I wouldn’t even have attempted this before agents”
- 情報源: x-stylex-migration-solo-jun04-direct（2026-06-04）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（作業実態の表明）
- 主張の状態: 新規（後の 2026-06-11 の StyleX への UI 移行 PR の提示、2026-06-12 のスタイリング移行の経験の表明に先立つ、移行作業の最中時点の表明）
- メモ: 同一の移行作業かどうかは、この返信だけからは断定しない。

### 2026-06-05: 使用量の多くは自動トリアージ・修正の automations によるものという表明

- 要約: 彼女のトークン使用量への反応に対する返信3件で、消費の多くはバグや issue の自動トリアージと自動修正を行う automations によるものだと述べ、自分の記事「How I Use Cursor」（5月26日）を引用した。
- 原文引用: “a lot of this usage is from my automations that automatically triage and fix bugs”
- 情報源: x-automations-usage-jun05-direct（2026-06-05）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（利用実態の表明）
- 主張の状態: 新規（この主張の初期の明示。2026-06-17 の「大半は automations 経由」という肯定で再確認される）
- メモ: 71.2B tokens という数値への反応の文脈で述べられた。数値自体は彼女の Cursor プロフィールの表示に基づく。

### 2026-06-05: 「エージェントを信頼できれば、もっと自信を持って出荷できる」

- 要約: 本人投稿で、エージェントへの信頼が出荷の自信につながると述べ、pstack の Cursor マーケットプレイスページを紹介した。画像は本人のコントリビューション（708 commits、1位、2026年3月〜6月）のグラフ。
- 原文引用: “when you can trust your agents, you can ship so much more with confidence”
- 情報源: x-trust-agents-pstack-jun05-direct（2026-06-05）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（意見表明。画像の数値も本人が共有したプロフィール表示に基づく）
- 主張の状態: 再確認（信頼を軸とする方法論の反復）
- メモ: 特になし。

### 2026-06-06: 「pstack が時間を空けるので、エージェントの書いたコードを実際に読める」

- 要約: コードレビューへの取り組みと、信頼のためのガードレールを問う投稿への返信で、「pstack frees up my time to actually read code my agents write」と述べた。自動化で生まれた時間を、エージェントの生成コードを自分で読むことに充てているという表明。
- 原文引用: “pstack frees up my time to actually read code my agents write”
- 情報源: x-pstack-read-code-jun06-direct（2026-06-06）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（働き方の表明）
- 主張の状態: 再確認（検証を律速とする方法論と、コードを読む姿勢と同方向）
- メモ: 特になし。

### 2026-06-06: /setup-pstack（v0.8.0）でモデルを選べるように

- 要約: pstack v0.8.0 の新スキル /setup-pstack を告知した。ロールごとに使うモデルと推論バジェットを設定でき、プラグインは自動更新されると述べた。リンク先は cursor/plugins の当該 SKILL.md。
- 原文引用: “now you can choose your own models”
- 情報源: x-setup-pstack-v080-jun06-direct（2026-06-06）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（ただしリンク先の公開ページで、スキルの存在と説明自体は確認できる）
- 主張の状態: 新規（v0.8.0 時点の /setup-pstack のモデル選択機能）
- メモ: モデル選択の設定は、後の /setup-pstack の表明（2026-07-09）にも現れる。

### 2026-06-07: ループに留まるためのプロンプトの工夫（「直す」ではなく「調べる」）

- 要約: 彼女の投稿を読んで試したという利用者への返信で、自分がループに留まりたいときは「fix this（直して）」ではなく「investigate this（調べて）」と、「build this（作って）」ではなく「sketch this out（素描して）」とプロンプトすると述べた。
- 原文引用: “i might prompt investigate this rather than fix this, or sketch this out instead of build this”
- 情報源: x-stay-in-loop-prompts-jun07-direct（2026-06-07）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（プロンプトの方法の表明）
- 主張の状態: 新規（「ループに留まる」ための具体的なプロンプト手法の表明）
- メモ: 「stay in the loop」はこの時期の反復する主題で、6月8日の親投稿（信頼が先という趣旨、未捕捉）や6月9日の利用者への返信にも同語が見える。

### 2026-06-08: pstack をクラウドエージェントと使うという肯定

- 要約: 「pstack をクラウドエージェントと使っているか」という問いへの返信で、「Yeah!」と肯定した。
- 原文引用: “Yeah!”
- 情報源: x-pstack-cloud-agents-jun08-direct（2026-06-08）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（彼女自身の利用実態の表明）
- 主張の状態: 再確認（Cursor のクラウドエージェントを内側のループで使うという従来の表明と同方向）
- メモ: 質問文の命題を肯定する形の短い返信を実質的に数える扱いは、第84チャンクの前例による。

### 2026-06-08: pstack は Cursor の /loop スキルともよく合う

- 要約: 自己投稿への自己返信で「pstack also works great with /loop」と述べ、Cursor の変更履歴（Shared Canvases と /loop スキル、2026年5月20日）へリンクした。
- 原文引用: “pstack also works great with /loop”
- 情報源: x-pstack-loop-skill-jun08-direct（2026-06-08）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（Cursor 公式の /loop スキルとの併用の表明）
- メモ: 親投稿は「ループはまず信頼を築く必要があり、信頼の低いループはトークンの無駄だ」という趣旨だが、スレッド表示では途中で途切れており、親投稿そのものは今回の走査では行として捕捉できていない。全文の捕捉は今後の再走査の対象。

### 2026-06-09: Noodle は副業プロジェクトで、しばらく手をつけていない

- 要約: 「これには Noodle を勧めるか」という問いへの返信で、Noodle は副業プロジェクトでしばらく作業しておらず、Cursor を使う方が良い体験が得られると思うと述べた。
- 原文引用: “noodle was a side project, i haven't worked on it in a while”
- 情報源: x-noodle-dormant-jun09-direct（2026-06-09）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（Noodle の現在の状態についての表明）
- 主張の状態: 新規（Noodle の現状（休止状態）の明示）
- メモ: 翌6月10日には Noodle を「時代に先んじていた」と回顧している。現在の推奨は Cursor という位置づけ。

### 2026-06-10: 副業プロジェクト Noodle の回顧と「良いループ」の難しさ

- 要約: Meta を辞めた後に作った自作の副業プロジェクト Noodle は時代に先んじていたと振り返り、「良いループを作るのは難しいが、難しくあるべきではない」と述べた。リンク先は Noodle の紹介ページ（スキルを用いてエージェントを編成するツール）。
- 原文引用: “making good loops is difficult, but it shouldn't be”
- 情報源: x-noodle-loops-jun10-direct（本人投稿、2026-06-10）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 対象外（意見・回顧の表明）。Noodle の存在自体は本人のプロジェクトページで確認できる
- 主張の状態: 再確認（ループの設計を重視する従来の表明と同方向）
- メモ: この「ループ」観は、6月25日のエッセイ「Loops You Can Trust」に具体化していく。

### 2026-06-10: 「自分のコミットには Fable の助けが大きかった」

- 要約: 「Fable が最後のひと押しをしたのか」という趣旨の問いかけへの返信で、「yeah, lots of help from Fable for my commits」と、自分のコミットに Fable の助けが大きかったと述べた。
- 原文引用: “yeah, lots of help from Fable for my commits”
- 情報源: x-fable-commits-help-jun10-direct（2026-06-10）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（Fable の利用実態の表明）
- 主張の状態: 再確認（Fable を主力に使うという従来の表明と同方向）
- メモ: 特になし。

### 2026-06-10: コンパイルの高速化が消費者の利益だという肯定

- 要約: 「私たち消費者の利益は何か。コンパイルが速くなることか」という問いへの返信で、「yup」と一語で肯定した。高速化の実測値は示されていない。
- 原文引用: “yup”
- 情報源: x-faster-compilation-jun10-direct（2026-06-10）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 質問文の命題を肯定する形の短い返信を実質的に数える扱いは、第84チャンクの前例による。

### 2026-06-10: Oxc の対応作業についての表明

- 要約: Oxc に関するスレッドで、@boshen_c が Oxc へ対応を追加する作業をしていると述べ、続けて @magic_akari が swc 対応に取り組んでいると述べた。いずれも他者の作業についての彼女の表明で、外部からは検証していない。
- 原文引用: “is working on adding support for this in Oxc”／“is working on swc support”
- 情報源: x-oxc-support-jun10-direct、x-oxc-swc-support-jun10-direct（2026-06-10）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（他者の作業の帰属の表明）
- 主張の状態: 新規
- メモ: 「this」が指す対象はスレッドの文脈に依存し、特定しきれない。

### 2026-06-10: Fable を使ったコンパイラの issues と PR の精査

- 要約: 自己投稿「merged!」への自己返信で、Fable を使いながら、TS と Rust 両方のコンパイラの未解決の issues と PR をすべて見て、さらに修正を landed できるか試している最中だと述べた。
- 原文引用: “going through all the open compiler issues and PRs now with Fable”
- 情報源: x-fable-compiler-issues-jun10-direct（2026-06-10）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（作業の表明）
- 主張の状態: 新規（Fable の具体的な用途として、コンパイラの保守作業への投入が現れた）
- メモ: 同スレッドで「fable fast mode when」と Fable の高速モードへの希望も添えている（台帳のみ）。

### 2026-06-11: 「pstack + fable」という組み合わせへの肯定

- 要約: 本人投稿で「pstack + fable goes hard」と、自分のスキル集 pstack とモデル Fable の組み合わせを肯定する一文を示した。
- 原文引用: “pstack + fable goes hard”
- 情報源: x-pstack-fable-jun11-direct（本人投稿、2026-06-11）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 対象外（意見の表明であり、検証可能な事実の主張は含まれない）
- 主張の状態: 再確認（Fable を最難タスクや計画・統括に使うという従来の使い分けの表明と同方向）
- メモ: Fable の実体は未確認（未確認事項を参照）。

### 2026-06-11: pstack のトークンコストは「手戻りの前倒し」だという見方

- 要約: pstack はトークンを大量に消費するという利用者の問いへの返信で、エージェントに作業を検証させるのは確かにトークン集約的だが、それは手戻りに使っていたトークンを前に移したものだと述べた。「measure twice, cut once（二度測って一度切る）」という考え方を示し、具体的に何がトークンを食うのかを逆に尋ねている。
- 原文引用: “moving the tokens you would've otherwise spent on reworking things earlier”／“measure twice, cut once”
- 情報源: x-pstack-token-cost-jun11-direct（2026-06-11）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（検証コストの正当化という方法論の表明）
- 主張の状態: 再確認（「律速は検証」という従来の方法論と整合）
- メモ: 検証の並列化の経済学（2026-07-30 の verification swarms の議論）など、後のトークン経済の表明につながる。

### 2026-06-11: StyleX への UI 移行 PR のスクリーンショット提示

- 要約: 「100k行の PR を書かなければ本物の開発者ではない」という趣旨の投稿を引用し、「phew im still a real developer」と述べて、@anysphere/ui のプリミティブとコンポーネントを StyleX へ移行する大きな PR のスクリーンショットを添えた。画像の見出しは「ui: migrate all @anysphere/ui primitives & components to StyleX #125416」で、Merged 表示、450 commits、Files changed 2077 と読める。
- 原文引用: “phew im still a real developer”
- 情報源: x-stylex-ui-pr-jun11-direct（2026-06-11）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（数値は本人が投稿した PR 画面のスクリーンショットの表示に基づく。対象は非公開とみられ、外部からは検証できない）
- 主張の状態: 新規
- メモ: この提示は、6月24日の「UI ライブラリを移行済み」という表明の移行先が StyleX である可能性を示す。ただし同一の移行かどうかは断定しない。画像の細部の文字までは読み取れていない。同投稿への自己返信で「自分も多くを壊した」という冗談を添えている（台帳のみ）。

### 2026-06-12: スタイリング移行の経験（「styling at a distance」への依存と移植）

- 要約: 以前のスタイリングは「styling at a distance（離れた場所からのスタイリング）」に頼りすぎていて、移植は単体ではピクセルパーフェクトだったがスパゲッティなスタイリングを壊した。それが良い方向に働き、素早く整理できたと述べた。
- 原文引用: “our previous styling was relying too much on styling at a distance”
- 情報源: x-styling-port-jun12-direct（2026-06-12）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（本人の経験の報告）
- 主張の状態: 新規
- メモ: 6月24日の UI ライブラリ移行の返信や、6月25日のエッセイの StyleX 移行とは、移行先が同一か特定できないため同一視しない。

### 2026-06-12: 「書き直しは実は良いことだ」という表明

- 要約: 本人投稿で「rewrites are good actually」と、書き直しは実は良いことだという見方を一文で示した。
- 原文引用: “rewrites are good actually”
- 情報源: x-rewrites-good-jun12-direct（本人投稿、2026-06-12）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 対象外（意見の表明であり、検証可能な事実の主張は含まれない）
- 主張の状態: 新規
- メモ: 同日の返信「time to rewrite everything in rust!」は冗談として台帳のみ。

### 2026-06-12: 初心者への助言——何も無い状態から始め、失敗モードを観察してスキル化する

- 要約: tokenmaxxing 初心者への助言を求められて、何も無い状態から始め、プラグインもスキルも AGENTS.md も入れず、まずプロンプトして失敗モードを観察し、繰り返すものをスキルへ成文化することを勧めた。さらに良いのは、lint ルールを書くか、誤りが起きないようコードベースを構造化することだという。「every chef has their own set of knives」と、自分の道具一式を持つべきだとも述べた。
- 原文引用: “start with nothing. don’t download any plugins or skills.”／“codify them into skills when they repeat”
- 情報源: x-start-with-nothing-jun12-direct（2026-06-12）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（方法論の表明。質問文中の「Fable 5」は質問者側の言及で、彼女の発言ではない）
- 主張の状態: 再確認（失敗モードを観察してスキルへ成文化する進め方は、従来の方法論の表明と同型）
- メモ: 助言の最後に「or just use pstack heheh」と添えている。

### 2026-06-15: 「文化はトップから流れる」という自己投稿を引用して再提示

- 要約: @nayshins への返信で、3月14日の自分の投稿（文化はトップから流れる。買収やレイオフをいくらしても直らない、という趣旨）を引用し、「saw it coming」と述べて再提示した。
- 原文引用: “culture flows from the top.”（引用した3月14日の自己投稿より）／“saw it coming”
- 情報源: x-culture-flows-top-jun15-direct（2026-06-15）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 対象外（意見の表明であり、検証可能な事実の主張は含まれない）
- 主張の状態: 再確認（文化をめぐる見方は、2026-06-20 の「culture is truly the only moat left」と主題がつながる。3月14日の原投稿は3月分の走査で確認する）
- メモ: 引用元の自己投稿が指す対象（どの企業の買収・レイオフか）は、この投稿からは特定できない。同日の「👀」だけの返信は台帳のみ。

### 2026-06-17: 「Year in code」の利用実績を画像で投稿（177.34B トークン、86日）

- 要約: Cursor の「Year in code」サマリー画像を投稿した。2026年3月22日以来、86日間（86 active days）で 177.34B トークンを使用し、928人の中でトークン使用量トップ1%と表示されている。
- 原文引用: （画像内の表示）“177.34B Tokens used”／“86 Days with Cursor”
- 情報源: x-year-in-code-jun17-direct（本人投稿、2026-06-17）
- 出所の確かさ: 高（本人の X 投稿を直接確認。数値は画像内の表示）
- 内容の裏付け: 本人申告のみ（集計画像はプラットフォーム生成の表示だが、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 数値系の自己申告の一例。画像右上の小さなバッジの細部は読み取れていない。

### 2026-06-17: トークン消費の大半は automations 経由、と肯定

- 要約: 「トークン消費の大半は automations 経由か」という問いへの返信で「yup」と肯定した。質問文の命題を肯定する形だが、彼女の利用実態についての表明として記録する。
- 原文引用: “yup”（問い “Is a majority of token consumption via automations?” への返信）
- 情報源: x-automations-token-majority-jun17-direct（2026-06-17）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（2026-06-19 の Automations 中心の説明と整合する）
- メモ: 同日の他の投稿・返信（pbrain の命名への感想、Origin 発表への祝福の引用、SpaceX との提携への「see you on the moon」等）は台帳のみ。

### 2026-06-19: Benny の仕組みを連続返信で説明（統括は Automations、管理者は Opus）

- 要約: @leerob の投稿（Cursor の Slack でボットが顧客課題を解き、別のボットが修正を再現・確認している）への引用投稿で、Benny の作り方についての投稿を書いていると告知した。同日午後の連続返信では、問い合わせに対して Benny の仕組みを説明した：統括は Cursor Automations で行い、automations はそれぞれ独自のコンピュータを持ち、Benny にはチケットを起票するようプロンプトしていて、自動で再現・修正されるのはバグと性能問題だけであり、Opus が管理者として Composer のサブエージェントを起動する構成だという。
- 原文引用: “it's actually very simple, just automations”／“automations have their own computer”／“we prompt it to file a ticket, and only bugs or perf issues get auto reproduced and fixed”／“opus as the manager and it spawns composer subagents”／“writing a post on how i built benny!”
- 情報源: x-automations-orchestration-jun19-direct、x-benny-ticket-autofix-jun19-direct、x-opus-manager-composer-jun19-direct、x-building-benny-post-jun19-direct（いずれも 2026-06-19）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（Benny の運用実態）。Automations という仕組み自体の存在と概要は、返信のリンク先である Cursor Docs の公式ページで確認した。
- 主張の状態: 新規（モデルの使い分けについては、2026-06-26 の表明（中間とサブエージェントには composer）と方向が整合する）
- メモ: この引用投稿への6月24日の自己返信「will post tomorrow」（第77チャンク）が、6月25日のエッセイ「Loops You Can Trust」の公開予告だった可能性が時系列上考えられるが、同一視はしない。引用元投稿の添付画像（Slack 会話のスクリーンショット）は全文までは読み取れていない。

### 2026-06-20: 「文化こそが唯一の堀」という表明

- 要約: 本人投稿で「culture is truly the only moat left」と述べ、文化こそが唯一残された堀（競争優位）だという見方を一文で示した。
- 原文引用: “culture is truly the only moat left”
- 情報源: x-culture-moat-jun20-direct（本人投稿、2026-06-20）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 対象外（意見の表明であり、検証可能な事実の主張は含まれない）
- 主張の状態: 新規
- メモ: 同日の返信3件（StyleX についての「im keeping the dream alive」、Cursor の Slack 連携で困っている相手への聞き返し、@levelsio への「come to cursor!」）は台帳のみ。

### 2026-06-24: Cursor の利用実態への短い返信3件（複数リポジトリ環境、UI ライブラリ移行、pstack）

- 要約: 返信3件で Cursor の利用実態に触れた。(1) 複数リポジトリが動かないという投稿に対し、対応済みであり「add environment」から複数のリポジトリを選べると製品の仕様を説明した。(2) Cursor で「それ」を使っているかという問いに対し、UI ライブラリをそれへ移行済みで、残りのコンポーネントも自動化で徐々に移行中だと述べた。(3) gstack を日常的に使う人に会ったことがないという投稿に対し、「they use pstack」と述べた。
- 原文引用: “this is supported!”／“just migrated our ui library to it, and slowly migrating the rest of our components as well via an automation”／“they use pstack”
- 情報源: x-multirepo-environment-jun24-direct、x-ui-library-migration-jun24-direct、x-pstack-use-jun24-direct（いずれも返信、2026-06-24）
- 出所の確かさ: 高（本人の X 投稿を直接確認。ただし UI ライブラリ移行の対象（「それ」）と、pstack の利用者（「they」）の範囲は、返信本文だけでは特定できない）
- 内容の裏付け: 本人申告のみ（製品仕様と移行・利用の実態についての表明）
- 主張の状態: 未言及（新規の短い表明。既存の表明を改訂するものではない。UI ライブラリ移行の話は、2026-06-25 のエッセイで述べられた StyleX 移行を自動化で進めた話と響き合うが、対象の同一性は未確認のため同一視しない）
- メモ: 同日の自己返信「will post tomorrow」（Benny についての投稿の予告）は台帳のみ。移行対象が今後の走査で特定できれば本項目を更新する。

### 2026-06-25: エッセイ「Loops You Can Trust」を公開（検証が律速、pstack の由来、自律ループ）

- 要約: X 長文エッセイ。Andy Grove『High Output Management』の「3分卵」の朝食工場を枠組みに、エージェントの管理は人間のマネジメントと似ていると論じる。前稿の主張「律速は検証である」を引き、Cursor 入社2日目にマネージャーから Agents Window（glass）の性能問題を任された経緯、エージェントに Chrome DevTools Protocol 経由で実アプリを操作・計測させる /control-glass スキル、繰り返す失敗モードをスキル化していった結果として pstack が生まれたこと、Cursor Automations（3月）で Slack を制御室とする triage→再現→修正の自律ループ（各段階が「ラインを止められる」）、「信頼せよ、しかし検証せよ」（成果物が尤もらしい説明に勝る）、/show-me-your-work の決定ログと別モデル系統のレビュー、StyleX 移行（約400K行の PR、生成 CSS が3万行超から約6千行へ）の教訓から1コンポーネント単位の自動化へ移ったことを述べる。2025年4月に React Compiler 用の試作 MCP を作り、「エージェントは人間と同じシグナル（コンパイラ診断、lint、静的解析）を見るべきだ」という仮説を持っていたことも明かす。
- 原文引用: "Verification has become the limiting step, or long pole of software development" / "I never set out to build pstack"（失敗モードをスキル化していった結果だという趣旨） / "“I fixed it” isn’t good enough. Show me the failing test and the passing test."
- 情報源: x-loops-essay-user-copy
- 出所の確かさ: 高（本人の文章。ユーザー提供の写しで、表示日時が status ID の復元日時と一致し、全文を精読した）
- 内容の裏付け: 一部あり（/show-me-your-work と create-verification-skill は cursor/plugins に実在することを 2026-10-30 に確認。一方 /control-glass は公開リポジトリに無く Cursor 内部のスキルとみられる。StyleX 移行の数値は本人の自己申告）
- 主張の状態: 新規
- メモ: 返信欄ではモデル選択にも触れている（正確さが要る作業は GPT、曖昧なものの推論は Opus、Composer は…と続くがスクリーンショットでは文が途切れる）。本文に埋め込まれた本人の別投稿（2026-06-12、@theo への返信）では「何も持たずに始めよ。プラグインやスキルはダウンロードするな。失敗モードを観察し、繰り返されたらスキルとして体系化せよ。それより良いのは lint ルールを書くことや、特定のミスを不可能にするコードベースの構造化だ」と述べている。「入社2日目に glass」は oq-002 の一次資料になったが、入社時期そのものはこの文章からは特定できない。末尾の「実例スキルのオープンソース化」は 2026-07-31 の verification-skill-example に対応する。

### 2026-06-25: X記事「Loops You Can Trust」（信頼できる自律ループ）

- 要約: X記事「Loops You Can Trust」を公開した。エージェントの管理を、朝食工場の3分卵を起点とする「制限工程（long pole）」になぞらえ、検証・成果物の証拠・各段階での停止を軸に、信頼できる自律ループの作り方を説く。実例として pstack や Cursor Automations によるトリアージ・再現・修正の自動化（Benny の自動化例へのリンクを含む）が挙げられている。
- 原文引用: “The best way to manage agents starts with a three minute egg.”（冒頭の一文）
- 情報源: x-loops-you-can-trust-direct（X記事、2026-06-25）
- 出所の確かさ: 高（本人の X 記事を直接確認。記事内のリンク12件の href は記事ページで確認。リンク先の個別の開封要約と記事内画像の細部は未実施）
- 内容の裏付け: 本人申告のみ（方法論の表明。参照される成果物（Benny の自動化例など）は記事内リンクとして実在が確認できる範囲）
- 主張の状態: 再確認（「律速は検証である」という中核の主張や、停止と証拠を軸にする信頼の考え方を、記事の形で体系化して再提示したもの）
- メモ: 第70チャンクで確認した Benny のフィードバック自動化の表明と合わせて、ツール総覧（docs/tool-stack.md）の次回更新で反映する候補。

### 2026-06-26: モデルの使い分け（タスクの性質による）

- 要約: /poteto-mode 等のループを駆動するモデルについて問われ、タスク次第であると答えた。正確に実行したいときは gpt、曖昧な事柄の推論には opus、中間とサブエージェントには composer が良いと述べた。
- 原文引用: “depends on the task! gpt is great when i want something done very exactly, opus is good for reasoning through vague things, and composer sits somewhere in between. for subagents composer is great”
- 情報源: x-model-choice-jun26-direct（@magikarptrades への返信、2026-06-26）。同内容は @argarcia_21 への返信でも自己引用された（ID 2070180205197750356）
- 出所の確かさ: 高（本人の X 投稿を直接確認）
- 内容の裏付け: 本人申告のみ（自分の実践についての表明）
- 主張の状態: 未言及に近い別軸の表明（2026-09-12 の表明は難易度による軸で Composer／Grok／Fable だった。本表明はタスクの性質による軸で、モデル名も異なる。どちらがどちらを改訂したとは言えないため、別個の表明として併記する）
- メモ: モデル名の版は未特定。ツール総覧（docs/tool-stack.md）のモデルの使い分けの節へ、次回更新で本表明を反映する候補。

### 2026-06-30: Cursor for iOS の立ち上げへの関与

6月30日 02:11（JST）の @cursor_ai の投稿（Cursor for iOS の発表）への引用投稿で、Cursor for iOS のプロジェクトの立ち上げに少し関わったと述べた。

- 情報源: x-cursor-ios-quote-direct（本人の投稿を直接確認）
- 出所の確かさ: 高（本人の投稿）
- 内容の裏付け: 本人申告のみ（関与の具体的な内容と程度は未確認）
- 主張の状態: 未言及（彼女の Cursor での担当範囲に関する具体例）
- メモ: 引用元の発表では、常時稼働のクラウドエージェントの起動と、自分のコンピュータで動くエージェントのアプリからの遠隔操作が Cursor for iOS の機能として挙げられている。引用元の status ID は表示上の制約で抽出できなかった。

### 2026-07-01: Cursor フィードバックの自動仕分けと Benny による自動修正の自動化

7月1日 01:25（JST）の @XDevelopers の投稿（ホスト型 X MCP の告知）への引用投稿で、Cursor への主要なフィードバックを見つけて課題チャンネルへ投稿し、Benny が自動で仕分けと修正を行う自動化を組んだと述べた。

- 情報源: x-benny-feedback-automation-direct（本人の投稿を直接確認）
- 出所の確かさ: 高（本人の投稿）
- 内容の裏付け: 本人申告のみ（自動化の実在と動作は独立には未確認）
- 主張の状態: 未言及（Benny の役割の具体例。後の情報源で再確認されるかは未確認）
- メモ: 引用元のリンク先 https://docs.x.com/tools/mcp は X API の MCP サーバーに関する公式ドキュメント。彼女の投稿自体に外部リンクはない。

### 2026-07-09: Grok 4.5 の公開——pstack を対応更新し「速く、安く、良い」と評価

- 要約: SpaceXAI の Grok 4.5 の公開に合わせ、pstack を Grok 4.5 対応に更新したと告知した（リンク先は cursor/plugins の Pull Request #142。カード表示からの記録で、遷移先の直接確認はしていない）。Artificial Analysis の評価投稿を引用し、Grok 4.5 を「速く、安く、良い。これからもっと出てくる最初のもの」と評した。
- 原文引用: "it's fast, cheap, and good. first of many more!"
- 情報源: x-pstack-grok45-update-direct、x-grok45-fast-cheap-quote-direct
- 出所の確かさ: 高（本人の投稿と引用投稿を個別ページで直接確認）
- 内容の裏付け: 引用元の Artificial Analysis の順位・数値は同社の評価であり、彼女自身の測定ではない。PR #142 の実在はカード表示に基づく。
- 主張の状態: 新規
- メモ: Grok 4.5 を速度・価格・品質のバランスで評価する表明。第61チャンク（7月10日）の /arena でも grok 4.5 が横断対象に挙がっていた。

### 2026-07-09: /setup-pstack で選んだモデルは上書きされない

- 要約: @stanzilla への返信で、/setup-pstack を自分のモデルで実行すればその選択は変更されず、EU で Grok 4.5 が使えるようになったら再実行できると説明した。@jessethanley への返信では「自動で更新されるはず」「もうすぐ、これを楽にするものが出る」とも述べた（何が対象かは返信の文脈が未確認）。
- 原文引用: "if you run /setup-pstack with your own models that won't get changed"
- 情報源: x-setup-pstack-own-models-jul09-direct、x-pstack-easier-soon-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: 本人申告のみ。返信先の投稿内容は未確認のため、「自動で更新される」「楽にするもの」の対象は特定できない。
- 主張の状態: 新規
- メモ: /setup-pstack のモデル選択が保持される仕様の表明。7月12日の pstack の始め方の説明と同系列。

### 2026-07-10: /arena——fable、sol、grok 4.5 を横断する並行実行

- 要約: 今週登場した多数の新しいモデルが Cursor で使えることを取り上げ、余裕があれば pstack の /arena で fable、sol、grok 4.5 を横断して「最も難しいタスク」に取り組めると紹介した。スレッドでは pstack のマーケットプレイス掲載とプラグイン本体へのリンクを付け、@dagostpro への返信で /arena を「いつも使っている」と述べた。モデル名として新たに「sol」が現れた（実体は未確認）。
- 原文引用: "you can get an /arena (from pstack) across fable, sol, and grok 4.5 to work on your hardest hardest tasks"
- 情報源: x-arena-models-direct
- 出所の確かさ: 高（本人の投稿とスレッドを個別ページで直接確認）
- 内容の裏付け: リンク先（マーケットプレイス掲載と pstack ディレクトリ）の実在を確認した。/arena の動作そのものは未検証。
- 主張の状態: 新規
- メモ: 複数モデルを同一タスクで横断・比較する使い方の表明。ツール総覧（docs/tool-stack.md）のモデル節と /arena は、次回の総覧更新で反映する候補。

### 2026-07-12: pstack の始め方（/setup-pstack と /poteto-mode）

- 要約: @mweinbach への返信で、自分のプラグイン pstack を推薦し、始め方を説明した。/setup-pstack で使いたいモデルを選ぶこと、厳密さが要る作業では何にでも /poteto-mode を使うこと、他のスキルは状況依存であり mode スキルが必要に応じてそれらを使ってくれること、という構成である。
- 原文引用: "run /setup-pstack and choose which models you want" / "use /poteto-mode whenever you're doing anything that requires rigor"
- 情報源: x-pstack-getting-started-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: リンク先の pstack ディレクトリ（cursor/plugins）の実在を確認した（現在の内容と当時の同一性は未確認）。
- 主張の状態: 新規
- メモ: pstack の利用開始手順とスキルの階層（mode が他のスキルを束ねる）の一次資料。

### 2026-07-14: 大きな移行とリファクタリングについての記事を告知

- 要約: 「一人で大きな移行とリファクタリングに取り組む方法について、新しい記事を書く」と告知した。
- 原文引用: "alright im gonna write a new post on tackling big migrations and refactors by yourself"
- 情報源: x-migration-post-announce-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: なし（告知のみ。記事そのものは本チャンク時点では未特定）
- 主張の状態: 新規
- メモ: 彼女の方法論の中核（検証可能性を保ちながら大きな変更を進める）の文章化の予告として記録する。

### 2026-07-14: 文章はいつも手で書く（書くことは考えること）

- 要約: @MountainsGuy1 への返信で「文章はいつも手で書く。書くことは考えることであり、外注したくない」と述べた。AI への全面的な委譲とは一線を引き、文章作成は自分の思考の過程として手元に残すという線引きである。直後、@luisdepombo への返信でこの発言自体を引用し「promise!」と添えた。
- 原文引用: "i always do my writing by hand. writing is thinking and i don't want to outsource that!"
- 情報源: x-writing-by-hand-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（本人の姿勢の表明）
- 主張の状態: 新規
- メモ: エージェント活用の線引き（何を委ね、何を委ねないか）の一例として記録する。

### 2026-07-16: pstack のマーケットプレイス掲載を運用している

- 要約: Cursor Marketplace の pstack 掲載について「週次利用上限をリセットした」と告知した。彼女自身がこの掲載（プラグインの配布面）を運用する立場にあることが分かる投稿である。
- 原文引用: "i just reset weekly usage limits for cursor.com/marketplace/cu... enjoy!"
- 情報源: x-pstack-usage-reset-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: リンク先の https://cursor.com/marketplace/cursor/pstack の実在を確認した。
- 主張の状態: 新規
- メモ: 同日に @SpaceXSI の Grok Build Coding Agent のオープンソース化の投稿をリポストしている（台帳の対象外として件数のみ記録）。

### 2026-07-16: Meta を辞めた経緯を語る

- 要約: @handotdev の記事投稿を引用する形で、Meta を辞めた経緯を長文で語った。去年（2025年）の時点で既に辞めたくなっていたが次は決まっておらず、仕事が楽しくなく1時間が苦痛だった。1か月のリチャージ期間は副業プロジェクトに没頭し、関係者調整や PSC を気にせず作れる解放感があった。仕事では1時間も耐えられないのに副業では16時間働いて幸せだったことから、変化が必要だと分かった。Cursor では自発的に週7日・12時間超働いている（楽しいから）。笑顔で没頭できるものを見つけることが最良の仕事につながる、という結びである。同日の返信では、Meta について「会社文化が他のすべて、楽しい部分さえ覆い隠した」とも補足した。
- 原文引用: "i knew i wanted to leave meta as early as last year" / "at @cursor_ai i voluntarily work 12 hours+ 7 days a week. why? because it's fun!"
- 情報源: x-leaving-meta-quote-direct、x-meta-culture-reply-direct
- 出所の確かさ: 高（本人の引用投稿と返信を個別ページで直接確認）
- 内容の裏付け: 本人の自己申告のみ。添付画像に「8,659 contributions in the last year」と表示されていたが、GitHub 側での独立した照合はしていない。
- 主張の状態: 新規（経歴の時系列を埋める一次資料）
- メモ: 「去年」は投稿時点（2026年7月）から2025年を指す。Meta 在籍中の不満の理由づけが「会社文化」に帰されている点は、同日の返信と合わせて読む。

### 2026-07-17: 「you can just do things」——言うのではなく、作って見せる

- 要約: 「"we should" と "can we" を語彙から消せ。代わりに作って、PR かプロトタイプを共有せよ。you can just do things」と投稿した。提案は言葉ではなく成果物（PR・試作品）で示すという、働き方の表明である。
- 原文引用: "delete “we should” and “can we” from your vocab. build it and share a PR or prototype instead. you can just do things"
- 情報源: x-just-do-things-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: なし（本人の見解・姿勢の表明）
- 主張の状態: 新規
- メモ: 同日に @rauchg の猫の投稿を同じ文句で引用する冗談も投稿している（台帳のみ）。

### 2026-07-19: 「organic architecture」を公開（最良のルールはコードの中にある）

- 要約: X 長文。良いコードベースは常に強い基盤と制約で保たれてきたが、レビューで強制するスタイルガイド方式は「キーボードを持った無限の猿」の到来で陳腐化した。エージェント向けに設計されたコードベースには、最も愚かなエージェント（と操縦者）でも意味のある貢献ができる硬い制約が要る。コードベースのリファクタリングと、強い型システム／コンパイラ診断を持つ技術選定は、AGENTS.md やスキルの調整よりはるかに大きな影響を持つ。「最良のルールはコードの中にある」。
- 原文引用: "the best rules are in your code." / "codebases designed for agents need hard constraints so that even the dumbest agent (and pilot) can contribute meaningfully"
- 情報源: x-organic-architecture-user-copy、x-organic-architecture-direct
- 出所の確かさ: 高（本人の文章。ユーザー提供の写し。status ID の復元日時 2026-07-19 02:10 JST がスクリーンショットの最終更新表示と分単位で一致し、翌月の gardener 投稿が本記事を引用している）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 新規（後の信頼の階層の土台になる主張）
- メモ: 第三者の一覧では 2026-07-18 とされるが、status ID の復元では JST 2026-07-19 02:10（UTC では 07-18）であり、時差による表記の差と判断する。 2026-10-31 の X 遡行調査（第52チャンク）で X の原投稿そのものも直接確認した（同じ status ID で、表示は編集後の最終更新 02:10）。

### 2026-07-19: 原則スキルは直接使わず、/poteto-mode に任せる

- 要約: @mohvmedyvssine への返信で、原則（principle）スキルは通常は直接使わず、たいてい /poteto-mode だけで済ませ、あとはエージェントが判断すると述べた。スキルを細かく使い分けるのではなく、統合されたモード1つに寄せる運用である。
- 原文引用: "i usually don't use the principle skills directly! to be honest i mostly just use /poteto-mode for everything and the agent figures it out"
- 情報源: x-poteto-mode-everything-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: スキルの実在と所在は cursor/plugins で確認済み（7月27日分）。常用しているかどうかは本人の申告のみ。
- 主張の状態: 新規（7月27日の所在案内では、この時点で既に /poteto-mode の名で常用していたことが分かる）
- メモ: 特になし。

### 2026-07-19: pstack の導入を勧める引用投稿

- 要約: @VictorTaelin の「AI を大規模に使う方法が分かった」という投稿を引用し、「pstack を入れて github.com/cursor/plugins を使え。後で感謝することになる」と導入を勧めた。自分の道具立てを他者へ広げる発信である。
- 原文引用: "install pstack and use github.com/cursor/plugins"
- 情報源: x-pstack-install-quote-direct
- 出所の確かさ: 高（本人の引用投稿を個別ページで直接確認）
- 内容の裏付け: リンク先の https://github.com/cursor/plugins は実在し、pstack が置かれていることを確認済み。
- 主張の状態: 新規
- メモ: 引用元の全文は未取得（冒頭のみ記録）。

### 2026-07-23: Cursor Router の発表への反応（コストと、選択の自由）

- 要約: Cursor がモデルルーター「Cursor Router」を発表した日、彼女は2件の引用投稿と1件の返信で反応した。価格については「臓器を売らなくても買えるようになった」と手頃さを強調し、用途例として「予想問題を解いて、DoorDash で Popeyes を注文する」を挙げた。「他人にモデルを決められたくない」という声には「you can still choose!」と答え、ルーターを使ってもモデル選択は利用者に残る点を説明した。モデルの使い分けを自分で握るという彼女の実践と一致する反応である。
- 原文引用: "with Cursor Router you no longer need to sell your organs to afford this"
- 情報源: x-cursor-router-launch-direct、x-cursor-router-cost-direct、x-router-still-choose-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 彼女の主張は見解と製品説明。「frontier-quality results at 60% lower cost」という数字は @cursor_ai の発表文の主張であり、彼女自身の主張ではない（引用動画内の数値表記には 59% と見える場面もあり未検証）
- 主張の状態: 新規
- メモ: 後のモデル使い分けの表明（9月12日資料など）の、前段にあたる製品側の動き。

### 2026-07-27: pstack の所在と、旧名 lstack

- 要約: 「Lauren mode」と呼ばれる彼女のスキルの所在を聞かれ、cursor/plugins リポジトリの pstack がそのプラグインだと案内した。あわせて、そのスキルは同一のもので、以前の名前 lstack が面白く聞こえたため別の名前にした、と名称の由来を説明した。後の pstack という名前が定着する前の、名称の履歴が分かるやり取り。
- 原文引用: "it's the same skill, just used a different name because lstack sounded funny"
- 情報源: x-pstack-plugin-location-direct、x-lstack-name-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認し、リンク先も確認）
- 内容の裏付け: 本人申告（名称の履歴）。リポジトリの実在は裏付けあり
- 主張の状態: 新規
- メモ: リンク先は現在の main で確認したもので、当時の内容との同一性は未確認。

### 2026-07-28: 「one harness to rule them all」

- 要約: @cursor_ai による Kimi K3 の Cursor 搭載の発表を引用し、「one harness to rule them all」（すべてを統べる一つのハーネス）と短く位置づけた。モデルが増えても使い手の環境は Cursor という一つのハーネスに集約される、という彼女の環境観の表明と読める。
- 原文引用: "one harness to rule them all"
- 情報源: x-one-harness-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: 位置づけは本人の見解。Kimi K3 の搭載自体は @cursor_ai の発表（第三者の公式発表）
- 主張の状態: 新規
- メモ: 短い表明だが、複数モデルを使い分ける彼女の実践（モデルは入れ替わる、ハーネスは一つ）と整合する。

### 2026-07-29: 「今月ほぼ1,000件の PR」の自己申告

- 要約: 「shipped almost 1000 PRs this month with cursor」と投稿し、今月 Cursor で1,000件近くの PR を出したと述べた。直後の返信では、工場的な方法と人間が選んだタスクの併用であり、コードベースをエージェントフレンドリーにするために大量のリファクタリングを行っていると方法を説明した。翌30日には、この投稿への自己返信（信頼と生産性への所感）と、経緯を書いた記事への案内が続いた。
- 原文引用: "shipped almost 1000 PRs this month with cursor"
- 情報源: x-1000prs-jul29-direct、x-refactor-agent-friendly-jul29-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 本人申告のみ（PR 件数の外部測定はない。「this month」という月間単位の表明である点は直接確認できた）
- 主張の状態: 新規
- メモ: 網羅表で探索対象だった「1,000件の PR」投稿の原投稿を回収した。単位は月間であり、8月27日分で部分的に見えていた彼女の単位感覚と一致する。

### 2026-07-30: verification swarms の経済学（速く安いモデルが検証の並列化を可能にする）

- 要約: Grok 4.5 の fast mode のように速くて安くて良質なモデルがあると、仕事への取り組み方の計算が変わると述べた。以前はコストの都合で PR ごとに検証者を1人しか立てなかったが、今は「verification swarms」（検証の群れ）を使う。品質を犠牲にしないモデルのコストと速度が大規模並列のエージェント群を可能にし、多くの大きなプロジェクトを同時に進める自信につながる、という主張。同日の返信では、fast mode はモデルセレクターから切り替えられるが使用量の消費が増えるという製品情報と、「利用者に無制限のトークンはない」という制約の指摘もあった。
- 原文引用: "we now use verification swarms per PR"
- 情報源: x-verification-swarms-economics-direct、x-fast-mode-toggle-direct、x-users-no-unlimited-tokens-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 本人申告のみ（運用の実態は外部から測定できない）
- 主張の状態: 新規（7月31日の verification skill 発表と連続する「検証」系列）
- メモ: 検証の律速を、モデルの経済性（速さ・安さ）で緩めるという発想。検証スキルの整備（供給側）と並ぶ、需要側の話。

### 2026-07-30: エージェントフレンドリーなアーキテクチャへの投資と、メインエージェントの運用

- 要約: 誰のエージェントでも高品質なコードをコードベースに貢献しやすくするため、多くのリファクタリングを行っており、解決の大きな部分はエージェントフレンドリーなアーキテクチャにある。最近はそこに多くの時間を使っており、まだ多くの作業が残っていると述べた。同じ日、メインエージェントの運用として、メインエージェントが書いた同じプロンプトを複数回実行することもあれば、メインエージェントに課題を細分化させることもあるという使い分けも示した。また、自分の7月29日の投稿（今月 Cursor で1,000件近くの PR を出した）への自己返信では、量がすべてではないとしつつ生産性の向上への驚きと、「エージェントの行動を信頼できると指数関数的に進められる」という所感を述べ、経緯を書いた記事への案内も投稿した。
- 原文引用: "when you can trust the behavior of the agent you can move exponentially faster"
- 情報源: x-agent-friendly-architecture-direct、x-main-agent-prompt-runs-direct、x-trust-exponential-direct、x-1000prs-explainer-direct、x-arena-multiple-models-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 「1,000件の PR」主張の原投稿は2026年7月29日分（第42チャンクで取得予定）。この日の案内投稿が、その主張の出所として彼女自身の記事を指している。

### 2026-07-31: verification skill 2件の発表（create / maintain と feature map）

- 要約: pstack に /create-verification-skill と /maintain-verification-skill が追加されたと発表した。前者は、エージェントにアプリの実行・操作・デバッグ方法を教えるスキルと、アプリの全機能と到達・操作方法を記した「feature map」を作成する。後者は Cursor Cloud Agents の日次自動化として走り、アプリの変更に合わせて feature map を最新に保つ。彼女は強い検証スキルを「チームの重要なインフラ」と位置づけている。同日の返信では、各プロダクトに検証スキルが1つずつあり、参照はオンデマンドでのみ読み込まれるためトークンコストは grep した機能分だけで済むという設計と、具体例リポジトリ（poteto/verification-skill-example、下の項目）の案内、スキルはリポジトリにコミットして共有できるという運用も示された。
- 原文引用: "a strong verification skill becomes key infrastructure for your team"
- 情報源: x-verification-skills-launch-direct、x-verification-skill-per-product-direct、x-verification-skill-example-jul31-direct、x-commit-control-skill-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認し、スキルファイルとリポジトリへのリンクも確認）
- 内容の裏付け: 部分的にあり（スキルファイルの実在はリポジトリで確認できる。効果の主張は本人申告）
- 主張の状態: 新規
- メモ: 「律速は検証である」という彼女の方法論の、具体的な実装の発表。feature map がすぐに古くなる問題を日次自動化で解く設計は、記録の鮮度維持の考え方と同型。

### 2026-07-31: verification-skill-example を公開（検証スキルの公開実例）

- 要約: プロジェクトローカルの検証スキルと、大規模デスクトップアプリの振る舞いレベルの機能マップの実例を公開した。架空の「Atlas / Harbor Labs」を題材に大幅にフィクション化したものである旨と、「実在の製品ではない」旨を本人が明記している。Wiki ではなくスキル＋機能マップの形式を採る理由として、エージェントは再読のたびにトークンを消費する点を挙げる。機能ファイルは約30件。2026-10-29 時点でスター 177、コミット 1。
- 原文引用: "A wiki is great for humans. Agents pay for every token they reread."
- 情報源: github-poteto-verification-skill-example
- 出所の確かさ: 高（本人のリポジトリのメタデータと README）
- 内容の裏付け: 対象外（リポジトリ自体の記述。実在製品の話ではないと本人が明記）
- 主張の状態: 新規
- メモ: 作成日時は 2026-07-30T20:07:47Z で、JST では 2026-07-31。pstack の検証スキル群（/create-verification-skill 等）に対応する公開実例とみられるが、対応関係は README では明言されていない。

### 2026-08-03: dark factory と、full autopilot への3段階

- 要約: 「dark factory を数日間オンにしていて、かなりすごい」と運用を報告し、full autopilot への3段階の方法論を示した。(1) エージェントが既定で良いコードを書くようコードベースを書き換える、(2) 高品質な verification skill と PR ごとの cloud agents の swarm を与える、(3) pstack の full autopilot playbook を使う。同日、エージェントに強い制約を課し「楽な道を最良の道にする」社内フレームワークを開発中で、自分の PR をレビューなしで自動マージし始めたことも明かしている。遊びで作った /no-comments スキル（無用なコメントを消すエージェント「Comment Sicko」を spawn する）の発表もあった。
- 原文引用: "i've had my dark factory on for a few days now and it's pretty wild"
- 情報源: x-dark-factory-on-direct、x-three-steps-autopilot-direct、x-internal-framework-automerge-direct、x-no-comments-skill-aug03-direct、x-skills-compound-ship-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認し、スキルファイルへのリンクも確認）
- 内容の裏付け: 部分的にあり（スキルの実在はリポジトリで確認できる。自動マージの運用実態は本人申告）
- 主張の状態: 新規
- メモ: 「強い制約で楽な道を最良の道にする」は、彼女の制約の符号化の考え方の中核表現。

### 2026-08-04: cloud agents の利用実態

- 要約: 「100k cloud agents」の話題への返信で、自分は cloud agents をかなり多く使っていると述べた。@cursor_ai の cloud agents のトークン効率改善（20〜30%改善等）の発表を引用し、「cloud agents are pretty good」と評価している。
- 原文引用: "i do use cloud agents quite a lot also"
- 情報源: x-use-cloud-agents-a-lot-direct、x-cloud-agents-pretty-good-direct
- 出所の確かさ: 高（本人の返信・引用投稿を個別ページで直接確認）
- 内容の裏付け: なし（利用実態の自己申告。トークン効率の数値は @cursor_ai の発表であり本人の主張ではない）
- 主張の状態: 新規

### 2026-08-05: coordinator ワークフローの表明と、Factorio

- 要約: 標準ワークフローとして、1つのローカルな coordinator agent が cloud subagents を spawn して全作業を行い、coordinator が全体を管理し subagents の動作を確認する運用を表明した（各 subagent は独自の VM を持ち、安価で高速な subagents を多数 spawn する swarm スキルにも言及）。cloud agents はまだローカル subagents を spawn できないという当時の制約と、できるようになれば cloud へ全面移行するという方針も示している。加えて、検証については verification skill がエージェントに dev build の実行と操作を教え、CDP 経由で操作できるようにしていること、「エージェントの管理について知っていることはすべて Factorio で学んだ」という発言もあった。
- 原文引用: "everything i know about managing agents i learned from playing Factorio"
- 情報源: x-coordinator-workflow-direct、x-cloud-cant-spawn-local-direct、x-verification-skill-cdp-direct、x-factorio-agents-direct、x-in-cloud-rule-skill-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認し、リンク先も確認）
- 内容の裏付け: 部分的にあり（swarm スキルのファイルはリポジトリで確認できる。運用の実態は本人申告）
- 主張の状態: 新規
- メモ: coordinator がコードを書かず管理に徹するという彼女の方法論の、X 上での早期の表明（この時点では Cursor の文脈）。

### 2026-08-06: SDK と subagents の案内（Matt Pocock への返信）と /swarm

- 要約: エージェントが他のエージェントを生成する方法を論じていた Matt Pocock への返信で、Cursor を試すよう勧め、SDK を使えば容易に実現できること、subagents は任意のモデルを使えることを案内した。同日、/swarm を使って物事を処理できるという利用法の示唆もある。
- 原文引用: "you can do this easily with our sdk. or use our subagents, which can be any model"
- 情報源: x-mattpocock-cursor-sdk-direct、x-swarm-things-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（製品機能の自己申告）
- 主張の状態: 新規

### 2026-08-07: pstack の利用を勧める

- 要約: 他者のサブエージェント機能の投稿への返信で、「pstack を試してみて」と cursor/plugins のリンクを提示した。この日の走査で得られた実質的な投稿はこの1件のみだった。
- 原文引用: "give pstack a try!"
- 情報源: x-give-pstack-try-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認。リンクは表示ドメインからの特定）
- 内容の裏付け: なし（勧誘の表明）
- 主張の状態: 新規

### 2026-08-08: 「計画は Fable、実行は Grok」と、2日間で221 PR

- 要約: モデルの使い分けについて「計画は Fable、実行は Grok」という簡潔な方針を示した（後の9月12日の使い分け表明と同系列）。同日、「2日間で221件の PR をマージ・出荷した」という実績を発表した（本人申告）。運用面では、Bugbot と agentic review によりエージェントが本物のバグに自動的に対処し、自分でマージすること、小さい PR の方がマージしやすいこと、エージェントが origin でスタックして作業することを述べ、すべてのデスクトップアプリを自ら構築中の新しいエージェントフレンドリーなフレームワークへ書き換え中であることも明かした。仕事観として、Cursor はこれまでで最も楽しい職場であり、仕事の楽しさは自己実現だ、とも述べた。
- 原文引用: "fable for planning grok for execution"
- 情報源: x-fable-plan-grok-exec-direct、x-221-prs-2days-direct、x-agentic-review-automerge-direct、x-smaller-prs-easier-direct、x-rewriting-desktop-apps-direct、x-cursor-most-fun-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（投稿件数などの数値は本人申告のみ。運用の記述は本人の自己申告）
- 主張の状態: 新規
- メモ: デスクトップアプリの書き換えは、後の Dune（Grok Bot のクライアント）につながる作業とみられる。

### 2026-08-09: Cursor ワークショップの告知と、「前提条件」としての organic architecture

- 要約: Colin Matthews と共に、Cursor を使って @cursor_ai を作る方法を扱うワークショップ（Maven）を翌週水曜日に開くと告知した（この教材が8月15日に動画として公開された）。同日、他者のアプローチへの懸念に対して、自身の2026年7月19日の「organic architecture」論（良いコードベースには常に強い基盤と制約があったという主張）を「前提条件だ」と位置づける返信もしている。
- 原文引用: "yea this is a prerequisite"
- 情報源: x-workshop-announcement-direct、x-prerequisite-organic-arch-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（告知と方法論の表明）
- 主張の状態: 新規
- メモ: この日は投稿が3件のみだった。

### 2026-08-10: pstack の公開と、レビュー運用（Benny と bugbot.md）

- 要約: pstack が cursor/plugins リポジトリで公開され、ガイドもできたことを案内した。レビューについては、エージェント型レビュアー「Benny Reviews Your PR」を Slack チャンネルに接続し、依頼に応じて PR をレビューする運用があり、担当者を付けて準備でき次第共有するという。一方で、良い bugbot.md があれば通常は bugbot で十分であり、bugbot.md からレビューに使うスキルを指し示せる、とも述べた。pstack は複数モデルとサブエージェントに依存するため使用量が大きい、という特性も説明している。
- 原文引用: "usually bugbot is sufficient if you have a good bugbot.md"
- 情報源: x-good-news-plugins-direct、x-pstack-guide-now-direct、x-benny-reviews-pr-direct、x-pstack-usage-hungry-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認し、リポジトリへのリンクも確認）
- 内容の裏付け: 部分的にあり（pstack の公開自体はリポジトリで確認できる。Benny の運用は本人申告）
- 主張の状態: 新規
- メモ: 「レビューの知識を bugbot.md とスキルに外化する」という発想は、彼女の制約の符号化の考え方の具体例。

### 2026-08-11: クラウドのサブエージェントを推奨し、ローカルは例外扱い

- 要約: クラウド環境が整っている場合はクラウドのサブエージェントを推奨すると述べ、自分のマシンでしかできないタスクの場合にのみローカルを使うが、それはごくまれだという運用方針を示した。翌日の Grok Bot ローンチ告知（各エージェントが自分のコンピュータで動く）へつながる考え方である。
- 原文引用: "i only use local these days if a task can only be done on my machine, which is very rare"
- 情報源: x-cloud-subagents-recommend-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（運用方針の表明）
- 主張の状態: 新規
- メモ: この日は投稿が5件のみと少なかった。

### 2026-08-12: Grok Bot のローンチを告知（クライアントを Dune へリファクタリング）

- 要約: Grok Bot のローンチを告知した（公式 @bot の告知を引用）。自分は Grok Bot をカレンダー管理とコードの出荷に使い、ボットのチームが私生活（『The Odyssey』の IMAX 70mm チケット探し、毎日の昼食の注文、Slack 用の絵文字探し）も助けていると述べる。クライアントのアーキテクチャについては、素早い緩いプロトタイプとして始まったものを、数週間かけて自作のエージェント向けフレームワーク「Dune」（コードネーム、仮称）の上に全面リファクタリングしたと明かす。Dune は、文脈の少ないエージェントでも既定で高品質なコードが書けるよう設計されているという。
- 原文引用: "I've completely refactored it to be built on top of a new agent friendly framework I've been building that I'm currently codenaming \"Dune\"" / "It's a claw that Just Works."
- 情報源: x-grok-bot-launch-user-copy、x-grok-bot-launch-direct、x-agents-merge-own-prs-aug12-direct、x-bots-share-one-vm-direct、x-brand-new-app-direct
- 出所の確かさ: 高（本人の投稿。ユーザー提供の写しで本文とスクリーンショットが一致。2026-10-31 の X 遡行調査で本人の投稿を直接確認済み）
- 内容の裏付け: ローンチ自体は @bot の公式告知と一致する。Dune の性質とリファクタリングの範囲は本人の自己申告
- 主張の状態: 新規
- メモ: ガイド Part 2 では /technical-writing を「Dune の文書のために作った」と述べており、Dune が文書面でも実在の開発対象であることがうかがえる。Dune の公開範囲は未確認。 ローンチ当日の自己返信では、Dune のおかげでエージェントが自分の PR を自己マージするようになり、本人は不在時・睡眠中に main へ取り込まれた内容を見る形でレビューすると述べている。同日、bot は1つの VM を共有し画面は個別だという仕様も明らかにした。

### 2026-08-12: 今月約2,000 PR の見込みと、Grok Bot と Cursor の使い分け

- 要約: @bot と @cursor_ai のおかげで今月約2,000 PR の出荷見込みだと投稿し（グラフ画像では 3,164 commits）、別の返信では「586 PRs, +653,041 / −578,815」という数値も示した（対象期間は未確認）。使い分けとしては、Grok Bot は多くのクイックフィックスに使い、調整を多く要する大きなプロジェクトには依然 Cursor を使うと述べた。翌日の Maven 登壇（pstack の歩みと月2,000 PR）も予告している。
- 原文引用: "on track to shipping ~2000 PRs this month"
- 情報源: x-2000-prs-this-month-direct、x-586-prs-stats-direct、x-grokbot-vs-cursor-split-direct、x-maven-tomorrow-announce-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（数値はすべて自己申告）
- 主張の状態: 新規（PR 件数の主張系列の早い時点のもの。後に「1000PR は月単位」と本人が単位感覚を補足している）
- メモ: 数値の扱いは claims-audit の分類に従う。

### 2026-08-13: Grok 4.6 の登場と、MTSlive への出演

- 要約: SpaceX の公式発表を引用して「4.6 is here!」と Grok 4.6 の登場を伝え、価格あたりの知能の大きな前進だと評価した。同日、@roshan_s とともに @MTSlive のライブに出演する旨を告知し、Grok Bot モバイルの開発が活発に進んでいる（iPad 対応を含む）ことも共有した。返信では、stack の規模は約50行から数百行程度まで幅があると述べた。
- 原文引用: "a big leap forward in intelligence per $"
- 情報源: x-grok-46-is-here-direct、x-mtslive-appearance-direct、x-grok-bot-mobile-cooking-direct、x-stack-size-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（Grok 4.6 の提供自体は SpaceX の公式発表。性能の数値はベンチマーク表の画像を未読み取りのため未確認）
- 主張の状態: 新規
- メモ: MTSlive は翌週以降も彼女の発言の場として繰り返し現れる。

### 2026-08-14: 「worktrees は終わり、cloud agents が未来」

- 要約: Cursor の公式投稿を引用して、worktrees は終わり cloud agents が未来だと主張した。各エージェントが独自のコンピュータを持ち、コード実行・動画やスクリーンショットの撮影・UI 操作ができるため信頼できること、cloud agents と pstack により月間数千件の PR を高い確信で出荷できること、Grok 4.6 エージェントの検証 swarm で fuzz すれば自律的にマージさせられることを述べた。同日の返信では、主に /in-cloud でクラウドのサブエージェントを起動し、1人の coordinator が管理する運用や、@bot 自身もクラウドエージェントを起動・統括できることを説明している。プロジェクトごとに1つの会話を保ち続ける運用も好みだと述べた。
- 原文引用: "worktrees are dead, cloud agents are the future"
- 情報源: x-worktrees-dead-cloud-agents-direct、x-in-cloud-coordinator-direct、x-bot-orchestrate-cloud-agents-direct、x-one-conversation-per-project-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（運用形態は本人申告）
- 主張の状態: 新規（coordinator がコードを書かず統括する二重ループ運用の、X 上の一次資料）
- メモ: この投稿の当日に、彼女は Cursor の買収完了発表をリポストしている。

### 2026-08-14: クラウドエージェントの self-hosted と高速化、pstack への外部評価

- 要約: Mac Mini を private worker として設定する self-hosted の方法（Cursor 公式ドキュメント）を案内し、クラウドエージェントの起動を3倍高速化したと発表した。プラグインをリポジトリに入れれば全クラウドエージェントから使えること、リポジトリとの同期で rules や skills がそのまま動作することも説明している。あわせて、CTO の友人からの評価として、pstack の eng review が微妙な XSS を発見したという話を紹介した（伝聞）。Grok 4.6（非 fast）は本当に手頃だ、とも述べている。
- 原文引用: "you can run cloud agents on your own machines!"
- 情報源: x-mac-minis-private-workers-direct、x-run-cloud-agents-own-machines-direct、x-cloud-agent-startup-3x-direct、x-plugin-accessible-cloud-agents-direct、x-synced-with-repo-direct、x-pstack-god-mode-direct、x-grok-46-affordable-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認し、ドキュメントのリンクも確認。友人の評価は引用＝伝聞）
- 内容の裏付け: 部分的にあり（self-hosted の提供自体は Cursor 公式ドキュメントで確認できる）
- 主張の状態: 新規
- メモ: 高速化の数値（3倍）は本人申告であり、測定条件は示されていない。

### 2026-08-15: Cursor が SpaceX の一部になったことへの所感

- 要約: 前日（2026-08-14）に @cursor_ai が公式に発表した「Cursor は SpaceX の一部になり、チームは @spacexai に加わる」という発表を引用し、入社当初から Cursor の特別さを感じていたこと、野心的で意欲的な人々と働く楽しさ、今後への期待を述べた。3日後の8月18日に彼女は SpaceXAI での初日を迎えている。
- 原文引用: "I knew Cursor was special from the day I walked in."
- 情報源: x-cursor-part-of-spacex-direct
- 出所の確かさ: 高（本人の引用投稿を個別ページで直接確認。引用先は @cursor_ai の公式発表）
- 内容の裏付け: あり（買収完了の発表自体は Cursor 公式アカウントの一次発表）
- 主張の状態: 新規（経歴の区切り。Cursor 期から SpaceXAI 期への移行の文脈）
- メモ: 彼女の移籍は個人の転職というより、Cursor の SpaceX 参画に伴うものとして記録するのが正確。

### 2026-08-15: Maven 動画の公開と、autopilot playbook の案内

- 要約: Maven の無料レッスン「How Cursor Turned AI Agents Into Better Engineers」（Colin Matthews との共演）の動画公開を告知した。同日、積み重ねた PR の運用には autopilot stack playbook を、自身で PR をマージさせたい場合は full autopilot を使うよう案内し、@bot が会議に出席して議事録を取る事例にも反応している。
- 原文引用: "Video is up!"
- 情報源: x-maven-video-up-direct、x-autopilot-stack-playbook-direct、x-bot-attends-meeting-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認し、リンク先も確認）
- 内容の裏付け: なし（動画の内容自体は未視聴）
- 主張の状態: 新規
- メモ: autopilot stack / full autopilot の playbook は pstack（cursor/plugins）内に公開されている。

### 2026-08-16: @bot へのフィードバック運用と、pstack のコスト助言

- 要約: 「@bot でどんなバグを見たか、直すから教えてほしい」と募集し、報告者には Help > Send feedback から bot を開いたまま送るよう繰り返し依頼した（送信には bot ID が付き、調査に使えるという）。あわせて、bot をセクションで整理する機能を紹介し、月額約200ドルの予算の相談には /setup-pstack で推論の強さを下げることや、高価な Fable を外すことを勧めた。iPad 対応は @lingxi が開発中だとも述べた。
- 原文引用: "What bugs have you seen in @bot? We will fix them!"
- 情報源: x-what-bugs-direct、x-feedback-bot-id-direct、x-bot-sections-direct、x-setup-pstack-budget-aug16-direct、x-ipad-support-cooking-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（製品情報・運用情報はいずれも自己申告）
- 主張の状態: 新規
- メモ: ユーザーからの報告を bot ID つきで受け取り、本人が triage する運用の様子が多数の定型返信から観測できる。後の routines や検証スウォームによる自動化の前段として読める。

### 2026-08-17: 是正の階層（Correction hierarchy）を提示

- 要約: エージェントの出力を人が介入して直すたびに、その介入自体を不要にする方法を考えるべきだという是正の階層を提示した。価値の順に、(1) アーキテクチャやデータ構造の選択で問題をカテゴリとして排除する、(2) lint ルールやテストにして CI で捕まえる、(3) スキルやルールにする、(4) 人間のレビューで捕まえる（本人は「ngmi」と評する）。同日に @iampatrickjane への返信で、コードベースも記憶の一形態だとも述べている。
- 原文引用: "every time you intervene and correct your agent, you should think about how to eliminate it entirely"
- 情報源: x-correction-hierarchy-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 2026-10-17 の信頼の4層（x-trust-hierarchy-user-copy）とガイド Part 2 の /correct の階層（x-pstack-guide-2-user-copy）と同型で整合する。実践の実態は本人の自己申告
- 主張の状態: 新規
- メモ: oq-017 で URL のみ特定されていた原文を、ログインして直接確認した（2026-10-30）。この項目をもって oq-017 は解消した。

### 2026-08-21: 「every team needs a gardener」を公開（抜いた雑草はルールになる）

- 要約: どのチームにも gardener（庭師）が要る。PR の流れを静かに見守り、今週3つ目の isRecord や、丁寧に計画された庭に蔦のように這う lint 抑制といった「におい」に気づく人。丁寧に手入れすれば庭は庭のままであり、抜いた雑草はすべてルールになって二度と生えない。手入れがなければ、ただ生えただけのものになる。本投稿は organic architecture（2026-07-19）を引用しており、その実践編にあたる。
- 原文引用: "every weed you pull becomes a rule, so it can't grow back"
- 情報源: x-gardener-user-copy、x-gardener-post-direct
- 出所の確かさ: 高（本人の投稿。2026-10-31 の X 遡行調査で原文を直接確認し、ユーザー提供の写しと一致した）
- 内容の裏付け: なし（本人の実践の表明）
- 主張の状態: 再確認（ガイド Part 1 が言及する gardener 像の原型であり、Part 1 は本投稿を指している）
- メモ: 第三者の一覧では 2026-08-20 とされるが、status ID の復元では JST 2026-08-21 06:08（UTC では 08-20）であり、時差による表記の差と判断する。2026-10-31 に X 上で原文を直接確認した（第19チャンク）。

### 2026-08-17: Solid から React への移行の総括（「Much love」投稿）

- 要約: Solid 2 の発表に際して、Cursor の Solid から React への移行を総括する長文を投稿した（編集済み）。移行はほぼ完了し、scss と Tailwind は StyleX に変換され（Cursor と @bot の両方）、新しい agents window は 99% React、@bot は社内の React フレームワーク Dune 上に構築され 100% React で、useEffect を原則禁止しフレームワーク提供のフック経由でのみ公開する運用だという。動機はパフォーマンスと保守性で、シグナル方式では大規模・複雑なアプリで意図しない fan-out が起きやすいこと、人間がコードを読まなくなった後はレビューが機能せず、エージェントも reactivity graph の依存の影響を理解しにくかったことを、背景として述べた。翌日の「Cursor は Solid をまだ使っている」という主張をめぐる応酬は、この投稿が前段にある。
- 原文引用: "Much love"
- 情報源: x-much-love-solid-migration-direct、x-humans-not-reading-code-direct
- 出所の確かさ: 高（本人の引用投稿を個別ページで直接確認。編集済みのため初回投稿時刻は未確認）
- 内容の裏付け: なし（移行の内訳は自己申告）
- 主張の状態: 新規（2026-08-18 の訂正の応酬、2026-08-25 の StyleX 100% 化の発言につながる）
- メモ: 「人間が読まなくなった」という前提は、検証と制約への彼女の投資の理由づけとして繰り返し現れる。

### 2026-08-18: SpaceXAI での初日と、その夜の「bot factory」

- 要約: 00:07 に「First day at @spacexai!」と投稿し、SpaceXAI での勤務初日がこの日であることを告知した。その12分後には、Cursor + @bot への乗り換えを考えている人へ、他のサブスクリプションの解約スクリーンショットを DM で送れば Ultra を1か月無料で送る、という募集を出した。応募が殺到し、自分の1台の bot が苦戦したためチームを作り、「小さな bot factory ができてきた」「もう十分すぎるほど集まった」とスレッドで実況している。
- 原文引用: "First day at @spacexai!"
- 情報源: x-first-day-spacexai-direct、x-free-month-ultra-dm-direct、x-one-bot-struggling-direct、x-little-bot-factory-direct、x-more-than-enough-people-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（配布の実績は未確認）
- 主張の状態: 新規（経歴の区切り。Cursor から SpaceXAI への移籍日が確定した）
- メモ: 初日の深夜から、複数 bot のチーム運用（bot factory）が始まっている。後のマルチ bot・coordinator 運用の起点として読める。

### 2026-08-18: Origin の開始（GitHub 障害の日に「switch to Origin」）

- 要約: Cursor のコードホスティング Origin の開始日に、GitHub の障害を指して「github is down, time to switch to Origin!」と告知を引用した。仕組みとしては、GitHub 側に何の変更もなく使えるようリポジトリをミラーしており、ミラーは @bot に頼んでもできる、と説明している。
- 原文引用: "time to switch to Origin"
- 情報源: x-github-down-origin-direct、x-origin-mirror-no-gh-change-direct、x-origin-mirror-easy-direct
- 出所の確かさ: 高（本人の投稿・返信を個別ページで直接確認し、Cursor 公式 changelog へのリンクも確認）
- 内容の裏付け: 部分的にあり（Origin の提供自体は Cursor 公式ページで確認できる範囲）
- 主張の状態: 新規
- メモ: 彼女の所属は SpaceXAI に移ったが、Cursor の製品（Origin）の告知にも同日関与している点は、移籍の形態（Cursor の人々と一緒に、という8月23日の発言）と合わせて記録する。

### 2026-08-18: 「Cursor は Solid をまだ使っている」という主張への訂正の応酬

- 要約: 第三者（@devagrawal09）が「Cursor はまだ Solid を使っている」と主張したことへの訂正として、一連の応酬があった。彼女の説明は、結局はチームに良い Solid コードを書く馴染みがなかったことと、エージェント側の技能の問題が大きかったことであり、React の方が馴染みがあり、React Compiler と少数の lint ルールが助けた、というもの。あわせて「公には『Solid を離れた』とは言っていない」「投稿は Solid への当てこすりではない」と、言い分の範囲も明確にした。技術面では、React 上に残る Solid の store が性能問題の一因であること、StyleX の選定理由は大規模対応（数千人のエンジニア、転じて数千のエージェント）であること、scss と比べて StyleX の保守性が高いことも述べた。
- 原文引用: "a lot of skill issues on our agents' part"
- 情報源: x-correct-devagrawal09-direct、x-cursor-did-not-leave-solid-direct、x-came-down-to-familiarity-direct、x-solid-stores-react-framework-direct、x-stylex-at-scale-direct、x-stylex-vs-scss-direct、x-install-react-compiler-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（技術的な経緯は本人と関係者の言い分の範囲）
- 主張の状態: 新規（2026-10-03 の Matt Pocock 対談等で語られた Cursor での技術選択の、X 上の一次資料）
- メモ: 「エージェントの技能の問題」という自己批評的な説明は、彼女の「モデルのせいにせず factory を直す」姿勢と一貫する。

### 2026-08-19: Grok @Bot をうまく使う「三つの美徳」

- 要約: 「The three virtues of using Grok @Bot well」として3つを挙げた。Laziness（全体のエネルギー支出を減らすため大きな努力を払う性質で、「自分ではなく bot にやらせられないか」と問う）、Impatience（「すべきか」と問う代わりに @bot を使って自分で作り、PR やフィーチャーフラグを共有する）、Hubris（自分の手で作っていなくても成果に責任を持つ性質）。プログラマの三大美徳の言い換えとして、bot との働き方を定式化した投稿。
- 原文引用: "The three virtues of using Grok @Bot well"
- 情報源: x-three-virtues-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: なし（方法論の表明）
- 主張の状態: 新規
- メモ: 彼女の方法論の、姿勢・心構えの層を表す定式化。Laziness の定義は「任せられるものは bot に」という委譲の原則そのもの。

### 2026-08-19: DockYard の人々が渡米を助けた（経歴の断片）

- 要約: オーストラリアの大学を出たばかりの、無名の独学開発者だった頃、Brian（Cardarella）と DockYard の人々の助けで米国へ移ったことへの謝意を述べた。OSS と Elixir/Phoenix の優れた人々から学ぶ機会を得たという。同日の別の返信では、@theo からの投資への謝意（「thanks for the investment!」）もあった。投資の対象や文脈はこの返信だけでは分からない。
- 原文引用: "helped me move to the US"
- 情報源: x-dockyard-move-to-us-direct、x-thanks-for-investment-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（2026-08-24 のキャリア総括投稿の DockYard 就職・渡米の記述と整合する。いずれも本人発信だが、別の機会の発言同士が支え合う）
- 主張の状態: 再確認（キャリア総括の骨格の補強）
- メモ: 渡米の経緯に具体的な支援者の名が出たのは、この断片が初めて。投資への謝意は未確認事項として残す。

### 2026-08-20: 先月1,000件の PR と Full Autopilot の運用像

- 要約: 先月1,000件の PR を出荷し、今月はその倍のペースだと述べ、すべて cloud agents のおかげだとした。生産性の内訳として、自作のスキル集 pstack（コードベース内では /lauren-mode、pstack 内では /poteto-mode と呼ぶ）、Slack のバグ報告や X のユーザー苦情などの文脈収集を @Bot のルーティンで「outer loop」に供給すること、/goal・/loop・/swarm を多用する Full Autopilot playbook（タスクを最初から最後までエージェントが所有・検証・出荷する）、すべてが cloud agents 上で動くため bot が24時間働くことを挙げた。連投ではコントリビューション・グラフ（3,593 commits の表示）も示した。
- 原文引用: "you can just ship things"
- 情報源: x-1000prs-autopilot-direct、x-you-can-just-ship-3593-direct
- 出所の確かさ: 高（本人の引用投稿と返信を個別ページで直接確認）
- 内容の裏付け: なし（件数とペースはすべて自己申告）
- 主張の状態: 新規（2026-08-26 の「2,000 PRs」の記録への挑戦、2026-08-27 の「1,000 PR は月単位」という訂正とつながる一連の自己申告の起点）
- メモ: pstack の二重の呼び名（/lauren-mode と /poteto-mode）はこの投稿でも確認できた。

### 2026-08-20: 「factory を直す」方法論の詳述（マージ後に読み、制約に符号化する）

- 要約: この日、方法論の中核が複数の返信で詳しく語られた。エージェントがマージした後にコミットを読み、問題を見つけたら factory を直して軌道修正する（ハードな制約の追加など）。Grok Bot のコードは、悪いコードを書くことが不可能か非常に難しい、エージェントに優しいコードベースへリファクタリングされ、すべての PR は厳格な検証スウォームを通る。自分のフィードバックを制約に符号化して自分を不要にすること、厳密に観察しループの改善に執着すること、最良のレビューはコードベースと lint ルールで強制されるものであることも述べた。実績として、2026-07-20 以降の PR が 2,174 件で、変更行数の中央値 +177/−29、平均 +746/−394 だという統計も提示した。
- 原文引用: "the factory is the product"
- 情報源: x-read-merged-fix-factory-2174-direct、x-review-commits-after-merge-direct、x-observe-constraints-loop-direct、x-encode-feedback-redundant-direct、x-best-review-enforced-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（統計も含め自己申告）
- 主張の状態: 再確認（「検証が律速」「介入は制約への符号化」という既存の中核主張の、最も詳しい一次資料のひとつ）
- メモ: 彼女が繰り返し引用する2026-08-17 の投稿（介入して正すたびに、それを完全になくす方法を考える）が、この方法論の出発点として同日に3回引用された。

### 2026-08-20: 計画はプロトタイピングで、コードベースは慣習と依存グラフで守る

- 要約: 計画の立て方については、主にプロトタイピングで行うと述べた。異なるモデルで使い捨ての試作をいくつか agent に作らせ、planning playbook も持っているという。コードベースの守り方については、最も効果的な戦略はリファクタリングだとし、Electron のスレッド境界をエージェントが誤って越える問題を、依存グラフ分析と CI の失敗で防ぐ実例を挙げた。フォルダ構成は慣習的に命名・整理し、置き場所を自明にする。会社のワークフロー化の前にパワーユーザーへ余地を与えるべきだという順序論や、デザインシステムと Figma モックの話も同日に出た。
- 原文引用: "i mainly plan through prototyping"
- 情報源: x-plan-through-prototyping-direct、x-refactoring-depgraph-direct、x-room-for-power-users-direct、x-design-system-figma-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（方法論の表明）
- 主張の状態: 新規
- メモ: 計画の方法（プロトタイピング先行）は、彼女の検証中心の考え方の「作る前」の側面を示す。

### 2026-08-20: 製品メモ（webhook 予告、cloud agents が未来、Grok Bot に注力）

- 要約: 製品面の短い発言が集まった日でもある。webhook 対応が来ること、現在は Grok @Bot に注力中で未リリースの機能・修正・改善が多数あること、ある機能は pstack に以前からあったが不活性だったこと。Decagon でのクラウドエージェント利用が6倍になったという第三者の投稿を引用し、worktree を手放して cloud agents が未来だという立場も示した。
- 原文引用: "webhook support is coming"
- 情報源: x-webhook-support-coming-direct、x-focusing-grok-bot-direct、x-pstack-inert-feature-direct、x-let-worktrees-go-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（製品情報は自己申告）
- 主張の状態: 新規
- メモ: webhook は Grok Bot のイベント駆動の広がりを示す予告として記録する。

### 2026-08-21: 「出荷が好き」なチームの自己定義（ドッグフーディングとパワーユーザー志向）

- 要約: @cursor_ai と @bot で働くうえで本当に好きな点は、ただ出荷（ship）することが好きだという点だと述べた。邪魔になる製品やモデルを作らないなど、あらゆる仕事にその姿勢が表れ、自分たちの仕事を強迫的にドッグフーディングし、自分たちのツールのナンバーワンのパワーユーザーになることを目指しているという。だからこそ @grok は出荷が好きな人のために作られている、という製品の位置づけも示した。同日には、第三者（@RayFernando1337）が Grok Bot を「CTO」として使い poteto-mode を活用する実践を、「Lauren Bot を CTO として雇える」という一文で共有している。
- 原文引用: "we just love shipping"
- 情報源: x-love-shipping-dogfood-direct、x-hire-lauren-bot-cto-direct
- 出所の確かさ: 高（いずれも本人の投稿を個別ページで直接確認。CTO の実践自体は第三者のもの）
- 内容の裏付け: なし（姿勢と位置づけの表明）
- 主張の状態: 新規
- メモ: 「自分が一番のパワーユーザーであること」は、彼女の検証中心の方法論の土台にある自己定義として読める。

### 2026-08-21: スキルと anti-slop の共有（cursor/plugins と外部リソース）

- 要約: 自分のスキル集の置き場所として cursor/plugins（pstack）を繰り返し案内し、pstack ガイドへのリンクも共有した。あわせて、slop を抑える独断的な TypeScript ルール集 dmmulroy/anti-slop を紹介し、それが自分の投稿の大きな着想源だったと明かした。インストールは個人用ではなくリポジトリプラグインとして行う必要がある、という製品情報も添えた。Bot Directory の紹介投稿も引用している。
- 原文引用: "was a big inspiration for my post"
- 情報源: x-pstack-guide-share-0821-direct、x-skills-in-plugins-direct、x-repo-plugin-install-direct、x-anti-slop-check-direct、x-anti-slop-inspiration-direct、x-bot-directory-intro-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認し、主要リンクの最終 URL を確認）
- 内容の裏付け: 部分的にあり（リンク先リポジトリの存在は確認。内容の評価はしていない）
- 主張の状態: 新規
- メモ: anti-slop は彼女の「匂いをルール化する」実践の外部の参照点。着想源の自己申告として記録する。

### 2026-08-22: Compile On The Road への登壇告知（ロンドンとアムステルダム）

- 要約: ロンドン（9月16日）とアムステルダム（9月22日）の Compile On The Road で登壇すると告知した。半日・対面のイベントで、builders がソフトウェアの未来を議論する場だとし、参加希望を募った。リンク先は cursor.com/compile。
- 原文引用: "for builders to discuss the future of software"
- 情報源: x-compile-on-the-road-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認し、カードの最終 URL も確認）
- 内容の裏付け: 部分的にあり（イベントページの存在はリンク先として確認。登壇の実施自体は今後の確認対象）
- 主張の状態: 新規
- メモ: 登壇歴の時系列に加わる。実施後の記録があれば月次確認で拾う。

### 2026-08-22: DM 企画の再実施と無料 Pro+ の配布、仮想化の実装情報

- 要約: DM が混乱状態であることを認めつつ、@bot コミュニティへの好意から、他のサブスクリプションを迷っている人への無料 Pro+ 配布企画を再実施すると告知し、DM を開放した（自身の2026-08-18の投稿を引用）。製品面では、Grok Bot の仮想化は @_chenglou の pretext の上に自前の virtualizer を書いたもので、非常に滑らかだと述べた。
- 原文引用: "we wrote our own virtualizer"
- 情報源: x-dm-rerun-proplus-direct、x-dms-open-again-direct、x-virtualization-pretext-direct、x-products-actually-good-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（配布の実施も実装の詳細も、本人申告のみ）
- 主張の状態: 新規
- メモ: DM 経由の個別対応を本人が担う運用は、2026-08-24 の「リクエスト対応は一人」という発言と地続き。

### 2026-08-23: 「coding is solved」への応答（問題を解くことは未解決、園芸の比喩）

- 要約: @bcherny の「Coding is solved, bugs are not yet solved」への引用応答。コードを打つ行為の意味なら解決済みだが、コードで問題を解く意味なら断じて未解決だとした。エージェントは速くコードを生成できるが、適切な制約なしでは問題を増やす。人間が意図を持って舵を取るのがエンジニアであり、英語がエンジニアリング成果のための新しいプログラミング言語になる、という見方を示した。自身は独学で、Excel マクロからコードを学んだことにも触れた。
- 原文引用: "let a thousand gardens bloom!"
- 情報源: x-coding-solved-gardens-direct
- 出所の確かさ: 高（本人の引用投稿を個別ページで直接確認）
- 内容の裏付け: なし（主張と方法論の表明）
- 主張の状態: 新規（2026-08-21 の「every team needs a gardener」と園芸の比喩でつながる）
- メモ: 「検証が律速」という彼女の核の考え方の、表現を変えた提示。大学で financial modeling をしていたという同日の短答（x-financial-modeling-college-direct）と合わせ、Excel 起点の経歴が裏側からも見える。

### 2026-08-23: routines のコスト管理の方法論（原投稿）

- 要約: Grok Bot の利用量を抑える方法を単独投稿で提示した。頻繁に走る定期ルーチンは避けること（15分間隔のルーチンは1日約100回走り、毎回トークンを消費する。1時間に1回や1日数回で十分）、bot とのチャットが長いとルーチンが高額化するので、定期的なものは新しい bot に任せてメイン bot との会話を続けること（chief of staff の例え）。彼女が繰り返し「routines についての投稿を見たか」と周囲に尋ねていたのは、この投稿のこと。
- 原文引用: "chief of staff"
- 情報源: x-routines-cost-guide-direct、x-will-improve-it-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: なし（運用の方法論と自己申告。回数の概算は計算として妥当な桁）
- 主張の状態: 新規（2026-08-24・25 の routines が高くつくという発言群は、この投稿の再提示にあたる）
- メモ: 末尾には、この投稿を自分の bot に渡して手伝ってもらうよう促す文言がある（内容の記録のみ。当方は実行していない）。

### 2026-08-23: 「poteto signal」の告知と、直後の絵文字返信の集中（観察）

- 要約: 「poteto poteto poteto」と X で唱えると、自分（または自分の bot）を呼び出せるという「poteto signal」を告知した。その直後、🥔絵文字のみの返信が数十件、数秒間隔で集中し、多くに「AIで生成」の表示があった。本人はその最中に「i immediately regret this」「bot going crazy」と投稿している。返信の書き手については、観察の範囲では断定できない。
- 原文引用: "it's the poteto signal for emergencies"
- 情報源: x-poteto-signal-direct（返信群は台帳の2026-08-23 の行に個別に記録）
- 出所の確かさ: 高（告知は本人の投稿を個別ページで直接確認。返信群は一覧と一部個別ページで確認）
- 内容の裏付け: なし（返信の投稿手段は未確認）
- 主張の状態: 新規（観察記録）
- メモ: 2026-09-01 の「返信はすべて本人が行い、bot は通知のみ」という主張との関係は、主張監査の追記22に記録した。断定はしない。

### 2026-08-24: キャリアは X に負っている（フォロワー5万人での総括）

- 要約: フォロワー5万人到達を機に、長文でキャリアを振り返った。ブログ投稿をきっかけに EmberConf へ招かれて登壇したことが転機になり、DockYard への就職と渡米につながった。Netflix も登壇経由、Facebook（React チーム）は Dan Abramov 経由で入り、今は Cursor と SpaceXAI にいる。独学で CS 専攻ではなく、FAANG の面接は辞退しかけたこと、インポスター症候群が常にあることも明かした。全文は転記せず、要旨のみ記録する。
- 原文引用: "i owe my entire career to it"
- 情報源: x-career-owed-to-x-direct
- 出所の確かさ: 高（本人の投稿を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（登壇や在籍の骨格は既存の記録と整合する。誰に誘われたか等の個別の経緯は本人申告のみ）
- 主張の状態: 新規
- メモ: 2026-08-26 の「Meta 時代は燃え尽きたと思っていた」と対になる経歴資料。キャリアは X への投稿から作られたという自己理解（2026-08-28 の発言）を、本人が最も詳しく語った一次資料。

### 2026-08-24: 重要なものは bot の VM の外に保管する（データの置き場所と、モデル効率の使い分け）

- 要約: bot の VM に重要なものを置かないよう勧めた。bot が保存するファイルの大半は使い捨て・スクラッチのはずで、保存する価値はあまりない、という見解。モデルの効率については、coordinator には大きなモデル、コードを書く作業馬には Auto や Grok の非 fast 版のような効率的なモデルを選ぶこと、既定のモデルは高くつくので Grok 4.6 などトークン効率の良いモデルを選ばせることを、複数の返信で案内した。
- 原文引用: "storing anything important out of the bot's vm"
- 情報源: x-store-outside-bot-vm-direct、x-setup-pstack-coordinator-models-direct、x-setup-pstack-token-efficient-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（設計の見解と運用案内であり、外部検証の対象ではない）
- 主張の状態: 新規（モデル使い分けは2026-08-25・26 の同種の発言に先行する）
- メモ: 永続させるものと使い捨てるものの切り分けは、私たちの保管庫設計（Drive は入口、原本は保管庫）とも響き合う論点。

### 2026-08-24: Grok Bot の多言語対応（日本語翻訳への言及）

- 要約: Grok Bot が複数言語に対応していることを告知し、翻訳のおかしい点と次に足すべき言語を募った。日本語対応を褒める投稿へは、そのために言語対応を足したので、日本語の翻訳でおかしい点があれば直す、と返した。
- 原文引用: "let me know if any of the Japanese translations are weird"
- 情報源: x-grok-bot-multilingual-direct、x-language-support-japanese-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: なし（対応状況は製品側の自己申告）
- 主張の状態: 新規（2026-08-27 の5言語追加予告に先行する。既存の対応の上に言語を足していく流れ）
- メモ: 日本語の翻訳品質に本人が直接関心を示した記録。

### 2026-08-25: モデル使い分けの具体例（計画・統括は Fable、コード記述は Grok）

- 要約: 自分の使い分けとして、計画と統括には Fable、コードを書くことには Grok を使う傾向があると述べた。別の返信では、パネルごとに異なるモデルを使う方が一般に良く、コストを気にするなら推論レベルを low や medium に下げられる、とも述べた。
- 原文引用: "i tend to use Fable for planning/orchestrating and Grok for writing code"
- 情報源: x-fable-planning-grok-coding-direct、x-panel-models-reasoning-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（使い分けは本人の自己申告）
- 主張の状態: 新規（後の2026-09-12 のモデル使い分けの記録に先行する具体例）
- メモ: Fable の実体の特定は未了（未確認事項のまま）。

### 2026-08-25: スキルが好きな理由（合成可能で、常時ロードされない）と、ルールの置き場所

- 要約: スキルを好む理由として、合成可能であることと、AGENTS.md と違って常時ロードされないため柔軟であることを挙げた。あわせて、スキルの定義がリポジトリ内にあるなら、そのパスを bot の説明に書けば bot が参照先を覚えること、個人ルールはクラウドエージェントにも適用すべきことを述べた。ガイドの「make it yours」の節（スキル変更のブラインドテスト）への案内もあった。
- 原文引用: "they're composable and not always loaded (unlike AGENTS.md)"
- 情報源: x-skills-vs-agents-md-direct、x-skills-path-bot-description-direct、x-personal-rules-cloud-agents-direct、x-make-it-yours-guide-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（pstack とガイドの実在は確認済み。設計判断そのものは本人の表明）
- 主張の状態: 新規
- メモ: 常駐させる指示と、必要なときだけ読むスキルの使い分けという、彼女の環境設計の核のひとつ。

### 2026-08-25: OpenClaw への言及と Grok Bot の位置づけ

- 要約: Grok Bot の利点を問われて、検討中だとしつつ、Mac mini で OpenClaw を動かしている場合にマシンを空けられること、複数の bot を作れること、出来の良いモバイルアプリがあること、今後も新機能を足すことを挙げた。別の返信では、Grok Bot からクラウドエージェントを起動できることも確認した。
- 原文引用: "free up a machine"
- 情報源: x-openclaw-mac-mini-direct、x-bot-spins-cloud-agents-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（OpenClaw の実在は当方が2026-10-31に一次情報で確認済み。優位性の主張は本人の見解）
- 主張の状態: 新規
- メモ: パーソナルAIエージェントのカテゴリで、彼女自身が競合として OpenClaw を名指しした一次資料。

### 2026-08-25: 学び方（エージェントに教えさせるスキル、1つのものを千回）と StyleX

- 要約: 今もコードは読み、エージェントに物事を教えさせる。そのためのスキル（teach）を作ったと述べた。学び方の形としては、自分の知識のフロンティアにある全てについて、エージェントに教えさせ・テストさせる方法を挙げ、「1つのものを千回作る」という助言もした。技術面では、Cursor と Grok Bot は 100% StyleX になり、エージェントには制約が必要で型安全性が効くと述べた（StyleX には Rust コンパイラが必要という言及もあり）。
- 原文引用: "build one thing a thousand times"
- 情報源: x-teach-skill-direct、x-learn-knowledge-frontier-direct、x-build-one-thing-thousand-times-direct、x-stylex-100-percent-direct、x-stylex-rust-compiler-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（teach スキルの実在は pstack 側で確認できる。StyleX 化の割合は内部実装の自己申告）
- 主張の状態: 新規。「今もコードは読む」は翌2026-08-26 の同内容の発言に先行する。「千回」は2026-08-26 の千回の反復の議論に先行する
- メモ: 学習をスキルの形に外部化する点が、失敗モードのスキル化と同系統。

### 2026-08-26: Meta 時代は燃え尽きたと思っていた（経歴と心境）

- 要約: 「how is poteto?」と聞かれての回答。Meta 在籍時は燃え尽きたと思い、プログラマーに向いていないのではないかと考えていた。辞めて1日12時間以上サイドプロジェクトに取り組んで、自分はプログラミングと作ることが好きなのだと分かった。Cursor と SpaceXAI での仕事は楽しく、IC 駆動で、重要だと思うことを誰にも正当化せずにでき、評価されていると感じる、と述べる。
- 原文引用: "i thought i was burnt out, and that i wasn't cut out to be a programmer anymore"
- 情報源: x-meta-burnout-leaving-direct
- 出所の確かさ: 高（本人の返信を個別ページで直接確認）
- 内容の裏付け: なし（経歴と心境の自己申告）
- 主張の状態: 新規
- メモ: 2026-08-27 の助言（仕事で学ぶ時間は失われた、side projects で学ぶ）と体験的に地続きである。

### 2026-08-26: コードを読み続け、エージェントに観察させる（Dune の設計と千回の反復）

- 要約: 今もコードは読む。エージェントがランドしたものとチームのマージをレビューし、コードの匂いを観察して、問題はリファクタで消すか lint で防ぐ。エージェントには24時間、静かにコードベースを観察・改善させ続ける。Grok Bot のクライアントフレームワーク Dune の設計原則は、最初のプロトタイプと Cursor のコードベースの反省から導き、/technical-writing を用いた readme 駆動設計で作った。別返信では、熟達には千回の反復が要ること、エージェント時代にも「何を頼むべきか」を知るための理解には大きな alpha があること、「正しい言葉を知ることが全てを分ける。私たちは呪文の詠唱者になった」という見方を示した。
- 原文引用: "we are spellcasters now"
- 情報源: x-still-read-code-dune-direct、x-mastery-thousand-times-direct、x-spellcasters-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（Dune や /technical-writing の実在は pstack 側で確認できる。運用の実態は自己申告）
- 主張の状態: 新規（「今もコードは読む」は2026-08-28 の発言と同内容で、あちらからは「再確認」に当たる）
- メモ: 検証と仕組みで直すという核の考え方が、コードレビューとフレームワーク設計の両面に出ている。

### 2026-08-26: 製品と運用の告知（ディープリンク、bot の監視と通知、ブログ改装を bot に）

- 要約: Grok Bot デスクトップ版のディープリンクを出荷した（モバイルは近日）。自分の bot は面白いものがあれば監視して通知してくる、と述べ、長年放置したブログ no.lol の全面改装のアイデアを公募し「@bot に作らせる」と宣言した。pstack の宣伝文句としては「try pstack! it's like hiring me but it's free:)」と表現した。
- 原文引用: "my bots watch and notify me when there's something interesting"
- 情報源: x-deeplinks-shipped-direct、x-bots-watch-notify-direct、x-blog-makeover-by-bot-direct、x-try-pstack-hiring-me-direct
- 出所の確かさ: 高（いずれも本人の投稿・返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（no.lol の実在は確認済み。改装の実施状況は未確認）
- 主張の状態: 新規
- メモ: 「返信は本人が書き、bot は通知だけ」（2026-09-01）と同系統の bot の役割分担。

### 2026-08-27: 規模の自己申告に訂正と追加（1000PR は月単位、トークンは1日平均約15B）

- 要約: 「1日に1000PRか」という問いへの返信で「not a day, a month!」と訂正し、トークン消費は「1日平均約15B（150億）」と自己申告した。同日の別の投稿では、所属チームが「1日あたり数百の PR をランドしている」とも述べた。いずれも自己申告であり、独立した測定はない。
- 原文引用: "i probably average about 15b tokens / day"
- 情報源: x-15b-tokens-per-day-direct、x-bot-smoothest-app-direct
- 出所の確かさ: 高（本人の返信・投稿を個別ページで直接確認）
- 内容の裏付け: なし（本人の自己申告のみ）
- 主張の状態: 新規（PR 件数の単位感覚が月間であることが、従来の月間系の自己申告と整合する形で明確になった）
- メモ: 主張の監査は docs/claims-audit.md の追記18を参照。

### 2026-08-27: 学習・熟達の助言と、Cursor と @bot の使い分け

- 要約: エージェント時代には仕事で学ぶ時間が失われるため、side projects で深く理解し、興味のあるソフトを再現すること、エージェントを使う場合も hello world から段階的に進めることを勧めた。熟達については「コードは無くならない。無くなるのはタイプ入力だけだ」と述べた。使い分けでは、大規模プロジェクトは Cursor で数百の subagent を管理し、@bot では小〜中規模のタスクを行うとした。/lauren-mode（/poteto-mode の内部名）をリポジトリにインストールしてクラウドエージェントに使わせる運用、インフラ作業の検証の難しさと TLA+ への言及、Cursor チームの運用方針（「PR を開け、PRD ではない」）も同日に語った。
- 原文引用: "code is not going away, it's just the typing that is solved"
- 情報源: x-agent-era-learning-direct、x-mastery-steer-code-direct、x-big-projects-cursor-direct、x-lauren-mode-installed-direct、x-verify-infra-tla-direct、x-cursor-team-pr-not-prd-direct
- 出所の確かさ: 高（いずれも本人の返信を個別ページで直接確認）
- 内容の裏付け: 部分的にあり（/poteto-mode の実在は cursor/plugins で確認済み。運用の実態は自己申告）
- 主張の状態: 新規（学習観は2026-08-28 の AMA と同系統で、あちらからは「再確認」に当たる）

### 2026-08-28: Grok Bot のコードベースでもコメントを禁止していると返信

- 要約: Jamon Holmgren の「エージェントのコメントを禁止せよ。バグが減る」という投稿への返信。「うちも Grok Bot のコードベースではコメントを禁止している。そのためのスキルも作った。エージェントはコメントを、回避策や絆創膏を正当化して核の問題に対処しないために使いがちだ。やがてハックの上にハックが積み上がる」と述べ、pstack の no-comments スキル（cursor/plugins）へリンクした。
- 原文引用: "yup, we ban comments in the grok bot codebase too. also made a skill for it."
- 情報源: x-comments-ban-user-copy
- 出所の確かさ: 高（本人の返信。ユーザー提供の写しで、表示日時 2026-08-28 10:38 が status ID の復元日時と完全一致）
- 内容の裏付け: 部分的にあり（no-comments スキルの実在は cursor/plugins で 2026-10-30 に確認した。Grok Bot のコードベースで実際に禁止が運用されているかは本人の自己申告）
- 主張の状態: 新規
- メモ: 第三者解説が「コメント禁止」として伝えていた内容の原文が、一次資料で確認できた。

### 2026-08-28: キャリア AMA で助言を連投し、botvillage を公開

- 要約: 若手エンジニア向けに AMA を開き、多数の助言を返信した。核は ownership（利用者の体験から逆算し全体に責任を持つ。AI 時代には agent の「meat proxy」になることへの警告）、反復と苦労による専門性の形成（同じものを何度も作る、harness を千回作る）、基礎の広さと「何を頼むべきか知る」ことの重要性で、就職・採用（インターン中心）への見解も含む。仕事面では、今もコードは読むが agent に全コミットを走査させて匂いを lint ルール化し、ガードレールを積めば PR はほぼ自動マージできるという運用、リファクタ用 swarm のスキルを語った。Cursor 入社前、orchestrator の試作（noodle）を6回書き直した経歴も明かした。同日、bot の活動を可視化する島（botvillage）と /Make Bot UI スキルを公開し、Android アプリの事前登録も告知した。
- 原文引用: なし（要旨のみ）
- 情報源: x-career-ama-offer-direct、x-ownership-mindset-direct、x-still-read-the-code-direct、x-swarm-refactoring-direct、x-noodle-six-rewrites-direct、x-botvillage-island-direct、x-make-bot-ui-skill-direct、x-android-preregister-direct ほか同日の返信群
- 出所の確かさ: 高（本人の投稿・返信を直接確認）
- 内容の裏付け: noodle リポジトリの実在はリンク先で確認。助言と運用の記述は本人の意見・自己申告で、第三者の測定はない
- 主張の状態: 新規（キャリア観・教育観のまとまった表明）／再確認（是正の仕組み化、反復による熟達は2026-08-26の投稿とも同系統）
- メモ: AMA の起点投稿から同日中に多数の返信が連なった。コメント禁止の返信については、ユーザー提供の写しで既に単独項目がある（この日の前項目）ためここでは触れない。botvillage のプロンプト本文は指示文の形を含むため、主題のみを記録し逐語的には扱っていない

### 2026-08-29: Dr Eggbot v0.1.0 を公開し、検証スキルの具体策を示す

- 要約: bot を作る bot「Dr Eggbot（v0.1.0）」を発表した（コーディング用 bot は pstack を使い、非コーディング用も同様の厳密さで作る）。同日、困りごとを教えてくれれば Dr Eggbot に bot を作らせるという呼びかけ、検証スキルの実例リポジトリの提示、/create-verification-skill の実行と /maintain-verification-skill の毎日の実行の推奨、/setup-pstack でのモデル選択、pstack の全スキルへの disable-model-invocation: true の付与など、pstack 運用の具体策を相次いで示した。PR 運用については、agentic review で大半の PR が自動レビュー・承認され、重要な領域のみ人間が見るという体制を明かした。Grok Bot の仮想クレジットカード（全リクエストを本人が承認）の @bot 投稿を引用して広め、自分のマシンで cloud agent を worker として動かす使い方（iOS シミュレータでの検証）も紹介した。個別の利用者向けに作った bot のカードも多数配っている。
- 原文引用: なし（要旨のみ）
- 情報源: x-dr-eggbot-v010-direct、x-dr-eggbot-offer-direct、x-verification-skill-example-direct、x-create-verification-reminder-direct、x-maintain-skill-regularly-direct、x-setup-pstack-guide-card-direct、x-disable-model-invocation-direct、x-agentic-review-direct、x-virtual-credit-card-direct、x-cloud-agents-own-machines-direct ほか同日の投稿・返信群
- 出所の確かさ: 高（本人の投稿・返信を直接確認）
- 内容の裏付け: verification-skill-example と cursor/plugins の実在はリンク先で確認。Dr Eggbot の記載リンク（短縮形）は現在開けないが、完全な URL は同日のカードで確認できた。agentic review の運用実態は本人の自己申告
- 主張の状態: 新規（Dr Eggbot の公開、agentic review の体制）／再確認（検証スキルの生成と鮮度維持）
- メモ: 彼女が個別に作って配る bot の多さが、この日の返信の大半を占める

### 2026-08-30: X プラグインと Linux 版の復活、agent と bot の区別を表明

- 要約: Grok Bot の X プラグインの追加を案内し、自身を「X2（彼女の X マネージャー）」と称する引用投稿を行った。同日、Grok Bot for Linux の復活を発表し、密かに戻したとも返信した。返信では、コーディング agent は一過性のツールであり、bot は identity と自分のコンピューターを持つ恒常的なチームメイトだという区別と、コーディネーターには高い推論を、コードを書く subagent には高速で効率的なものを使うという使い分けを表明した。bot 削除時にテンプレートを削除しない変更とテンプレート管理 UI の追加予定、webhook サポート、Android アプリの近日公開予告、Excel がコーディングを教えてくれたという経歴への言及もあった。
- 原文引用: なし（ブラウザ報告が要旨中心のため未取得）
- 情報源: x-x-plugin-announce-direct、x-x2-manager-direct、x-grokbot-linux-back-direct、x-agents-tools-bots-teammates-direct、x-coordinator-reasoning-split-direct、x-template-deletion-fix-direct、x-android-coming-soon-direct、x-webhook-support-direct、x-excel-taught-coding-direct ほか同日の返信群
- 出所の確かさ: 高（本人の投稿・返信を直接確認）
- 内容の裏付け: X プラグインと Linux 版のダウンロードページの実在はリンク先で確認した。agent と bot の区別と推論の使い分けは本人の方法論の表明（意見）で、裏付けの対象ではない
- 主張の状態: 新規（agent と bot の区別は、後のガイド Part 1／Part 2 の coordinator 論に連なる初期の表明）
- メモ: 「X2」の実体（X 運用を担う bot／エージェントの名称か、愛称か）は未確認で、oq-019 として追う

### 2026-08-31: 「最良のメモリは不要になったメモリ」と、月間 2,000 PR の理由を説明

- 要約: メモリについての返信で、最良のメモリはコードベース自体がそれを反映していて不要になったものであり、「常に新しいパッケージを使う」というメモリがあるなら、旧 API の新規利用を禁止する lint ルールを入れ、移行を完了させて新しい方法だけを残す方がよいと述べた。PR 数については、1日1000件というのは小さなコミットを main へ直接マージする場合や小規模プロジェクトの場合だろうとし、今月 2,000 件の PR を出荷できた理由は、高確信で出荷できるよう Grok Bot のコードベースを設計したためだと説明した。ガイドを執筆中であることも明かした（翌9月1日に Part 1 を公開）。
- 原文引用: なし（ブラウザ報告が要旨中心のため未取得）
- 情報源: x-best-memory-lint-direct、x-1000-pr-a-day-direct、x-2000-prs-guide-teaser-direct、x-unreleased-build-direct、x-in-the-loop-design-direct ほか同日の返信群
- 出所の確かさ: 高（本人の返信を直接確認）
- 内容の裏付け: PR 件数（今月 2,000 件）は本人の自己申告のみで、独立した測定はない。ガイド Part 2 の「8月末時点で 2,462 件」という精密な自己申告との関係（累計か月間か）は本人が明示していない
- 主張の状態: 再確認（是正を仕組みで消すという持論の具体化。2026-08-17 の是正階層と同系統）／新規（2,000 PR の理由付け）
- メモ: 設計の段階では自分がもう少しループに入るという返信（x-in-the-loop-design-direct）もあり、全面委任ではなく段階に応じた関与の調整がうかがえる

### 2026-09-01: pstack ガイド Part 1 を X 長文で公開（検証は基幹インフラ、Grok Bot の gardener）

- 要約: X 長文記事「The Complete Guide to pstack, Part 1 – Verification is all you need」の全文を、第三者アーカイブ経由で精読した。pstack を「月に2,000件の PR を本番へ送る」ための自分のスキル集と位置づけ、検証スキルを「基幹インフラ（critical infrastructure）」と呼ぶ。Grok Bot には約2か月前から関わり、自らをその gardener and maintainer と称し、チームが1日に数百件の PR を land するコードベースの品質維持を担うと述べる。設計思想として、Feature Map を「materialized memory（具体化された記憶）」とし、コードベースこそが究極の記憶だという考え方、ボットは作業者ではなく cloud agent を spawn する coordinator として扱う運用（ボット自身の文脈ウィンドウを汚さないため）を明示している。
- 原文引用: "ship 2,000 PRs a month to production" / "Being Grok @Bot's gardener and maintainer"
- 情報源: archive-codenewsletter-pstack-guide-1
- 出所の確かさ: 高（本人の文章の全文。ただし保存主体は第三者アーカイブで、X 原文との照合はできていない）
- 内容の裏付け: なし（PR 件数やチームの land 数は本人の自己申告）
- 主張の状態: 新規
- 設計思想（ガイド全10章の精読による裏付け）: 付随するガイド文書（cursor/plugins の pstack/docs/guide/、全10章＋索引）を精読した。設計の中核は次のとおり。(1) /poteto-mode は目標と完了条件を受けて23種のプレイブックへ振り分けるルーターで、手順の列挙ではなく目標と「pass/fail できる完了条件」を渡すのが使い方。(2) 24件の原則スキルが判断の語彙になり、原則名の一言で作業を操舵する。(3) 検証が中心で、「コンパイルできた」は証拠ではない（原則 Prove It Works）。数値は /benchmark-checklist の7問で吟味し（原則 Explain the Number）、プロジェクトには検証スキルと形式的検証スキル（順序問題には TLA+ が既定）を生成して基盤として維持する。「失敗するのを見たことのない検査は何も証明しない」。(4) 夜間の自律実行は信頼を先に稼ぐことが前提で、完了条件・作業分離（worktree／cloud）・決定ログが契約になり、朝の監査では別モデル系統のレビュアーが記録を読む。coordinator はコードを書かず、変更の判定者は作成者と分ける。(5) 同じ失敗の是正は /correct で「アーキテクチャで不可能にする→型・lint・CI で止める→テスト→文書・ルール」の順に環境側へ埋め込み、人間のレビューはその一覧に入らない。
- メモ: 投稿日は status ID から復元した 2026-09-01（JST）。Part 2 の status ID（2097732320606507506、2026-09-10 JST）も判明しているが、全文は未取得。2,000 件という表記は oq-001（数字の使い分け）の実例になる。ガイド文書の内容は Part 1／Part 2 の投稿と対になる本人の著述として、この項目に集約した。

### 2026-09-01: ガイド公開日の返信群で運用の実像を詳述（返信は本人が行い、計画は恒久保存しない）

- 要約: ガイド Part 1 の公開（別項）と同日の返信群で、運用の実像が具体化した。返信はすべて本人が行い、bot は通知のみだという。コーディングの大半は bot が spawn する Cursor cloud agent で行い、bot はオーケストレーション専任で、その文脈ウィンドウを清潔に保つ。feature map は /maintain-verification-skill による自動化と、PR に伴って agent が更新することで鮮度を保つ。計画については、大きく長期・段階的に着手するものだけ docs/plan にコミットし、恒久保存は陳腐化して文脈を汚すため否定的だとした。計画とブレインストーミングは、詳細な事前仕様ではなくコードスケッチによるプロトタイプで進める。保守できるならモノレポを支持する。コントリビューショングラフは自分たちのモノレポの通算図で、自分より多い2人は創業者と初期からの founding engineer だと説明した。製品面では、Microsoft プラグイン3件と Google／Slack プラグインの出荷、Linux 版への AppImage／rpm の追加が案内された。
- 原文引用: なし（ブラウザ報告が要旨中心のため未取得）
- 情報源: x-replies-are-mine-direct、x-bots-orchestrate-direct、x-one-coordinator-many-agents-direct、x-cloud-agents-clean-context-direct、x-feature-map-automation-direct、x-maintain-verification-skill-direct、x-plan-storage-stance-direct、x-prototype-planning-direct、x-monorepo-support-direct、x-contribution-graph-monorepo-direct、x-contributors-chart-direct、x-google-slack-plugins-shipped-direct、x-ms-plugins-announce-direct ほか同日の投稿・返信群
- 出所の確かさ: 高（本人の投稿・返信を直接確認）
- 内容の裏付け: プラグイン各ページの実在はリンク先で確認した。運用と方法論は本人の表明（意見・自己申告）で、第三者の測定はない
- 主張の状態: 再確認（coordinator 体制、検証スキルの鮮度維持）／新規（計画の保存方針、プロトタイプ先行の計画法）
- メモ: 「返信はすべて本人が行う」という表明は、彼女の X 上の大量の返信が自動化されていないという自己申告として記録する（検証不能、本人申告のみ）

### 2026-09-02: Dr Eggbot v0.2.0 と tinkabot の公開（作る bot と、直し続ける仕組み）

- 要約: 自作の bot 2件を同じ日に公開・更新した。Dr Eggbot v0.2.0 では、routines のヘルスチェック（未使用・高コストな routines の検出。週次が既定）と、最近のチャットの摩擦（訂正、誤解、「そういう意味ではない」）を日次で拾って skills、bots、routines の改善提案を行う routine が加わった。もう1件の tinkabot (v0.1.0) は、API を見て MCP や skills を作り、プラグインとして提出できる形に包む bot で、彼女自身が「Dr Eggbot は bot を作り、tinkabot はプラグインを作る」と役割を区別している。同日、/poteto-mode で skill を更新・eval し hillclimb もできるという、スキル改善の具体的な回し方も助言している。
- 情報源: x-dr-eggbot-v020-direct、x-tinkabot-v010-direct、x-eggbot-tinkabot-roles-direct、x-poteto-mode-eval-hillclimb-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-31 に直接確認。両 bot のカード遷移先も実際に開いて確認した）
- 内容の裏付け: なし（機能の実態は本人の告知・説明に基づく。bot のページ自体の実在は確認できた）
- 主張の状態: 新規（ヘルスチェックと摩擦収集による継続改善の仕組みの製品化）
- メモ: 翌9月3日には、v0.2.0 の新しい routines がテンプレートに含まれていなかったというバグを、原因の明示つきで公表し修正した（台帳に記録）。失敗を隠さず原因ごと直す進め方の観察例である。

### 2026-09-05: バグ報告の仕組み（合言葉つきフィードバックとトリアージ用エージェント）

- 要約: Grok Bot のバグ報告をアプリ内 Send Feedback で募集し、特定の合言葉を書けば自分の bot 群が調査すると告知した。あわせて、メンション監視型のトリアージ用クラウドエージェントの仕様を提示した。Slack チャンネルで自分の名前へのメンションを監視し、各メンションでトリアージ用のクラウドエージェントを起動して、調査、再現確認、main で直っているかの報告までを行わせるという設計である。同日、チームの全 bot を作るのに使っている Dr Eggbot の推奨も行っている（全 bot のヘルスチェックを予定し、高品質な bot を作る）。
- 情報源: x-bug-report-call-direct、x-triage-cloud-agent-spec-direct、x-dr-eggbot-roster-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認。Dr Eggbot カードの遷移先も実際に開いて確認した）
- 内容の裏付け: なし（運用の実態は本人の自己申告）
- 主張の状態: 新規（フィードバック収集と自動トリアージの具体的な仕組みの提示）
- メモ: 合言葉の転記は避け、仕組みの骨格だけを記録した（取得の共通規約の安全側の扱いに従う）。このトリアージ設計は、後に固定投稿の講演やガイドで展開される「問題を環境側で拾う」考え方と同型である。

### 2026-09-09: pstack 0.15.0 の公開と「最後の人間のスキルは文章力」という表明

- 要約: pstack 0.15.0 を公開した。主な変更は、セッションに読み込まれる skill 数に応じてトークン使用量を3〜11%削減したこと、迷走した文体ノイズ（セミコロンや em ダッシュ、mannered prose）を大量に除去したこと（手法は Anthropic のガイドに依る旨を同日に共有した）、新原則を2件追加したこと（前提を攻撃すること、実装ではなく振る舞いをテストすること）である。同日、10年間コードの書き方を学んできたが最終的に必要だったのは英語の作文力だった、機械は指示どおりに何でもするので残るのは明確な考えを言葉にできるかどうかだ、という意見を投稿し、文章力と思考の明晰さが最後の人間のスキルであり磨くべきだとも述べた。文章を書くことだけは agent に手放さないとも表明している。
- 情報源: x-pstack-0150-announcement-direct、x-english-composition-post-direct、x-writing-last-skill-direct、x-fable-guide-share-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認。Anthropic ガイドの共有カードの遷移先も実際に開いて確認した）
- 内容の裏付け: なし（削減幅などの数値は本人の自己申告。意見表明については裏付けの対象ではない）
- 主張の状態: 新規（0.15.0 の変更内容と、文章力を最後のスキルとする立場の明示）
- メモ: 同日のスレッドでは、pstack は自動で更新されること（再インストール不要）も繰り返し説明している。9月12日の返信は、この 0.15.0 告知を引用して「今も Fable をメイン coordinator に使っている」と述べたもの。

### 2026-09-10: pstack ガイド Part 2 を X 長文で公開（自分より賢い相手を監督する技術）

- 要約: 「The Complete Guide to pstack Pt. 2」を公開した。Part 1 の検証の土台の上に、「何を作るかをどう決めるか」を扱う。中心概念は「自分より賢い相手を監督する技術」で、失敗モードを（1）意図の指定不足、（2）コンテキストの不足と整理し、エージェントの使い方は「質の高いコンテキストでコンテキストウィンドウをどれだけ準備できるか」に帰着すると述べる。技法として、エージェントに自分の言葉で問題を言い直させる間接プロンプト、/teach・/how・/why によるメンタルモデル構築、過去の会話を再利用する /recall、README 駆動開発と Diátaxis に基づく /technical-writing（Dune の文書のために作った）、プロトタイピングによる計画、/architect の設計ループ（土台固め→並列候補と相互審査→スケッチに沿った実装→設計が誤りなら破棄）を展開する。抽象的な計画は「進歩の錯覚」だとして退ける。冒頭で、8月末時点で 2,462 件の PR を本番に出したと記している（oq-001 の精密値）。
- 原文引用: "Using agents well comes down to how well you're able to prime the agent's context window with high quality context." / "Prototyping is planning, but with code."
- 情報源: x-pstack-guide-2-user-copy
- 出所の確かさ: 高（本人の文章。ユーザー提供の写しで、スクリーンショットの表示日時が status ID の復元日時と一致し、記事全体をカバーすることを確認。精読は節ごとの読み取りによる）
- 内容の裏付け: なし（2,462 件などの数字は本人の自己申告）
- 主張の状態: 新規
- メモ: Part 3 への予告で締められている。本文は「3つの具体例」と述べるが実際は Example 1〜4 の4件が列挙されている（本人の文章内の数の不一致として記録）。2026-09-01 の項目のメモにあった「Part 2 の全文は未取得」は、この取得で解消した。 第10チャンクで原投稿そのもの（status 2097732320606507506、表示 2026-09-10 02:02 JST、記事 URL https://x.com/poteto/article/2097732320606507506）も X で直接確認した。

### 2026-09-11: Cursor Projects の公開への反応と全面 Project 化の運用

- 要約: Cursor の新機能 Projects の公開日に、公式の紹介投稿を引用して「it's here!」と投稿し、Projects をしばらく使って数千件の PR を出荷したこと、pstack との併用で coordinator が数百〜数千の agent を統括して cloud で並列化できること、配管なしに個人の software factory（彼女の比喩では Michelin kitchen）を作れることを述べた。同日に「clean up your sidebar!」と題して、Projects をチャットの特別なフォルダと考えるヒント（coordinator agent が project 内の agent を監督し、既存チャットをドラッグして入れられる）も投稿し、自分のチャットは通常チャットが0件で全部 Project だと明かした。モデル構成については、Fable をメイン coordinator とし Grok subagents を workhorse として多く使う傾向を改めて述べた。
- 情報源: x-projects-launch-quote-direct、x-clean-up-sidebar-direct、x-most-beautiful-sidebar-direct、x-fable-coordinator-workhorse-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（PR 件数や agent 数は本人の自己申告。Projects の機能自体は Cursor 公式の紹介投稿が存在する）
- 主張の状態: 新規（Projects 併用の規模感の表明）。モデル構成は9月12日の表明とあわせて再確認として扱う
- メモ: 同日の返信群には、目的別に Project を分ける運用、ADR は agent のノイズになるのでリポジトリに置かないという判断、自分のプロジェクトの一部は自ら PR をマージし land 後にレビューするという運用も含まれる（台帳に記録）。

### 2026-09-12: pstack の質問募集と集中回答（起源は noodle、evals の定期実施）

- 要約: 「what questions do you have about pstack?」と質問を募集し（返信133件）、同日から翌日にかけて多数の質問に回答した。主な回答は、pstack の原則は Cursor 入社前のサイドプロジェクト noodle に由来し、過度に具体的でない durable な skills で第一原理から自分の考え方を教えたかったこと。skills の evals は定期的に回していること。poteto-mode には pstack 自体を改善する eval playbook があること。モデル構成は Fable を project coordinator に置き、Grok の subagents を監督させること。Project は目的別に1つずつ分けること（Grok Bot の性能改善用、React 19.3 アップグレード用など）。予算があればエージェントに Grok Bot の PR を自らマージさせるほど pstack を信頼していること。
- 原文引用: "i run evals on the skills periodically!" / "i like to use fable as my project coordinator though, while it supervises my grok subagents"
- 情報源: x-pstack-questions-post-direct、x-pstack-origin-noodle-direct、x-skill-evals-periodically-direct、x-fable-coordinator-grok-subagents-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認。質問募集投稿のカード遷移先 https://x.ai/bot/plugin/9717366 と、noodle の GitHub リポジトリの実在も確認した）
- 内容の裏付け: なし（運用は本人の自己申告。noodle リポジトリの実在は独立に確認できたが、原則の由来そのものは本人の説明のみ）
- 主張の状態: 新規（evals の定期実施と pstack の起源が一次発言で判明。モデル構成は同日の Evals Q&A と同型の表明で、そちらは再確認として扱う）
- メモ: この募集への回答は9月13日分にも続く（pstack の使い方3点、トークン消費の定量化、fork の位置づけなど。台帳に記録）。回答の全件は台帳に記録し、ここには主張として意味の大きいものを集約した。

### 2026-09-12: pstack についての質問に回答（モデル選択と eval の実践）

- 要約: 本人の募集投稿「what questions do you have about pstack?」への Richard Berry の3問（優先するワークフローは何か、Composer と Grok はどんな作業に向くか、pstack をどう改善しているか）に回答した。(1) 厳密さが要るものには何でも使い、小さいタスクでは省略できる。(2) Composer は自明で単純なタスク、Grok はそれ以外全般、Fable は最も難しいタスクに勧める。(3) 「evals を回している。poteto-mode の eval プレイブックを見よ」。
- 原文引用: "composer probably for trivial/straightforward tasks, grok for everything else, and fable for hardest tasks is what i'd suggest" / "i run evals! see poteto-mode eval playbook"
- 情報源: x-evals-qa-user-copy
- 出所の確かさ: 高（本人の返信。ユーザー提供の写しで、質問側の投稿も含めてスクリーンショットで確認）
- 内容の裏付け: なし（本人の実践の自己申告。eval プレイブックの実在は cursor/plugins の構造実測と整合する）
- 主張の状態: 新規（モデル選択の実務が一次資料で判明した）
- メモ: 第三者の一覧で「Evals（2026-09-12）」とされていた投稿の原文。Fable はモデルの呼称とみられるが、どのモデルのことかは本文では特定できない。

### 2026-09-13: Grok Bot Galaxy の事前告知（3日間で会社を構築するライブ配信）

- 要約: 翌週に Matt Palmer、Roshan Sadanani とともに、Grok Bot のみを使って新しい会社を3日間で構築するライブ配信（Grok Bot Galaxy）を行うと告知した。失敗すれば pizza にされるという冗談と、Cursor Compile カンファレンス（London／Amsterdam）を欠席し、代わりに自分の講演の拡張版を録画して無料で公開する予定であることも記している。9月15日の彼女の投稿（申込約7万件の報告）がこの告知を引用していたものである（第9チャンクで確認）。
- 情報源: x-galaxy-announcement-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認。カード遷移先 https://x.ai/galaxy の実在も確認した）
- 内容の裏付け: イベントの実施自体は Luma 公式ページと公式リプレイで裏付けあり
- 主張の状態: 新規（Galaxy 参加の本人の事前表明）
- メモ: 原文の全文引用は取得した要旨の範囲に留め、ここでは転記しない。Compile 講演の拡張版を録画して公開する予定は、後の固定投稿の講演（2026-09-22）として実現したものと整合する。

### 2026-09-15: Grok Bot Galaxy（3日間のライブ配信）にスタジオ共同ホストとして参加

- 要約: オンラインイベント Grok Bot Galaxy（2026-09-15〜17）に、Matt Palmer、Roshan Sadanani とともにスタジオホストとして参加した（Luma 公式イベントページに3名の名前が明記）。部門別セッションの合間にスタジオから進行を担い、自分の画面を共有しながら Dr. Eggbot に並行作業を spawn させる様子も書き起こしに残っている。なお「Grok Bot for Engineering」セッションの登壇者は彼女ではなく Lingxi であり、本イベントに「2,500件の PR」の講演は含まれていない（書き起こし集成に "2,500" の言及なし）。
- 原文引用: "So yeah we showing Lauren's screen for right now"（スタジオ区間。書き起こし集成経由）
- 情報源: galaxy-luma-event、galaxy-session-book、galaxy-replays
- 出所の確かさ: 参加自体は高（イベント公式ページ）。発言の引用は中（第三者の書き起こし集成経由で、公式リプレイの音声との照合は未了）
- 内容の裏付け: 参加については Luma 公式ページとセッションブック表紙の2系統で一致
- 主張の状態: 新規
- メモ: セッションブックは Yash Kavaiya による非公式の集成（表紙に "not an official xAI publication" と明記）。彼女の発言の原文確認は公式リプレイ（galaxy-replays）側で行う。X 調査（第9チャンク）で配信期間中の彼女自身の投稿も確認した：初日に「going live in about an hour!」と Luma カード付きで告知し、配信の申込が約7万件になったと報告してアイデアを募集した。2日目には「WE ARE PIVOTING」と Day 2 の配信カードを投稿し、最終日には新規アカウント向けの期間限定キャンペーンとゲームのローンチを告知した（情報源: galaxy-replays、galaxy-luma-event。台帳に記録）。

### 2026-09-15〜17: Galaxy スタジオでの彼女の発言（リプレイ書き起こしで確認）

- 要約: 公式リプレイ3本の書き起こしから、彼女の発言と特定できた区間（文脈上の根拠が強い24区間）で内容を確認した。主なものは次のとおり。(1) Day2 の単独デモ：ローカルエージェントにゲーム内容を「自分の言葉で言い直させて」理解を確認する進め方、ELO の設計、pstack の architect スキル（複数モデルに計画を競わせる）の解説と、プロトタイプでは architect を飛ばして速く作る判断。(2) Day1 の画面ウォークスルー：Slack の PR レビューチャンネルと pstack を使う Cursor Automation（正確さ・リスク・不足テストの確認）、検証スキルの2部構成（決定論的にアプリを操作する CLI と Feature Map）。(3) Day3：factory の自動マージを語り、コードを一切見ずに poteto-mode と pstack で進めたと述べた。(4) Day3：音声指示で、ユーザーフィードバックのトリアージ→再現→Notion 起票の factory ワークフローを構築・実演した。(5) Day2：Comment Sicko の説明（エージェントがコメントを回避策の正当化に使う問題への対処）。(6) Day2 の締め：Dr Eggbot に全ボットの会話をレビューさせてボトルネック（人間のマージ待ち等）を洗う運用と、「まだループの中にいるが autopilot 化したい」という考え。
- 情報源: galaxy-replays、galaxy-transcripts-vault
- 出所の確かさ: 中〜高（公式リプレイの書き起こしに基づく。2026-10-31 に音声による話者照合を実施：confirmed 24区間のうち18区間が彼女の声と整合し、反証は0件。残り6区間は判定不能（自己紹介ラウンドで彼女の発話が数秒のみ、混在が解けないもの等）で、反証ではない。この項目で取り上げた主な区間はいずれも音声照合で整合した。限界：照合は区間単位の自動判定であり、彼女と Matt Palmer の声は近く、混在区間では判定が不安定）
- 内容の裏付け: なし（実演と本人の説明に基づく。ただし「自分の言葉で言い直させる」「検証スキル」「自動マージ」の各主張は、本人の投稿・講演など他の一次資料と同型であり、主張の状態は再確認としても扱う）
- 主張の状態: 新規（Galaxy の場での具体的な実演内容）＋再確認（方法論の中核の表明として）
- メモ: 彼女の発言区間38件（confirmed 24件・probable 14件、合計6,151秒）を切り出して動画化し、全編音声と書き起こしとともに保管庫（Hugging Face の私的データセット muse-ksk/muse-vault の lauren-tan/galaxy/ 配下）へ収容済み。台帳は data/vault-manifest.jsonl。probable 区間（ホスト3人の掛け合い）はこの項目の根拠には使っておらず、音声照合でも probable 14件は consistent 0件・inconsistent 11件・判定不能3件で、当初の位置づけと整合した。区間の境界は推定値である。話者照合の詳細は保管庫ではなく作業領域の speaker-verification.md／.jsonl に記録（手法：話者埋め込みによる3話者の最近傍分類。キャリブレーションでは彼女の確実な発話で割合0.84〜0.98、他話者のみの範囲で0.00〜0.01）。

### 2026-09-15: unslop の自動呼び出し無効化の理由（トークン効率のための設計判断）

- 要約: pstack のスキル unslop が disable-model-invocation: true（自動呼び出し無効）である理由を尋ねられ、pstack を既定で読み込ませないことでトークン効率を上げる狙いだったと答えた。あわせて、unslop だけは常時有効化してもよいかもしれないと述べた。全スキルが自動呼び出し無効を既定とする設計（ガイドで確認済み）の背景にある、コストと文脈消費への配慮が本人の言葉で示された例である。
- 原文引用: "make pstack more token efficient"
- 情報源: x-unslop-invocation-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（設計意図の自己申告。スキルの frontmatter の実在は公開リポジトリで確認済みの設計と整合する）
- 主張の状態: 新規（スキル設計の意図の表明）

### 2026-09-20: Bend への強気（自己検証できるコードベースと「コードレビューは解ける」）

- 要約: 言語 Bend に強気だと表明した（@VictorTaelin の投稿を引用）。弱い型システムと lint では限界があり、コードベース自体が形式的に検証できるようになれば信じられない速さで出荷でき、コードレビューという問題は解ける、という趣旨。自己返信で Bend 公式サイトへのリンクも添えた。翌21日には、コードがすべて Bend になれば理論上 pstack は不要になるという見解も返信で述べた。形式的検証への傾斜が、スキル基盤そのものを不要にしうるという見通しとして提示されている。
- 原文引用: "code review is solved"
- 情報源: x-bullish-on-bend-direct、x-bend-no-pstack-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明。Bend 公式サイトの実在は確認した）
- 主張の状態: 新規（言語と検証可能性への賭け。2026-10-19 の /create-formal-verification-skill へつながる）

### 2026-09-21: ボットファクトリーのデザイン運用（ガントレットループと承認の分担）

- 要約: 自分のボットファクトリーの UI/UX の扱いを尋ねられ、ボットにガントレットループ（検証の関門）を回させ、新しいデザインの承認は自分が行うと答えた。同日、Galaxy 配信で作ったゲーム Thursday Arena のシーズン3を告知し、自分のボットファクトリーが作ったと述べた。
- 原文引用: "i approve new designs"
- 情報源: x-bot-factory-design-approval-direct、x-thursday-arena-s3-direct
- 出所の確かさ: 高（本人の返信・投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（運用の実態は本人の自己申告。Thursday Arena のサイトの実在は確認した）
- 主張の状態: 新規（生成と承認の分担の具体例）

### 2026-09-22: 固定投稿で講演動画を公開（"here's how i shipped 2,500 PRs"）

- 要約: 講演動画を X に投稿し、固定表示にした。投稿本文によると、この講演は本来 Cursor Compile（ロンドン）向けに準備されたもので、本人が Grok Bot Galaxy のライブ配信のため参加できなかったため、X で無料公開した。動画は38分02秒。動画のタイトル画面は「i shipped 2000 PRs last month」と表示され、投稿本文の 2,500 とは数が異なる（oq-001）。
- 原文引用: "here's how i shipped 2,500 PRs last month to production" / "this was originally supposed to be for Cursor Compile in London. i couldn't make it since i was livestreaming for Grok @Bot Galaxy so i'm making it available for free here on X!"
- 情報源: x-pinned-talk-2026-09、x-pinned-talk-user-copy
- 出所の確かさ: 高（本人の投稿。ユーザー提供の写しで、スクリーンショットの表示日時 2026-09-22 0:01 が status ID の復元日時と一致。表示回数 4.2M はスクリーンショット時点の表示）
- 内容の裏付け: なし（PR 件数は本人の自己申告）
- 主張の状態: 新規
- メモ: 講演が Galaxy の配信そのものだったという以前の推測は、本人の投稿本文により訂正された（Galaxy のため Compile に行けず、別途収録して X に公開したもの）。2026-10-30 に音声を書き起こして内容を確認した（書き起こしは自動生成のため固有名詞に表記揺れを含むが、数字と主張の骨格は明瞭）。講演内では一貫して「2,000 PRs」と述べており、タイトル画面の 2,000 と一致する。確認できた主な内容: Cursor 入社直後に Agents Window の性能問題を任された経緯と、最初に作った検証スキル「Control Glass」（Chrome DevTools Protocol でアプリを操作し、トレースとヒープスナップショットを取る）、Feature Map は "materialized memory"、信頼の階層（コードベース→静的解析→ルール／Bug Bot／スキル→人間のレビュー。是正は「カテゴリカルに不可能にする」ことが最上位）、Dune の3原則（技術的負債の削除、単一の舗装路、悪いパターンには lint ルールを書く）、コメント禁止の理由（エージェントがコメントを回避策の正当化に使うため）、庭師（gardener）の役割、Grok Bot は外側のループで routines が Cursor のクラウドエージェントを起動する構図。

### 2026-09-22: 講演スレッドでの応答（エージェントが自ら PR をマージする）

- 要約: 固定投稿の講演スレッドで、「2,500 件の PR はレビュアーにとって地獄では」という指摘に対し、自分のエージェントが自ら PR をマージし、人間のレビューはないと答えた。自己返信では Bend 公式サイトを案内し、Bugbot についての質問には公式ページのカードを共有して応じた。
- 原文引用: "my agents merge their own PRs"
- 情報源: x-agents-merge-own-prs-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（マージ運用の実態は本人の自己申告。信頼の4層で人間のレビューを最もスケールしない層とする主張と整合する）
- 主張の状態: 再確認（agentic code review によるマージ運用の表明）

### 2026-09-23: Grok Bot デスクトップアプリの性能改善53件を発表

- 要約: Grok Bot デスクトップアプリがさらに高速になったとして、数日で出荷した53件の性能修正を数値付きで列挙した（不安定な接続後の再接続、ラップトップの復帰、画面切替、メモリ使用量などの改善）。スレッドでは利用者からの不具合報告や要望に次々と対応の返信をしており、Intel macOS 版のダウンロードリンクの提示、Omarchy で既に動作することの明言なども含まれる。
- 原文引用: "we shipped 53 perf fixes"
- 情報源: x-grokbot-desktop-perf-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（件数と改善値は本人の自己申告であり、独立した測定はない）
- 主張の状態: 新規（担当プロダクトの性能改善の実績申告）

### 2026-09-24: Galaxy で始めたゲームスタジオと Thursday Arena

- 要約: 前週の Grok Bot Galaxy 配信で Grok Bot を使ってゲームスタジオを始めたことのまとめを投稿した。配信のアーカイブ（x.ai/galaxy）、スタジオの最初のゲーム Thursday Arena（ブラウザで遊べる無料のオートバトラー）、Grok Bot のガイド集へのリンクを添えている。同週の投稿では、Thursday Arena のシーズン4の予告（9月22日）やマッチメイキング調整（9月20日）も確認した。スタジオは @mattyp、@roshan_s との共同である（@thursdayarena のプロフィールによる）。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-game-studio-recap-direct、x-thursday-arena-s3-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認。リンク先3件の実在も確認した）
- 内容の裏付け: なし（活動の実態は本人の自己申告）
- 主張の状態: 新規（ボット群によるゲーム開発・運営の実践）

### 2026-09-25: Cursor Projects と pstack で10件以上のプロジェクトを並行稼働

- 要約: Cursor Projects と pstack の組み合わせで、常時少なくとも10件のプロジェクトを並行稼働させていると投稿した。対象は性能改善、技術的負債の解消、Bend2 や Rust の実験、ユーザーフィードバック対応、新しいダッシュボードやゲームの開発など多岐にわたる。投稿への返信群では使い方の詳細を答えている：Project はリポジトリ単位ではなく「問題領域」単位で分ける、スキルがリポジトリ内にあれば Project でも引き継がれる、使い分けはコーディングが Cursor（Grok Bot がクラウドエージェントを起動）でそれ以外は Grok Bot、ローカルで完結させたい作業はコーディネーターにローカルワーカーを spawn させる。Dr Eggbot にはボット群の定期レビュー（微調整や引退の判断）を行う routines があるとも述べた。自己返信では毎日8〜9時間の睡眠を取っているという生活習慣の申告もある。
- 原文引用: "i now routinely have at least 10 projects running in parallel"
- 情報源: x-projects-parallel-10-direct、x-project-per-problem-space-direct、x-project-skills-in-repo-direct、x-cursor-grokbot-split-direct、x-coordinator-local-worker-direct、x-dr-eggbot-review-routines-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（並行件数や運用の実態は本人の自己申告。カード先の Cursor 公式ブログ「Introducing Projects」の実在は確認した）
- 主張の状態: 新規（Projects の運用規模と使い分けの具体像）

### 2026-09-26: X 長文記事「Coding is dead, long live Coding」を公開

- 要約: コーディングの喪失を嘆く人々へ宛てた X 長文記事を公開した。コードを書くクラフトは形を変えて生き続けること、独学でプログラミングを始めた自分の来歴に触れつつ、より多くの人がものづくりの喜びを発見することへの期待を述べている。同日、/setup-pstack で使うモデルを選択できるという返信（トークン消費の懸念への応答）も確認した。
- 原文引用: "I can't wait to see what you build!"
- 情報源: x-coding-is-dead-article-direct、x-setup-pstack-models-direct
- 出所の確かさ: 高（本人の記事・返信を 2026-10-30 に直接確認。本文の骨子は投稿ページで確認）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 新規（コーディングの将来についてのエッセイ）

### 2026-09-27: Behind the Craft に出演（Grok Bot のボット群）

- 要約: Peter Yang のポッドキャスト／動画番組 Behind the Craft に、Peng Zheng と共同で出演した。2人は SpaceXAI で Grok Bot のリードエンジニア／デザイナーと紹介され、自分たちが使う14のボットを紹介した。彼女の eng lead bot の名前は「Matcha」で、ボットを設計・監査する Dr. Eggbot、複数都市の旅行を予約するアシスタント bot、彼女が読む前に PR を land する eng bots 等が挙げられている（以上は公式ページの番組側要約による）。本人の発言の逐語引用は未確認。
- 原文引用: 引用なし（公式ページの記事は番組側の要約であり、本人の逐語引用を確認していないため）
- 情報源: behind-the-craft-grok-bot
- 出所の確かさ: 高（番組公式ページで出演を確認）
- 内容の裏付け: あり（x-poteto の自己紹介に grok bot @SpaceXAI の記載があり、Grok Bot 担当という役割は裏付けられる。ボット個々の詳細は番組側要約のみ）
- 主張の状態: 新規
- メモ: 2026-09 の固定投稿の講演（x-pinned-talk-2026-09）と同時期の出演であり、Grok Bot の運用実態を語る一次資料として重要。YouTube 版の動画 ID は xZ5TEaleUdg。

### 2026-09-28: /poteto-mode の使い方と、Behind the Craft 出演の共有

- 要約: pstack の使い方を尋ねられ、/poteto-mode を実際のモードとして起動し（補完時に opt + enter）、あとは忘れるという運用だと答えた。同日、Peter Yang の番組出演（前日の Behind the Craft）を引用投稿で共有している。
- 原文引用: "just /poteto-mode as an actual mode"
- 情報源: x-poteto-mode-as-mode-direct、behind-the-craft-grok-bot
- 出所の確かさ: 高（本人の返信・投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の運用の自己申告）
- 主張の状態: 新規（poteto-mode の日常的な起動方法の具体像）

### 2026-09-29: 最も使うプロンプトは「自分の言葉で言い直させる」

- 要約: 最近最も使うプロンプトとして、エージェントに「自分の言葉で、あなたの目標と解こうとしている問題を言い直して」と指示するものを公開した。自己返信では応用として、音声で10分話して（yap）から言い直させる方法も補足している。同日、ガイド Part 2 の自分の投稿を引用して「check out my guide for more tips!」と案内もした。
- 原文引用: "restate in your own words what you think my goals are"
- 情報源: x-most-used-prompt-direct、x-yap-then-restate-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の実践の自己申告。「意図の指定不足が失敗モード」というガイド Part 2 の主張と整合する）
- 主張の状態: 新規（意図の伝達に関する実践の具体例）

### 2026-10-01: Grok Bot とクラウドエージェントの活用例（Bot はマネージャー役に専念）

- 要約: Grok Bot と Cursor クラウドエージェントの組み合わせについて、自分の好きな活用例を投稿した。新しい Team Bot を作って Slack に追加し、コーディング作業を任せたいときに Bot へ声をかける。Bot には Projects（関連するエージェント群を1つの会話にまとめる仕組み）を作らせることもでき、クラウドエージェントは各自のコンピュータで Cursor の任意のモデルを使えるため、Bot 自身はコードを書く役ではなくマネージャー役に専念できる、という。同日夕方には、Bot に自分の「脳」を与えたので何が欲しいか正確に分かっているという比喩とともに、full autopilot のバグ修正フロー（クラウドエージェントがまず再現し、コード変更前にアプリで再現を必須とし、修正・回帰テスト追加・同じ操作の再確認・PR 作成まで行い、PR 後に根本原因とリンクと before/after スクリーンショットを投稿する）のスクリーンショットも投稿した。
- 原文引用: "it frees up your bot to be more of a manager rather than write the code itself!"
- 情報源: x-grokbot-cloud-agents-use-case-direct、x-bot-brain-autopilot-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（活用例と運用の実態は本人の自己申告。coordinator 分担の考え方はガイド Part 1・Sandcastle の記述と整合する）
- 主張の状態: 新規（2026-10-07 の「First mile and last mile」に先立つ、外側ループの活用例の提示）
- メモ: X 調査の第6チャンク後半（2026-10-01〜05 分）で取得した。

### 2026-10-01: 前職での燃え尽きと回復を自己申告

- 要約: 仕事の楽しさについての投稿（@jennywen の投稿を引用）への自身の言葉として、Cursor と SpaceXAI へ入る前の前職でひどく燃え尽きており、自分はエンジニアに向いていないのではないかとまで思ったが、今は燃え尽きておらず、とても楽しんでいるおかげで thriving（好調）だと述べた。
- 原文引用: "i was super burnt out at my last job before i joined cursor and spacexai"
- 情報源: x-burnout-recovery-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の自己申告。経歴・心境に関する申告であり、独立した裏付けはない）
- 主張の状態: 新規（経歴の小片。前職がどこかはこの投稿では特定できない）

### 2026-10-03: Matt Pocock とのライブ対談（PR の数、信頼の階、インナー／アウターループ）

- 要約: Matt Pocock のチャンネルでライブ配信された対談（約65分）。PR の数について、本人は先月の実績として2,500件を述べる一方、「2,000 or however many」と概数でも語り、2,500件の多くは新機能ではなく「ガーデニング（手入れ）」だと限定した（oq-001）。方法論の中核は、自分の能力を「スキル」として抽出してエージェントに与える「信頼の階」、最も重要なスキルとしての「検証（エージェントに手と目を与える）」、仕事の流れを内側（意図に向けてコードを書く）と外側（Slack・Linear・X 等からの入力を受ける）に分け、外側を Grokbot、内側の調整役をコーディネーター・エージェントに担わせる二重ループである。レビューは全件ではなく毎日のサンプリングで行い、個別のエージェントではなく環境（スキル・制約・型）を直す。仕事の比喩として「工場」ではなくミシュランのキッチンを用い、人間はキッチン全体を組織するシェフだとした。
- 原文引用: "domain expertise is more important than ever" / "how do I make the easy thing the right thing?"
- 情報源: yt-matt-pocock-live
- 出所の確かさ: 高（本人の発言を収録した対談動画。ただし確認は音声の聴き取りによるもので、逐語の書き起こしではない）
- 内容の裏付け: なし（PR 件数等は本人の自己申告であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 聴き取り確認済みの区間は約0〜23分、34〜57分、60〜65分。約23〜34分と57〜60分は未確認。YouTube の文字起こし本文は取得できなかった（oq-008）。「1,000件」という数字は確認区間には現れなかった。

### 2026-10-03: 「deleting the product」—チーム文化と評価指標への批判

- 要約: 「deleting the product」と題する単独投稿で、チーム文化のあり方を論じ、OKR や個人の評価指標がその文化を損なうという趣旨の批判を展開した（全文を直接確認）。同日には、検証スキルの共有と Slack による文脈共有について述べた返信や、Matt Pocock 対談の紹介投稿（見出しに「2,500 PRs last month」。情報源: x-matt-pocock-2500prs-post-direct、x-verification-skill-slack-context-direct）も確認した。
- 原文引用: 引用なし（要約のみ。全文は情報源で確認）
- 情報源: x-deleting-the-product-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 新規（チーム文化と評価制度についての見解の表明）

### 2026-10-04: pstack 0.15.9 の告知（/correct 新設、Grok Bot 向けプロンプト例）

- 要約: pstack 0.15.9 の告知投稿の全文を、第三者アーカイブ経由で精読した。新スキル /correct の追加、/architect の改善（エージェントに優しいアーキテクチャ設計の指示の追加）、/benchmark-checklist の新設（Brendan Gregg のチェックリストに基づく）。Grok Bot 向けに、/poteto-mode で /correct と /architect を使って再設計を指示するプロンプト例が掲載されている。2026-10-30 の X 調査で X 原文も直接確認し、アーカイブ全文との照合が成立した。自己返信では pstack for Grok Bot のプラグインと Dr Eggbot へのリンクも示している。
- 原文引用: 引用なし（要約のみ。全文は情報源のアーカイブで確認）
- 情報源: archive-codenewsletter-pstack-0159、x-pstack-0159-direct
- 出所の確かさ: 高（本人の文章の全文。保存主体は第三者アーカイブだが、X 原文との照合が成立した）
- 内容の裏付け: なし（バージョンの内容は原典リポジトリ側でも照合可能だが、時点指定の照合は未実施）
- 主張の状態: 新規
- メモ: 投稿日は status ID から復元した 2026-10-04（JST）。

### 2026-10-05: 型システムとエージェントの並行性について返信

- 要約: Matt Pocock との対談を評価する Patrick Skinner の投稿（対談で彼女が「エージェントのスコープ決めは TypeScript の型付けのようだ」と語った点が一番良かった、という趣旨）への返信。「制約を与えるシステム（例：型システム）と、エージェントを効果的かつ大規模に使うことの間には、多くの並行性があると感じる。直接制御できない極端な量を扱うときは、環境を形作るしか選択肢がない。TypeScript を効果的に使おうとした自分自身の旅に触発された」と述べ、2019年の自分の記事「Type Narrowing in TypeScript」（no.lol）へリンクした。
- 原文引用: "when you are dealing with extreme volume that you cannot control directly you have no choice but to shape the environment"
- 情報源: x-pskinnertech-reply-user-copy
- 出所の確かさ: 高（本人の返信。ユーザー提供の写しで、表示日時 2026-10-05 10:09 が status ID の復元日時と完全一致）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 再確認（organic architecture の主張と同型の考え方を、対談の文脈で再び述べている）

### 2026-10-05: 制約が人間とエージェントを自由にする

- 要約: 制約が人間とエージェントを自由にするという方法論の単独投稿を確認した（依拠する講演動画へのリンク付き）。同日には「how we ship thousands of PRs」と題する講演（Matt Pocock 対談）の紹介投稿（情報源: x-ship-thousands-lecture-post-direct）や、Projects のグループ化の考え方を述べた投稿（情報源: x-projects-grouping-direct）も確認した。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-constraints-freedom-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の方法論の表明。同日の型システムとエージェントの並行性の返信と同型の考え方）
- 主張の状態: 再確認（制約＝環境を形作るという主張の別形の提示）

### 2026-10-06: pstack の新スキル /poteto-help を発表（スキルの段階的導入と自動更新）

- 要約: pstack v0.15.13 の新スキル /poteto-help の発表。自分が書いたガイド群を学習させ、pstack のスキルや poteto-mode が役立つ場面を尋ねられるようにした。関連する返信では、スキルは全部入りでなく段階的に採用できること、/poteto-help は自動更新されること、まずは1つのスキルから始められること（例示のカードは pstack ガイドの 04-design へのリンクと確定）を繰り返し述べている。発表投稿のカードの遷移先は pstack for Grok Bot のプラグインページ（x.ai/bot/plugin/9717366）と確定し、台帳へ登録済み。
- 原文引用: "not true, you can adopt these skills incrementally"
- 情報源: x-poteto-help-announce-direct、x-poteto-help-intro-direct、x-skills-incremental-direct、x-poteto-help-autoupdate-direct、x-one-skill-start-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の発表・自己申告）
- 主張の状態: 新規（スキルの使い方を教える側のスキルの追加）

### 2026-10-06: Grok Bot テンプレート報酬（Creator Rewards）の告知

- 要約: 高品質な Grok Bot テンプレートの作成者への報酬制度を告知し、作った・使っている良いテンプレートをスレッドで共有するよう呼びかけた。関連返信では、テンプレートは招待不要で作って投稿すればよいと述べた。規約への案内（legal.x.com のカード）の遷移先は Grok Bot Template Rewards Terms のページと確定し、台帳へ登録済み。同日にはワークショップ「Grok Bot 101」の告知（Luma のイベントページへのリンク）も確認した。
- 原文引用: "you can get rewarded for creating high quality Grok Bot templates!"
- 情報源: x-template-rewards-direct、x-template-howto-direct、x-template-rewards-terms-direct、x-grokbot-101-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の告知。制度の紹介は @SawyerMerritt の投稿を引用したもの）
- 主張の状態: 新規

### 2026-10-06: Projects の使い方（文脈は Grok Bot 経由、コーディネータがスレッドを管理）

- 要約: Cursor Projects の使い方について、文脈は Grok Bot 経由で Projects へ送る（Bot は全プロジェクトを見て管理できる）と述べ、詳細は Cursor で近く見る。別の返信では、賢いコーディネータがスレッドを管理すればサイドバーのスレッドの散らかりを見る必要がなく、エージェントの使い方が完全に変わったと述べた。Bots から対応モデルで project や cloud agent を spawn できることも説明した。
- 原文引用: "you don't need to see threads cluttering up your sidebar if you have a smart coordinator managing them"
- 情報源: x-projects-context-direct、x-projects-coordinator-direct、x-bots-cloud-agents-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: coordinator 分担の考え方はガイド Part 1・Sandcastle の記述と整合する。運用の実態は本人の自己申告
- 主張の状態: 再確認（coordinator 型作業分担の具体像の追加）

### 2026-10-06: シンガポール生まれと明言（経歴の小片）

- 要約: 返信の中で「yes i was born there!」と述べ、その「there」がシンガポールを指すことをスレッド文脈で確定した。本人がシンガポール生まれであることを明言した経歴的事実である。同日のスレッド内では、@TilburyCody の支払いトラブルへの「checking」という短い返信（検索フィードに現れないスレッド限定返信）も確認した。
- 原文引用: "yes i was born there!"
- 情報源: x-born-in-singapore-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認し、指示対象をスレッド文脈で確定）
- 内容の裏付け: なし（本人の自己申告。出生地に関する申告であり、独立した裏付けはない）
- 主張の状態: 新規（経歴の小片）

### 2026-10-07: 「First mile and last mile」を公開（Grok Bot の使い方と毎日のループ）

- 要約: Grok Bot の一番の用途は、仕事の「最初の1マイル」と「最後の1マイル」だという。最初の1マイルは「そもそも何をすべきか」を決める段階で、Bot をカレンダー、CRM、Slack、メール等のアプリやサービスに接続して文脈を集めさせ、細かく指示する代わりに文脈を与える。routines（定時実行と、Slack の新着のような出来事への反応）でさらに自動化できる。最後の1マイルは実行と締めであり、工学作業は Cursor のクラウドエージェント（自分のコンピュータでコードを書く）へ引き継ぐ。毎日使うループの実例を具体的に開示している：Slack チャンネルのフィードバックを監視→Linear にチケットを作成→Cursor クラウドエージェントが pstack を使って単独で切り分けと再現→明確に再現したら修正を出し、小さなエージェントの群れで PR を fuzz→問題がなければ Slack で本人に知らせ、1時間後に（変更要求がなければ）rebase して自動マージ。末尾では自分のボット Dr Eggbot を入れて同様のループの組み方を教わらせる使い方にも触れる。
- 原文引用: "my favorite use case for Grok Bot is for the first and the last mile of getting work done"
- 情報源: x-first-mile-user-copy
- 出所の確かさ: 高（本人の投稿。ユーザー提供の写しで本文とスクリーンショットが一致）
- 内容の裏付け: ループの構成要素（routines、/swarm 的な fuzz、coordinator 型の引き継ぎ）はガイド Part 1 の記述と整合する。日々の運用の実態は本人の自己申告
- 主張の状態: 新規（外側ループの具体像が一次資料で判明した）
- メモ: 第三者の一覧では 2026-10-06 とされるが、status ID の復元では JST 2026-10-07 01:37（UTC では 10-06）。同日未明には release-manager Team Bot「Sandcastle」の投稿もあった（原文は 2026-10-30 に直接確認し、同日の項目として別に記録した）。

### 2026-10-07: Team Bot「Sandcastle」によるリリース・QA 自動化を報告

- 要約: リリースと QA の工程を Grok Bot で自動化したと報告した。Team Bot を2つ作り、release manager の「sandcastle」と engineer bot の「poteto」を Slack のリリース管理チャンネルへ追加した。流れは次のとおり。本人が sandcastle にリリースの切り出しを指示すると、寄稿者全員へ各自の PR へのリンク付きの DM を送り、ブロッカーや異議があれば返信を受け付ける。続いてビルドを開始して自動で監視し、自動の fuzz swarm を走らせる（通常は10以上のエージェントが Grok 4.7 xhigh で、検証スキルと feature map を使って実ユーザーのように操作し、一部は「chaos monkey」としてランダムに操作して壊れ方を見る）。問題が見つかれば engineer bot の poteto が Cursor Project を起こして高優先度の問題を切り分け・修正し、深刻度に応じてリリースブランチへ修正を取り込んでパッチリリースを切るか、既存の問題は次回リリースに含める。自己返信では、この仕組みは高品質な検証スキルがあったから可能だったとして、cursor/plugins の pstack へ誘導している。
- 原文引用: "i just automated our release and QA process!"
- 情報源: x-sandcastle-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 同日の「First mile and last mile」（x-first-mile-user-copy）の毎日のループ（routines、fuzz の群れ、Cursor クラウドエージェントへの引き継ぎ）と構成が整合する。運用の実態は本人の自己申告
- 主張の状態: 新規（Team Bot によるリリース自動化の具体像が一次資料で判明した）
- メモ: oq-017 で URL のみ特定されていた原文を、ログインして直接確認した（2026-10-30）。

### 2026-10-07: Team Bots のローンチとプラグインの展開（Teams・Atlassian・Xero）

- 要約: Team Bots をローンチしたと返信で伝え、+ボタンで作成してチーム全体で共有でき、Slack にも追加できると述べた。同日、Microsoft Teams を Grok Bot に追加できることを単独投稿で発表し、Atlassian と Xero のプラグインへのリンクも返信で示した。
- 原文引用: "We recently launched Team Bots!"
- 情報源: x-team-bots-launch-direct、x-teams-plugin-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: Teams プラグインのページ（x.ai/bot/plugin/63354504）の実在を直接確認。Atlassian（同 717）・Xero（同 56809991）へのリンクも投稿内で確認した
- 主張の状態: 新規

### 2026-10-07: Grok Bot 初回利用の案内（まず1つの Bot で全部やる）

- 要約: 初めて Grok Bot を試す人向けに、日常使うアプリ（カレンダー、Slack、issue tracker、CRM、Google Drive 等）をまず接続して Bot に文脈を与えるよう勧めた。複数の Bot を急いで作る必要はなく、主 Bot 1つで全部やることから始め、専門化と整理のために後から Bot を増やす。増やす際は Bot マーケットプレイスと、自作ボット設計用の Dr Eggbot を案内した。
- 原文引用: "i'd even recommend doing everything with one bot first before you make new ones"
- 情報源: x-grokbot-first-setup-direct
- 出所の確かさ: 高（本人の投稿を 2026-10-30 に直接確認）
- 内容の裏付け: マーケットプレイスのページを直接確認し、Featured に「dr eggbot by Lauren Tan」、Engineering 欄に彼女の「tinkabot」も掲載されていることを確認した
- 主張の状態: 新規（利用者向けの導入論。10月6日の Bot 数の助言とも整合）

### 2026-10-07: 自分の PR の内訳と担当範囲（リファクタリング・性能改善・バグ修正が中心）

- 要約: 自分の PR はリファクタリング、性能改善、バグ修正が中心で、チームが速く自信を持って動けることに注力すると述べた。担当は1つではなく、モバイルアプリ、バックエンド、CI 基盤等にも PR を出し、PR は数千行ではなく数百行規模が多いとも述べた。
- 原文引用: "most of my PRs are refactoring, performance improvements, bug fixes"
- 情報源: x-her-pr-mix-direct、x-her-scope-pr-size-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の自己申告。件数の主張ではなく内訳と規模感の申告であり、独立した測定はない）
- 主張の状態: 新規（PR 件数の主張に対する内訳の補足。庭師の役割像と整合）

### 2026-10-07: 検証スキルによるファズの説明（エージェントが実ユーザーのように操作）

- 要約: 検証の実務を説明した。アプリ用の検証スキルを作り、ファズとは実テストユーザーアカウントで本番バックエンドに対し、全機能を e2e テストのように操作することだと述べた。別の返信では、数体のエージェントにテストアカウントで本番環境の実アプリを操作させ、実ユーザーのようにクリックして問題を探させると述べ、エージェントへの指示は最初は十分な方向付けを与え、その後は pstack と自己検証で走らせるとした。
- 原文引用: "fuzzing just means running through all the features like an e2e test on a real test user account against the prod backend"
- 情報源: x-fuzz-verification-direct、x-agents-test-prod-direct、x-direction-then-pstack-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認。検索フィードに現れずスレッド表示でのみ発見された返信を含む）
- 内容の裏付け: create-verification-skill の SKILL.md の実在を直接確認（44行・6.38 KB）。運用の実態は本人の自己申告
- 主張の状態: 再確認（検証中心の方法論の具体化）

### 2026-10-08: TTR（全面書き直しまでの時間）思考実験の提案

- 要約: コードベースがエージェント向けにどれだけ整っているかを近似する思考実験として「TTR（time to fully automated, hands-off rewrite）」を提案した。別言語・別アーキテクチャへ書き直すと決めたとき、どれだけかかるか。数値自体は比較可能な実数ではなく粗いヒューリスティックだと本人が明記する。TTR が高い理由（例：エージェントが自分の作業を検証できず結果を信頼できない）は、そのまま現在の作業の遅さの理由にもなる。関連返信では、検証できないエージェントはバグと手戻りを生んでトークンを浪費すること、決定的な改善策は高品質なテストスイートや XState・Effect 等のライブラリであること、コードベースはエージェントの記憶であり入力であることを述べた。
- 原文引用: "think of it as a thought experiment and rough heuristic, not a real number that can be compared"
- 情報源: x-ttr-post-direct、x-ttr-token-efficiency-direct、x-rewrite-thought-experiment-direct
- 出所の確かさ: 高（本人の投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の方法論の提案。検証中心の主張群と整合する）
- 主張の状態: 新規（「律速は検証」を測る側の思考実験としての提示）

### 2026-10-08: エージェント活用の測定指標の候補を提示

- 要約: エージェント活用の良し悪しの測り方について、候補として3つを挙げた。エージェントが書いたコードがマージされる割合、revert／rework 率、承認された PR あたりの人間のメッセージ数（少ないほど良い）。
- 原文引用: "# of human messages per accepted PR (less is better)"
- 情報源: x-agent-metrics-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（指標の候補提示であり、実測値の主張ではない）
- 主張の状態: 新規（TTR 思考実験と同じ日の、測定への関心の表れ）

### 2026-10-08: Feature Map の目的を説明

- 要約: Feature Map について、エージェントがアプリの全機能と、ユーザー視点で各機能へどう到達するかを理解しやすくするためのものだと説明した。「docs のようなもの」だとも述べた。
- 原文引用: "just makes it easier for your agents to understand all the features available in your app"
- 情報源: x-feature-map-purpose-direct
- 出所の確かさ: 高（本人の返信を 2026-10-30 に直接確認）
- 内容の裏付け: Feature Map＝materialized memory というガイド Part 1 の記述と整合する
- 主張の状態: 再確認

### 2026-10-09: 「volume does matter」を公開（量が意味を持つ条件は信頼）

- 要約: エージェント以前は、量（コード行数や PR 数）を生産性の指標にすることへの懐疑は正当で、本人も同意していた。量が話題になるのは分布の両端、つまり苦戦している人と「coding machine」（部屋にこもって大量の PR を抱えて出てくる人）だけだった。しかしエージェントによって誰もが coding machine になれるようになり、大企業の問題は中小企業の問題にもなった。この世界で以前と同じ PR 数しか出せていないなら、なぜもっと生産的でないのか立ち止まって考えるべきだ、と主張する。前提は信頼であり、エージェントの出力への信頼を築く仕事をしていなければ、量を拡大することは難しい。コストは「知能あたりのコスト」で考え、トークンは高価だが6か月から1年で安くなる可能性が高く、1人のエンジニアとエージェントで数十人から数百人分の仕事をその何分の一かのコストでできる。エンジニアの仕事は「ソフトウェアそのもの」から「ソフトウェアを書く機械」を作ることに変わった。その機械を本人はソフトウェア工場ではなくミシュランのキッチンと呼ぶ。
- 原文引用: "this idea of a software factory, or a Michelin kitchen as i like to call it" / "our job is not merely to produce software any longer"（ソフトウェアを書く機械を作ることが仕事だ、という趣旨）
- 情報源: x-volume-user-copy
- 出所の確かさ: 高（本人の投稿。ユーザー提供の写しで本文とスクリーンショットが一致）
- 内容の裏付け: なし（本人の見解と自己申告。トークン価格の見通しは予測）
- 主張の状態: 再確認（ガイド Part 1 冒頭の主張を単独で展開したもの。Matt Pocock 対談のキッチン比喩とも一致する）
- メモ: 第三者の一覧では 2026-10-08 とされるが、status ID の復元では JST 2026-10-09 05:17（UTC では 10-08）。

### 2026-10-09: 多数の PR の出所の列挙と、agentic code review によるマージ運用

- 要約: @emilkowalski への返信で、自分の PR 量の出所を列挙した。継続的な性能改善、ユーザー報告のバグ修正、Grok Bot コードベースのエージェント向けリファクタリング、スキル改善、新機能、UI の磨き込み、harness 改善、開発ツール・リリース管理・可観測性、その他サイドプロジェクトであり、すべてに pstack を使っているという。同日、全 PR をリスク評価し低〜中リスクは人間のレビューなしでマージする agentic code review の運用（BugBot も併用）や、人間のレビュー工程が要るものへの否定的な見方も述べている。また優先順位はエージェント以前と変わらない（ユーザーと体験が最重要、次に自分とチームが速くなること）とも返信した。ただし全部を並行にできるようになった、というのが変化である。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-pr-volume-sources-direct、x-agentic-code-review-direct、x-prioritization-direct、x-bot-x-digest-routine-direct、x-agent-visualization-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（PR 量の出所もマージ運用も本人の自己申告であり、独立した測定はない）
- 主張の状態: 新規（PR 件数の内訳を本人が初めて具体的に列挙した）
- メモ: 同日、Omarchy 向け Grok Bot プラグインへのフィードバック募集も投稿した（x-omarchy-plugins-direct）。また、自分の Bot への指示として、X 上で Grok Bot の面白い活用事例を探して毎朝9時に Slack でダイジェストを送る routine の実例（x-bot-x-digest-routine-direct）や、理解のためにエージェントへ可視化や図を考えさせる使い方（x-agent-visualization-direct）も同日に確認した。これらは 2026-10-30 の10月9日単日再照合で新たに取得したものである。

### 2026-10-10: 「skill compression」と、SWE 面接の技術2ラウンド化

- 要約: ソフトウェア工学のスキル論として「skill compression」という本人の造語を提示した。専門家の独占だった技能が新しい作り手へ開かれる変化を指し、iPhone の比喩で説明している。同日、SWE 面接は技術ラウンド2つ（システム設計と、エージェントと実物を作るオンサイトプロジェクト）へ集約できるという主張もした。
- 原文引用: "skill compression"
- 情報源: x-skill-compression-direct、x-swe-interviews-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 新規
- メモ: 関連して同日、「The Resilience of Alien Chess」へのリンク付きで、原則は残るが高水準の変化の中で差別化要因ではなくなるという趣旨の返信もした（x-alien-chess-direct）。X 調査（2026年10月分）の確認で取得した。

### 2026-10-10: 「what did you get done this week with @bot?」の問いかけとボット活用の広がり

- 要約: フォロワーに向けて、今週ボットで何を成し遂げたかを問いかける投稿をした。Grok Bot の活用事例を集める意図の投稿で、彼女自身のボット活用（仕事の最初と最後の1マイル、毎日のループ）の外側に、他者の使い方の広がりがあることを示す動きである。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-what-did-you-get-done-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 対象外（問いかけの投稿そのものが主題）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-11: コードベースには常に slop があった—Good Code の3性質

- 要約: コードベースには常に slop があったという単独投稿。Good Code の定義は「正しい、バグがない、速くてリソース効率が良い」の3性質であり、人間のレビューを前提とする原則は意図的に外した、としている。自己返信で要約として「すべてのコードは slop だ（自分のものは除く、という冗談付き）」と述べ、Meta のエンジニアリングブログのソフトウェア品質論へのリンクも添えた。関連する自己返信では、保守性は当初4番目の性質だったがエージェント時代にはほぼ問題にならないと結論したとも述べている。
- 原文引用: "tldr all code is slop"
- 情報源: x-good-code-slop-direct
- 出所の確かさ: 高（本人の X 投稿と自己返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明。リンク先は Meta 公式ブログの過去記事で、彼女の定義の裏付けではない）
- 主張の状態: 新規（Good Code の定義を性質として明示した）
- メモ: 翌 2026-10-12 の保守性論へ直結する。X 調査（2026年10月分）の確認で取得した。

### 2026-10-11: pstack を10%小型化、Cursor Projects 16並行、evals プレイブック

- 要約: pstack 本体を約10%小型化したと投稿した（継続的な簡素化の一環）。同日、Cursor Projects を16個並行で実行していること、最も使うプロンプトは「前回以降を全部キャッチアップし、判断材料があれば要約付きで出せ」という趣旨であることも投稿した。自己返信では pstack の eval プレイブック（poteto-mode の playbooks/eval.md）への GitHub リンクも提示している。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-pstack-smaller-direct、x-cursor-projects-16-direct、x-evals-playbook-direct
- 出所の確かさ: 高（本人の X 投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: 一部あり（eval プレイブックの実在はリンク先が cursor/plugins 内の実ファイルであることで確認できる。小型化の割合と Projects 数は本人の自己申告）
- 主張の状態: 新規
- メモ: 2026-10-24 の「Cursor Projects 27個」（x-cursor-projects-27-direct）とは時点が異なり、数え方（並行実行中／運用総数）も異なる可能性があるため、両者を混同しない。X 調査（2026年10月分）の確認で取得した。

### 2026-10-12: 保守性・クリーンコードは依然重要という前提への反論

- 要約: 自身の前日の投稿を引用し、保守性・クリーンコードが依然重要だという前提は更新すべきだと主張した。クリーンコードには性能コストがあり、それは人間が保守する時代の原則だったというのが理由で、エージェント向けアーキテクチャの新しい原則が来る、としている。同日には、エージェントが正しいコードを書く条件として検証スキルに触れる投稿（自身の検証スキル公開投稿の引用）や、Moore's Law と保守性／性能のトレードオフ、モデルは賢くなり続けるという趣旨の返信群もあった。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-maintainability-update-direct、x-agents-correct-code-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明）
- 主張の状態: 再確認（前日 2026-10-11 の Good Code 論の展開）
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-12: Grok Bot 0.70.2 の修正リリースと活用アイデアの募集

- 要約: Grok Bot 0.70.2 の修正リリースを告知した。同日、Grok Bot の使い方のアイデアを募集する投稿もしており、プロダクトの改善と利用事例の収集を並行して行う動きが見える。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-grokbot-0702-fix-direct、x-grokbot-use-ideas-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認。ただし活用アイデア募集の投稿は投稿ページでの全文確認が未了で、フィード表示の範囲に基づく）
- 内容の裏付け: なし（リリースの告知自体は本人の自己申告）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-13: 文章は自分で書く—書くことは考えること

- 要約: 文章は自分で書くという単独投稿。対象は文書・投稿・プロンプトまで及ぶ。書くことは考えることであり、本物らしさのためでもある、というのが理由である。語彙を知ることが、エージェントへの指示の質を上げるという主張も含む。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-writing-is-thinking-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解と実践の表明。tibot の投稿を代行しないという 2026-10-28 の表明と整合する）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-13: slop は「自分に起きていること」ではない—検証手段と「コードベースは記憶」

- 要約: @thdxr の投稿を引用し、slop は「自分に起きていること」ではないと主張した。要点は2つで、(1) エージェントに自分の仕事を検証する手段を与えること、(2) コードベースは記憶であること。観察した失敗や悪いパターンはすべて制約へ変え、さらに進めばエージェントの反パターンがカテゴリとして不可能になるようリファクタリング／自作フレームワーク化する（Grok Bot の例）。
- 原文引用: 引用なし（要約のみ）
- 情報源: x-slop-codebase-memory-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の見解の表明。枠組みは Loops You Can Trust や是正の階層と整合する）
- 主張の状態: 再確認（「律速は検証」「コードベースは記憶」は既出の主張の再提示）
- メモ: 同日、統一サブスクリプションの発表を引用する投稿もあった（x-unified-subscription-direct）。X 調査（2026年10月分）の確認で取得した。

### 2026-10-14: コメント禁止の元投稿を公開（「ban and delete most if not all code comments!」）

- 要約: pstack の /no-comments スキルを紹介する形で、コードコメントの大半を禁止・削除すべきだと主張した単独投稿。エージェントは既存のものを真似るため、一時的な回避策を説明する一見無害なコメントがコードベースにハックと陳腐化したコメントを広げる「ウイルス」になる、というのが理由である。ブラウザの癖を説明するような本来残すべきコメントは残し、回避策はリファクタリングで根本から解くようスキルが導く、としている。@bot への指示例として、/poteto-mode で /swarm を起動し /no-comments で剪定候補を洗い出すプロンプトを提示した。310件の返信・49万表示と、この期間で最も反響の大きい投稿の一つ。
- 原文引用: "ban and delete most if not all code comments!"
- 情報源: x-comments-original-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: あり（/no-comments スキルの実在と内容を cursor/plugins で確認済み。2026-08-28 のコメント禁止エッセイ（ユーザー提供の写し）とも内容が一致する）
- 主張の状態: 再確認（2026-08-28 の主張の再提示。以後 10-14〜10-16 にかけて多数の返信で展開）
- メモ: X 調査（2026年10月分）の確認で取得した。この投稿への応答群が下の項目。

### 2026-10-14: コメント論への大量の応答（陳腐化・非強制性・トークン浪費）

- 要約: 元投稿への @zeeg らとの応酬で、主張を具体化した。コメントはすぐに陳腐化して人とエージェントを混乱させ、エージェントが回避策の説明に使い、強制力がなくトークンを浪費する。散文（コメント、ルール、AGENTS.md、スキル）を、決定論的な lint ルール・良い API 設計・型へ移すことが、はるかに効果的で強制可能でトークン効率が良い、というのが全体のビジョンである。移行ではコメントに頼らず、新規利用を止める lint ルールと既存パターンの書き換え PR を使う。自分の管理外の事情を説明するコメントは残す。「most if not all」であって「all」ではない、という限定も繰り返した。同日の別の返信では、高性能エージェントの時代には action at a distance のようなコードを積極的にリファクタリングすべきだとし、エージェントの書くコメントは質が悪いと述べた。
- 原文引用: "my whole vision is about moving things out of prose"
- 情報源: x-comments-vision-direct、x-comments-cluster-direct、x-comments-lint-reply-direct、x-refactor-agent-era-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: あり（no-comments スキルと comment-sicko サブエージェントの実在・内容を cursor/plugins で確認済み。主張の骨格は本人の自己申告）
- 主張の状態: 新規（元投稿の主張の具体化）
- メモ: X 調査（2026年10月分）の確認で取得した。同一文の返信が複数宛先に送られている（2110214216783401042 ほか）。

### 2026-10-14: 新スキル /in-your-own-words を発表（pstack 0.15.23）

- 要約: pstack 0.15.23 の新スキル /in-your-own-words を発表した。9月29日に共有した「自分の言葉で目標と解こうとしている問題を言い直せ」というプロンプトをスキル化したもので、自分とエージェントの目標理解が一致しているかを確認するのに非常に有用だとしている。同日の自己返信で、pstack を Grok Bot や Cursor 経由で入れた場合は自動更新されることも案内した。
- 原文引用: "extremely useful to ensure that you and your agent are aligned on the goal"
- 情報源: x-in-your-own-words-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: あり（pstack のガイドとスキル群の実在を cursor/plugins で確認済み）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-14: ボット同士がメールで話す時代と、バグ報告用ボット tibot の案内

- 要約: 「have your bot talk to my bot」が当たり前になる日は近いとして、メール越しのマルチプレイヤー Grok Bot の用途（デバッグ＝自分のボットへのバグ報告、カスタマーサポート、会議やイベントの予約、共同購入、Craigslist での売買）を挙げた。バグ報告は、自分のボットから tibo@mail.grokbot.com 宛てにメールさせるよう案内している（tibot は 2026-10-28 に公開された彼女の X アカウント管理ボットの前史）。同日、Grok Bot の X Communities（GTM、Product、Marketing、Engineering、Recruiting、Design のキュレーション制グループチャット）への参加募集も投稿した。
- 原文引用: "it won't be long before "have your bot talk to my bot" becomes common!"
- 情報源: x-bot-mail-direct、x-tibot-bugreport-direct、x-grokbot-communities-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 一部あり（tibot の実在は 2026-10-28 の公開投稿とプラグインページで確認済み。Communities のページ x.ai/bot/community の実在も確認済み）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。ボット名は tibot、メールアドレスは tibo@mail.grokbot.com。

### 2026-10-15: pstack の工学原則は約10〜20行の簡潔なスキルだと説明

- 要約: pstack の最も持続的な部分は工学原則だとして、良い実践を核まで蒸留した約10〜20行の簡潔なスキルだと説明した。モデルが賢くなるにつれ、スキルの大半は短い原則かワークフローへ圧縮され、いくつかは削除できるようになると見ている。/poteto-mode は利用可能な原則の短い索引を持ち、エージェントに「判断を形作った原則の名前と、それが変えた具体的な選択」を返信に書かせるため、応答の末尾に「Principles Named or Used」の節が現れる。原則の多くは今年初めからエージェントを是正してきたセッションから抽出したもので、Attack the Premise は VictorTaelin の投稿に着想を得た。原則は /principle-<name> でスキルとしても使える。同日、原則ガイド（08-principles.md、24の原則を個別スキルとして同梱）への案内もした。
- 原文引用: "perhaps one of the most durable parts of pstack are its engineering principles"
- 情報源: x-pstack-principles-direct、x-guide-principles-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: あり（原則スキル24件とガイド文書の実在・構成を cursor/plugins で実測済み（2026-10-29））
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-15: スキルの運用論（自動投入の無効化、柔軟性、継続的な調整）

- 要約: この日の返信群でスキルの運用を具体化した。pstack のスキルはすべて disable-model-invocation: true が既定で、呼ばない限り読み込まれない（10-16 の返信でも併用時のトークンコストがない理由として再確認）。スキルは省略や随時呼出ができる柔軟性が利点だが、一般的には散文を決定論的なコード（lint ルール、強い型、良い API 設計）へ移す方がコメント・AGENTS.md・ルール・スキルより優れる。コストの主因は大きな swarm を作ることであり、/setup-pstack で予算を選び、セッション中は swarm を作らないよう指示すればよい。スキルは常時調整し、不要になった節を ablation（除去実験）で削る必要がある、とも述べた。自分のエージェント／ボットはたいてい /poteto-mode に置いてスキル選択を任せている。同日、ワークフローとしてのスキル（例：/arena）はエージェントが自動ではやらない手順の列挙だとも説明した。
- 原文引用: "i'm a big advocate of moving prose into deterministic code"
- 情報源: x-disable-invocation-direct、x-skills-workflow-direct、x-skills-cost-direct、x-skills-ablation-direct、x-poteto-mode-habit-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: あり（disable-model-invocation の既定は pstack のスキルファイル群で実測済み。運用習慣の部分は本人の自己申告）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。同日には「コメントは非構造的な文章で何も強制しない。lint ルールや API の削除の方がはるかに効果的」という返信（x-comments-unenforceable-direct）もあり、10-14 の主張の再確認にあたる。

### 2026-10-16: pstack の紹介投稿と、コメント監査プロンプトの再提示

- 要約: @taylorotwell の「pstack is the new solid」を引用し、pstack を「エージェントと厳密かつ自律的に作業するための自分のスキル集」と紹介する10秒チュートリアルを投稿した（/setup-pstack で予算選択、厳密にやりたいプロンプトの前に /poteto-mode、迷ったら /poteto-help）。同日、10-14 のコメント禁止投稿を引用する自己返信で、コメント監査用のプロンプトを再提示した。コメントは非構造的で強制力がなく、エージェントに安易なハックの逃げ道を与えるため、強い型・良い API 設計・lint ルールでコメントが不要になる機会を探す監査を勧めている。coordinator にはローカルのワーカーだけを spawn させることもできる（10-14 の返信）。
- 原文引用: "it's my personal set of skills for rigorous and autonomous engineering with agents"
- 情報源: x-pstack-tutorial-direct、x-comments-audit-prompt-direct、x-local-workers-direct、x-pstack-mix-match-direct
- 出所の確かさ: 高（本人の X 投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: あり（pstack 本体と Grok Bot 向けプラグインページ https://x.ai/bot/plugin/9717366 の実在を確認済み。Cursor marketplace 側のリンクの完全形は表示省略のため未確定）
- 主張の状態: 再確認（pstack の位置づけとコメント論の再提示）
- メモ: X 調査（2026年10月分）の確認で取得した。同日、Grok Bot（と Grok、Cursor）のプラグイン投稿受付 https://x.ai/bot/marketplace/submit-a-plugin の案内も投稿した（x-plugin-submissions-direct）。

### 2026-10-17: 「how do you trust your agents' work more?」を公開（信頼の4層の逆ピラミッド）

- 要約: エージェントの仕事をより信頼するための方策を、4層の逆ピラミッドとして提示した。(1) コードベースの改善：優れたソフトウェア工学そのものであり、より良いアーキテクチャ、強い型と不変条件、明確な境界を指す。エージェントは既存のものを真似て最短経路を取るので、「簡単なことを正しいことにせよ」。コードによって問題を範疇的に排除すれば、二度と考えなくてよい。(2) 静的解析：lint ルール、テスト、CI、検証（例：TLA+）。事前に問題を捕まえる、トークン効率の良い方法。(3) 文章：コメント、ルール、AGENTS.md、スキルなど、強制できずエージェントの判断が要るもの。最小限に使うが、/create-verification-skill は使う。(4) 人間のレビュー：最もスケールしない。エージェントがコードを land する速度では全 PR の徹底的なレビューはほぼ不可能であり、その労力は最もレバレッジの高い点、すなわちエージェントが既定で正しいことをする環境の設計に使う。努力は最上位の層に最も多く、最下位に最も少なく配分する。コードベースの改善は決定的であり、トークン効率が良く、夜もよく眠れる、と締める。
- 原文引用: "make the easy thing the right thing" / "you want most of your effort at the top, least at the bottom"
- 情報源: x-trust-hierarchy-user-copy
- 出所の確かさ: 高（本人の投稿。ユーザー提供の写しで本文とスクリーンショットが一致）
- 内容の裏付け: /create-verification-skill の実在は cursor/plugins で 2026-10-30 に確認した。枠組み自体は本人の見解の表明
- 主張の状態: 再確認（/correct の是正階層（2026-09-01 の項目）や、第三者経由で知られていた 2026-08-17 の Correction hierarchy と同型の枠組みを、信頼の観点から再提示したもの）
- メモ: 本文には、読み手が自分のエージェントへ渡すことを想定した手順部分も含まれている。その部分は彼女の主張そのものではないため転記していない（原文は Drive とローカルに保持。情報源の注記を参照）。

### 2026-10-17: エージェント UI の投票を実施し、散文の決定論化を返信で説明

- 要約: 「is chat the final form of agent ui?」という投票を実施し、25,074票で yes 27.8%／no 72.2% となった（この結果への考察は 2026-10-19 の項目）。同日、@JoshARosen への返信で、自分の投稿の要点は物事を散文から出して決定論的にすることであり、共有しているスキルはそのための道具だと説明した。
- 原文引用: "to move stuff out of prose and make it deterministic"
- 情報源: x-agent-ui-poll-post-direct、x-prose-deterministic-direct
- 出所の確かさ: 高（本人の X 投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: 投票数と結果は投稿ページの表示による。主張の骨格は本人の自己申告
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-18: 新しい verification skill を開発中だと表明。最初のボットの名前は Benny だったと訂正

- 要約: pstack 向けの新しい verification skill を開発中だと投稿した（10-19 の /create-formal-verification-skill 発表、10-30 の /statechart 安定版へつながる流れ）。同日、@mvanhorn の彼女についての記事投稿への返信で、Grok Bot 以前に作った最初のボットの名前は Binnie ではなく Benny だったと訂正し、「自分の職業人生のすべては @X のおかげだ」とも述べた。フォロワーへの感謝を述べる単独投稿も同日。
- 原文引用: "working on a new verification skill for pstack"
- 情報源: x-verification-skill-wip-direct、x-first-bot-benny-direct
- 出所の確かさ: 高（本人の X 投稿・返信を 2026-10-30 に直接確認）
- 内容の裏付け: verification skill 系の実在は cursor/plugins で確認済み。Benny の件は本人の自己申告（記事側の Binnie 表記との食い違いを本人が訂正したもの）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-19: /create-formal-verification-skill を発表（pstack v0.15.27）

- 要約: pstack v0.15.27 の新スキル /create-formal-verification-skill を発表した。検証したい性質の特徴から、形式検証のスイート自体を生成するメタスキルで、状態機械や並行システムのモデル化には TLA+、Rust の未定義動作の検査には kani を使う例を挙げている。形式的検証が主流にならなかった理由はモデル化と証明の難しさと、要件との同期の維持だったが、意図どおりに動くことを形式的に確かめられればエージェントが正しいソフトウェアを書く力は大きく伸びる、というのが本人の見立てである。自分のコードを TLA+ でモデル化する実験で、すでに複数のバグを見つけたと述べている。
- 原文引用: "being able to formally verify that the code does what you intended gives your agents superpowers in writing correct software"
- 情報源: x-create-fv-skill-direct、github-cursor-plugins-pstack
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: あり（/create-formal-verification-skill の実在を cursor/plugins の pstack 本体と harness 移植版の両方で 2026-10-30 に確認した。GitHub API のツリーによる）。バグ発見の件数は本人の自己申告
- 主張の状態: 新規
- メモ: 2026-10-30 の /statechart 安定版告知（既存の項目）へつながる前史。X 調査（2026年10月分）の確認で取得した。

### 2026-10-19: エージェント UI の将来についての考察（投票結果を受けて）

- 要約: 自身の投票「チャットはエージェント UI の最終形か」への回答（約70%が「いいえ」）を受けて、見解を述べた。回答者の立場は、エージェントを「自分の心の拡張（サイボーグ）」と見る派と、将来のエージェントを「独立した人工の存在」と見る派に分かれつつある。前者は BCI 等で入力の壁が消える未来を想像し、後者は同僚や家族との協働が会話で成り立つことを根拠に、チャット（音声を含む）が最終形でもおかしくないとする。本人はどちらの側とも明言していない。
- 原文引用: "one that sees agents as an extension of their own mind"
- 情報源: x-agent-ui-poll-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 対象外（本人の見解そのものが主題。投票結果の数字は本人の集計の自己申告）
- 主張の状態: 新規
- メモ: 投票そのものは 2026-10-17 の投稿（信頼の4層と同日の別の投稿）。X 調査（2026年10月分）の確認で取得した。

### 2026-10-23: Grok Bot のコストの主因は routines だと返信

- 要約: @itsnotmannyy／@bot への返信で、Grok Bot のコストは routines（定期実行）が嵩むことが主因だと述べ、対策として高額なルーチンの確認とボット同士のメッセージの削減に言及した。
- 情報源: x-grokbot-cost-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の自己申告）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。当初は台帳のみの記録だったが、2026-10-30 の検証スクリプトの指摘で統合漏れが判明し、項目化した。

### 2026-10-24: Cursor Projects を27個運用していると回答

- 要約: @JackEllis への返信で、Cursor Projects を27個運用していると回答した。本人の作業環境の規模を示す数字である。同日の他の返信でも、プロジェクトの立ち上げやメールの確認とトリアージを @bot（Grok Bot）へ指示する様子が複数確認できる。
- 原文引用: "i love projects so much! i'm up to 27 right now"
- 情報源: x-cursor-projects-27-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の自己申告）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-25: ボット同士を協働させる使い方を共有

- 要約: 自分のボット同士を協働させることが好きだと投稿した（Slack のスクリーンショット付き）。ボットを Slack へ追加し、チームメイトのように一緒に働くという使い方である。10月29日には @nathanbarry への返信で、現状は Team Bot が必要だが、近く任意のボットを Slack へ追加できるようになり、ボット同士も協働できると説明している。
- 原文引用: "one of my favorite things to do is to have our bots collaborate with each other!"
- 情報源: x-bots-collaborate-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: Sandcastle の Team Bot 運用（x-sandcastle-direct）や「First mile and last mile」のループ（x-first-mile-user-copy）と整合する
- 主張の状態: 新規
- メモ: 同日、別の返信では pstack を継続的に更新・簡素化していること、モデルが賢くなるほど指示は少なくて済み、スキルは最終的に保存済みプロンプト程度まで縮むという見通しも述べている（x-pstack-simplification-direct）。

### 2026-10-26: 経歴の小片（Excel が入口、金融のインターンで転向）

- 要約: 返信群で、Excel がプログラミングへの入口だったこと、作り込んだスプレッドシート作りの楽しさ、Excel とコーディングでは見え方が違うこと、金融のインターンを経験して金融の道から離れたことを述べている。本人の経歴の初期部分にあたる一次発言である。
- 原文引用: "excel was my gateway to programming"
- 情報源: x-excel-finance-direct
- 出所の確かさ: 高（本人の X 返信3件を 2026-10-30 に直接確認）
- 内容の裏付け: なし（本人の自己申告）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。当初は台帳のみの記録だったが、2026-10-30 の検証スクリプトの指摘で統合漏れが判明し、項目化した。

### 2026-10-26: エージェント時代の信頼性あるソフトウェア構築（形式検証への関心）

- 要約: Ron Minsky（Jane Street）の講演「Now more than ever: building reliable software in the age of agents」の要点をまとめて共有した。型はエージェントへの最良のフィードバックの一つであり、不正な状態を型で表現不能にすればコードベース全体へ規則を強制できること、プロパティベーステストや fuzz、決定的なシミュレーションテスト、振る舞いを可読にする expect tests の有用性、形式的検証はエージェントの登場で費用対効果が変わったこと、が要点である。同日の返信では、本番投入に近い厳密で検証可能な言語は Rust + Verus が最も近いという見立てと、Jane Street の OxCaml と形式検証への関心も述べている。
- 原文引用: "agents thrive on feedback, and types are one of the best kinds"
- 情報源: x-yminsky-talk-direct、x-fv-maturity-direct、x-fv-sync-direct、yt-yminsky-bugbash
- 出所の確かさ: 高（本人の X 投稿と返信を 2026-10-30 に直接確認）
- 内容の裏付け: 講演そのものの実在と題名・話者は、YouTube の録画（yt-yminsky-bugbash）と BugBash 2026 公式アジェンダで 2026-10-30 に確認した。要約の各点は講演の書き起こしの主題とも大筋で一致する。型と制約、検証の階層という本人の従来の主張とも整合する
- 主張の状態: 新規（本人の関心が Jane Street 系の形式手法へ及んでいることが一次発言で判明した）
- メモ: 2026-10-23 の返信でも、形式検証の革新とコード／仕様の同期について言及していた（x-fv-sync-direct）。X 調査（2026年10月分）の確認で取得した。

### 2026-10-28: X アカウント管理ボット「tibot」を公開

- 要約: 自分の X アカウントの運用を補助する Team Bot「tibot」を共有した。自分やキーワードに言及する投稿をタグの有無を問わず集め、1日1回（または時間単位）の短いダイジェストを出し、スパムやノイズを除き、外国語の投稿を翻訳し、荒らしや abuse を自動でブロックする。投稿の代行はせず、投稿と記事はすべて本人が手で書いていると明言している。
- 原文引用: "i still write all my posts and articles by hand"
- 情報源: x-tibot-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: 対象外（本人の道具の公開そのものが主題。運用の実態は本人の自己申告）
- 主張の状態: 新規
- メモ: 本人の生活・運用面での AI 利用の一例。X 調査（2026年10月分）の確認で取得した。

### 2026-10-28: Grok Bot チーム全体で1日に複数百件の PR を出すと投稿

- 要約: Grok Bot チームの出荷ペースについて投稿した。「正しいことを簡単なことに」するようエージェントに優しいコードへ投資してきたこと、エンジニア・デザイナー・PM の全員が1日に複数百件の PR（バグ修正、体験の磨き込み、高速化と信頼性）を出していること、失敗からは学んでボットが同じ間違いを繰り返さないようワークフローを改善すること、トークン消費の行き先として「品質と速度の両立」が業界最良の例だと考えていることを述べている。
- 原文引用: "engineers, designers, and PMs all contribute multiple hundreds of PRs a day"
- 情報源: x-team-prs-direct
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: なし（チーム全体の数字は本人の自己申告であり、個人の月間 PR 件数の主張（oq-001）とは単位の異なる別の数字）
- 主張の状態: 新規
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-29: コメント禁止の理由と例外を返信で説明

- 要約: @erikdunteman への返信で、コードベースでコメントを禁止した理由を説明した。エージェントはコメントを使って安易なハックを正当化し、気づけばそのハックが全体に広がってしまう、というのが理由である。同日、別の返信で例外も示した。上流の issue や RFC 等への URL を含むコメントと、法律・ライセンス関係のコメントは許容される。
- 原文引用: "agents love justifying their lazy hacks with comments, and before you know it the hack spreads everywhere"
- 情報源: x-comments-reason-direct、x-comments-exceptions-direct
- 出所の確かさ: 高（本人の X 返信を 2026-10-30 に直接確認）
- 内容の裏付け: 2026-08-28 の本人の主張（x-comments-ban-user-copy）および固定投稿の講演での説明（音声確認済み）と整合する
- 主張の状態: 再確認された（禁止の理由と例外の範囲が一次発言で具体化した）
- メモ: X 調査（2026年10月分）の確認で取得した。

### 2026-10-30: /statechart スキルが安定版になったと告知（pstack v0.15.36）

- 要約: pstack v0.15.36 の /statechart スキルが安定版になったと告知した。/create-formal-verification-skill と組み合わせ、状態機械や分散システムを抽象的にモデル化してバグを探す用途である。スキルには小さな TLC コンパイラが含まれ、記述を小さな中間表現へ下げて mermaid 記法へ出力するバックエンドを持つ。本人はこのスキルで実際のバグを2件見つけたと述べている。
- 原文引用: "the /statechart skill in pstack v0.15.36 is now stable and ready for use!"
- 情報源: x-statechart-direct、x-statechart-teaser-direct、github-cursor-plugins-pstack
- 出所の確かさ: 高（本人の X 投稿を 2026-10-30 に直接確認）
- 内容の裏付け: あり（/statechart スキルの実在を cursor/plugins の harness 移植版で 2026-10-30 に確認した。GitHub API のツリーによる）。v0.15.36 という版数と、バグ2件の発見は本人の自己申告
- 主張の状態: 新規
- メモ: 前史として、2026-10-19 に /create-formal-verification-skill が発表され（別項目）、2026-10-21 には statechart を描かせて TLA+ でバグを探す手法の投稿（x-statechart-method-direct）、2026-10-23 にはコンパニオンスキルの予告があった。X 調査（2026年10月分）の確認で取得した。


### 2026-10-31: 「コードは激しい流れのように書かれる」と改めて表明し、/statechart の共有を呼びかけ

- 要約: Joseph Cox 氏の投稿（Proton CTO の AI マニフェストに関する記事）への引用投稿で、より速いペースに適応するため多くのソフトウェアの再構築・書き直しが必要になり、コードは一滴ずつではなく連続した流れのように書かれるようになる、コードベースは有機的なアーキテクチャになり、エージェントが活躍できるよう制約とガードレールを設計して混乱を制御すべきだ、コーディングの死を悼む時代はとうに過ぎた、と述べた。同日、ソフトウェアは保守が必要で人の嗜好が変わるため（ユーティリティとライブラリを除く）人間向けソフトウェアは常に変化するという見解を返信で示し、/statechart で作ったチャートと /create-formal-verification スキルで見つけたバグの共有を呼びかけた。
- 原文引用: なし（ブラウザ報告が要旨のみのため、原文の短い引用は未取得）
- 情報源: x-coding-dead-torrent-direct、x-software-always-changes-direct、x-statechart-share-call-direct
- 出所の確かさ: 高（本人の X 投稿・返信・引用投稿を 2026-10-31 に直接確認）
- 内容の裏付け: 主張・見解の表明であり、発言の存在は直接確認した。有機的なアーキテクチャの考え方は 2026-07-19 の本人の投稿と同系統である
- 主張の状態: 再確認された（有機的アーキテクチャと「コーディングの死」をめぐる見解は 2026-07-19／2026-09-26 の表明の再確認）。/statechart の共有呼びかけは新規
- メモ: 直近分の前方確認（ブラウザ実行はランタイム実測 2026-10-31 11:21〜11:30 JST、X の制限表示なし）で取得した。10月31日分は同日09:19の投稿までを確認済みで、それ以降の投稿は未確認（次回確認の対象）。
### 2026-11-01: Grok bot の作り方とチーム管理のガイドを投稿し、routine による能動化を続編で説明

- 要約: 未明に、質の高い Grok bot の作り方とチーム管理についての短いガイドを投稿した。骨子は、少数の良い bot で十分なこと、スキルを指示として与えること、非公開リポジトリでのスキル保存、各種アクセスの付与、作業の棚卸しと自動化である。その続編では、定期的・購読型の routine で bot を能動的にすること、間隔の目安、イベントの絞り込み、作業のコード化・スキル化と保存、共有方法、管理者としての品質管理を述べた。同時間帯の他の7件は短い返信・歓迎・賛意などで、台帳にのみ記録した。
- 原文引用: なし（ブラウザ報告が要旨のため、原文の短い引用は未取得）
- 情報源: x-grok-bot-guide-nov01-direct、x-grok-bot-routines-nov01-direct
- 出所の確かさ: 高（本人の X 投稿・返信を 2026-11-01 に直接確認）
- 内容の裏付け: なし（方法論の表明。ガイド投稿のカードリンクの遷移先は x.ai の bot 紹介ページと確認したが、ページ内容の精査はしていない）
- 主張の状態: 新規（bot チーム運用の考え方は既存の pstack・自動化の表明と同方向）
- メモ: 前方キャッチアップ（ブラウザ実行はランタイム実測 2026-11-01 02:43〜02:52 JST、X の制限表示なし）で取得。検索：新規詳細9件・対象期間内の純粋なリポスト1件、フォロー中：新規2件（ガイド投稿と続編、検索と重複）、通知：対象期間内の新規通知1件（本文表示なし、遷移先はタイムラインで特定の1投稿への直リンクではない）。フォロー維持を確認。

### 日付不明: pstack の公開状態（cursor/plugins、2026-10-29 確認）

- 要約: エージェント向けスキル集 pstack は、本人の個人アカウントではなく Cursor 公式プラグインリポジトリ cursor/plugins の pstack ディレクトリで公開されている（MIT ライセンス）。入口は /poteto-mode で、プレイブック 23 種、スキル群、原則（principles）24 件、サブエージェント 2 種（poteto-agent、Comment Sicko）、自動化パック「benny」を含む。本人は README で、AI が粗いコード（slop）を量産するという見方に同意し、「速く行きたければ、まず深く行け」とする立場、コード行数の最大化ではなく「少なく、より高品質に書く」ことが目標だと明示した。検証の原則では、成果物そのもので確かめることを求めている。計画専用スキルを意図的に入れていない理由として、計画を信じていないことと「最良の仕様はコードである」ことを挙げている。公開日そのものはリポジトリのページから確認できなかったため日付不明とし、ここに記すのは 2026-10-29 確認時点の README の状態である。
- 原文引用: "pstack is my answer. these are the same skills i use every day to ship high quality code at Cursor." / "if you want to go fast, go deep first." / "i don't believe in planning. the best spec is code."
- 情報源: github-cursor-plugins-pstack
- 出所の確かさ: 高（本人が執筆した README を原典リポジトリで直接確認）
- 内容の裏付け: なし（「Cursor で毎日使っている」などの勤務実態は本人の自己申告。ただし成果物の存在と内容そのものはリポジトリで直接確認できる）
- 主張の状態: 新規
- メモ: oq-005（pstack の公開範囲）はこれで解決し、解決済みへ移した。README は更新され続けており、モデル名（既定のパネル等）の記述は確認時点のもの。

### 日付不明: 講演セッション（同一講演の再編集 2 件）— 音声確認済み

- 要約: 2件の動画（yt-session-ojP3Mabj75E、掲載は第三者チャンネル「Get into AI」／yt-session-PcO998TSzIs、掲載は第三者チャンネル「Ai insider」）は、別々の収録ではなく同一講演の再編集である。2026-10-29 に音声をサンプリング確認した。スライドに「Lauren Tan / Software engineer | SpaceXAI」と表示され、司会者が本人に「Lauren」と呼びかけ、登壇者が Cursor の Agent Window（内部名 Glass）と自作プラグイン pstack について一人称で語るため、話者は本人とみられる（ただし確認範囲に口頭での自己紹介はない）。講演時点で「Cursor に入って5か月、Agent Window を担当、その前は Meta」と語る。内容の柱は、信頼曲線（Trust Curve）、検証（エージェント自身がコードを実行し、トレースやスナップショットで動作確認できること）、実務者のように働ける高品質なスキル（pstack、feature map 等）、エージェントに優しいアーキテクチャ、非技術職にとって使いやすい入口としての GrokBot である。本人が音声で述べた数字は、先月1,000件の PR、今月は12日時点でほぼ800件が land、今朝20件が land、検証できない状態では100体のエージェントは spawn できない、というものである。「15+」「21+」というエージェント数はタイトル・説明文だけの数字で、確認範囲の音声では本人の発言として確認できなかった。
- 原文引用: 引用なし（確認は音声の聴き取りによるもので、逐語の書き起こしではないため）
- 情報源: yt-session-ojP3Mabj75E、yt-session-PcO998TSzIs
- 出所の確かさ: 中（掲載は第三者の再編集だが、音声と画面表示で話者と内容の骨子を確認した。口頭の自己紹介は未確認）
- 内容の裏付け: なし（PR 件数等は本人の自己申告）
- 主張の状態: 新規
- メモ: 聴き取り範囲は動画1が冒頭約10〜15分・中盤と終盤の各約3分、動画2が冒頭約10分・中盤と終盤の数分ずつ。全編の逐語確認ではない。同一講演の再編集であるため、2件を独立した証言として数えない。原典（イベント公式の録画）の所在は未確認（oq-006）。講演の正確な日付も未確認（Cursor 入社5か月時点という本人の発言が手がかり）。

### 日付不明: スタジオセッションで Dune の設計原則と「信頼」を解説（第三者の再編集コピー、フレーム確認）

- 要約: SpaceXAI のスタジオで、本人が自分の資料を画面共有しながら約57分にわたって解説するセッションの録画（第三者 @ecommartinez が字幕を焼き込んだ再編集コピー。ユーザー提供の写しで、2026-10-30 にフレーム8点を確認して同定した。原典のイベント名と日付は未特定）。前半は「エージェントの数と信頼」の曲線と「how do i trust my agents more?」——検証（evals）、pstack のような高品質スキル、エージェントに優しいアーキテクチャへのリファクタリング——を説く。後半は内部フレームワーク Dune の設計文書「Agent-friendly architecture」を読み進める：Dune は「文脈の狭い貢献者」が局所的には正しく見える変更で大域的に正しい変更を壊すことを前提に設計され、5つの原則に従う。(1) 正規の経路は近道より判断が少なくて済む。(2) 禁止された依存関係は機械的に失敗する。(3) 永続する値はすべて、書き手が1つに明らか。(4) 新規のプロダクト作業は共有ルートに分岐を足さず、独立したファイルを足す。(5) 例外は狭く、明示的で、アーキテクチャ変更としてレビューされる。あわせて、Feature が所有フォルダを持ち、Entrypoints と Transcript cards が共有台帳への登録ではなくファイルから発見されること、パッケージは sand/dune に置かれアプリ本体は sand/src で、「Dune はアプリケーションのコードを決して import しない」ことが示された。終盤には信頼の階層の手書きリスト（コードベース／静的解析／ルール・bugbot／スキル／スタイルガイド）も映る。
- 情報源: x-ecommartinez-session-user-copy
- 出所の確かさ: 本人の映像と自作資料の画面（第三者の再編集コピーをユーザーが提供）
- 内容の裏付け: 本人申告のみ（Dune の内部設計は公開情報で独立に裏付けられない。信頼の枠組み自体は 2026-10-17 の投稿ほかの本人の一次資料と整合する）
- 主張の状態: 新規（Dune の5原則は初出の具体化）
- メモ: 音声の全編確認は未実施（フレーム確認のみ）。原典の特定は oq-018 として継続する。

### 日付不明: QCon San Francisco 2018 で「Learning to Love Type Systems」を講演（2026-10-29 確認）

- 要約: QCon San Francisco 2018 で、講演「Learning to Love Type Systems: Swipe Left, Uncaught TypeError」を行った。QCon 公式アーカイブに講演概要とスピーカー紹介（Engineering Manager @Netflix）が残っている。講演の正確な日付と録画の所在は未確認。
- 原文引用: "Sometimes, undefined is not a function."（講演概要の冒頭）
- 情報源: qconsf-2018-type-systems
- 出所の確かさ: 高（会議公式アーカイブで確認）
- 内容の裏付け: 対象外（講演の存在自体が主題）
- 主張の状態: 新規
- メモ: 同題の講演は DotJS 2018 でも行われた（speakerdeck-poteto のデッキ「DotJS 2018 - Learning to Love Type Systems」）。InfoQ に47分の録画が 2019-01-26 に公開されたと第三者（grokipedia-lauren-tan）が伝えるが、InfoQ 本体では未検証（oq-015）。

### 日付不明: 本人の講演スライド集（Speaker Deck）とスピーカー紹介 Gist（2026-10-29 確認）

- 要約: 本人の Speaker Deck（@poteto）に講演スライド17件が公開されている（2015年の EmberConf 等を含む）。また本人の GitHub Gist にスピーカー紹介があり、2015–2019年の登壇歴（>15 talks）、スライドと講演動画へのリンク、出演ポッドキャストの一覧（Front End Happy Hour、Hanselminutes、EmberWeekend、ElixirFountain）が本人の手でまとめられている。今回の追加収集では、この一覧が Changelog 以外のポッドキャスト出演を掘り起こす一次手がかりになった。EmberWeekend と ElixirFountain は、回単位の特定が残っている（oq-010）。
- 原文引用: "Front End Happy Hour, Hanselminutes, EmberWeekend, ElixirFountain"（Gist の「Podcasts I've been in:」の記載）
- 情報源: speakerdeck-poteto、gist-speaker-profile
- 出所の確かさ: 高（Gist は本人の GitHub アカウントの投稿であり、Speaker Deck へはその Gist から本人がリンクしている）
- 内容の裏付け: 対象外（本人の自己申告の一覧そのもの）
- 主張の状態: 新規
- メモ: Gist は Netflix 在籍時点の記述であり、最終更新日は未確認。Gist 内の講演動画リンク（bit.ly/talks-by-lauren-tan）の遷移先は未確認（oq-016）。
