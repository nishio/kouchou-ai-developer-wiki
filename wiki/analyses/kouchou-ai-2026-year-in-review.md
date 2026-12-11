---
title: 2026年の広聴AI
type: analysis
summary: "2026 年（12-11 まで）の広聴AI を月ごとに振り返る。本体に merge された PR は 382 本で、10 月の大規模レビューと鍵漏洩の修正（v4.1.0・v4.2.0）が山。1〜2 月の analysis-core への作り替え、5 月の LLM 直接グルーピングと wiki の開始、9 月のブラウザ版の方針、11 月の公開用データの契約と閲覧画面の強化、v5.0.0 を書籍の発売に合わせる判断までを並べ、2027 年に持ち越す論点をまとめる"
sources:
  - kouchou-ai-v4-1-0-release-2026-10.md
  - retrospective-2026-10-28.md
  - long-term-strategy-2026-11-02.md
  - slack-dev-kouchouai-2026-q1.md
  - user-api-key-leak-2026-10.md
---

## このページについて

2026 年の広聴AI に何があったかを、初めて読む人にも追えるように 1 本の流れにまとめる。個々の出来事の詳細はリンク先のページにあり、このページは **何がいつ起きて、年の終わりに何が残ったか** だけを書く。

観測の範囲は次のとおり。

- 本体のコードは kouchou-ai の main `e48f1d59`（2026-12-04）まで。merge された PR の一覧は 2026-12-11 に GitHub から取り直した
- 議事メモ・Slack・書籍の動きは、この wiki に記録済みのページから拾った。この振り返りのために一次ソースを読み直してはいない。各ページの観測時点を超えて「今どうなっているか」は断定しない

## 数字で見る 2026 年

本体に merge された PR は **382 本**（2026-01-01〜12-11）。月ごとの本数は次のとおり。

| 月 | PR | 主な出来事 |
|---|---:|---|
| 1 月 | 13 | コアと実験的な拡張の分離、pandas から polars へ、docs サイト新設 |
| 2 月 | 29 | レポートの再利用、Docker イメージの縮小、散布図の「詳細クラスタ」 |
| 3 月 | 4 | 空のコメントを LLM に送らない修正 |
| 4 月 | 1 | 依存の更新のみ |
| 5 月 | 39 | analysis-core の PyPI 公開、LLM 直接グルーピング、この wiki の開始 |
| 6 月 | 11 | 公開ビューアのビルドと起動の分離、CodeQL の指摘対応 |
| 7〜8 月 | 0 | 開発は止まり、書籍の改題とイベント準備 |
| 9 月 | 26 | 作成前の確認画面・読み方ガイド・失敗の検知、ブラウザ版の方針 |
| 10 月 | 184 | docs の作り直し、v4.1.0、大規模レビュー 4 段、鍵漏洩の修正と v4.2.0 |
| 11 月 | 70 | 公開用データの契約、閲覧画面の強化、Lean での検証、MCP |
| 12 月 | 5 | 旧形式レポートの表示修正、依存の更新 |

作者別では nishio が 347 本で、ほとんどは AI エージェント（5〜9 月は Codex、10 月以降は Claude Code が中心）に書かせて nishio が merge したもの。人間のほかの作者は shingo-ohki（[[ohki-shingo]]）9 本、yasumorishima 5 本、[[tokoroten]] 5 本、katsushi2441 2 本、101ta28 2 本で、このうち yasumorishima・katsushi2441・101ta28 の 3 人は今年初めて PR が入った。ほかに Dependabot 8 本、Copilot 3 本、Devin 1 本。

リリースは 2 回。**v4.1.0**（10-13）は 2025-12-27 の v4.0.0 から約 10 か月分、約 160 PR をまとめたもので、**v4.2.0**（10-26）は鍵漏洩の修正を含む。分析エンジンの Python パッケージ analysis-core は 5 月に PyPI 公開を始め、10 月末に 0.3.0 になった。[[kouchou-ai-v4-1-0-release-2026-10]]より

活動は一定ではなく、3〜4 月と 7〜8 月にほぼ止まり、その後に nishio の集中作業で山が来る、という波を繰り返した。この形と、開発が nishio と AI に集中していることの意味は [[long-term-strategy-2026-11-02]] の 1 章で詳しく扱っている。

## 前史：2025 年 12 月に決めたこと

2026 年の動きは、2025 年 12 月の 2 回の方向性の議論から始まっている。そこで「書籍の出版まで今の作りを安定版 v4 として保ち、次の世代への作り替えは別の軸で進める」と決め、12-27 に v4.0.0 を出した。[[kouchou-ai-direction-2025-12-06]]より [[kouchou-ai-direction-2-2025-12-13]]より [[versioning-strategy]]より

実際には作り替えを別ブランチに分けず、main の上で段階的に進め、v4 の枠のまま v4.1.0・v4.2.0 を出した。

## 1〜3 月：差し替えられる作りへ

**1 月**は、安定して動かしたいコアと実験的な拡張を分ける設計変更（[#746](https://github.com/digitaldemocracy2030/kouchou-ai/pull/746)）から始まった。分析エンジンを analysis-core として切り出し、入力・分析・可視化の 3 か所を plugin で差し替えられる形にする作り替えで（[[plugin-system]]・[[refactoring-status]]）、同じ週にデータ処理を pandas から polars に移し（[#753](https://github.com/digitaldemocracy2030/kouchou-ai/pull/753)）、MkDocs の docs サイトを作った（[#754](https://github.com/digitaldemocracy2030/kouchou-ai/pull/754)）。2025 年参院選でチームみらいのために作った階層リストも、このとき公開ビューアの可視化 plugin として移植した。[[retrospective-2026-10-28]]より

**2 月**の中心はレポートの再利用（[#769](https://github.com/digitaldemocracy2030/kouchou-ai/pull/769)）。Slack では、これは計算の節約ではなく「同じ入力・同じ抽出・同じ埋め込みで、クラスタリングの方法だけを変えて比べる」ための土台だと説明されている。LLM でグルーピングする分析をどこに差し込むか、自治体から出た「予算のカテゴリに合わせて分けたい」という要望をどう扱うかも、この時期に話されている。[[slack-design-intents-2026-q1]]より

tokoroten は散布図に「詳細クラスタ」タブとクラスタの輪郭（凸包）の表示を足し（[#798](https://github.com/digitaldemocracy2030/kouchou-ai/pull/798)）、API の Docker イメージを約 34GB から約 2.7GB に縮めた（[#807](https://github.com/digitaldemocracy2030/kouchou-ai/pull/807)）。

**3 月**はコードの動きが少ない。Slack のアルゴリズムのチャンネルでは、UMAP で 2 次元にしてから k-means で切る今の方式への批判と、その代わりの案が議論された。[[slack-niizuma-umap-kmeans-thread-2026-03-18]]より

## 4〜6 月：CLI を先に、そして wiki の開始

4 月にほぼ止まったあと、**5 月**に再開した。

- analysis-core を PyPI で公開する仕組みを入れ（[#831](https://github.com/digitaldemocracy2030/kouchou-ai/pull/831)）、CLI から単体の HTML レポートを出せるようにした（[#825](https://github.com/digitaldemocracy2030/kouchou-ai/pull/825)）
- Web 画面も analysis-core を経由して分析する形に切り替え（[#840](https://github.com/digitaldemocracy2030/kouchou-ai/pull/840)）、散布図を作らずに LLM で直接グルーピングする分析モード（[#866](https://github.com/digitaldemocracy2030/kouchou-ai/pull/866)）と、既存の出力を使って再実行する仕組み（[#867](https://github.com/digitaldemocracy2030/kouchou-ai/pull/867)）を入れた
- Windows の実機での導入の確認と、その軽い CI を足した（[#862](https://github.com/digitaldemocracy2030/kouchou-ai/pull/862)）

この時期に方針として固まったのは「高度な機能は CLI から先に出し、Web 画面は単純に保つ」ことで、[[design-principles]] の最初の項目になった。ラベルの品質をどう測るか（人に 2 つの案を見比べてもらう、1 度に 1 つの要素だけを変えて実験する）もこの時期に整理した。[[experiment-methodology]]・[[label-quality]]

**この wiki は 2026-05-17 に始まった。** 議事メモ・Slack・コードを AI エージェントが読んで、設計判断と経緯をここに書き戻す運用で、年末までに 400 を超えるページになった。運用の考え方は [[wiki-driven-workflow]] にある。

**6 月**は公開ビューアのビルドと起動を分け（[#888](https://github.com/digitaldemocracy2030/kouchou-ai/pull/888)）、CodeQL のコード検査の指摘を直した（[#892](https://github.com/digitaldemocracy2030/kouchou-ai/pull/892)）。6 月末には、8/2 のイベントに向けて、公開事例の一覧や docs の入口を整える作業が中心になった。[[event-2026-08-02-broadlistening-readiness-2026-06-30]]・[[japan-broadlistening-use-case-map-2026-06-30]]

## 7〜8 月：コードは止まり、外の準備が進む

この 2 か月、本体に merge された PR は 0 本。週次の開発定例の議事メモも 7-27 で記録が止まった。[[long-term-strategy-2026-11-02]]より

一方で、DD2030 の書籍は 7-21 に「政治・自治体・企業に広がるブロードリスニング」（インプレス）へ改題された。8 月には DD2030 の全体定例で、各プロジェクトが年 1 回の戦略会議を開くことが提案され、広聴AI と [[idobata]] の合同ミーティングでは「統合せず並べて置く」という結論になった。[[broad-listening-book]]より [[long-term-strategy-2026-11-02]]より

## 9 月：迷わずに使える画面と、ブラウザ版

9-07〜09 に 26 本の PR が入った。多くは、初めて使う人がつまずく箇所をなくすもの。

- レポートを作る前に、入力と API の接続を確かめる画面（[#922](https://github.com/digitaldemocracy2030/kouchou-ai/pull/922)）
- 意見の抽出やラベル生成が一部失敗したら、黙って続けずに止める（[#910](https://github.com/digitaldemocracy2030/kouchou-ai/pull/910)・[#919](https://github.com/digitaldemocracy2030/kouchou-ai/pull/919)）
- レポートに読み方ガイドを出して、件数の読み違えを防ぐ（[#924](https://github.com/digitaldemocracy2030/kouchou-ai/pull/924)）
- データを含まない公開ビューアの静的出力（yasumorishima、[#935](https://github.com/digitaldemocracy2030/kouchou-ai/pull/935)）

同じ時期に、tokoroten が個人で作っていたブラウザ版（サーバーを立てずにブラウザだけで分析する版）を、最初に使ってもらう入口の有力な候補とする方針案をまとめた。誰がどの版を使うのがよいか（読むだけの人、個人で CSV を分析する人、組織で鍵を管理したい人、手法を比べたい人）で役割を分ける整理で、本流にするかどうかはこの時点では決めていない。[[serverless-product-direction-2026-09-08]]より

## 10 月：作り直しと大規模レビューの月

1 年の PR の半分近く（184 本）がこの月に入った。

**前半（10-05〜10-13）**は docs と機能の拡張。docs は「まず導入手順」から「まず実例を見る」入口に組み替え、閲覧者・自治体向けの空白のページを埋め、レポートの責任の所在を 3 つの層に分けて書いた（[[kouchou-ai-docs-overhaul-2026-10]]）。README の英語版・韓国語版（katsushi2441、[#959](https://github.com/digitaldemocracy2030/kouchou-ai/pull/959)）もこの時期に入った。機能では、Web 画面から分析方式（LLM 直接グルーピング）を選べるようにし（[#987](https://github.com/digitaldemocracy2030/kouchou-ai/pull/987)）、決められたカテゴリへの分類（[#996](https://github.com/digitaldemocracy2030/kouchou-ai/pull/996)）、意見ごとのラベル付け（[#975](https://github.com/digitaldemocracy2030/kouchou-ai/pull/975)）、埋め込みモデルの独立した選択（[#984](https://github.com/digitaldemocracy2030/kouchou-ai/pull/984)）を足した。AGPL の表記の誤りも直した（[#970](https://github.com/digitaldemocracy2030/kouchou-ai/pull/970)、[[analysis-core-license-intent-2026-10-12]]）。ここまでをまとめて **10-13 に v4.1.0** を出した。

韓国からの取材に対応する中で出た要望（侮辱・ヘイト表現の比率、政策提案だけの地図、全画面のままの粒度と表示言語の切り替え）も実装した（[[interview-feature-requests-2026-10-08]]）。取材で扱ったデータをコーディングエージェントで分析した例は、月末に docs の事例になった（[#1175](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1175)）。

**後半（10-16〜10-26）**は大規模なコードレビュー。複数の AI エージェントで領域ごとに問題を洗い出し、別の担当が 1 件ずつ反証してから直す、という進め方を 4 段繰り返し、修正 PR は合わせて 100 本を超えた。レビューの途中で、管理画面で入力した「ユーザー API キー」が結果ファイルと公開ページに書き出されていた問題が見つかった。関係者に先に連絡して約 1 週間の猶予を置き、**10-26 に修正（[#1136](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1136)）・v4.2.0・Security Advisory を同じ日に公開**した。流れと教訓は [[retrospective-2026-10-28]]、問題そのものは [[user-api-key-leak-2026-10]] にある。

10 月末には、LLM の API が「送りすぎ」（429）を返したときに送る側で速度を調整する仕組みも入った（[#1152](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1152)）。

## 11 月：公開する結果の形を決め、読む体験を広げる

**11-02** に、AI が観測から立てた長期戦略の叩き台を書いた（チームの決定ではない）。診断は「製品の形は落ち着き、技術負債も一巡したが、開発と判断が nishio と AI に集中していて、使われ方を測る仕組みと判断の場が無い」というもの。[[long-term-strategy-2026-11-02]]

この月に入った主な変更は次のとおり。

- **公開用データの契約**：公開してよい項目だけを書き出す `public_result.json` を定め（[#1179](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1179)）、公開 API もそれを返すようにした（[#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)）。10 月の鍵漏洩の原因（結果ファイルを丸ごと公開していた）を、出口の形で塞ぐもの。元のコメント本文はレポートごとの opt-in で載せられるようにした（[#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155)）
- **tokoroten の賛否分離の手法の取り込み**：意見ごとの賛否スコアと新規性スコアを任意の工程で付け（[#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165)）、事前に計算した対立軸を表示する plugin を足した（[#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249)）。10 月の振り返りで「未決」とした論点の一部がここで形になった
- **階層リストを「全部読む」ための表示に**：散布図とは別の読み方として位置づけ（[#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166)）、すべて開く・検索で一致したグループを開く（[#1221](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1221)・[#1222](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1222)）、末端で元のコメントを読む（[#1258](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1258)）までを足した
- **自治体の研究会からの要望**：大木さんが自治体の AI 利活用の研究会で会議の録音をその場で分析し、要望を 14 件の Issue にした。閲覧画面の 4 件はすぐ PR にし、会議に固有の見せ方は本体の外で試作する、と決めた。[[municipal-workshop-issues-triage-2026-11-24]]・[[meeting-transcript-score-prance-2026-11-19]]
- **ローカル LLM**：品質と、PC で動かすときの時間・メモリを測って docs にした（[#1192](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1192)・[#1202](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1202)）。Amazon Bedrock（東京リージョン）で動かす構成例も足した（[#1191](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1191)、[[domestic-data-residency-options-2026-11-10]]）
- **正しさの確かめ方を増やす**：工程の依存関係やクラスタの木の性質を Lean で証明して CI で回し（[#1239](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1239)、[[lean-verification-trial-2026-11-24]]）、ミューテーションテストも試した（[[mutation-testing-trial-2026-11-24]]）
- **外から使う口**：サーバー版のレポートを読み取り専用の REST API と MCP で参照する（[#1253](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1253)、[[server-admin-api-and-mcp-2026-11-25]]）、編集できる PowerPoint に書き出す（[#1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268)）、公開ビューアで意見を対話的に切り直して共有する（[#1267](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1267)）

ブラウザ版は 11-24 に tokoroten の個人 repo から DD2030 の org に fork し、本体と同じ契約テストで結果の互換を確かめる形にした。[[serverless-implementation-2026-11-24]]・[[serverless-read-compatibility-contract-2026-11-26]]

Polis（投票型の意見集約ツール）の投票データから参加者の地図を作る試作もこの月に始めた。[[polis-participant-map-design-2026-11-25]]

## 12 月（11 日まで）

- 旧形式のレポートでも公開ビューアが表示できるように直した（[#1277](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1277)）
- Dependabot が pnpm の間接依存を自動で上げられない原因が分かり、手で塞ぐ手順を決めた（[#1280](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1280)、[[security-maintenance]]）
- **v5.0.0 は今は出さず、中身を綺麗にしてから書籍の発売に合わせて出す**、と nishio が決めた（12-01）。[[book-release-reader-readiness-2026-11-25]]
- [[idobata]] と kuboon の [[idobata-bot]] を読み、広聴AI を remote MCP にするときの参考にした。[[idobata-bot-lessons-for-kouchou-ai-2026-12-11]]

## 1 年を通して見えたこと

- **作り替えは main の上で少しずつ進めた**。2025 年 12 月には「v4 は凍結し、v5 は別に作る」つもりだったが、実際には plugin 化・analysis-core への切り替えを main で段階的に入れ、v4 のまま 2 回リリースした。v5 は「新しく作るもの」から「書籍に合わせて約束を確定させる区切り」に意味が変わった。[[versioning-strategy]]
- **CLI を先に、Web 画面は後に**。LLM 直接グルーピング、決められたカテゴリへの分類、UMAP 平面の使い回し、賛否スコアなどは CLI に先に入り、一部だけが Web 画面に上がった。[[design-principles]]
- **公開物は出口で守る**。鍵漏洩の教訓は「秘密が設定に入りうるかを追うより、書き出す直前で落とす方が壊れにくい」で、11 月の `public_result.json` はそれを契約にしたもの。[[user-api-key-leak-2026-10]]・[[gotchas]]
- **AI エージェントで開発の量は増えたが、判断の量は増えていない**。PR の 9 割超が nishio と AI によるもので、merge・告知・方針の判断は人に残した。人が誰で何人でも止まらない形（既定の案と期限で決める、手順を repo に置く）が、来年に向けた課題になっている。[[long-term-strategy-2026-11-02]]・[[coding-agents]]

## 2027 年に持ち越す論点

- **v5.0.0 の中身**：書籍の発売に合わせることは決まったが、「綺麗にする」が何を指すかは未定。[[meeting-report-draft]]
- **ブラウザ版を本流にするか**（[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)）：配布・分析・データの役割分担の案はあるが、決定はしていない。[[serverless-product-direction-2026-09-08]]
- **使われ方を知る仕組み**：PyPI のダウンロード数と事例の報告以外に、利用の実態を知る手段がない。[[long-term-strategy-2026-11-02]]
- **散布図を前提にしない結果の形**：結果 JSON が分析・表示・説明を 1 ファイルで背負う問題は、`public_result.json` で公開側だけ切り分けた段階。[[open-decisions]]

## Open Questions

- 書籍の発売日は、この wiki では 11-25 の時点で確定日を確認できていない（[[book-release-reader-readiness-2026-11-25]]）
- 広聴AI の戦略会議は 11-02 の時点で日程未確定。その後に開かれたかは、この wiki では確かめていない
- 8/2 のイベントは準備の記録だけがあり、当日の内容と反応はこの wiki に記録がない
- 3〜4 月と 7〜8 月の Slack の動きは、2026 年 Q1 の抜粋（[[slack-dev-kouchouai-2026-q1]]）より後の期間について、この wiki では読み込みが薄い

## Updates

- 2026-12-11: 初回作成。PR の本数・作者・月ごとの内訳は `gh pr list --search "merged:2026-01-01..2026-12-31"` の結果（12-11 取得）から数えた
