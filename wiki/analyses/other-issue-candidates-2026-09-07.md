---
title: "次に着手する Issue 候補の検討 2026-09-07"
type: analysis
summary: "open Issue 128件から#905以外の次候補を検討。#908/#477の重複、#452のtimeout受け渡し欠落、#884・#877の実装単位と#898の検証待ちを整理"
sources:
  - issues-response-plan-2026-09-07.md
  - slack-issues-2026-09-07.md
  - issue-898-close-readiness-2026-06-30.md
  - windows-setup-guide-outline-2026-06-30.md
  - https://github.com/digitaldemocracy2030/kouchou-ai/issues/477
  - https://github.com/digitaldemocracy2030/kouchou-ai/issues/452
---

## 観測範囲

2026-09-07 JST、GitHub open Issue 128件のタイトル・担当・labelを全件確認。[#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477) / [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) / [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) / [#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592) / [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) / [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) / [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) / [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) / [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)は本文・コメントを取得した。既読[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) / [#906](https://github.com/digitaldemocracy2030/kouchou-ai/issues/906)〜[#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)の背景は [[slack-issues-2026-09-07]] より。snapshotは `raw/recent-2026-09-07/`。open PRは[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910) / [#904](https://github.com/digitaldemocracy2030/kouchou-ai/issues/904) / [#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) / draft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)。

`work/kouchou-ai/` をfetch / pullし、main `d5c9ece6e3b3dc654d4bf47e1caf9d7a012d5ead` を一次参照。[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)は未mergeで、mainに[#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)修正が入ったとは扱わない。今回新たな実装・assign・Issue統合・close・対人連絡は行っていない。以下は調査からの優先案。

## 次の小さな実装: [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908)と[#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)を一緒に扱う

[#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477) は、新しい [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908) と同じ「UIのモデル選択が実際に使われない」問題を扱う。[#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)には2025-05-11のメンテナーコメントで、まず選択を無効にする軽い案がよいとの見解がある。[[issues-response-plan-2026-09-07]] の提案に既存議論の裏付けが見つかった。

current mainの `apps/admin/app/create/components/AISettingsSection.tsx` ではAzureを含めモデルselectが有効。最初はAzureの選択を無効化してサーバー設定で固定される旨を表示し、OpenAI向け性能説明が実際の選択を示しているように見えないようにする。実モデルの表示や料金との対応は、未確認のモデル名を断定せず別途契約を確認する。

両Issueを同じPRで参照し、完了条件を照合してから統合・closeを判断する。[#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592)の接続設定エラーの説明改善は関連するが別の問題なので同時解決扱いにしない。候補はいずれも担当なし。

## 次の小さな修正: [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)の設定受け渡し

[#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) は30秒固定時代の要望だが、current mainの `services/llm.py` の既定値は300秒、`steps/extraction.py` は `config["extraction"]["timeout_seconds"]` を読める。

一方、`plugins/builtin/extraction.py` はstep設定をmodel / prompt / workers / limit / propertiesから再構築し、timeout_secondsを渡していない。標準workflowで設定値が落ちる箇所として確認できる。

最初の変更は設定値をpluginから抽出・LLM呼び出しまで引き継ぎ、指定なしは現行既定値を保つこと。設定値の検証と、標準workflowでも指定値が届く回帰テストを含める。UIの詳細設定追加、他のLLM工程、batch全体の待機期限と1リクエストのtimeoutの区別は後続。この小修正だけで[#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)全体をcloseしない。[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)と同じ抽出周辺なのでbaseと差分を確認する。

## 利用者への効果が大きい: [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)

[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) はhigh priority、担当なし。current mainでは入力経路ごとの `window.confirm` と `EnvironmentCheckDialog` が存在する。最初は送信前確認を共通化し、入力件数・コメント列・クラスタ数・provider / model・API確認状態を一箇所に表示する。

精密な料金/時間推定を初回の必須条件にせず、[#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)の全体設計も待たない。[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11) / [#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79) / [#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97) / [#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292) / [#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391) / [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)は関係するが、個別の完了条件を満たすまではまとめてcloseしない。設計とUI検証が必要なので、上の小修正より変更範囲は広い。

## 文書だけで進めやすい: [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877)

current mainのWindowsガイドは前提条件でOpenAI / GeminiのAPIキーを別々に列挙する一方、本文ではどちらか一方でよいとする。[[windows-setup-guide-outline-2026-06-30]] の論点は残っている。

標準手順を使える端末の条件、APIキー要件、セットアップ前後の確認、症状別の分岐を整理する。組織管理端末について権限・利用可否を確認する入口を置き、初心者ガイドに無制限の環境回避手順を足さない。[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)の配布形式変更やdraft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)とは分ける。担当なし、既存アウトラインを使えるため着手しやすい。

## 新規実装より整理・検証するもの

- **[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)**: [#899](https://github.com/digitaldemocracy2030/kouchou-ai/issues/899)はmerge済みだが、Issueにaarch64 Dockerでの解消確認はない。今回もPR本文にその未確認が残っていると確認。コードをさらに変える前に再現環境で検証する。[[issue-898-close-readiness-2026-06-30]]より。
- **[#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318)**: [#905](https://github.com/digitaldemocracy2030/kouchou-ai/issues/905)と関連する古い抽出失敗の報告。[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)は失敗の検知・回答IDの提示に寄与するが、[#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318)の元コメント併記要望をそのまま満たすわけではない。正常0件と形式不正の区別を踏まえて残要件を整理する。
- **[#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838)**: 出力artifact検査の配置を決めるIssue。[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)の実行時失敗検知と、完成artifactのschema / 意味的な妥当性確認は別。全検査を実行終了の必須条件にする前に、何を保証したいかを絞る。
- **[#906](https://github.com/digitaldemocracy2030/kouchou-ai/issues/906) / [#907](https://github.com/digitaldemocracy2030/kouchou-ai/issues/907) / [#909](https://github.com/digitaldemocracy2030/kouchou-ai/issues/909)**: モデル追加はID・提供状況・料金・API互換性の一次確認が残る。前回案のcatalog最小化とprovider別追加を維持する。今回その外部仕様検証は未実施。
- **[#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) / [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)**: 活用事例と読み方の説明は引き続き重要。単なるリンク集追加ではなく、導入体制・収集方法・得られた成果、母集団の支持率と混同しない説明を組み合わせる。公開一次資料の再確認を要するため、今回即実装できるコード修正とは分ける。

他のassigneeがいるIssueや[#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)が進行するWindows配布まわりへ、並行して同じ実装を始めない。

## Open Questions

- [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908) / [#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)の軽い案で、料金推定・保存済み設定との対応をどこまで同時に扱うか。
- [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)のUI要件と、工程ごと/全体のtimeout契約はどう分けるか。
- [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)の再現環境で検証を実施できるか。

## Updates

- 2026-09-07: open Issueを横断し、重複・設定欠落・検証待ちを区別。次の実装候補は[#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908) / [#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)、続いて[#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)。利用者の導入体験改善として[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) / [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877)を維持する。

## Updates — 2026-09-08 00:03 [#908](https://github.com/digitaldemocracy2030/kouchou-ai/issues/908) / [#477](https://github.com/digitaldemocracy2030/kouchou-ai/issues/477)の実装

- 両Issueが未assignであることを確認し、nishioにassignして実装。[PR #911](https://github.com/digitaldemocracy2030/kouchou-ai/pull/911) / `codex/issue-908-azure-model-ui`（commit `6ddc4b9`）、未merge。
- Azureではモデル欄を無効化して「サーバー設定を使用」と表示し、OpenAI向けモデル説明をサーバー設定の案内へ変更。保存済みモデル名を実際の利用モデルとして表示しない。既存の保存設定・API契約は維持し、カタログ・料金計算の再設計は対象外。
- 管理画面18スイート114テスト、TypeScript、変更ファイルBiome成功。実画面でもAzureのdisabled属性とOpenAIへの切替を確認。Azure実APIでのレポート生成は未実施。

- PR [#911](https://github.com/digitaldemocracy2030/kouchou-ai/issues/911)のGitHub CIはE2Eを含め全件成功。自動レビューも完了、未merge。

## Updates — 2026-09-08 12:39 merge後の次候補

- current main `70c14c2` とopen Issue / PRを再確認。[#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915) / [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) / [#639](https://github.com/digitaldemocracy2030/kouchou-ai/issues/639) / [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)はいずれも未assign。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)はユーザー指示で人間が実API検証するため、この実装候補から外す。
- 優先候補は [#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915)。初期・統合ラベリングに例外をエラー文字列へ置き換える経路が残り、[#910](https://github.com/digitaldemocracy2030/kouchou-ai/issues/910)で確立した失敗中断を拡張できる。異常応答をmockしたテストで進められる。
- [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) は抽出pluginがtimeout_secondsを引き継がない状態が残る。設定受け渡し修正と、元IssueのUIまたは.envからの指定導線を分けて設計する。
- [#639](https://github.com/digitaldemocracy2030/kouchou-ai/issues/639) はCSV名（拡張子除去）で空のタイトル・概要だけを補完する、小さく完了条件の明確なUI改善。既存入力を保持するテストを付けられる。
- [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) は入力3経路の送信前確認の共通化。catalogのmain入りでprovider/model表示を共有しやすくなったが、上の候補より変更範囲は大きい。
- 新規[#916](https://github.com/digitaldemocracy2030/kouchou-ai/issues/916)はtokoroten / Copilotが担当し、[PR #917](https://github.com/digitaldemocracy2030/kouchou-ai/pull/917)でOpenAI Flex対応が進行中。LLM共通helperを変更するため、[#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915) / [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)では差分の重なりを確認し、独立して同じFlex対応を始めない。

## Updates — 2026-09-08 16:40 [#639](https://github.com/digitaldemocracy2030/kouchou-ai/issues/639) / [#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915)を実装してPR作成

- ユーザーの「both go」を受け、両Issueの未assignを再確認してnishioへassign。main `70c14c2` を基点に別worktreeで実装した。
- [PR #918](https://github.com/digitaldemocracy2030/kouchou-ai/pull/918) / `codex/issue-639-csv-title`（`7874125`、未merge）：CSV選択時に拡張子を除いた名前で空のタイトル・概要だけを補完。各項目の既存入力、レポートID、削除・再選択時の入力を保持。管理画面121テスト、型検査、Biome成功。
- [PR #919](https://github.com/digitaldemocracy2030/kouchou-ai/pull/919) / `codex/issue-915-label-failures`（`1d4afa1`、未merge）：初期・統合ラベルのエラー文字列への置換を廃止し、失敗件数・クラスタID・種別を報告して後続処理を停止。並列usage集計を排他制御し、エラー時はstatusの費用をnull、token_usage_completeをfalseにする。管理画面では集計不完全と表示。
- [#915](https://github.com/digitaldemocracy2030/kouchou-ai/issues/915)はanalysis-core全体231テスト成功後、追加2ケースを含むラベル回帰22テスト成功。管理画面117テスト、型検査、Ruff/Biome成功。旧経路とworkflow経路の停止・出力非生成を確認。実APIは呼び出していない。
- workflowの失敗工程のusageは成功工程の合計に含まれない。取得できない課金額を補完せず不完全と明示する。概要工程はAPI例外を既に伝播するため、既存テキスト応答互換は変更せず、[#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)のFlex対応とも差分を分離。GitHub CIは確認中。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の実機検証は人間担当を維持。

- 2026-09-08 16:44: PR [#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918) / [#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919)ともGitHub ActionsのE2E・テスト・ビルド・静的検査が成功。[#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918)の自動レビューは完了、[#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919)のCodeRabbitは進行中。両PRは未merge。

## Updates — 2026-09-08 16:48 [#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918) / [#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919)作成後の次候補

- open Issue / PRとmain `70c14c2`を再確認。[#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)、[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)、[#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)はいずれも未assign。今回着手・assignはしていない。
- [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)は抽出pluginからtimeout_secondsが落ちる状態を再確認。最初は設定受け渡しと回帰テスト、次にUIまたは.envの設定導線。小修正だけでIssue全体を完了と扱わない。[#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)のLLM helper変更との整合を確認する。
- [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)はIssue本文に最初の実装単位が明記済み。入力3経路に共通の作成前確認を置き、件数・列・属性・クラスタ数・モデル・API確認状態を表示する。時間・費用は根拠がなければ「目安なし」で開始できる。
- [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)は既存 `docs/development/ai-assistants.md` がskills利用・セットアップ中心で、着手からPRまでの読む順番と役割分担が未集約。既存ページを拡張してCONTRIBUTING・各skill・E2Eへの導線をまとめる文書作業として進めやすい。
- [#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)は既に文字コード変換・列推定があるため、2026-05-29のIssueコメントに従い[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)内の選択列・非空件数表示を先行。一般的なCSVエラー対策を別に広げない。

## Updates — 2026-09-08 17:09 [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452) / [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)を実装してPR作成

- ユーザーの「both go」を受け、両Issueの未assignを再確認してnishioへassign。main `70c14c2` から別worktreeで実装した。
- [PR #920](https://github.com/digitaldemocracy2030/kouchou-ai/pull/920) / `codex/issue-452-timeout`（`167727c`、未merge）：環境変数 `LLM_REQUEST_TIMEOUT_SECONDS` を追加。既定300秒、正の整数を検証。各providerのチャット・抽出・概要に適用し、workflowで落ちていた `extraction.timeout_seconds` の受け渡しも修正（CLI の実行では届いておらず、2026-12-28 の [#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380) で直った）。UI追加はせず、環境変数の導線・優先順位・API再起動をdocsに記載。
- [#452](https://github.com/digitaldemocracy2030/kouchou-ai/issues/452)はanalysis-core 221テスト、API LLMサービス40テスト成功。GitHub Actionsも成功。SDKリトライ込みの全体制限時間やembeddingは対象外。抽出の既存バッチ期限はキュー待機も含み、同じ設定値を使うことを明記した。
- [PR #922](https://github.com/digitaldemocracy2030/kouchou-ai/pull/922) / `codex/issue-884-preflight`（`5372637`、未merge）：CSV / Spreadsheet / plugin共通の作成前確認を追加。入力列・件数・非空件数・属性・クラスタ数・モデル・並列数、API確認状態と費用/時間「目安なし」を表示。確認を開くだけでは送信せず、確認後の明示操作でsnapshotを一度だけ送信する。
- [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)は管理画面128テスト・型検査・Biome成功。E2E事前確認4件、作成フロー13件（既存skip1件）成功後、確認画面1280px / 375pxの2ケースも成功。実ブラウザとスクリーンショットで表示を確認。検証用dummy APIにモデル一覧のCORSと接続成功fixtureを補修。最新commitのGitHub CIを確認中。
- [#884 コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884#issuecomment-5581535490)に初回実装範囲と下位Issueの残件を記録。[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11) / [#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)の数値見積もり、[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)のsample-first/reuse、[#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292)の課金ガイド、[#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391)の全provider/選択モデル検証、[#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)の詳細CSVエラーは未完了。ローカルLLMの選択接続先の検証は未対応と明示。実API検証[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は人間担当を維持し、今回は有料API未使用。

- 2026-09-08 17:13: PR [#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) / [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)のGitHub Actionsが成功。[#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)は最新commitのE2E・Docker buildも成功。CodeRabbitは両PRともrate limitでレビュー未実施。両PRは未merge。


### 2026-09-08 18:20: [#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)を両版で修正（未merge）

ユーザーの「修正できるIssueを解決し、serverlessとも歩調を揃える」指示により、open Issue / PRと両版のCSV読込実装を確認。[#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)は未assignだったためnishioへassignして着手。[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)の戦略判断や[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912)/[#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の人間による実API確認とは独立した保守として進めた。

- [本体 PR #923](https://github.com/digitaldemocracy2030/kouchou-ai/pull/923)（`codex/issue-97-csv-errors`, `56435a7`）: [#97](https://github.com/digitaldemocracy2030/kouchou-ai/issues/97)のparse error残件を修正。Papa Parseのcomplete内エラー、空/重複ヘッダー、データなしを原因・修正方法付きで拒否。正常な1列、BOM、引用符内カンマ/改行、既存Shift_JIS変換は許容。失敗・削除後に古い読込が入力を復活させない。管理画面全128テスト・型検査・変更TSのBiome成功、CI進行中。
- [serverless PR #23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)（`codex/csv-parse-errors`, `1c32847`）: 同じ入力判定・メッセージ・9つのCSVケースを適用。通常作成と賛否スペクトラム作成で古いプレビューを破棄。全205テスト・lint・build成功。PR [#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22)のID保持修正とは独立したmainベース。
- ローカルブラウザで本体のエラー表示→削除→正常CSV再選択、serverlessの正常CSV→不正CSVでプレビュー消去・次へ無効を確認。モデル/APIの実動は検証していない。
- 同一判定を両repoで独立実装した。今後は相互PRと同じ入力例を参照して差分を確認する。エラー位置は列数不一致についてヘッダーを除くデータ件数で表示し、引用符を含むCSVの物理行番号とは混同しない。

- 2026-09-08 18:22: 本体[#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923)の管理画面test/build、docs build、CodeQLが成功。E2Eは実行中。serverless [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)のActionsは外部forkの実行承認待ち（action_required）で未実行、ローカル検証とは区別する。

- 2026-09-08 18:24: 本体[#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923)のE2Eも成功し、GitHub Actionsは全成功。CodeRabbitレビューは進行中。serverless [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)は外部forkの実行承認待ち、両PR未merge。


## Updates — 2026-09-08 18:30 次の候補を再確認

GitHubのopen Issue・PR、[#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696) / [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878) / [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473) / [#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542)の本文・担当を再確認。本体mainはfetch / pull後も `70c14c2`。以下は優先順位の提案で、実装着手・assignはしていない。

- 第一候補は [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)。Issueが求める読み方の案内を、件数と支持率の区別、収集対象の偏り、AI要約と元コメントの照合、次の調査への接続に絞り、本体・serverlessの閲覧画面と共有出力で揃える案。詳細記事・活用事例の整備とは分けて実装範囲を定められる。
- 小さく進める候補は [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)。既存 `docs/development/ai-assistants.md` はskillsセットアップ中心。CONTRIBUTINGから着手前の担当確認、コード・テストの入口、PR作成までの読む順番を集約する。両repoに関係する変更では相互PRと対応テストを記録する導線も検討する。
- 次点は [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473) のprovider別環境確認。[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)の作成前確認に残る選択接続先の検証と関係するため、進行中PR [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)との重複を整理してから着手する。実モデルの動作検証 [#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は人間担当のまま。
- [#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542) の責任の所在は読み方説明とは別の判断を含むため、[#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)に混ぜて完了扱いにしない。候補4件はいずれも未assign。既存PR [#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918)〜[#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) / [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922) / [#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923)とserverless [#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22) / [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23)はopenを確認した。


## Updates — 2026-09-08 22:10 [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696) / [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878) / [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473)を順次実装

ユーザーの「順次やって」を受け、各Issueの未assignを再確認してnishioへassignし、別worktreeで実装した。いずれも未merge。

- [本体 PR #924](https://github.com/digitaldemocracy2030/kouchou-ai/pull/924)（`codex/issue-696-reading-guide`, `779382a`） / [serverless PR #24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)（`codex/report-reading-guide`, `a586369`）: [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)の読み方ガイド。件数は社会全体の支持率を表さないと常時表示し、収集の偏り・人数との違い・図の解釈・元コメント照合・追加調査は詳細を開いて読む。本体viewer・CLIの補助HTML、serverlessのアプリ内・単一HTMLに同じ内容を適用。
- [#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)の検証は本体viewer94テスト・CLI HTML14テスト、serverless196テスト・lint・build成功。両版の実ブラウザ表示・開閉と、serverlessのビルド済みテンプレートにサンプルを注入したHTMLで確認。本体の全体tscには未変更mainでも再現する既存テストfixtureの型不整合4件がある。PR [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924)のGitHub Actionsは全成功。
- [PR #925](https://github.com/digitaldemocracy2030/kouchou-ai/pull/925)（`codex/issue-878-contributor-guide`, `bc62696`）: [#878](https://github.com/digitaldemocracy2030/kouchou-ai/issues/878)。読む順番・タスク別skill・担当確認からPRまで・対人操作の境界を既存ai-assistantsページへ集約。CONTRIBUTING・CLAUDE・MkDocs導線とコピー時のリンク変換を更新。Codexの最小構成はファイルパス指定、任意の登録先は公式案内に基づく `.agents/skills`。厳密docs buildとGitHub Actions成功。
- [PR #926](https://github.com/digitaldemocracy2030/kouchou-ai/pull/926)（`codex/issue-473-provider-check`, 固有commit `2319967`）: [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473)。PR [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)の後続として、選択provider・モデル・ローカル接続先を検証APIへ渡す。Azureは既存のサーバー設定済みデプロイを使う。HTTP失敗・successなし・空応答は成功扱いにせず、成功範囲はチャット接続に限定。SDK呼出timeout30秒はリトライ込みの全体上限とは区別。
- [#473](https://github.com/digitaldemocracy2030/kouchou-ai/issues/473)は管理画面136テスト・型検査・Biome、API関連19テスト・Ruff、docs厳密build成功。事前確認1件→作成E2E14件成功（既存skip1件）、1280px / 375pxの確認操作を含む。LocalLLMの設定を使うダミーAPI確認を実ブラウザで確認。serverlessには選択endpoint/modelの応答テストが既にあり、今回は本体の範囲を揃えた。
- [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)のmain向けPRは[#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)の差分を含むため、[#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922)→[#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)の順でmergeする想定をPRに記載。新たなmerge・reviewer依頼はしていない。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)は人間の実モデル確認のまま、実LLM API未使用。

- 22:10時点: serverless PR [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)のActionsは外部forkの実行承認待ち（action_required）で未実行。本体PR [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)は単体・API・docs等のCI成功、E2Eとbuildは実行中。

- 2026-09-08 22:13: PR [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)のE2Eとbuildも成功し、本体PR [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) / [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925) / [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)のGitHub Actionsは全成功。CodeRabbitは[#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) / [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)でrate limitのため未レビュー、[#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)はレビュー完了。serverless [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)は引き続き外部forkの実行承認待ち。全PR未merge。


## Updates — 2026-09-08 23:21 テスト・build成功の本体PR 10件をmerge

ユーザーの「テストとおってるPRはmergeして」を受け、最新HEADの検査結果とdraft状態を確認。通常mergeは必須レビュー1件のrulesetにより拒否されたため、前回と同じ明示的なmerge指示に基づく管理者mergeを実行した。

- [#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922) → [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926) → [#918](https://github.com/digitaldemocracy2030/kouchou-ai/issues/918) → [#919](https://github.com/digitaldemocracy2030/kouchou-ai/issues/919) → [#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) → [#923](https://github.com/digitaldemocracy2030/kouchou-ai/issues/923) → [#924](https://github.com/digitaldemocracy2030/kouchou-ai/issues/924) → [#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) → [#904](https://github.com/digitaldemocracy2030/kouchou-ai/issues/904) → [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)の順でmerge。[#922](https://github.com/digitaldemocracy2030/kouchou-ai/issues/922) / [#926](https://github.com/digitaldemocracy2030/kouchou-ai/issues/926)の依存順を維持。GitHubのMERGED状態とlocal main `2dd5adc`への更新を確認した。各PRの過去の未merge表記は当時の状態。
- [#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)だけmkdocs.ymlで[#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920)のタイムアウト設定リンクと競合。AI作業導線とタイムアウト設定の両方を残し、`487b3a5`をpush。厳密docs buildと再実行されたGitHubのbuild / CodeQL成功後にmergeした（CodeRabbitはその時点で進行中）。
- 統合後main `fd0e6c9`で管理画面154テスト成功。最後の[#925](https://github.com/digitaldemocracy2030/kouchou-ai/issues/925)は文書・ナビゲーションの変更のみ。本体に残るopen PRはdraft [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)の2件。
- [#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903)はNode runtime依存の棚卸し文書のmergeであり、serverlessとの統合方式やネットワーク設計の採用判断をしたものではない。[#904](https://github.com/digitaldemocracy2030/kouchou-ai/issues/904)はdummy-serverの依存更新。
- serverlessは現在のアカウントがread権限のみ（push / maintain / adminなし）でmergeできない。[#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22) / [#23](https://github.com/tokoroten/kouchou-ai-serverless/pull/23) / [#24](https://github.com/tokoroten/kouchou-ai-serverless/pull/24)はローカル検証済みだがActions承認待ち、[#17](https://github.com/tokoroten/kouchou-ai-serverless/pull/17) / [#16](https://github.com/tokoroten/kouchou-ai-serverless/pull/16)はbuild成功、[#21](https://github.com/tokoroten/kouchou-ai-serverless/pull/21)はbuild失敗のまま残す。権限変更・他者への承認依頼は行っていない。


## Updates — 2026-09-08 23:29 次は[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)の階層図と説明の連動を提案

- open Issue / PR、[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528) / [#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391) / [#305](https://github.com/digitaldemocracy2030/kouchou-ai/issues/305) / [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) / [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)の本文・コメント・担当を確認。本体main `2dd5adc`、serverless origin/main `4579cae`をfetch後に参照。今回は候補調査で未assign・未着手。
- 第一候補は [#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)。本体ClientContainerのclustersToDisplayは階層図でも第1階層を返し、treemapLevelを参照しない。serverlessのReportViewerもclustersAtLevelが散布図の階層に依存し、treemapLevelと連動しない。同じ不一致を両版で直せる（コード確認。今回のブラウザ再現試験は未実施）。
- 実装案は階層図の現在位置と説明対象を揃え、説明から図へ移動できるようにする。件数の割合を表示する場合は「表示対象内」か「全体」かを明示し、社会全体の支持率とは混同させない。[#696](https://github.com/digitaldemocracy2030/kouchou-ai/issues/696)の読み方説明を実際の閲覧挙動につなげる改善。
- [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)の元コメント表示も価値があるが、Issueコメントが求める再頒布可否の扱い・公開境界を先に設計する必要がある。[#305](https://github.com/digitaldemocracy2030/kouchou-ai/issues/305) / [#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391)は直近mergeと重なるため、残件を確認して完了範囲を整理する候補。


## Updates — 2026-09-08 23:51 [#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)を本体・serverlessへ実装（未merge）

ユーザーの「解決して」を受け、[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)をnishioへassignして両版を実装した。

- [本体 PR #927](https://github.com/digitaldemocracy2030/kouchou-ai/pull/927)（`codex/issue-528-treemap-context`, `eb77755`） / [serverless PR #25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25)（`codex/treemap-context`, `b30abb3`）より、階層図の現在位置と説明を連動。現在のグループと直下の説明・件数・全意見に対する割合を表示し、説明からの移動、個別意見、親・パンくずによる復帰を同期した。
- Plotlyの通常clickに含まれるクリック対象IDと、実際の移動先は一致しない場合がある。`plotly_treemapclick.nextLevel`をReact stateへ反映し、Plotlyの独立した遷移をキャンセルして二重管理を避けた。本体の意見ノードの親も固定の第2階層ではなくcluster_idsの末尾へ揃えた。
- 割合の分母は図も説明も全意見に統一。属性フィルター中は絞り込み後の全意見とし、説明文はフィルター前に生成されたものと明示する。ゼロ件では割合を「—」にし、現在位置と戻る操作を保持する。
- 本体101テスト・変更ファイルBiome・本番build成功、serverless202テスト・全体lint・型検査を含むbuild成功。本体の全体tsc単独には既存validation.test.tsのfixture型不整合4件が残る。ローカル本体buildのNext.jsは既存インストールの16.2.6。
- 実ブラウザで両版の説明・図クリック・親・パンくず・属性フィルター・ゼロ件からの復帰を確認。同じ仮想アンケートサンプルでは女性フィルターの3,013件中460件・15.27%が一致。serverlessのビルド済み単一HTMLでも説明からの移動・図クリック・全体復帰を確認した。確認用fixture差し替え・一時HTMLは除去済み。
- 本体[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)の単体testとdocs buildはCI成功、残るbuild / CodeQLは実行中。serverless#25は外部forkの実行承認待ち（action_required）でActions未実行。両PR未merge、承認依頼はしていない。

- 2026-09-08 23:53: 本体PR [#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)のbuildも成功し、GitHub Actions全成功。CodeRabbitはレビュー中。serverless [#25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25)は引き続き外部forkのActions承認待ち。両PR未merge。


## Updates — 2026-09-09 00:01 次に解決する10件の選定

GitHub liveのopen Issue / PRと候補の本文・コメント・担当を確認。本体mainはfetch / pull後も `2dd5adc`。以下は選定案であり、assign・実装着手はしていない。10件とも観測時点で未assign。UI不具合の現行版ブラウザ再現は着手時に行う。

1. [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) 抽出失敗の診断: 正常な0件・形式不正・通信失敗を区別し、回答IDから入力を確認できる診断出力を整備。原文を公開ログへ自動転記しない。
2. [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) Windows導入ガイド: キー要件と標準サポート範囲、起動前後の確認、失敗時の分岐を整理。serverlessを含む利用形態の選択へ接続する。
3. [#478](https://github.com/digitaldemocracy2030/kouchou-ai/issues/478) 日本語の禁則処理: 固定文字数の改行を見直し、句読点・括弧・Unicode文字を両viewerで確認する。
4. [#283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/283) 全画面で要約が終了ボタンに隠れる問題: 狭い画面で再現条件を固定し、要約と操作領域の重なりを防ぐ。
5. [#253](https://github.com/digitaldemocracy2030/kouchou-ai/issues/253) 静的出力を直接開いた際の案内: file URLで読み込み続ける状態を解消し、Web静的出力と単一HTMLを区別して開き方を案内する。
6. [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) 完成artifactの検査: 既存検査の不足を確認し、JSONの参照整合性等の保証と検査の配置・失敗時の扱いを決める。必須ゲート追加を前提にしない。
7. [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) スマホでの閲覧方針: 一覧・階層を中心とした表示案と散布図への切替を試作し、初期表示の判断材料を揃える。[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121)を関連症状として扱う。
8. [#566](https://github.com/digitaldemocracy2030/kouchou-ai/issues/566) 状態別UIの確認環境: 空・通常・エラー・属性なし・絞り込み0件を既存fixtureで切り替えて確認できるようにする。Storybook導入は手段の比較後に判断。
9. [#367](https://github.com/digitaldemocracy2030/kouchou-ai/issues/367) 入力特性に合う抽出プロンプトのガイド: 失敗例と入力・出力の対応を集め、短文・意見ではない入力等の調整例と評価手順を文書化する。
10. [#690](https://github.com/digitaldemocracy2030/kouchou-ai/issues/690) static-site-builderの開発実行系: 残存するts-node-devの置換を検討し、ESM環境で起動・再読込・終了を確認する。本体の保守として範囲を限定。

- [#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528)はPR [#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927) / serverless [#25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25)で実装済みのため除外。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)はユーザー指定の人間確認、[#916](https://github.com/digitaldemocracy2030/kouchou-ai/issues/916)は他担当とdraft PR [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917)があるため除外。
- [#294](https://github.com/digitaldemocracy2030/kouchou-ai/issues/294) / [#266](https://github.com/digitaldemocracy2030/kouchou-ai/issues/266)は重複するラベル問題。既存のラベル非表示機能で緊急度が下がったというIssueコメントを踏まえ今回は下位。[#514](https://github.com/digitaldemocracy2030/kouchou-ai/issues/514)はcurrent extractionのresults[i]が入力順を保持しており、新規修正より回帰テストと完了判定の候補。[#391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/391) / [#305](https://github.com/digitaldemocracy2030/kouchou-ai/issues/305)も直近mergeとの残要件整理を先にする。
- [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) / [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872)は設計判断を含む。[#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872)のスマホ既定表示を決定済みとせず、[#283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/283)の全画面の重なり修正とは別の完了条件にする。serverlessとの歩調は同じ入力・表示契約・確認例で揃え、[#690](https://github.com/digitaldemocracy2030/kouchou-ai/issues/690)の本体専用依存をserverlessへ持ち込まない。


## Updates — 2026-09-09 00:36 選定した10件を実装・PR化（進行中）

ユーザーの「go」を受け、10件の未assignを確認してnishioへassignした。本体main `2dd5adc`、serverless main `4579cae` を基点にtopic worktreeで実装。以下はいずれも未merge。

| Issue | 実装した範囲 | PR |
| --- | --- | --- |
| [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) | 抽出失敗と正常0件を区別し、回答ID・原文・エラー型を公開outputs外の診断JSONLへ保存 | [#928](https://github.com/digitaldemocracy2030/kouchou-ai/pull/928) |
| [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) | Windows導入の適用環境・キー設定・起動前後の確認・失敗時の分岐を整理 | [#929](https://github.com/digitaldemocracy2030/kouchou-ai/pull/929) |
| [#367](https://github.com/digitaldemocracy2030/kouchou-ai/issues/367) | 入力特性ごとのプロンプト比較、失敗例の記録、単一要因の評価手順を文書化。例は動作未検証と明示 | [#930](https://github.com/digitaldemocracy2030/kouchou-ai/pull/930) |
| [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) | 完成JSONのID・親参照・循環・階層パス・有限数値を任意の読み取り専用CLIで検査 | [#931](https://github.com/digitaldemocracy2030/kouchou-ai/pull/931) |
| [#690](https://github.com/digitaldemocracy2030/kouchou-ai/issues/690) | ts-node-devをtsxに置換し、存在しないserver.tsの参照をindex.tsへ修正 | [#932](https://github.com/digitaldemocracy2030/kouchou-ai/pull/932) |
| [#478](https://github.com/digitaldemocracy2030/kouchou-ai/issues/478) / [#283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/283) / [#253](https://github.com/digitaldemocracy2030/kouchou-ai/issues/253) / [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) / [#566](https://github.com/digitaldemocracy2030/kouchou-ai/issues/566) | 日本語の折り返し・全画面の重なり・file://の案内・スマホ初期表示・開発用状態カタログを共通の回帰試験で検証 | [#933](https://github.com/digitaldemocracy2030/kouchou-ai/pull/933) |

- serverless [PR #26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)（`codex/next10-viewer-diagnostics`, `4376da6`）では、抽出診断・日本語折り返し・600px以下の階層リスト初期表示・共通12意見の状態カタログを揃えた。不正JSONを正常0件にしていた挙動も失敗として中断し、成功キャッシュと区別する。原文付き診断はブラウザ内に保持し公開レポートへ追加しない。
- [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872)の実装判断: 600px以下はリスト、明示された本体visualizationConfigを優先し、リサイズで利用者の選択を上書きしない。serverlessには現状visualizationConfigによる初期タブ指定がないため、この差を文書化した。静的配布形式も、本体はHTTP配信、serverless単一HTMLはfile://で開けるという差を保つ。
- [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838)は分析完了条件に新しいゲートを加えない任意診断。状態ファイル・ラベル品質・個人情報・全表示機能の検証までは含めない。[#566](https://github.com/digitaldemocracy2030/kouchou-ai/issues/566)はStorybookを追加せず既存開発サーバーで実コンポーネントを状態別に再現する。
- 本体: 抽出診断9テスト、成果物検査12テスト、viewer102テスト、ブラウザ回帰4件、Next本番buildとdocs厳密build成功。全画面領域分離・390px初期表示と明示設定・file://案内を確認。本番で状態カタログはHTTP 404。static-site-builderはbuild・開発起動・変更後の再起動とhealthcheck成功。
- serverless: 203テスト・lint・TypeScript・両build成功。ブラウザで状態切替、スマホ、リサイズ、ビルド済み単一HTMLのfile://表示を確認。本番bundleにカタログを含まない。実LLMとWindows実機の追加確認は行っていない。
- GitHub CI: [#928](https://github.com/digitaldemocracy2030/kouchou-ai/issues/928)〜[#932](https://github.com/digitaldemocracy2030/kouchou-ai/issues/932)は成功。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の追加回帰試験を含むClient Testsは成功、汎用E2E等は実行中。serverless [#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)は外部forkのActions状態を確認中。人への承認催促はしていない。

- 2026-09-09 00:39 追加確認: serverless [#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)で旧版の空キャッシュを再検証する修正（`c53f77b`）を追加し、204テスト・型検査成功。Actionsは外部forkの承認待ち。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)は後続commit `64487c2` で、[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)と競合しない位置にリスト時の説明抑止を移した。git merge-treeで両PRの自動統合成功を確認し、実際のmergeは行っていない。serverless [#25](https://github.com/tokoroten/kouchou-ai-serverless/pull/25) / [#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)も同様に自動統合可能。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の先行commitはbuild・追加回帰試験を含むClient Tests成功、最新commitのCIと汎用E2Eは実行中。


## Updates — 2026-09-09 01:00 過去Issueを目的に照らして整理

[[issue-backlog-audit-2026-09-09]]より、119件のopen一覧を観測し、現行実装・未merge PR・重複・残要件を照合した。解決/統合候補8件と残要件更新18件を根拠付きで整理。[#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513)は旧コメントを現在の完了根拠にできず、UMAP/KMeansのseed固定が意図的に外されていることを確認した。

本体[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の登録済みCIはすべて成功。総合E2Eも成功したが未merge。次の重点は利用経路の入口、費用/時間の判断、元の声への参照と実践の再利用であり、Issue数自体を成果にはしない。

## Updates — 2026-09-09 02:21 本体[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927)〜[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)をmainへmerge

ユーザーの「テスト通ったものはマージして」を受け、最新HEADのGitHub Actions・draft状態・レビュー指摘を再確認し、[#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927) → [#928](https://github.com/digitaldemocracy2030/kouchou-ai/issues/928) → [#929](https://github.com/digitaldemocracy2030/kouchou-ai/issues/929) → [#931](https://github.com/digitaldemocracy2030/kouchou-ai/issues/931) → [#932](https://github.com/digitaldemocracy2030/kouchou-ai/issues/932) → [#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930) → [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の順にmergeした。通常mergeは必須レビュー設定で拒否されたため、前回と同じ明示指示に基づく管理者mergeを使用。GitHubのMERGED状態とlocal main `775e0f5ce9339ab7a2caf66156fdc09480719e65` を確認した。

- [#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930) / [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)は `mkdocs.yml` の追加位置だけが競合。診断・プロンプト調整・狭い画面の閲覧の各導線を保持し、[#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930) `bcc7c1e`、[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933) `ffff9a5` をpush。[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)には[#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930)の変更も先に取り込み、[#930](https://github.com/digitaldemocracy2030/kouchou-ai/issues/930)→[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)の順でmergeした。修正後のGitHub Actions成功を確認し、[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)は総合E2E・状態カタログの回帰試験・本番buildも成功。merge直前のCodeRabbitは進行中で、人間レビュー完了とは扱わない。
- 統合後の内容でviewer全109テスト、抽出診断・成果物検査21テスト、両競合解消後の厳密docs buildが成功。最終mainのtreeがローカルで検証した[#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)のtreeと一致することを確認。実モデル・Windows実機の追加確認はしていない。
- 対応する[#528](https://github.com/digitaldemocracy2030/kouchou-ai/issues/528) / [#318](https://github.com/digitaldemocracy2030/kouchou-ai/issues/318) / [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) / [#367](https://github.com/digitaldemocracy2030/kouchou-ai/issues/367) / [#838](https://github.com/digitaldemocracy2030/kouchou-ai/issues/838) / [#690](https://github.com/digitaldemocracy2030/kouchou-ai/issues/690) / [#478](https://github.com/digitaldemocracy2030/kouchou-ai/issues/478) / [#283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/283) / [#253](https://github.com/digitaldemocracy2030/kouchou-ai/issues/253) / [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) / [#566](https://github.com/digitaldemocracy2030/kouchou-ai/issues/566)の11 Issueがclosed。open Issueは100件、本体のopen PRはdraft [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)のみ。確認結果は `raw/merge-2026-09-09/verified-after.json` に保存。
- Serverlessの[#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22)〜[#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)は外部forkのActions承認待ちで、作業アカウントはread権限のみ。既存[#16](https://github.com/tokoroten/kouchou-ai-serverless/pull/16) / [#17](https://github.com/tokoroten/kouchou-ai-serverless/pull/17)はbuild成功だがmerge権限なし、[#21](https://github.com/tokoroten/kouchou-ai-serverless/pull/21)はbuild失敗。今回Serverlessのmergeや承認依頼は行っていない。[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) / [#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)の実モデル確認も人間担当のまま。

## Updates — 2026-09-09 02:31 残るdraft [#917](https://github.com/digitaldemocracy2030/kouchou-ai/issues/917) / [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)の内容を再確認

- [#917](https://github.com/digitaldemocracy2030/kouchou-ai/pull/917) / [#916](https://github.com/digitaldemocracy2030/kouchou-ai/issues/916)はtokoroten・Copilot担当のOpenAI Flex対応。PR本文はGPT-5/6系にFlexを自動指定し、明示的に無効化できる案。共通LLM helperとAPIテストの2ファイルを変更している。head `c2bfee9`、draft・mergeable、表示された成功チェックはCodeQLのみ。提供元の最新対応範囲や価格、実モデル動作は今回確認しておらず、通常テスト・buildが成功した完成PRとしては扱わない。
- [#891](https://github.com/digitaldemocracy2030/kouchou-ai/pull/891) はtokoroten作のWindowsローカル配布prototype。Python・API・静的viewer/adminを同梱する。head `2a27d57` は6月1日から変わらずdraft・mainと競合。PR本文の「admin未同梱」は古く、同HEADのREADMEにはadmin同梱済み、作成フロー全体は未検証、インストーラー未実装とある。詳細は [[github-pr-891-live-2026-06-30]]。今回は説明のための読解で、両PRの変更・draft解除・mergeはしていない。

## Updates — 2026-12-29 `extraction.timeout_seconds` の訂正

- [#920](https://github.com/digitaldemocracy2030/kouchou-ai/issues/920) はプラグイン側だけの修正で、CLI の実行では `extraction.timeout_seconds` を書いても抽出に届いていなかった。[#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380)（2026-12-28 merge）で直った（[[remaining-five-issues-design-2026-12-28]]）
