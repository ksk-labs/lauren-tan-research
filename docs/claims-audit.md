# 主張の監査：ローレン・タン調査

作成日: 2026-10-29（材料は `docs/timeline.md` と `data/sources.json`。この監査では新規の裏付け取得は行っていない。材料が増えたら再分類する）

## 目的

時系列記録（timeline）に含まれる検証可能な事実の主張（所属・役職・在籍時期、日付、件数などの数字、公開物の存在と内容）を抽出し、主張ごとに裏付けの状態を分類する。意見・比喩・キャリア観などの価値判断は対象外とする。材料の中に無いことは裏付けとして数えない。

## 分類の定義

- **独立裏付けあり**: 本人以外の独立した情報源（番組・会議・媒体の公式記録、プラットフォームのメタデータ、原典リポジトリの実物など）でも確認できる。
- **本人申告のみ**: 根拠が本人の発言・ブログ・自己紹介・本人のリポジトリ記述だけであり、独立した確認が材料内に無い。
- **第三者情報のみ**: 根拠が番組側の要約・説明文や第三者の記述だけであり、本人の一次発言も独立した公式記録も材料内に無い。
- **矛盾・揺れあり**: 材料の中で、同じ対象について食い違う数字・日付・時期が併存する。
- **検証不能**: 材料だけでは真偽を判定できない（未取得・未確認であることが材料自体に明記されている場合を含む）。

## 監査表

| # | 主張の要約 | timeline の日付・見出し | 根拠の情報源 id | 裏付けの状態 | 判定理由 | 今後検証するなら何を確認するか |
|---|---|---|---|---|---|---|
| 1 | Hanselminutes #516（2016-02-26）に出演し、Ember と「Ambitious UX」について対談した | 2016-02-26: Hanselminutes #516 に出演 | hanselminutes-516、gist-speaker-profile | 独立裏付けあり | 番組公式ページ（本人以外の発行元）で出演を確認でき、本人の Gist の出演一覧とも一致する | 追加検証は不要（内容の詳細は #55 を参照） |
| 2 | hiring-without-whiteboards は 2017-03-15 に公開され、スター 52,965・コミット 2,176（2026-10-29 時点）で本人の個人リポジトリ最大のスター数 | 2017-03-15: hiring-without-whiteboards を GitHub で公開 | github-poteto-hiring-without-whiteboards | 独立裏付けあり | 作成日時と数値は GitHub のプラットフォームメタデータで確認できる | 時点が変われば GitHub API で再取得する |
| 3 | Front End Happy Hour Episode 066 に Kunal Bohra と共同ゲスト出演し、静的型システムを論じた | 2018-09-17: Front End Happy Hour Episode 066 に出演 | fehh-066、gist-speaker-profile | 独立裏付けあり | 番組フィードのショーノート（番組側記録）と本人の Gist の出演一覧の双方で確認できる | 番組公式サイトのエピソードページを直接取得する |
| 4 | Front End Happy Hour Episode 089 に共同ゲスト出演し、Netflix のスタジオエンジニアリングを語った | 2019-10-27: Front End Happy Hour Episode 089 に出演 | fehh-089 | 独立裏付けあり | ショーノートに加え、番組の dev.to 公式プロフィールのエピソード一覧でも存在を確認できる | 番組公式ページの直接取得 |
| 5 | The Changelog #386（2020-03-18 公開、収録 2020-03-06）に出演した | 2020-03-18: The Changelog #386 に出演 | changelog-interview-386 | 独立裏付けあり | 番組公式ページに全文書き起こしがあり、DEV の公式転載でも実在を確認できる | 追加検証は不要 |
| 6 | Junior to Senior（2021-02-01、39分）に出演し、当時の肩書きは Facebook の React Data Team エンジニア | 2021-02-01: Junior to Senior に出演 | juniortosenior-29 | 独立裏付けあり | 番組公式ページが肩書き付きで出演を紹介し、本人の発言引用集も掲載している | 追加検証は不要 |
| 7 | The Young Professionals Podcast #70（2021-07-11）に出演した | 2021-07-11: The Young Professionals Podcast #70 に出演 | typp-70 | 独立裏付けあり | 運営元 ADAPT の公式ゲスト一覧で出演を確認できる | 追加検証は不要 |
| 8 | React Conf 2024 の Day 1 で State of React キーノートを担当し、「Forget About Memo」を講演、React team Q&A にも登壇した | 2024-05-15: React Conf 2024 で State of React キーノートと「Forget About Memo」 | reactconf-2024-day1 | 独立裏付けあり | 公式配信のチャプターと React 公式ブログの Recap の双方で確認できる | 追加検証は不要 |
| 9 | React Conf 2025 の Day 1 キーノートで React Compiler v1.0 のリリースを発表した | 2025-10-07: React Conf 2025 のキーノートで React Compiler v1.0 を発表 | reactconf-2025-day1 | 独立裏付けあり | React 公式ブログの Recap が発表を明記し、公式配信でも所在を確認できる | 追加検証は不要 |
| 10 | noodle は 2026-02-22 に公開され、スター 564・フォーク 55・コミット 1,412、最終更新 2026-03-19（いずれも 2026-10-29 時点） | 2026-02-22: noodle を公開 | github-poteto-noodle | 独立裏付けあり | GitHub のプラットフォームメタデータで確認できる | 時点が変われば GitHub API で再取得する |
| 11 | brainmaxxing は 2026-02-27 に公開され、スター 347・コミット 3（2026-10-29 時点） | 2026-02-27: brainmaxxing を公開 | github-poteto-brainmaxxing | 独立裏付けあり | GitHub のプラットフォームメタデータで確認できる | 時点が変われば GitHub API で再取得する |
| 12 | how は 2026-04-15（JST）に公開され、スター 931・コミット 1（2026-10-29 時点）で、pstack にも同名スキルが収録されている | 2026-04-15: how を公開 | github-poteto-how、github-cursor-plugins-pstack | 独立裏付けあり | メタデータは GitHub で、同名スキルの収録は pstack の原典リポジトリの実物で確認できる | 追加検証は不要 |
| 13 | verification-skill-example は 2026-07-31（JST）に公開され、スター 177・コミット 1（2026-10-29 時点） | 2026-07-31: verification-skill-example を公開 | github-poteto-verification-skill-example | 独立裏付けあり | GitHub のプラットフォームメタデータで確認できる | 時点が変われば GitHub API で再取得する |
| 14 | Behind the Craft（2026-09-27）に Peng Zheng と共同出演し、2人は SpaceXAI で Grok Bot の担当である | 2026-09-27: Behind the Craft に出演 | behind-the-craft-grok-bot、x-poteto | 独立裏付けあり | 番組公式ページの紹介と、本人の X 自己紹介（grok bot @SpaceXAI）が互いに一致する | 追加検証は不要 |
| 15 | pstack は Cursor 公式プラグインリポジトリ cursor/plugins の pstack ディレクトリで MIT ライセンスで公開され、プレイブック 23 種・原則 24 件・サブエージェント 2 種を含む | 日付不明: pstack の公開状態 | github-cursor-plugins-pstack | 独立裏付けあり | 本人の個人アカウントではなく Cursor 公式リポジトリ上の実物を直接確認できる | README は更新されるため、時点を明記して再確認する |
| 16 | QCon San Francisco 2018 で「Learning to Love Type Systems」を講演した | 日付不明: QCon San Francisco 2018 で講演 | qconsf-2018-type-systems | 独立裏付けあり | 会議公式アーカイブに講演概要とスピーカー紹介が残っている | 追加検証は不要（日付と録画は #49・#37 を参照） |
| 17 | Speaker Deck（@poteto）に講演スライド 17 件が公開されている | 日付不明: 本人の講演スライド集とスピーカー紹介 Gist | speakerdeck-poteto、gist-speaker-profile | 独立裏付けあり | Speaker Deck 上の掲載を直接確認でき、本人の Gist から本人がリンクしている | 時点が変わればデッキ一覧を再確認する |
| 18 | no.lol の最新記事は 2020-05-12 の「This Time Is Different」で、全 33 件のうちこれ以降の新規記事は無い | 2020-05-12: 「This Time Is Different」no.lol の最後の記事 | blog-no-lol | 独立裏付けあり | 本人の主張ではなく、2026-10-29 に記事一覧を直接観察して確認した時点の観察事実であるため | 月次確認で記事一覧を再観察する |
| 19 | ブログは 2014-09 に始まり、2019-03 に Medium から Gatsby＋Netlify の自前サイトへ移行した | 2019-03-17: ブログを Medium から自前サイトへ移行 | blog-no-lol | 本人申告のみ | 移行と開始時期の根拠は本人のブログ記事の記述のみ | Medium 側のアーカイブやドメインの履歴で確認する |
| 20 | 自作プログラミング言語の字句解析器と構文解析器がほぼ完成し、作業を Twitch で配信していた | 2019-12-28: 自作プログラミング言語の開発を報告 | blog-no-lol | 本人申告のみ | 開発状況の根拠は本人のブログ記事のみ | GitHub の boba-js 等のリポジトリの履歴で確認する（同一性は #51 を参照） |
| 21 | Netflix に約4年（うちエンジニアリングマネージャー約2年）勤務し、2020-02 にマネージャーを辞してエンジニアに戻ると発表した | 2020-02-17: 「Does It Spark Joy?」Netflix のエンジニアリングマネージャーを辞任 | blog-no-lol、changelog-interview-386 | 本人申告のみ | ブログと Changelog の双方で語られているが、いずれも本人の自己申告であり、独立した裏付けは材料内に無い | 会社側の記録や第三者の報道など、本人以外の情報源で在籍期間を確認する |
| 22 | 2020 年に Facebook へフロントエンドエンジニアとして移籍する（Changelog #386 の番組内で本人が公表） | 2020-03-18: The Changelog #386 に出演 | changelog-interview-386 | 本人申告のみ | 公表した事実は書き起こしで確認できるが、移籍という内容自体は本人の発言のみが根拠 | Meta 在籍を示す本人以外の記録（会議登壇記録等）で確認する |
| 23 | 先月の実績として 2,500 件の PR を本番へ送った | 2026-10-03: Matt Pocock とのライブ対談 | yt-matt-pocock-live | 本人申告のみ | timeline に「内容の裏付け: なし（本人の自己申告）」と明記されている | 本人以外の集計（勤務先の公開統計など）が存在するかを確認する |
| 24 | 2,500 件の PR の多くは新機能ではなく「ガーデニング（手入れ）」である | 2026-10-03: Matt Pocock とのライブ対談 | yt-matt-pocock-live、atlasnote-pstack | 本人申告のみ | 対談での本人の限定づけであり、第三者要約（atlasnote）も同じ対談の要約であって独立した裏付けにはならない | PR の実物サンプルや分類統計が公開されれば確認する |
| 25 | 仕事の流れは内側／外側の二重ループで、外側を Grokbot、内側の調整役をコーディネーター・エージェントが担うという運用体制である | 2026-10-03: Matt Pocock とのライブ対談 | yt-matt-pocock-live | 本人申告のみ | 本人の職場の運用に関する説明であり、材料内では本人の語り以外に確認手段が無い | 同僚の発言や勤務先の公式資料で確認する |
| 26 | pstack の README にある「Cursor で毎日使っている」という勤務実態 | 日付不明: pstack の公開状態 | github-cursor-plugins-pstack | 本人申告のみ | 成果物の存在は実物で確認できるが、日常的に使っているという実態は本人の記述のみ（timeline にもその旨が明記） | Cursor 側の公式事例紹介などがあれば確認する |
| 27 | Gist の登壇歴は 2015–2019 年で 15 件超（>15 talks）である | 日付不明: 本人の講演スライド集とスピーカー紹介 Gist | gist-speaker-profile | 本人申告のみ | 本人が作成したプロフィールの一覧であり、件数の実数確認はしていない | Speaker Deck のデッキと各会議のアーカイブを数え合わせて照合する |
| 28 | X プロフィールの自己紹介にある経歴（grok bot @SpaceXAI、react compiler core team、prev cursor, meta, netflix）と所在地 OC | （timeline 各項目の前提として参照） | x-poteto | 本人申告のみ | 自己紹介文は本人の記述であり、経歴の各区間の裏付けは項目ごとに別途必要 | 在籍時期は oq-002 の検証（会議記録・番組紹介等）で区間ごとに確認する |
| 29 | GitHub プロフィールの bio は「Software Engineer @xai-org & @react compiler core team」である | （timeline 各項目の前提として参照） | github-poteto | 本人申告のみ | bio は本人が設定する自己申告欄であり、所属の独立した証明にはならない | 勤務先側の公式な紹介ページ等で確認する |
| 30 | brainmaxxing は工学原則 16 件とスキル 6 件を含む | 2026-02-27: brainmaxxing を公開 | github-poteto-brainmaxxing | 本人申告のみ | 件数は本人のリポジトリの README と収録内容の自己申告に基づく（メタデータ部分は #11 で裏付けあり） | リポジトリ内のファイル実数を数えて照合する |
| 31 | Hanselminutes #516 出演当時の肩書きは DockYard の Senior Developer | 2016-02-26: Hanselminutes #516 に出演 | hanselminutes-516 | 第三者情報のみ | 番組公式ページ側の紹介文による肩書きであり、本人の一次発言での確認は材料内に無い | 当時の本人のブログや DockYard 側の記録で確認する |
| 32 | Front End Happy Hour Episode 070 に出演し、公開日は 2018-11-25 | 2018-11-25: Front End Happy Hour Episode 070 に出演 | fehh-070 | 第三者情報のみ | 番組フィードのショーノート転載と第三者のエピソード一覧の表記のみで、番組公式ページの直接取得ができていない | 番組公式サイトのエピソードページを直接取得する |
| 33 | single-threaded の回「Lauren Tan on Manager vs. Individual Contributor」（2021-03-24、41分）に出演した | 2021-03-24: single-threaded に出演 | single-threaded-lauren-tan | 第三者情報のみ | 番組フィードの転載（Listen Notes）でのみ確認し、番組公式ページの直接取得は未了（timeline の出所の確かさも「中」） | 番組公式ページ（Anchor 等）を直接取得する |
| 34 | 番組説明による経歴紹介：Monash 大学で Bachelor of Commerce を取得し、メルボルンで UX デザイナーを経て渡米した | 2021-07-11: The Young Professionals Podcast #70 に出演 | typp-70 | 第三者情報のみ | 運営元の番組説明文の記述であり、本人の発言の引用ではない | 本人のブログやインタビューでの自己言及を探す |
| 35 | Behind the Craft で、2人が使うボットは 14 である | 2026-09-27: Behind the Craft に出演 | behind-the-craft-grok-bot | 第三者情報のみ | 「14」は番組公式ページのタイトルと番組側要約の数字であり、本人の逐語発言は未確認（timeline に明記） | 番組の音声・動画を精査し、本人が数を述べた箇所があるかを確認する |
| 36 | 彼女の eng lead bot の名前は「Matcha」で、Dr. Eggbot 等の個別ボットが存在する | 2026-09-27: Behind the Craft に出演 | behind-the-craft-grok-bot | 第三者情報のみ | 個別ボットの詳細は番組側要約のみで、本人の逐語引用は未確認（timeline に明記） | 番組の音声・動画で本人の発言として確認する |
| 37 | QCon SF 2018 の講演録画が InfoQ に 2019-01-26 に 47 分の動画として公開された | 日付不明: QCon San Francisco 2018 で講演 | grokipedia-lauren-tan、qconsf-2018-type-systems | 第三者情報のみ | 第三者（grokipedia）の伝聞のみで、InfoQ 本体では未検証（oq-015） | infoq.com 本体で該当ページを検索・取得する |
| 38 | セッション録画 2 件の説明文が伝える内容（本人が GrokBot エージェントチームを運用する等の紹介） | 日付不明: YouTube のセッション録画 2 件 — 存在のみ確認 | yt-session-ojP3Mabj75E、yt-session-PcO998TSzIs | 第三者情報のみ | 説明文は掲載チャンネル側の宣伝文体であり、本人の発言として扱える一次テキストは取得できていない | 字幕・本文を取得し、本人の発言部分を特定する |
| 39 | 先月の PR 件数は 2,500 件なのか約 2,000 件なのか | 2026-10-03: Matt Pocock とのライブ対談／固定投稿の講演 | x-pinned-talk-2026-09、yt-matt-pocock-live | 矛盾・揺れあり | 講演タイトル（固定投稿）は 2,500 件だが講演内では約 2,000 件と発言し、対談でも 2,500 件を実績としつつ「2,000 or however many」と概数でも語る。使い分けの説明はあるが、厳密な実数としては両表記が併存する（oq-001）。（2026-10-29 追記: 本人の長文ガイド Part 1 の全文でも「2,000 PRs a month」と書かれていることを確認した。本人の文章での標準表記は 2,000 という構図が一次文章で裏付けられた） | 書き起こしが得られた時点で発言箇所を逐語確認し、数え方の定義（対象期間・対象リポジトリ）の言及があるかを確認する |
| 40 | Cursor への入社は 2026 年 3 月か 2026-04 か | 2026-10-03: Matt Pocock とのライブ対談 | yt-matt-pocock-live、grokipedia-lauren-tan | 矛盾・揺れあり | 対談では本人が Cursor 入社を「3月」と語る一方、第三者の経歴情報では 2026-04 の入社とされる（oq-002 の未解消部分）。（2026-10-29 追記: 本人の発言とされる「3月末」と公開プロフィールの参加日 2026-03-22 という手がかりが増え、3月側の材料が強まった。一次確認は未了） | 本人の X 投稿や Cursor 側の公式な紹介など、時期を特定できる一次情報で確認する |
| 41 | GrokBot のエージェント数は「15+」か「21+」か | 日付不明: YouTube のセッション録画 2 件 — 存在のみ確認 | yt-session-ojP3Mabj75E、yt-session-PcO998TSzIs | 矛盾・揺れあり | 第三者の掲載チャンネルの説明文同士で数が食い違う（15+ と 21+）。本人の主張同士の矛盾ではなく、第三者記述の食い違いである点に注意（oq-006）。（2026-10-29 追記: 音声確認でも 15+ と 21+ のどちらも本人の発言として確認できなかった。第三者だけの数字であることが強まった） | 原典（イベント公式の録画・資料）を特定し、本人の発言での数を確認する |
| 42 | Front End Happy Hour Episode 066 の公開日は 2018-09-17 か 2018-09-16 か | 2018-09-17: Front End Happy Hour Episode 066 に出演 | fehh-066 | 矛盾・揺れあり | フィードの記録は 2018-09-17（UTC）だが、米国表記では 2018-09-16 とされる場合がある（時差による表記差の可能性） | 番組のフィードの pubDate の原文を確認し、表記の基準（UTC／現地）を統一する |
| 43 | 自作言語の記事の日付は 2019-12-28 か 2019-12-27 か | 2019-12-28: 自作プログラミング言語の開発を報告 | blog-no-lol | 矛盾・揺れあり | サイト内の表記不整合：記事の表示日は 2019-12-28、URL スラッグは 2019-12-27 で 1 日ずれる | サイトのフィードや記事メタデータで発行日時を確認する |
| 44 | 「Does It Spark Joy?」の日付は 2020-02-17 か 2020-01-17 か | 2020-02-17: 「Does It Spark Joy?」Netflix のエンジニアリングマネージャーを辞任 | blog-no-lol | 矛盾・揺れあり | サイト内の表記不整合：表示日は 2020-02-17、URL スラッグは 2020-01-17 で月がずれる | サイトのフィードや記事メタデータで発行日時を確認する |
| 45 | 「This Time Is Different」の日付は 2020-05-12 か 2020-05-11 か | 2020-05-12: 「This Time Is Different」no.lol の最後の記事 | blog-no-lol | 矛盾・揺れあり | サイト内の表記不整合：表示日は 2020-05-12、URL スラッグは 2020-05-11 で 1 日ずれる | サイトのフィードや記事メタデータで発行日時を確認する |
| 46 | Matt Pocock 対談の未確認区間（約23〜34分、約57〜60分）に含まれる発言内容 | 2026-10-03: Matt Pocock とのライブ対談 | yt-matt-pocock-live | 検証不能 | 文字起こし本文が取得できず、聴き取り確認済み区間が限られるため、その区間の主張は判定材料が無い（oq-008） | 字幕・書き起こしを取得するか、該当区間の音声を聴き取って確認する |
| 47 | pstack が最初に公開された日 | 日付不明: pstack の公開状態 | github-cursor-plugins-pstack | 検証不能 | リポジトリのページから公開日を確認できなかったため、timeline でも「日付不明」とされている | cursor/plugins のコミット履歴で pstack ディレクトリの初出を確認する |
| 48 | YouTube のセッション録画 2 件が公式チャンネルの掲載かどうか | 日付不明: YouTube のセッション録画 2 件 — 存在のみ確認 | yt-session-ojP3Mabj75E、yt-session-PcO998TSzIs | 検証不能 | 掲載チャンネルの公式性が未確認で、第三者再編集の疑いがある（oq-006）。（2026-10-29 追記: 音声確認により、両動画は同一講演の第三者再編集であり公式掲載ではないことを確認した。本項目の分類は監査時点の記録であり、残る未確認は原典の所在のみ） | 掲載チャンネルの運営主体と、原典イベントの公式録画の所在を確認する |
| 49 | QCon SF 2018 の講演が行われた正確な日付 | 日付不明: QCon San Francisco 2018 で講演 | qconsf-2018-type-systems | 検証不能 | 公式アーカイブに講演の存在はあるが、正確な日付は未確認（timeline に明記） | 公式アーカイブのスケジュール情報や当日のプログラムで確認する |
| 50 | noodle と pstack の関係（後継か、別系統か、併用か） | 2026-02-22: noodle を公開 | github-poteto-noodle、github-cursor-plugins-pstack | 検証不能 | 両方の README を確認したが相互への言及は読み取れなかった（oq-009） | 本人の X 投稿や対談での説明を探す |
| 51 | ブログ記事の自作言語と GitHub の boba-js／monkers が同一の言語かどうか | 2019-12-28: 自作プログラミング言語の開発を報告 | blog-no-lol | 検証不能 | 記事では同一であることが明言されていない（timeline のメモに明記） | 各リポジトリの README や本人の言及で対応関係を確認する |
| 52 | verification-skill-example は pstack の検証スキル群に対応する公開実例かどうか | 2026-07-31: verification-skill-example を公開 | github-poteto-verification-skill-example、github-cursor-plugins-pstack | 検証不能 | 「対応する公開実例とみられる」が、対応関係は README では明言されていない（timeline のメモに明記） | 本人の言及や両リポジトリ間のリンクを確認する |
| 53 | スピーカー紹介 Gist の最終更新日 | 日付不明: 本人の講演スライド集とスピーカー紹介 Gist | gist-speaker-profile | 検証不能 | Gist は Netflix 在籍時点の記述であり、最終更新日は未確認（timeline に明記） | Gist のリビジョン履歴を確認する |
| 54 | Gist 内の講演動画リンク（bit.ly/talks-by-lauren-tan）の遷移先 | 日付不明: 本人の講演スライド集とスピーカー紹介 Gist | gist-speaker-profile | 検証不能 | この環境では bit.ly への取得ができず、遷移先を確認できていない（oq-016） | 遷移先に到達できる手段でリンク先のプレイリスト等を確認する |
| 55 | EmberWeekend と ElixirFountain の出演回の特定（回番号・公開日） | 日付不明: 本人の講演スライド集とスピーカー紹介 Gist | gist-speaker-profile | 検証不能 | 本人の Gist の一覧に出演自体は記載があるが、回単位の特定と公式ページでの確認ができていない（oq-010） | 両番組のアーカイブやフィード記録から該当回を特定する |
| 56 | Hanselminutes #516 の書き起こしに含まれる発言内容の詳細 | 2016-02-26: Hanselminutes #516 に出演 | hanselminutes-516 | 検証不能 | 公式ページに書き起こしは存在するが未精読であり、取得したのは番組側の説明文のみ（timeline に明記） | 公式ページの書き起こしを精読する |

## 集計

- 抽出した主張の総数: 56 件
- 独立裏付けあり: 18 件（#1〜#18）
- 本人申告のみ: 12 件（#19〜#30）
- 第三者情報のみ: 8 件（#31〜#38）
- 矛盾・揺れあり: 7 件（#39〜#45）
- 検証不能: 11 件（#46〜#56）

## 2026-10-29 追記（情報源の格付け訂正）

- galaxy-session-book は当初「公式セッションブック」と目されていたが、実物確認の結果、Yash Kavaiya（コミュニティ）による非公式の書き起こし集成だった（表紙に "not an official xAI publication" と明記）。格付けを 2 から 3 へ訂正した。本書を単独根拠にしていた主張は無いため、56件の分類への影響はない。あわせて、Galaxy の「Grok Bot for Engineering」セッションの登壇者は Lingxi であり彼女ではないことを確認した（要約記事等で彼女の登壇と誤認しないための注記）。公式リプレイ3件を galaxy-replays として格付け1で新規登録した。
