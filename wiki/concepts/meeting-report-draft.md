---
title: "月次報告の下書き"
name: meeting-report-draft
type: concept
summary: "進行中の作業、これから確かめること、相談の候補を置く下書き。月が変わったら、済んだ項目を前の月の報告ページへ移す"
sources:
  - meeting-minutes.md
  - source-code.md
  - source-review-findings-2026-10-16.md
  - code-health-review-2026-10-18.md
  - claude-provider-experiment-output-2026-10-17.md
  - issue-backlog-audit-2026-10-12.md
  - issue-backlog-audit-2026-10-28.md
  - sprint-group1-prs-2026-10-29.md
  - stale-issue-disposition-2026-11-02.md
---

## 目的

このページは、**AI エージェントが進めた作業を、人が短時間でつかむための下書き** である。Issue / PR / CI / wiki の更新は散らばるので、作業のたびにここへ要点を寄せ、月ごとの報告にまとめる。

「全部の変更履歴」ではなく、**共有したい判断と進み具合だけを残す**。詳しい根拠は各 concept / analysis / source ページへリンクする。

## 使い方

- 1 項目は 2〜4 行で、`やったこと / 現在地 / 次の一手` が分かる粒度にする。merge 済みか進行中かを明記し、issue 番号・PR 番号などの検索キーを残す
- 同じテーマで新しい情報が来たら、新しい項目を足さずに既存の項目を書き換える
- 項目は状態で置き場所を分ける。進行中の作業は「進行中」、終わった作業は「今月済んだこと」、人の返事や画面での確認を待つものは「これから確かめること」、チームの判断が要る論点は「相談の候補」
- **月 1 回、区切る**。月が変わって最初にこのページを触る人（またはエージェント）が、「今月済んだこと」を前の月の `wiki/concepts/meeting-report-YYYY-MM.md` へ移す。残る確認は「これから確かめること」に 1 行で引き継ぎ、「過去の報告」にリンクを足す。会を開くかどうかには左右されない

## 進行中

- **パブコメ支援など 5 件の設計（[#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302)・[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)・[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308)・[#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156)・[#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042)、一部を実装）**：順番と最初の PR を決めた。[#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) の最初の PR（パブコメ用の設定 [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1381)）は 2026-12-28 に main 済み。[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) の最初の PR（無作為に選ぶ設定 [#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394)）は 2026-12-29 に main 済み。[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) と [#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042) は最初の PR を出した（未 merge、「進行中」を参照）。残る [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) は未実装。同じ文面の意見の束ねは、手元のデータでは完全一致がほぼ 0 件なので最後にする（[[remaining-five-issues-design-2026-12-28]]）
- **公式サイトの「プロジェクトの歴史」を年表に刷新する（2026-12-25、進行中）**
  - 計画は [website #246](https://github.com/digitaldemocracy2030/website/issues/246)。週次レポートのリンク集から、出典つきの節目の年表に変える。並び順などの方針は nishio が了承した
  - [website PR #247](https://github.com/digitaldemocracy2030/website/pull/247)：年表（10 件）を作り、週次レポートは URL を変えずに月ごとに畳んだ。月ごとに一行要約も付けた（根拠は [[dd2030-monthly-activity-2025-03-2026-04]]）。いどばたの項目は、広聴AIが v2.0 からなのに合わせ、v1.0.0 から v2.0.0 に差し替えた（未 merge）
  - [website PR #248](https://github.com/digitaldemocracy2030/website/pull/248)：終わったサミットへのリンクをフッターから外した（merge 済み）
  - [website PR #249](https://github.com/digitaldemocracy2030/website/pull/249)：週次レポート 218 ページに見出しと「AI が要約した当時の記録」という注意書きを付け、サイト内検索から外す（未 merge）
  - 次に見ること：年表 10 件と月ごとの一行要約の、選び方と文面。年表の PR の merge 後に英語版（段階 3）へ進む
- **KJ法のグループ編成（2026-12-24、進行中 `codex/kj-bottom-up`）**。一次判定と大きな束の再検討を分けたCLI試作を本体の公開ブランチに保存し、取得・実行手順を追記した。公開データ 1,093 枚での実行（2026-11-27）の結果も記録した。126 束になり、再検討 438 回のうち否決は 2 回、表札は 126 のうち 37 が同じ内容の言い換えだった。束の良し悪しは、人がまだ評価していない。[[kj-method-broadlistening-framing-2026-05-25]]
  - 手作業で束を組み替える案では、架空の窓口の意見3枚をKozanebaに渡し、表札つきの2枚と単独の1枚を読み込めることを確認した。広聴AIからの自動出力は未実装。
- **CLI で Claude を使う（[#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415)、[#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042) の最初の PR、2026-12-29、未 merge）**：抽出・ラベル・要約を Claude で行い、埋め込みは手元で計算する。管理画面からは選べない。設定が足りなければ、料金がかかる前に止まる。実際の Anthropic の API では未確認で、[#1414](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1414) で確認をお願いしている
- **争点を探す CLI の試作（2026-12-29、試作扱い、draft PR [#1419](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1419)）**：分析結果から、参加者の賛否が割れる点を探す。立場の分かっている 60 人では最大の対立を見つけ、賛否の取り違えは 0 人。実際の投票がある英語データでは、争点 6 件のうち 3 件が見かけの対立だった。両立する意見が多い争点を外す確認も試したが、別の 17 会話では外した 20 件中 18 件が本物の対立だったので、既定では外さず、ぶつかる意見の組を根拠として見せる形にした。同じ 17 会話では、争点 52 件中 47 件が投票でも逆向きだった。analysis-core には入れず、いったん試作として draft のまま置く（nishio の判断）。[[crux-upper-groups-prototype-2026-12-29]]、[[crux-pair-check-2026-12-29]]
- **意見検索で一致した文言を強調する（[#1421](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1421)、PR [#1430](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1430)、2027-01-03、未 merge）**：リストでは背景色、散布図の吹き出しでは太字で、検索語と一致した箇所を示す。一致の規則は絞り込みと同じ。手元の画面で確認済み、CI は成功。CodeRabbit が回数の上限でまだレビューしていないので、通ってから merge する
- **LLM 直接グルーピングのレポートで「濃い意見」の絞り込みを出さない（[#1427](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1427)、PR [#1431](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1431)、2027-01-03、未 merge）**：Issue の案 B（ビューア側の手当て）。直す前は、10 グループの見本で、件数が少ないほうから 2 つだけが「濃い意見」として残った。作成済みのレポートにも効くのはビューア側の手当てだけなので、案 A（分析の側で密度を計算する）より先に要ると考えた（AI の判断）。結果の見え方が変わるので、人の確認を待つ。次に見ること：出さない形でよいか、値そのものをどうするか

## 今月済んだこと

2026-12 までの分は [[meeting-report-2026-12]] に移した。

- **PR を 6 本 merge した（2027-01-01）**：外部からの [#1422](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1422)・[#1423](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1423)、README のリンク切れ [#1424](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1424)、依存の更新 [#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426)、処理時間と token 数の要約を表示する `kouchou-usage-summary`（[#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401)、送信も保存もしない）、割り当てが欠けた意見を聞き直す修正（[#1399](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1399)）。main の CI は成功。次は、要約のコマンドを PyPI に公開してからの募集
- **「未分類」の画面を確かめ、階層図の絞り込みの不具合を Issue にした（2027-01-01）**：[#1427](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1427)。次に見ること：直し方の選択。[[llm-grouping-unassigned-view-check-2027-01-01]]
- **見た目のための可視化を 2 つ試作（2027-01-02、個人 repo で公開）**。LLM が付けた短い言葉を並べる「言葉の雲」と、ボロノイツリーマップ。押すと意見に降りられ、画像として保存できる。本体に入れるかは未判断。次に見ること：本体の散布図などに画像保存ボタンを付けるか。[[team-mirai-2025-open-dataset]]
- **依存ライブラリの alert 11 件を塞いだ（[#1425](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1425)・[#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426)、2027-01-01 に main 済み）**：open は 0 件になった。修正版が出るたびに手で上げる形は変わらない。セキュリティ点検で残った対策の一覧は、非公開 repo に移した。次に見ること：担当の決まっていない対策を、誰が引き受けるか。[[security-maintenance]]
- **GitHub organization の管理者を絞り、非公開の情報を置く repo を作った（2027-01-01）**：12-19 のセキュリティ点検がきっかけ。二要素認証を必須にし、基本権限を No permission に下げ、Owner を 11 人から 4 人にした。外す人は、この 1 年 GitHub で活動がないことだけで決めた。残りは、Team 作りと外部コラボレーターの見直し。[[github-org-permission-cleanup-2027-01-01]]

- **AI が書く知識ベースの有用性をまとめた（2027-01-02）**：developer-wiki を 7 か月あまり使った経験を、物語 3 本（復帰・ライセンス・輪郭）とまとめ 1 本にした。助かったのは nishio と手元の AI で、ほかの開発者が作業に使った記録は見つからなかった。次に見ること：ほかの人に使ってもらえない理由。[[knowledge-base-usefulness-2026]]
- **「よくあるご質問」の各項目に直接リンクできるようにした（[#1420](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1420)、PR [#1429](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1429)、2027-01-03 に main 済み）**：`/faq#scatter-axes` のような URL で、その項目が開いた状態で表示される。散布図の下の一行から、軸についての項目へ行ける。main の CI とデプロイは成功
- **Dependabot のメジャー更新 4 本を調べた（2027-01-03、merge はしていない）**：lefthook 2（[#1411](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1411)）と TypeScript 7（[#1413](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1413)）は、手元で今の main に載せて確かめ、merge してよいと判断した（AI の判断）。jest-environment-jsdom 30（[#1410](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1410)）は、テスト 2 ファイルに `@jest-environment node` を足せば通る。Biome 2（[#1412](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1412)）は、設定の移行と 163 ファイルの変更が要る。CodeRabbit は Dependabot の PR をレビューしない（check が skipped になる）。次に見ること：4 本をどうするか
- **次の意見募集の案と、問い合わせ先が働いていないこと（2027-01-03、AI の案）**：公開ビューアの「お問い合わせ」が案内する Slack のチャンネルには、開設以来、利用者の質問が 1 件も来ていなかった。使う人には、計画への賛否ではなく直近の体験を 5 問で聞く案を書いた。[[next-opinion-call-design-2027-01-03]]

## これから確かめること

- **本体**
  - 脆弱性ごとの Issue を、2027-01-01 に作った非公開 repo で始める。書く項目の案は [[security-maintenance]] にあり、採用するかは未定。[[zenn-ubie-security-factory-2026-12-21]]
  - LLM 直接グルーピングで割り当てが欠けた意見を先頭のグループに混ぜない修正 [#1399](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1399)（未 merge）のレビュー
  - 「投票で確かめたい文」の候補を書き出す CLI [#1400](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1400)（draft）を、投票で試す場探し。2027 年 3 月末までに投票の予定が立たなければ閉じる。[[common-ground-statement-design-2026-12-29]]
  - テストの抜けと説明の食い違いの 3 件（[#1416](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1416)・[#1417](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1417)・[#1418](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1418)、未着手）。[#1416](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1416) と [#1418](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1418) は範囲が小さいので、新しく来る人の最初の仕事の候補として残した（2027-01-03、AI の案。易しい仕事を先に片付けると入口が減る、という nishio の 01-02 の指摘を受けた）。[#1417](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1417) は、止めてよいかの材料として、手元にある過去の出力 478 件を調べ、意見 ID の食い違いも重複も 0 件だった（止める検査を入れても、この 478 件は止まらない）
  - 2027-01-01 以降に、Gemini 3.8 Flash の新しい単価が管理画面に出るか（[#1396](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1396)）
  - 一覧を読めない時の 503（[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)）：実際の Azure での動作と、503 の間もキャッシュ済みの公開ページが残ること。上書き前の版を残す設定、新旧の API が重なる間の上書き防止と合わせて [#1398](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1398) にまとめた（[#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) は close）
  - 検証のお願いへの返事：Azure の `make azure-fix-admin`（[#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383)）、1Password からのキーの受け渡し（[#1387](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1387)）
  - 実際の画面で未確認のもの：編集がデモ環境の公開レポートにすぐ出るか（[#1376](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1376)、保留中）、同じ ID の行を振り直した時の管理画面の表示（[#1351](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1351)）、属性フィルタの数値欄のスマホ実機での表示（[#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337)）、有効なキーでの YouTube の取り込み（[#1149](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1149)）
  - 次に該当する操作があった時に見るもの：画面を変えた PR への手順書のコメント（[#1378](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1378)）
- **公式サイト**
  - 「いどばた2027」の意見募集（12-31 まで）の結果と、いどばたのページの書き方が食い違わないか
  - 未決の Issue：プライバシーポリシーと利用規約（[website #117](https://github.com/digitaldemocracy2030/website/issues/117)）、About（[website #245](https://github.com/digitaldemocracy2030/website/issues/245)）、`SECURITY.md`（[website #220](https://github.com/digitaldemocracy2030/website/issues/220)）
- **v5.0 と書籍に向けて**
  - 「これまでの貢献者」のページの作成（[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)）
  - 書籍 Web 版から広聴AIの入口ページへのリンクの依頼（人が行う）。[[book-reader-entry-2026-11-25]]
- **意見を聞くもの**
  - tokoroten さん：ブラウザ版の実験の印の書き方（[[serverless-experimental-marker-proposal-2026-12-24]]）、賛否を分ける 2 手法の説明（[#1174](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1174)）

## 相談の候補

- **公開ビューアの「お問い合わせ」の行き先（2027-01-03、AI の提案）**：いまは Slack の「6_ホストユーザー相談」を案内しているが、使われていない。候補は、GitHub の Issue、コミュニティへの参加の案内と「開発_広聴AI」、その両方。「迅速にサポート」の約束も、守れる文面に直す。[[next-opinion-call-design-2027-01-03]]
- **OpenRouter 経由の 3 モデルを選べなくするか（2027-01-01、期限は 1 月 14 日）**：1 つは既に無く、1 つは OpenAI の終了と同時に使えなくなりそう。管理画面の初期値と接続確認の既定も含む。[#1304](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1304)、[[model-deprecation-check-2027-01-01]]
- **12 月の調査と修正から残った判断**
  - 使ってよい AI プロバイダをサーバー側で制限する設定を作るか。[[fork-adoption-review-2026-12-29]]
  - ラベルを意見の文で書く案を [#882](https://github.com/digitaldemocracy2030/kouchou-ai/issues/882) の比較に足すか。[[sensemaker-comparison-2026-12-29]]
  - 依存を手作業で更新する時も、公開直後の版を避ける設定を入れるか。[[zenn-ubie-security-factory-2026-12-21]]
- **ブラウザ版とサーバ版の役割をチームの方針にするか（[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)、2026-12-28 追加）**：案は「両方をメンテし、ブラウザ版は一人で試す入口、サーバ版はチームでの継続利用」。確認できたら [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) を閉じる。開発の正本をどちらに置くかは、別に相談する
- **v5.0 を長期の安定版にする条件（2026-12-25、AI の案）**
  - GPT-4 系の提供終了（2027-01-14）は v5.0 を待てないので、既定モデルを替えた v4.2.1 を先に出す（[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303)、nishio が 2026-12-25 に決定）。修正の PR：main 向け [#1319](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1319)、v4.2 系向け [#1320](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1320)。既定設定の実 API で 30 件の通常分析と LLM 直接グルーピングが通った（[結果](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303#issuecomment-8062514739)）。[v4.2.1](https://github.com/digitaldemocracy2030/kouchou-ai/releases/tag/v4.2.1) を 2026-12-25 に公開した。CLI 向けには、新機能も試せるよう main から analysis-core 0.4.0 を出すことに決めた（nishio）。実 API で 3 種類の分析が通り、2026-12-25 に PyPI へ [analysis-core 0.4.0](https://pypi.org/project/kouchou-ai-analysis-core/0.4.0/) を公開した（[#1325](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1325)、[結果](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303#issuecomment-8068995330)）。既定モデルの変更 [#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303) は完了として閉じた
  - API キーを `.env` に書かず 1Password などから渡せる任意の設定 [#1322](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1322)（2026-12-28 に main 済み `e2748f53`）。CLI では本物の 1Password から渡せた。レビューの指摘を受け、認証付きのローカル LLM のキーを使う時は送ってよい接続先（`LOCAL_LLM_ALLOWED_BASE_URLS`）も書くよう、ガイドに足した（`20b0cb6b`、CI 通過）。Docker 版は模擬の `op` で、キーの受け渡しと 10 件のレポート作成まで通った。本物の 1Password での Docker 版と、Windows は未確認のまま入れた。使わない人の動きは変わらない。レビューで、`-f` を付けた起動では設定が外れることと、Makefile での Azure へのデプロイには使えないことが分かり、説明を足す [#1388](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1388) を 2026-12-29 に入れた。本物の 1Password での Docker 版と Windows の確認は [#1387](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1387) でお願いしている。次は [#1387](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1387) の結果。[[gotchas]]
  - 2026-12-29 に、収束フェーズをやめて実験的に実装するフェーズにした（nishio の決定）。次の線引きは、v5.0 の時期の目処が立ってから決める
  - 決めたいこと：「標準／実験的」の線引き（意見の切り直しを既定でオフにするか、LLM 直接グルーピングを標準にするか）と、安定版を支える期間。[[v5-stable-release-readiness-2026-12-25]]
- **利用者の環境から統計情報を集める仕組み（2026-12-21、Slack、判断待ち）**。gpt-5.6-luna への切り替えで、処理時間と費用をメンテナが試せていない。新しいモデルを全部試すのも現実的でないので、nishio が「統計情報の送信に同意する」ダイアログの採用を提案した。大木の意見：利用者が送るかを選べるようにし、集めた統計を利用者にも返せばモデル選びの参考になる。過去の自治体案件のセキュリティ要件には、第三者サービスへのデータ送信に事前承認が要るもの、OSS が外部と通信するかどうか自体が確認項目のものがあった。だから同意に加えて、環境の設定で送信そのものを無効にできるようにする
  - 経緯：同じ趣旨の [#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104)（利用状況の把握）は、2026-10-12 に「運用者を横断した集約は当面見送り。必要になったら同意・オプトアウトの設計とセットで reopen」として閉じた。今回は目的が「どこで使われたか」から「モデルごとの時間と費用の比較」に変わった
  - 材料（main `617e4165`）：各レポートの `hierarchical_status.json` には、provider・model・段ごとの所要時間・入力と出力の token 数が既に残っている。AI の案として、まず送信せずに手元でこの要約を出し、利用者が自分で貼って提出する形にすれば、外部と通信しないまま始められる
  - 12-22：#104 は reopen せず、新しい Issue [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) に整理した（nishio の判断）。段階案（送信なし → 任意の送信 → 還元）と決めることのチェックリストを書いた。自動送信には受け取る側のサーバが要る（nishio の指摘）。運用の主体・費用・データの扱いが決まるまでは、GitHub の Issue フォームやフォームで受けて、サーバなしで件数を見る案を Issue に足した。整理は [[usage-statistics-collection-2026-12-22]]
  - 決めること：既定値（無効か、同意を求めるか）、送る項目（意見の本文は送らない）、送り先と、集めた統計の返し方
- **広聴AI の Kami の憲章草案（2026-12-20、合意待ち）**。civic.ai の Kami の骨組みで、ソフトとコミュニティを健康に保つ AI の憲章 v0.3 と指示一式を [kami-of-kouchou-ai](https://github.com/digitaldemocracy2030/kami-of-kouchou-ai) に置いた。キーパーは西尾・大木（後任 tokoroten）、Devin の App で動き、PR は起動した人が merge してよい。Claude と Devin で書き込みなしの試し実行をして、憲章の矛盾を直した。合意が要るのは、草案そのもの、市民と新しく来た人の代弁者、名前、週 1 回のチェックの起動方法、費用の負担。2026-12-23 に、nishio が「2027 年の進め方」の文書を idobata-bot の「[広聴AI2027](https://idobata-bot.kuboon.workers.dev/d/21f2a030-c235-4c5f-8a5d-2cc3413f360c)」に載せ、2027-01-01 0:00 まで意見を募っている。中身は、v5.0.0 と書籍、ブラウザ版のリポジトリ、入口の役割分担、パブコメ支援、Kami の導入（憲章の全文つき）。[[kami-of-kouchou-ai-charter-2026-12-20]] 2027-01-01 に、締め切り後の意見 11 件を受けて、入れる理由、義務のないキーパー、名前「手入れ係AI（仮称）」などを直した。同じ日に、Slack へ 1 日に最大 1 回の知らせを試しに始めた（[[kami-daily-notice-with-devin-2027-01-01]]）。次に見ること：知らせがきっかけで返事や判断が進むか
- **書籍の発売までに整えたい読者体験（2026-11-25、提案）**。公式ページから設定なしで事例を開き、論点と根拠の意見をたどれる状態を優先する。次は初見の人にスマホで試してもらい、ブラウザ版のCSV分析を実AIで通す。v5の公開は回帰確認を条件に進める（12-01：中身を綺麗にしてから書籍の発売に合わせる、と nishio が決定）。[[book-release-reader-readiness-2026-11-25]]
  書籍Web版はDD2030トップへリンクし、公式のブロードリスニング総合ページは書籍と広聴AIの両方を案内している。紙版の掲載先は公開資料で確認できていない。
  書籍Web版側で導線を足す場合の実装先は [lukec/broad-listening-book-site](https://github.com/lukec/broad-listening-book-site)。[[broad-listening-book]]
  日本語トップの読書ボタンと目次の間から、舞鶴2040など公開レポート一件へ直接案内する案を整理した。本文には匿名で「視点を寄せる」機能があり、集まった声は非公開分析の範囲で活用できる。
- **次の利用者検証の提案（2026-11-25）**。自治体の研究会の要望とオープンPRを照合し、「CSVからの分析 → 重要な意見と原文の確認 → 公開レポートで説明」を優先する案を整理した。
  次は実案件を持つ担当者1人の操作を30分見て、最も大きなつまずきを一つ直す。利用後はどの指摘が実際の検討に入ったかを聞く。[[long-term-strategy-2026-11-02]]
- **広聴AI 戦略会議（鈴木健、日程調整中）の素材：現状把握と長期戦略の考察（11-02、AI の叩き台）**: nishio の依頼で AI が叩き台として、活動量（谷が 3 回、山は nishio のスプリント）・貢献者分布（2026-05 以降の merged PR の 9 割超が nishio）・利用の観測（PyPI はほぼチーム内、派生製品 Maniken「聴くAI」を 11-01 に大木が発見）・運営の場（週次定例の議事メモは 2026/07/27 で停止、戦略会議は 10/25 から調整中）を棚卸しし、12〜18 か月の戦略 5 本（書籍同期の v5.0 を「約束の確定」として切る / 利用の観測を仕組みにする / 人間がボトルネックにならない形にする（判断を規則にし、AI が進める） / 結果 JSON の層分離と散布図を必須にしない契約 / 入口の役割分担）と、戦略会議で決めてほしい問い 5 つを [[long-term-strategy-2026-11-02]] にまとめた。次：戦略会議の日程確定と、書籍の発売日の確認（tokoroten）。初稿の「判断者を複数にする」は nishio の指摘（OSS では人をアサインできない）で撤回済み。結果 JSON の層分離は nishio 提案で「公開用 artifact の契約を v5.0 に前倒し、丸ごと埋め込みをやめる工事は 5.x」の 3 段案に（採否未定）
- **analysis-core を lock なしで入れてテストする CI の job を足すか**: CI は lock でしか入れないので、PyPI の利用者が受ける上流のメジャー更新（2026-10 の openai 3・polars 2）に気づけない。0.2.0 は公開後に polars 2 が出て集計が動かなくなり、0.3.0 で直した
- Issue 棚卸しの残り方針会議候補 [#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255)（FAQ 文面・法務）/ [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)（ブラウザ版本流化）/ [#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227)（濃いグループ設定の粒度）の決定
- [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) ブラウザ版本流化は戦略会議（Polimoney は 10/24 確定、広聴AI/いどばたは 10/17-25 調整中）の意思決定事項。その後（2026-11-08）：nishio は「方向性（論点1＝「本流」の範囲を先に決めて Issue に記録する）はそれでよいが、tokoroten のアクション待ち」。2026-11-24：取り込み方を 3 案（org への repo 移管／本体 monorepo への統合／結果形式だけ合わせる）で比べ、「移管＋`public_result.json` への契約合わせ、monorepo 統合は見送り」を推奨（[[serverless-integration-options-2026-11-24]]）。移管は tokoroten にしかできない。あわせて、ブラウザ版の JSON を本体の公開経路に通すと元コメント本文の既定 off を素通りする穴を見つけた（本体側で塞げる）。同日、nishio の指示で org に fork（[digitaldemocracy2030/kouchou-ai-serverless](https://github.com/digitaldemocracy2030/kouchou-ai-serverless)）し、本体との適合性テストを fork の [PR #1](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/1) にし、nishio が merge した。fork の GitHub Pages も有効にして公開した（`https://digitaldemocracy2030.github.io/kouchou-ai-serverless/`）。54 件中 22 件が不一致で、上位クラスタの分け方（ward.D と ward.D2 の違い）、元コメント本文の既定公開、同じ文面の意見のまとめ方などが本体とずれている。差のうち回答の対応・失敗からの復帰・元コメントの公開範囲と ward の違いは、fork の [PR #2](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/2)（11-24 merge）で直した。本体 docs のリンクも org 版に差し替えた（[#1245](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1245)、11-25 main 済み）。残る判断は、役割分担をチームの方針にするか（「相談の候補」の先頭）と、開発の正本の置き場所。実装の整理は [[serverless-implementation-2026-11-24]]。
- **Sign in with ChatGPT (SIWC) を API キー不要ルートの候補として観測**（nishio 発案・Slack `#2_開発_広聴ai` 2026-10-12）。ユーザが自分の ChatGPT プランでサインインし、その plan 枠（Codex の weekly limit）で推論を回す OAuth 機能。nishio の仮説＝「定額プランの**未消化 weekly quota を切り替え間際に転用すれば実質無料**で分析できる」。自治体の決済制約（[[llm-providers]]）を緩める候補になりうるが、現時点は **feasibility アイデアとして観測**。要注意 caveat＝① **embedding は SIWC 対象外（Responses API 限定）** なのでクラスタリング中核は別キー/別プロバイダが必要で「pipeline 全体が無料」にはならない、② preview 機能・OpenAI ロックイン、③ hosted デモには不適合でユーザ端末 local 配布向け、④ weekly quota が自治体スケール（数千〜数万コメント）に耐えるか未確認。[[openai-siwc-token-sharing-docs-2026-10-12]]より。
- **2026-10 の経緯の振り返りと、残った論点**（[[retrospective-2026-10-28]]）: 大規模レビュー 4 段（修正 PR 100 本超、全件 merge 済み）→ 鍵漏洩の発見・猶予・公開 → v4.2.0 までを 1 本の流れとして整理した。判断が残るのは次の点。階層リストの位置づけと、tokoroten の賛否分離 2 手法の扱い（本体に取り込まず、docs で周辺の研究として紹介）は決まった（[[open-decisions]] の A13・A14）。
  - ズームできる付箋表示の置き場。nishio の個人 repo で試してから、本体に入れるかを決める方針
  - 考察 [[post-review-product-direction-2026-10-28]]：既定は散布図のまま、view を目的別 plugin として増やし、賛否・新規性・自分の投稿を「意見ごとの属性」として CLI の任意ステップで足す。順序は属性 → 階層リストの詳細モード化 → 全 view ギャラリー → 付箋表示の CLI artifact → 埋め込み重み付け → DivCon。**1〜3 は 11-07 に main 済み**（報告の項目）。10-29 の nishio 判断: 付箋表示は standalone HTML と Web plugin の両方（暫定）、tokoroten の 2 手法は本体に入れず docs で紹介（入れるとしても CLI から。11-11 に「まだ本体に取り込まれていない周辺の研究・実験」という呼び方に改めた）。判断が残るのは [#1159](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1159) の「ウケない」仮説を測り直す計測を足すか。11-07：階層リストは [#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166) で main 入り。付箋ズーム・マンダラートなどの可視化は、チームみらいのオープンデータ（[[team-mirai-2025-open-dataset]]）を共通の題材に nishio の個人 repo でカタログ化し、本体に入れるかはそこで試してから決める方針に
- **データ分析を国内だけで完結させる（11-10、Issue [#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190) を作成）**: shingo-ohki の Bedrock 提案（[#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169)／[#1170](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1170)）を受け、nishio の「国外に出したくないならローカルで計算したらいいのでは」を上位に置き直した。[#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169) は [#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190) の子 Issue で、実装案の一つ。案はローカル計算（第一候補）・Azure OpenAI の国内リージョン（今の機能で可能だが、Japan East の従量課金で使えるチャットモデルは 2 つだけで 2027-04-14 に廃止予定）・Bedrock・Vertex AI 東京。決めてほしいのは「国内」の意味（処理場所だけか／事業者も国内か／端末・庁内から出さないか）で、後の 2 つならクラウドの案は外れる（[[domestic-data-residency-options-2026-11-10]]）
- **Bedrock の構成例の docs（11-10、[#1191](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1191)、11-11 main 済み `67bc798d`）**: 大木さんの返信で、提案元は自治体向けに提案する SIer（2 社とも真っ先に Bedrock を挙げた）だと分かり、nishio の「動作確認なしのプロトタイプとドキュメント」の方針で `docs/self-hosting/amazon-bedrock.md` を書いた。コードは変えず、既存の LocalLLM に Bedrock 東京の OpenAI 互換の接続先と API キーを入れる構成。管理画面ではモデル一覧の API がある `bedrock-mantle` を使う。構造化出力・`seed` などは AWS で未確認で、結果は [#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169) に寄せてもらう。次：事業者側の参加者に実機確認を頼めるか
- **Bedrock の docs の追従（11-14、[#1201](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1201)、11-24 に main 済み）**: [#1193](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1193) で `LOCAL_LLM_REASONING_EFFORT` が入り、[#1191](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1191) の「思考の強さを指定する手段はない」が古くなったので直した。gpt-oss は `low`・`medium`・`high`（`none` は不可）、Bedrock が受け付けるかは未確認。11-15 時点で CI・CodeRabbit は通過・指摘なし。11-24 に nishio が merge（`ca485200`）。11-10 に大木さんから「事業者の環境で、この構成で動いているようだ」と伝聞の報告あり。次：事業者の構成（モデル・接続先・構造化出力）を [#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169) に残してもらえるか

## 過去の報告

- [[meeting-report-2026-12]] — 2026-12 に済んだ作業と決定の記録。HTML 書き出しの API への一本化、merge-gate、v4.2.1、活用事例の公開、テストの穴埋め、パブコメ用の抽出、open Issue 58 件の棚卸し、v5.0 の進め方の変更など
- [[meeting-report-2026-11]] — 2026-11 に済んだ作業の記録。公開用 JSON、自治体の研究会の要望への対応、溜まっていた PR の merge、Lean での検証、ローカル LLM の品質の比較、可視化の試作、止まった Issue の整理など
- [[meeting-report-2026-10]] — 2026-10 に済んだ作業の記録。AGPL への訂正、Issue の全件棚卸し、コードレビューと修正、API キーの漏洩の公開と v4.2.0、analysis-core 0.3.0、元コメントの表示など
- [[meeting-report-2026-09]] — 2026-09-07〜09-09 の作業の記録。抽出の失敗の修正、モデル管理、CSV の形式エラー、静的ビューアの土台、本体の PR のまとめての merge、過去 Issue の整理など
- [[meeting-report-2026-06]] — 2026-06 の作業の記録。public-viewer のビルドと配信の分離、公開事例の棚卸し、8/2 イベントの準備、Dependabot の確認、CLI の実験の進め方、自治体の利用者調査など
- [[meeting-report-2026-06-01]] — ラベル品質仕切り直し、構造把握スタンス、open issue 全件棚卸し、PR [#887](https://github.com/digitaldemocracy2030/kouchou-ai/issues/887) deploy false positive / runtime build risk、PR [#883](https://github.com/digitaldemocracy2030/kouchou-ai/issues/883) 撤回後の quickstart 再設計、Windows / local LLM route など
- [[meeting-report-2026-05-25]] — 大リファクタリング完了、LLM grouping 実験、ラベル refinement 実験、open issue 棚卸し、Windows setup 切り替えなど

## Updates

- 2026-12-29: 6 月〜10-17 の過去の報告も、月ごとのページに分け直した
- 2026-12-29: 毎週の会が続いていないので、会ごとでなく月ごとに区切る形に変えた。12-29 までに済んだ項目とこれまでの記録を、[[meeting-report-2026-10]]・[[meeting-report-2026-11]]・[[meeting-report-2026-12]] へ移した
- 2026-12-31: 「これから確かめること」から、使わなくなった API キーの返信待ちを外した。2026-12-30 に、発行者がキーの失効と設定の削除を済ませている（[website #170](https://github.com/digitaldemocracy2030/website/issues/170) の返信）
- 2027-01-01: 12 月の残りを [[meeting-report-2026-12]] へ移し、続きのあるものを「これから確かめること」と「相談の候補」に引き継いだ。Issue の Status の更新（[#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382)）は、2026-12-29 の実行で動いていると確かめたので外した（[[github-permission-narrowing-2026-12-29]]）
