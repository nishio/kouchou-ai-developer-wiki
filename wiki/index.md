---
title: 広聴AI 開発者Wiki
type: index
summary: 公開レポートの実例から広聴AIの使い方を知り、開発環境、設計判断、現在の開発状況を調べるための入口。
---

広聴AIが集まった声をどう整理するか、実際のレポートで試せます。開発に参加する方のために、実装の仕組みと設計判断もまとめています。

## 目的から選ぶ

- **実際の意見を読む**　[舞鶴市の公開レポート](https://maizuru2040.jp/kouchou-ai-reports/c479cdba-f3da-44d8-b096-08bdd335170f/)で「リスト」を開くと、公共交通の要約からバスの本数と運賃に触れた意見をたどれます。[操作例と件数の読み方](analyses/maizuru-report-walkthrough-2026-11-25.md)
- **使われた例を知る**　自治体・選挙・企業・市民活動などで広聴AIが使われた例を、出典つきで並べています。[広聴AIの活用事例](analyses/kouchou-ai-use-cases-2026-12-25.md)
- **自分のデータで試す**　CSVで分析を始める手順、必要なAI設定、組織で利用する場合の選択肢を案内しています。[書籍を読んだ方へ](https://digitaldemocracy2030.github.io/kouchou-ai/book)
- **開発に参加する**　[プロジェクトの概要](concepts/kouchou-ai.md)と[使い方の違い](concepts/usage-modes.md)を押さえてから、[分析コアとWeb画面の関係](concepts/analysis-core-and-web-ui.md)、[システム構成](concepts/architecture-overview.md)、[開発環境の準備](concepts/local-dev-setup.md)へ進めます。[開発でつまずきやすい点](analyses/gotchas.md)
- **進行中の作業を調べる**　直近7日間にWikiへ記録した調査や判断は[作業履歴](log.md)にあります。本体で現在開いているものは [Pull Request](https://github.com/digitaldemocracy2030/kouchou-ai/pulls) と [Issue](https://github.com/digitaldemocracy2030/kouchou-ai/issues) で確認できます。

## 開発者が共通して知るべきこと

- [security-maintenance](concepts/security-maintenance.md) — CodeQL/Dependabot 保守の durable hub と公開境界ポリシー

- [broadlistening](concepts/broadlistening.md) — ブロードリスニング手法の定義と用語
- [zipf-broadlistening](entities/zipf-broadlistening.md) — 「なぜサンプリングでなく全件か」を1枚で体験させる nishio のデモサイト（ランダムK件は割合pの意見を exp(-Kp) で丸ごと見落とす）
- [kouchou-ai](concepts/kouchou-ai.md) — プロジェクト全体像と 4 つの配布形態
- [analysis-stance](concepts/analysis-stance.md) — 広聴AI は構造把握スタンスのツールであって、定量分析スタンスのツールではない、という core stance
- [broadlistening-tool-ecosystem-vision](analyses/broadlistening-tool-ecosystem-vision.md) — simple Web UI + CLI 実験の二段構造エコシステムビジョン（analysis-stance の「別ツールで補完」への答え）
- [広聴AIの3つの使い方と仕組み](concepts/usage-modes.md) — CLI版・サーバー版・ブラウザ完結版で、どこで設定・分析・保存するかを図解
- [analysis-core-and-web-ui](concepts/analysis-core-and-web-ui.md) — なぜ Web UI は analysis-core を使う consumer で、Web は JSON、CLI は観察用HTMLを持つのか
- [architecture-overview](concepts/architecture-overview.md) — 4 サービスのランタイム構成
- [pipeline](concepts/pipeline.md) — 解析パイプライン（extraction → embedding → 階層クラスタリング → 可視化）
- [versioning-strategy](analyses/versioning-strategy.md) — 2025-12 に決めた v4 凍結 / v5 plugin 化の方針と、その後の実際（main で段階移行、v4.1.0 を 2026-10-13・v4.2.0 を 2026-10-26・v4.2.1 を 2026-12-25 に発行、v5 は未リリース）
- [llm-providers](concepts/llm-providers.md) — OpenAI / Azure / Gemini / OpenRouter / LocalLLM
- [local-dev-setup](concepts/local-dev-setup.md) — Docker 一発からネイティブ Rye/pnpm まで
- [testing](concepts/testing.md) — pytest / Jest / Playwright と lint
- [polis-local-testing](concepts/polis-local-testing.md) — Polis を手元で動かし、連携を確かめる手順
- [contributing](concepts/contributing.md) — Issue → 実装計画 → PR の流れ、CLA、レビュー
- [coding-agents](concepts/coding-agents.md) — Devin / Claude Code / Codex の協働運用
- [gotchas](analyses/gotchas.md) — 非自明な落とし穴の一覧

## 設計判断と過去の棚卸し

- [design-principles](concepts/design-principles.md) — **機能設計の方針**。高度な機能は CLI から先に出す / plugin だけが使う依存を本体に入れない / Web 版と Windows 版を 1 つの実装で両立させない / 所与カテゴリの分類には必ず「その他」を付ける / 「読めていない」を「無い」と扱わない / 入力の問題は CLI では止め、画面では止めずに続ける / 読み違えを注意書きの追加で防ごうとしない。新しい機能を提案・実装・レビューする前に読む

- [2026年の広聴AI](analyses/kouchou-ai-2026-year-in-review.md) — 2026 年を「AI で OSS を開発した 1 年」として振り返る。コードを書くことが安くなったとき、人の注意・判断・確かめ方が足りなくなった話
- [long-term-strategy-2026-11-02](analyses/long-term-strategy-2026-11-02.md) — **11月2日の現状把握と長期戦略案**。活動量・貢献者分布・利用の観測・運営の場（定例停止、戦略会議調整中）を棚卸しし、書籍同期の v5.0 宣言 / 利用の観測 / 人間がボトルネックにならない形にする（判断を規則にし、AI が進める） / 結果 JSON の層分離 / 入口の役割分担、の 5 本と戦略会議への問いを整理。11-25 の追記では、CSV の分析から重要な意見の確認、根拠を示した説明までを一つの利用例で通す案を整理

- [serverless-product-direction-2026-09-08](analyses/serverless-product-direction-2026-09-08.md) — dd2030の目的から見たブラウザ版・既存版の役割、互換範囲、次の開発順序（本流化は未決）

- [thinking-targets](concepts/thinking-targets.md) — 今、人間の思考と判断が要る論点のハブ (ラベル品質仕切り直し / 次の view 方向 / pipeline 境界 / 公開運用摩擦)
- [refactoring-status](analyses/refactoring-status.md) — Phase 別の実装状況、current main との同期
- [open-decisions](analyses/open-decisions.md) — 未定 / 方針決定済 / 着手済の三分類 (全体棚卸し)
- [issue-backlog-audit-2026-10-28](analyses/issue-backlog-audit-2026-10-28.md) — **10月28日のIssue棚卸し**（当時のopen 89件を同日のmainと照合。10-12 版 [issue-backlog-audit-2026-10-12](analyses/issue-backlog-audit-2026-10-12.md) と 2026-05〜06 の triage はこれに置換済み）。2026-11-02 に停滞 Issue 56 件の処し方を決め、30 件を close（[stale-issue-disposition-2026-11-02](analyses/stale-issue-disposition-2026-11-02.md)）
- [issue-triage-2026-12-28](analyses/issue-triage-2026-12-28.md) — **12月28日のIssue棚卸し**。open Issue 58 件を読み、5 件を閉じた記録。判断の根拠と、確かめていない所も分けて示す
- [kouchou-ai-docs-policy-history](analyses/kouchou-ai-docs-policy-history.md) / [kouchou-ai-docs-overhaul-2026-10](analyses/kouchou-ai-docs-overhaul-2026-10.md) — 本体 docs 方針の系譜と 2026-10 改善スプリントの総括
- [faithful-aggregation-vs-deliberation-dynamics](concepts/faithful-aggregation-vs-deliberation-dynamics.md) — 忠実な集約 vs 熟議ダイナミクス（分析スタンスの核）
- [dependabot-alerts-2026-10-14](analyses/dependabot-alerts-2026-10-14.md) — security / dependency 保守の観測（脆弱性の具体詳細は公開 wiki に書かない方針）
- [retrospective-2026-10-28](analyses/retrospective-2026-10-28.md) — 2026-10 の大規模レビュー 4 段と鍵漏洩の修正・v4.2.0 までの流れ、残った可視化 2 つと tokoroten の賛否分離 2 手法の取り込み案
- [user-api-key-leak-2026-10](analyses/user-api-key-leak-2026-10.md) — ユーザー API キーが結果 JSON と公開ページに含まれていた問題の原因・経緯・対応・教訓
- [deep-code-review-2026-10-19](analyses/deep-code-review-2026-10-19.md) — 8 領域＋横断フロー追跡の本格コードレビュー（36 件。修正 PR [#1032](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1032)–[#1041](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1041) は 2026-10-19 merge 済み）
- [code-health-review-2026-10-18](analyses/code-health-review-2026-10-18.md) — コード・wiki・Issue の健全性レビュー（新規改善点と 5 PR、未着手 backlog、Issue 整理提案。5 PR は 2026-10-19 merge 済み）
- [source-review-findings-2026-10-16](analyses/source-review-findings-2026-10-16.md) — ソースコードレビュー確定 10 件の棚卸し

### 過去の優先度整理

- [strategic-development-order-2026-05-23](analyses/strategic-development-order-2026-05-23.md) — 3 層 platform として見た時の長期順序
- [issue-priority-through-2026-09](analyses/issue-priority-through-2026-09.md) — 2026-09 書籍リリースを前提にした優先度整理
- [bug-issue-triage-2026-05-25](analyses/bug-issue-triage-2026-05-25.md) — `bug` ラベル open issue の current main 基準での再点検
- [fetch-reports-deprecation-and-storage-health-2026-05-26](analyses/fetch-reports-deprecation-and-storage-health-2026-05-26.md) — `fetch_reports.py` を migration 手段に降格し、storage health check を deploy safety に据える整理

## CLI / analysis-core 開発者向け

- [label-quality](concepts/label-quality.md) — クラスタラベルの契約と品質評価 5 レイヤの durable hub
- [experiment-methodology](concepts/experiment-methodology.md) — 実験設計の方法論（exploratory/clean・1 要素・blind A/B・judge 較正・3 層保存）
- [offline-local-clustering](concepts/offline-local-clustering.md) — 外部 LLM キー無しでローカル埋め込み＋クラスタリングだけを回す経路と落とし穴
- [extraction-faithfulness](concepts/extraction-faithfulness.md) — 意見抽出(step1)の忠実性（完走≠意味保持・モデル別書換・受け入れ条件）

- [チームみらい 2025 オープンデータ整備](analyses/team-mirai-2025-open-dataset-2026-10-30.md) — 広聴AIの出力を追試できる形で公開した事例。結果 JSON の config が再現の記録になる、arg-id と入力行の対応、`embeddings.pkl` を 2D と誤認して再計算していた件
- [ライセンスと結果公開](analyses/agpl-output-and-plugin-boundaries-2026-10-12.md) — データ・HTML・拡張の境界、CLIの案内自動付与と短いリンク表示の方針
- [cli](concepts/cli.md) — `kouchou-analyze` / `python -m analysis_core` CLI
- [plugin-system](concepts/plugin-system.md) — 入力／解析／可視化の plugin 化（v5 の中核。analysis 側は workflow engine が CLI の既定経路、外部 plugin の同梱はまだ無い）
- [llm-grouping-implementation-plan](analyses/llm-grouping-implementation-plan.md) — `analysis_mode=llm_grouping` 第2分析モードの実装方針
- [llm-grouping-supervised-classification](concepts/llm-grouping-supervised-classification.md) — LLM grouping の自動／指定カテゴリ分類（supervised）の2モードと「その他」必須の設計
- [jigsaw-sensemaker](entities/jigsaw-sensemaker.md) — Jigsaw Sensemaker は LLM grouping の一例であり、LLM grouping 全体を Jigsaw と呼ぶと混乱する、という用語整理
- [clustering-deep-research-findings-2026-05-25](analyses/clustering-deep-research-findings-2026-05-25.md) — UMAP / clustering / BERTopic の deep-research 整理
- [public-ui-requirements-for-broadlistening](analyses/public-ui-requirements-for-broadlistening.md) — 公開UI 7 要件、view plugin の上位契約

## WebUI 開発者向け

- 初回利用の案内に使える判断を整理。設定なしのサンプル、AIを選ぶ場所でのおすすめ、効果が伝わる操作名。[初回利用の設計判断](analyses/serverless-product-direction-2026-09-08.md)
- [広聴AIの解析結果を既存サービスに埋め込む](concepts/embedding-public-results.md) — 公開用 JSON の取得、公開ビューアの iframe 埋め込み、各可視化の入力条件
- [ブラウザ版の実装構造と本体との差](analyses/serverless-implementation-2026-11-24.md) — 通常分析・対話的再クラスタリング・賛否スペクトラム、ブラウザでの保存と再開、本体との互換範囲
- [ブラウザ版の取り込み方の検討](analyses/serverless-integration-options-2026-11-24.md) — org への fork、本体との適合性テスト（54 件中 22 件不一致）、Pages 公開までの判断と経緯
- [deployment](concepts/deployment.md) — Azure 本番、静的サイト書き出し、PyPI リリース
- [public-viewer-build-behavior](analyses/public-viewer-build-behavior.md) — public-viewer の build の前提（通常 build は API 不要、API が要るのは `build:static` だけ）と 2026-05 時点の build failure の切り分け
- [HTML 書き出しの仕組みと static-site-builder の廃止](analyses/static-export-without-node-build-2026-12-29.md) — 毎回ビルドする方式から、事前ビルドした画面とデータを API が組み立てる方式へ。理由・仕組み・影響・残件
- [npm-vs-pnpm](analyses/npm-vs-pnpm.md) — なぜ pnpm 必須か

## プロジェクト自体について

- [開発日報 — 2026年9月8日〜9日未明](analyses/daily-report-2026-09-09.md) — 本体とServerlessの実装・merge・Issue整理を、利用者に起きる変化と残課題から振り返る
- [wiki-driven-workflow](concepts/wiki-driven-workflow.md) — Wiki repo で整理しつつ `work/kouchou-ai/` を読み、本体 repo に PR を出す二層運用。議事録 / Slack の鮮度基準もここを見る
- [deploy-success-but-nothing-changed-story-2026-06-01](analyses/deploy-success-but-nothing-changed-story-2026-06-01.md) — wiki-driven-workflow が実際にどう動くかの一日エピソード (前提知識ゼロ向け narrative)
- [AI が書く知識ベースは、誰をどう助けたか](analyses/knowledge-base-usefulness-2026.md) — この wiki を 7 か月あまり使って分かったこと。4 つの物語（デプロイ・復帰・ライセンス・輪郭）から、効いた所と、うまくいかなかった所をまとめる
- [meeting-minutes](sources/meeting-minutes.md) — 議事メモ Google Doc (2025-03 〜)、ingest 時の refresh protocol
- [slack-logs-repository](sources/slack-logs-repository.md) — dd2030 Slack public channel log の新しい一次置き場。直近は mirror（raw の最新月と重なる rolling window。2026-10 時点で 75 日）、それより古い月は raw canonical（約 2 か月遅れ）を読む
- [slack-dev-kouchouai-2026-q1](sources/slack-dev-kouchouai-2026-q1.md) など — `#2_開発_広聴ai` の Slack ログ source（他 quarter / channel は index.txt で `slack-` 検索）
- [meeting-report-draft](concepts/meeting-report-draft.md) — 進行中の作業・これから確かめること・相談の候補をまとめた月次報告の下書き（最新の報告: [meeting-report-2026-12](concepts/meeting-report-2026-12.md)、その前: [meeting-report-2026-11](concepts/meeting-report-2026-11.md)、[meeting-report-2026-10](concepts/meeting-report-2026-10.md)、[meeting-report-2026-09](concepts/meeting-report-2026-09.md)、[meeting-report-2026-06](concepts/meeting-report-2026-06.md)、[meeting-report-2026-06-01](concepts/meeting-report-2026-06-01.md)）

## 全件カタログ / 人物・組織

Sources / Analyses / Entities の全件は [index.txt](index.txt) を参照。人物・組織（dd2030 / talk-to-the-city / nishio / tokoroten / nasuka / ohki-shingo / kuboon / anno など）も同ファイルから stem 検索で辿れる。

## Updates

- 2026-12-29: versioning-strategy の説明に v4.2.1（2026-12-25）を足し、12 月 28 日の Issue 棚卸しへの導線を加えた

- 2026-11-25。入口を公開レポートの読解、CSV分析、開発参加、進行中の作業に再編。10月の経緯は[振り返り](analyses/retrospective-2026-10-28.md)から参照できる。

- 2026-11-02: 「いま何を考えるか」の先頭に [現状把握と長期戦略の考察](analyses/long-term-strategy-2026-11-02.md) を追加し、「直近の状態」からも導線を張った
- 2026-10-21: 「直近の状態」を main `c57e0bfa` と GitHub の PR の状態に合わせて書き直し（merge 済みの PR を反映し、本格コードレビューへの導線を追加）、slack-logs の mirror の窓を 14 日から 75 日に訂正。あわせて versioning-strategy と public-viewer-build-behavior の説明を、今の内容（2025-12 の決定とその後の実際、build の前提）に合わせた
