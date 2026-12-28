---
title: "月次報告 2026-09（9 月の記録）"
name: meeting-report-2026-09
type: concept
summary: "2026-09-07〜09-09 の作業の記録。抽出の失敗の修正、モデル管理、CSV の形式エラー、静的ビューアの土台、本体の PR のまとめての merge、過去 Issue の整理など"
sources:
  - source-code.md
  - github-dev-docs.md
  - meeting-minutes.md
---

9 月に下書きへ書いた作業の記録で、9 月 7〜9 日の分だけがある。当時の下書きを、月ごとに分けて移した。「進行中」「未 merge」「次」などは、その日の時点の状態である。前の記録は [[meeting-report-2026-06]]、翌月は [[meeting-report-2026-10]] にある。

## 2026-09-07 最近のSlack / Issues

- [[recent-slack-issues-2026-09-07]] / [[slack-issues-2026-09-07]] に最新観測を整理。[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)は194回答中49回答の抽出0件が追試で0件になったが、失敗原因は未特定。
- [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)〜[#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)はopen・未assign。部分失敗の可視化、選択モデルの整合性、モデル一覧の継続保守を分けて読む。実装は未着手。
- 次は[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)の原因と完了判定、[#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908)のUI契約を確認する案。serverless移管・横断戦略会議の結論は未確認。

### 2026-09-07 Issue対応案の実装照合

- [[issues-response-plan-2026-09-07]] に[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)〜[#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909) / [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)の変更範囲・検証条件を整理。[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)は例外・時間切れ・parserの不正応答がすべて正常0件と混ざる。
- parserの人工入力で再現確認。既存retryはあるため、まず抽出失敗をerrorにする案。次にAzure選択の整合、最小catalog、個別モデル追加を検討する。
- コード実装未着手。モデル提供元の仕様確認と、部分成功を許容する要件は未確認。

### 2026-09-07 [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)抽出失敗の修正（進行中）

- [PR #910](https://github.com/digitaldemocracy2030/kouchou-ai/pull/910) / `codex/issue-905-extraction-failures`。正常0件とAPI例外・時間切れ・不正応答を分離し、errorで中断する。未merge。
- analysis-core 210件、API parser 19件、変更ファイルRuff成功。標準workflowの後段未実行も確認。ラベル段階と失敗時費用集計は残件。[[issues-response-plan-2026-09-07]]より

- PR [#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)のGitHub CIも全件成功。自動レビュー完了、未merge。

### 2026-09-07 Wiki公開リンクの修正

- 検索/Explorerの元のURL脱落は確認した経路では再現せず。一方、非公開raw artifactへの相対リンクがPages検査を失敗させ、公開が6月5日分で止まっていたことを確認。
- [[labelling-prompt-few-shot-template-confound-2026-06-03]] のリンクをローカル保存先表記へ修正。[[wiki-driven-workflow]] に確認範囲と原因を記録。

### 2026-09-07 [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)以外の次候補

- [[other-issue-candidates-2026-09-07]] にopen128件からの候補を整理。[#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908)は旧[#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)と同じ問題で、既存コメントもまず選択無効化を支持している。
- [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)はpluginがtimeout設定を引き継がない箇所を確認。[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) / [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877)は利用者向け改善、[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)は追加実装より検証待ち。新規実装・assignは未実施。

### 2026-09-08 00:03 [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908) / [#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477) Azureモデル表示の修正（進行中）

- [PR #911](https://github.com/digitaldemocracy2030/kouchou-ai/pull/911) / `codex/issue-908-azure-model-ui`。Azureではモデル選択を無効化し、サーバー設定の利用を明示。未merge。
- 管理画面114テスト・型検査・Biome成功。保存済み設定とプロバイダー切替も検証。料金・カタログは別課題として維持。[[other-issue-candidates-2026-09-07]]より

- PR [#911](https://github.com/digitaldemocracy2030/kouchou-ai/issues/911)のGitHub CIはE2Eを含め全件成功。自動レビューも完了、未merge。

### 2026-09-08 新規Issue全件の前進

- [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905) / [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908)はPR [#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910) / [#911](https://github.com/digitaldemocracy2030/kouchou-ai/issues/911)（未merge）。[#906](https://github.com/digitaldemocracy2030/kouchou-ai/issues/906) / [#907](https://github.com/digitaldemocracy2030/kouchou-ai/issues/907) / [#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)には公式仕様照合と実装分割・検証条件をIssueコメントとして投稿。[[issues-response-plan-2026-09-07]]より
- Gemini料金検索のprefix付きIDが0ドルになる不整合をローカル再現。新モデル実API試験・catalog実装は残件。

### 2026-09-08 01:19 モデル管理の判断確定と実装（進行中）

- [PR #914](https://github.com/digitaldemocracy2030/kouchou-ai/pull/914) / `codex/issue-909-model-catalog`、[#911](https://github.com/digitaldemocracy2030/kouchou-ai/issues/911)依存・未merge。モデル情報をサーバーへ集約し、新規作成・複製画面で共有。未検証も選択可能とする判断を実装。
- [#906](https://github.com/digitaldemocracy2030/kouchou-ai/issues/906) / [#907](https://github.com/digitaldemocracy2030/kouchou-ai/issues/907)の4モデルは「動作未確認」で追加。実API検証は[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)へ分離。API34・admin116・core関連54テスト成功。[[issues-response-plan-2026-09-07]]より

- PR [#914](https://github.com/digitaldemocracy2030/kouchou-ai/issues/914)のGitHub CIはE2E・API・admin・core・build・CodeQLを含め成功。実LLM検証は[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の残件であり、未検証フラグを維持。未merge。

### 2026-09-08 02:36 PR [#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910) / [#911](https://github.com/digitaldemocracy2030/kouchou-ai/issues/911) / [#914](https://github.com/digitaldemocracy2030/kouchou-ai/issues/914)をmerge（main済み）

- ユーザー指示でCI成功済みの3件をmerge。抽出失敗の検知、Azure UI修正、モデルカタログ統一・未確認モデル追加がmain `70c14c2` に入った。[[issues-response-plan-2026-09-07]]より
- [#906](https://github.com/digitaldemocracy2030/kouchou-ai/issues/906)〜[#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)はclosed。[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)の残件と[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の実API検証は引き続きopen。

### 2026-09-08 04:11 残件のIssue分離

- [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)のラベル生成などの残件を[#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915)へ移し、抽出段階は修正済みとして[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)をclosedにした。[[issues-response-plan-2026-09-07]]より
- 新モデル実API検証[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は認証情報の読み込み先を確認中。

### 2026-09-08 05:16 新モデルの検証担当

- [#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の実API検証は人間が実施する方針に確定。担当者は未定。Codexへの認証情報共有は不要。
- 人間の検証結果が記録されるまで「動作未確認」の表示を維持する。[[issues-response-plan-2026-09-07]]より

### 2026-09-08 16:40 — [#639](https://github.com/digitaldemocracy2030/kouchou-ai/issues/639) / [#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915)の実装（進行中）

- [[other-issue-candidates-2026-09-07]]より。[PR #918](https://github.com/digitaldemocracy2030/kouchou-ai/pull/918)（`codex/issue-639-csv-title`）でCSV名から空のタイトル・概要を補完。既存入力は保持し、管理画面121テスト成功。
- [PR #919](https://github.com/digitaldemocracy2030/kouchou-ai/pull/919)（`codex/issue-915-label-failures`）で初期・統合ラベル失敗時の後続停止と失敗クラスタ表示を実装。費用は集計不完全として表示。core全体231テストと追加ケースを含む回帰22テスト、管理画面117テスト成功。
- 両PRとも未merge、CIを確認中。実API検証[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は引き続き人間が行う。

- 2026-09-08 16:44: 両PRのGitHub ActionsはE2Eを含め成功。[#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919)の自動レビューのみ進行中、両PRは未merge。

- 2026-09-08 16:48: [[other-issue-candidates-2026-09-07]]で次候補を[#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)（timeout設定）、[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)（作成前確認）、[#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)（AI利用者向け作業導線）へ更新。未assignを確認、着手前。[#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)は[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)の入力確認に含める。

### 2026-09-08 17:09 — [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) / [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)の実装（進行中）

- [[other-issue-candidates-2026-09-07]]より。[PR #920](https://github.com/digitaldemocracy2030/kouchou-ai/pull/920)（`codex/issue-452-timeout`）でタイムアウトの環境変数設定とworkflowへの受け渡しを実装。core 221・API 40テストとCIが成功、未merge。
- [PR #922](https://github.com/digitaldemocracy2030/kouchou-ai/pull/922)（`codex/issue-884-preflight`）で3入力経路に共通の作成前確認を追加。API確認・空行/件数警告・費用/時間の目安なしを表示。管理画面128テスト、作成フローE2Eとモバイル確認成功、最新CI確認中・未merge。
- 数値見積もりなど下位Issueの残件を[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)コメントに明記。実API動作を保証せず、[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は人間担当のまま。

- 2026-09-08 17:13: PR [#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) / [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)のGitHub Actionsが成功。[#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)は最新commitのE2E・Docker buildも成功。CodeRabbitは両PRともrate limitでレビュー未実施。両PRは未merge。


### 2026-09-08: dd2030の目的からserverlessとの関係を整理（進行中PRあり）

- [[serverless-product-direction-2026-09-08]]より、ブラウザ版を初回利用の有力候補、既存版を組織運用、analysis-coreを分析交換・比較の候補として整理。本流化・移管の正式判断は[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)で未決。
- 両版の「互換JSON」は原文包含などに差がある。表示・根拠確認・再分析・公開の契約を分け、原文を無断で公開用JSONへ増やさない。
- [serverless PR #22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22)（`codex/preserve-comment-references`）で元コメントIDの先頭ゼロ・桁落ちによる誤対応を修正。198テストとbuild成功、未merge。
- 次はserverlessの抽出部分失敗と、現行版の原文なしJSONを読み込む時の契約を検証する。利用入口の正式変更は初見利用の観測と[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)の判断を根拠にする。

- 2026-09-08 17:45: file backで[[usage-modes]]と人間向け索引から上記方針への導線を追加。短期goalの完了範囲と、初見利用・本流化・相互互換性の未検証事項を区別して記録した。

- 2026-09-08 17:53: 次goalを抽出失敗修正へ直結させた提案を再検討。[[serverless-product-direction-2026-09-08]]に、実践の収集→分析→議論→応答の障害を起点として開発対象を選ぶgoal案を追記。役割分担・相互交換の優先度も検証仮説として扱う。


### 2026-09-08 18:20: CSV形式エラーを本体・serverlessで揃える（進行中）

- [[other-issue-candidates-2026-09-07]]より、本体[PR #923](https://github.com/digitaldemocracy2030/kouchou-ai/pull/923)（`codex/issue-97-csv-errors`）とserverless[PR #23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)（`codex/csv-parse-errors`）を作成。形式エラーを黙って受け入れる問題と、失敗後の古い入力の残留を修正。
- 同じCSV入力例・判定・日本語メッセージで歩調を揃えた。本体128テスト、serverless205テスト成功。正常CSVとエラーからの復帰も画面確認済み。
- 両PRは未merge。本体[#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)はmergeでcloseする構成。CIの結果と両版の検証条件の差分を追う。

- serverless [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)のGitHub Actionsは外部fork実行の承認待ち。ローカルの全テスト・lint・buildは成功済み。

- 2026-09-08 18:24: 本体[#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923)のE2Eを含むGitHub Actions全成功を確認。CodeRabbitレビュー進行中、未merge。


## 2026-09-08 18:30 次のIssue候補

- [[other-issue-candidates-2026-09-07]]より、次は [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696) の読み方説明を両版で揃える案と、[#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878) のコントリビュータ向け作業導線集約を優先候補とした。未着手。
- [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473) のprovider別環境確認はPR [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)との重複整理後の候補。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の実動テストは引き続き人間担当。


## 2026-09-08 22:10 読み方・開発導線・接続確認の3件（進行中）

- [[other-issue-candidates-2026-09-07]]より、[#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)を本体PR [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) / serverless PR [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)へ。件数の誤解釈を防ぐ案内を閲覧画面とHTMLへ追加し、両版のテスト・表示を確認した。未merge。
- [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)はPR [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)で読む順番とIssue着手からPRまでの導線を集約。docs厳密build・CI成功、未merge。
- [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473)はPR [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)で選択モデル・ローカル接続先を確認に渡し、成功をチャット接続の範囲に限定。136単体・19 API・14 E2E成功。PR [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)の後にmergeする想定。実モデルの動作確認は人間担当のまま。

- 2026-09-08 22:13: 本体PR [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) / [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925) / [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)のGitHub Actions全成功を確認。serverless [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)はローカル検証済み・Actions承認待ち。


## 2026-09-08 23:21 本体の10 PRをmainへ反映

- [[other-issue-candidates-2026-09-07]]より、[#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918) / [#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919) / [#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) / [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922) / [#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923) / [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) / [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925) / [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)と、既存[#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) / [#904](https://github.com/digitaldemocracy2030/kouchou-ai/issues/904)をユーザー指示でmerge。mainは `2dd5adc`。過去の「進行中」はこの更新でmain反映済みとなる。
- [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)のナビゲーション競合を解消して再build・CIを確認。統合後の管理画面154テスト成功。残る本体PRはdraft [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)。
- serverlessはread権限のみでmergeできず、[#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22) / [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23) / [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)は引き続きActions承認待ち。実モデル確認 [#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は人間担当のまま。


## 2026-09-08 23:29 次の候補

- [[other-issue-candidates-2026-09-07]]より、[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)の階層図と説明一覧の不一致を両版のコードで確認し、次の実装候補にした。未着手。
- [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)の元コメント表示は公開境界の設計を伴う別候補。[#305](https://github.com/digitaldemocracy2030/kouchou-ai/issues/305) / [#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391)は直近mergeとの重複を整理する。


## 2026-09-08 23:51 階層図と説明の連動（進行中）

- [[other-issue-candidates-2026-09-07]]より、[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)を本体[PR #927](https://github.com/digitaldemocracy2030/kouchou-ai/pull/927)（`codex/issue-528-treemap-context`） / serverless[PR #25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25)（`codex/treemap-context`）へ。図と説明の現在位置・件数・割合・戻る操作を揃えた。
- 本体101・serverless202テストと両build成功。同じ属性条件で件数・割合が一致し、両版のブラウザと単一HTMLの移動操作を確認した。
- 両PR未merge。本体CIは一部実行中、serverlessは外部forkのActions承認待ち。次はCI結果とレビューを確認する。

- 2026-09-08 23:53: 本体PR [#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)のbuildも成功し、GitHub Actions全成功。CodeRabbitはレビュー中。serverless [#25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25)は引き続き外部forkのActions承認待ち。両PR未merge。


## 2026-09-09 00:01 次の10件を選定

- [[other-issue-candidates-2026-09-07]]より、優先順を [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) → [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) → [#478](https://github.com/digitaldemocracy2030/kouchou-ai/issues/478) → [#283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/283) → [#253](https://github.com/digitaldemocracy2030/kouchou-ai/issues/253) → [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) → [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) → [#566](https://github.com/digitaldemocracy2030/kouchou-ai/issues/566) → [#367](https://github.com/digitaldemocracy2030/kouchou-ai/issues/367) → [#690](https://github.com/digitaldemocracy2030/kouchou-ai/issues/690) と提案。未assign・未着手。
- 診断・導入・読みやすさ・成果物の整合性を改善し、両版で共通の確認例を使う。スマホの既定表示など判断を含むものは試作・比較から始める。


## 2026-09-09 00:36 次の10件を実装（進行中）

- [[other-issue-candidates-2026-09-07]]より、10件を本体PR [#928](https://github.com/digitaldemocracy2030/kouchou-ai/issues/928)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)に実装。抽出診断・Windows案内・プロンプト比較・JSON整合性検査・tsx移行・日本語/全画面/スマホ表示・状態カタログを改善した。
- serverless PR [#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)で診断と閲覧を同期。スマホは600px以下でリスト、本体の明示設定を優先。公開レポートに診断の原文を混入させない。
- 本体viewer102テスト＋ブラウザ4件、serverless203テストと単一HTML確認、両build成功。全PR未merge。次は残るCIとレビューを確認する。実LLM確認 [#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は引き続き人間担当。

- 2026-09-09 00:39: serverlessの旧空キャッシュ互換も補強し204テスト成功。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933) / [#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)の競合を事前に回避した。serverless [#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)はActions承認待ち、本体[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の最新CIは実行中。


## 2026-09-09 01:00 過去Issueの完了根拠と残要件を整理

- [[issue-backlog-audit-2026-09-09]]より、実装済みと重複を8件整理し、18件へ現状・残作業を追記。並列抽出の順序をモック実行、作成画面の関連27テストで確認した。
- 「seed設定済み」「作成前確認があるから見積もりも済み」「階層図から意見を読めるから元コメントも済み」という誤った完了判断を避けた。
- 本体[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)のCIはすべて成功、未merge。次は[#876](https://github.com/digitaldemocracy2030/kouchou-ai/issues/876)の入口、[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)/[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)の見積もり、[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)の原文参照を、両版と利用事例の観測につなげる。

## 2026-09-09 01:44 今回の作業から再利用する判断をfile back

- [[wiki-driven-workflow]] と `CLAUDE.md` に、現行mainでの完了判定、確認した性質の範囲、Issue更新前後の照合を反映。古いコメントや部分実装による完了誤認を防ぐ。
- [[serverless-product-direction-2026-09-08]] に、両版で残す入力例・期待する挙動・復帰操作・配布上の差を追記。次は入口選択→費用時間→原文照合の流れで候補を評価する。今回のfile backではPR・CI・実モデルを再観測していない。

## 2026-09-09 日報を作成

- [[daily-report-2026-09-09]] に9月8日から9日未明の一連の活動を集約。13 PRのmain反映、本体7 PR・Serverless5 PRの進行中作業、Issue8件の整理・18件の更新を区別した。
- 個々の修正の効果と、利用者の行動を起点に方針を見直した経緯を記録。PR・CI状態は作業時の観測に基づく。

## 2026-09-09 02:21 CI待ちだった本体7 PRをmainへ反映

- [[other-issue-candidates-2026-09-07]] / [[daily-report-2026-09-09]]より、ユーザー指示で[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)をmerge。[#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930) / [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の文書メニュー競合を解消し、最新HEADのCI成功を確認した。mainは `775e0f5`。
- 統合後のviewer109テスト、抽出診断・成果物検査21テスト、厳密docs buildが成功。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の総合E2E・buildもCI成功、最終mainと検証した内容の一致を確認した。
- 対応11 Issueがclosed、本体open PRはdraft [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)のみ。Serverlessは権限不足とActions承認待ちで未merge。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は引き続き人間による確認を待つ。

## 2026-09-09 02:31 残るdraftの内容

- [[other-issue-candidates-2026-09-07]]より、[#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)はtokoroten / CopilotのOpenAI Flex対応、[#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)はtokorotenのWindowsローカル配布prototype。両方draftで、通常テスト・buildの成功確認は揃っていない。
- [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)はmainと競合し、PR本文も一部古い。HEADのREADMEではadmin同梱済みだが作成フロー全体・インストーラーが残る。今回は再確認のみ。

## 2026-09-09 02:57 draft2件を残す判断

- 西尾が[#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)のFlex対応と[#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)のWindows配布試作を確認し、両方をdraftのまま残すと判断。[[daily-report-2026-09-09]]へ内容・残件とともに追記した。
- 今回の一括mergeは本体[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)まで。残る2 PRの追加操作は行っていない。

## 2026-09-09 03:06 日報を初見の読者向けに再編集

- [[daily-report-2026-09-09]]の追記を本文へ統合し、背景→改善→Serverlessとの関係→検証→残課題の順に再構成。20 PRのmain反映とdraft維持を最終状態として読めるようにした。
- PR一覧は後半へ集約し、途中の未マージ表記との混在を解消。今回の作業は文書編集で、追加のPR操作・動作検証はしていない。


## 2026-09-09 PR [#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934) のレビュー（進行中）

- [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)後継の[#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934)（`fix/openai-flex-followup`）を確認。最新HEADで既存レビューの指摘は修正済み、CI成功、未merge。
- SDKを通した検証で、最大4回という説明に対して12回のHTTP送信を再現。再試行設計とtransportを使うテストが次の確認点。[[pr-934-flex-review-2026-09-09]]より


## PR [#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934)のマージ方針

- ユーザー判断で再試行の実装修正はマージ条件から外す。通常料金への自動切替はマージ後に別途議論する。[[pr-934-flex-review-2026-09-09]]より
- 指示に従い通常マージを試みたが、必須レビューのブランチ保護で拒否。管理者マージは未実施、未merge。


## 2026-09-09 15:41 PR [#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934)をmainへ反映

- ユーザー承認に基づく管理者マージで[#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934)を反映し、MERGEDを再取得確認（`c2390a1`）。直前のレビュー待ちは解消。[[pr-934-flex-review-2026-09-09]]より
- 再試行変更はマージ条件とせず、通常料金への自動切替の是非は今後の議論に残した。


## 2026-09-09 15:45 PR [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935) / [#936](https://github.com/digitaldemocracy2030/kouchou-ai/issues/936)を確認（進行中）

- [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)は共通画面を事前生成してJSONを同梱する静的viewer基盤。CI成功、配布物生成やnoindex等は後続範囲。
- [#936](https://github.com/digitaldemocracy2030/kouchou-ai/issues/936)は静的exportでOGP画像を生成しない実挙動への説明訂正。コードと整合を確認。両PR未merge。[[pr-935-936-overview-2026-09-09]]より


## 2026-09-09 15:51 [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)の追加検証とマージ判断

- [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)のshellビルド、単体テスト123件、ブラウザでの一覧・詳細・戻る・欠落表示、サブディレクトリ配信の動作を確認。オプトイン基盤としてマージ可と判断（未merge）。[[pr-935-936-overview-2026-09-09]]より
- 実配布接続時のtitle / noindexとE2E追加を残課題として保持。ルート配信でReact [#418](https://react.dev/errors/418)を1件観測したが操作は成功、原因は未特定。


## 2026-09-09 16:14 shell基盤マージとhydration修正（進行中）

- [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935) / [#936](https://github.com/digitaldemocracy2030/kouchou-ai/issues/936)をマージ。React [#418](https://react.dev/errors/418)を一覧初回表示で5/5再現し、shellのWebpackビルドで5/5解消を確認。
- 回帰テスト付き[#938](https://github.com/digitaldemocracy2030/kouchou-ai/issues/938)（`codex/shell-hydration-fix`）を作成、CI待ち。title / noindexは修正マージ後に[#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)由来のIssueへ切り出す。[[pr-935-shell-hydration-fix-2026-09-09]]より


## 2026-09-09 16:24 [#938](https://github.com/digitaldemocracy2030/kouchou-ai/issues/938)のCI対応（進行中）

- shell回帰テストはCI成功。通常staticのモバイル2件は折りたたみリストを展開せず子クラスタを探していたため、操作を補正。
- ローカル2件成功、[#938](https://github.com/digitaldemocracy2030/kouchou-ai/issues/938)へpushしてCI再実行中。[[pr-935-shell-hydration-fix-2026-09-09]]より


## 2026-09-09 16:31 [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)後続の修正・Issue化が完了

- [#938](https://github.com/digitaldemocracy2030/kouchou-ai/issues/938)をmainへ反映（`679ee9e`）。shell一覧のエラーを解消し、CIの全体E2E78件成功を確認。直前のCI待ちは解消。
- レポート別title / noindexは[#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)作者の制約由来として[#939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939)に切り出した。[#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)・[#936](https://github.com/digitaldemocracy2030/kouchou-ai/issues/936)マージから後続まで完了。[[pr-935-shell-hydration-fix-2026-09-09]]より

## 2026-09-09 17:33 [#939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939)のtitle/noindex対応（進行中）

- [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)由来の制約を[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)（`codex/issue-939-shell-metadata`）で実装。Pythonで配布HTMLにtitle/検索除外を挿入し、画面遷移でも整合を保つ。
- Python10件・shell E2E8件・viewer Jest123件成功、CI待ち・未merge。既存ダウンロード経路への接続は[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)の後続作業。[[issue-939-shell-metadata-2026-09-09]]より

## 2026-09-09 17:40 [#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)のCI成功

- 全体E2E81件成功（3 skipped）、ビルド・単体テスト・静的解析も成功。[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)は未mergeで、実装はレビュー可能。[[issue-939-shell-metadata-2026-09-09]]より

## 2026-09-09 17:58 [#937](https://github.com/digitaldemocracy2030/kouchou-ai/issues/937)・[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)を確認

- 両PRをマージ候補と判断、未merge・承認待ち。[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)は自動レビューまで成功。
- [#937](https://github.com/digitaldemocracy2030/kouchou-ai/issues/937)のCIは更新対象を起動しないため、Next 16.3.3でダミーAPI7ケースを追加確認。E2E pathsにdummy-serverがない点を記録。[[pr-937-940-review-2026-09-09]]より

## 2026-09-09 18:08 [#937](https://github.com/digitaldemocracy2030/kouchou-ai/issues/937)・[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)マージ完了

- ユーザー指示で両PRをマージし、[#939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939)も完了。main `751e2c8`へ反映済み。
- 通常open PRはなく、Draft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)のみ残る。[[pr-937-940-review-2026-09-09]]より

## 2026-09-09 18:23 3件のIssueを前進（未マージ）

- [#130](https://github.com/digitaldemocracy2030/kouchou-ai/issues/130)の貢献ガイドを[#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)、[#518](https://github.com/digitaldemocracy2030/kouchou-ai/issues/518)の静的成果物ダウンロードを[#942](https://github.com/digitaldemocracy2030/kouchou-ai/issues/942)、[#395](https://github.com/digitaldemocracy2030/kouchou-ai/issues/395)のエラー復帰E2Eを[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)にした。独立branchで実装、すべて未merge。
- docs・静的buildのCIとartifact閲覧を確認。新規エラーE2E5件＋既存15件はローカル成功、[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)のCI待ち。
- 常設公開、Spreadsheet・詳細設定テスト、通常staticのReact [#418](https://react.dev/errors/418)は残件として記録。[[three-issues-progress-2026-09-09]]より

## 2026-09-09 18:26 3PRのCI完了

- [#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)の全体E2E86件成功（2 skipped）。[#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)・[#942](https://github.com/digitaldemocracy2030/kouchou-ai/issues/942)・[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)の実行CIは成功、3件とも未merge。[[three-issues-progress-2026-09-09]]より

## 2026-09-09 18:52 追加3件のIssueを前進（未マージ）

- [#393](https://github.com/digitaldemocracy2030/kouchou-ai/issues/393)の公開前リンク確認ガイドを[#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)、[#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592)のAzure接続エラー案内を[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)、[#55](https://github.com/digitaldemocracy2030/kouchou-ai/issues/55)の密度初期値設定を[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)で実装。独立branch、すべて未merge。
- [#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)のCI成功。[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)は管理画面163件・API6件とブラウザの保存／再表示／viewer反映を確認、型エラー修正後のCI待ち。
- [#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592)の解析全体の例外整理と実Azure接続確認は残す。[[next-three-issues-progress-2026-09-09]]より

## 2026-09-09 18:56 追加3PRのCI完了

- [#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)の全体E2E81件成功（3 skipped）。[#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)のビルド／テストCIは成功、すべて未merge。
- 自動レビューは[#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)のみ完了、[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)は利用制限。[[next-three-issues-progress-2026-09-09]]より
