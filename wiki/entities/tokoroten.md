---
title: "中山心太(メンテナ・LocalLLM・書籍担当)"
name: tokoroten
summary: "中山心太 — kouchou-ai メンテナ。LocalLLM、属性フィルタ、書籍主担当"
type: entity
sources:
  - meeting-minutes.md
---

## Who

**中山心太 (tokoroten)**。[[kouchou-ai]] メンテナ（2025-05-07 〜）。

## kouchou-ai での主な貢献

- **LocalLLM (Ollama / LM Studio) 統合** — PR [#422](https://github.com/digitaldemocracy2030/kouchou-ai/issues/422)（Devin が作成、2025-05-08 merge）。「OpenAI API key が無くても使える」ことを目的化
- **属性フィルタ** — PR [#531](https://github.com/digitaldemocracy2030/kouchou-ai/issues/531)。年齢・地域などのメタデータでクラスタを絞る
- **技術解説スライド／動画** — `docs.docswell.com` の 1h40min プレゼン、YouTube `SpOI-JuJv5o`。新規コントリビュータが kouchou-ai のアルゴリズム全体像を掴むのに有用
- **sentiment-weighted UMAP 実験** — 賛否を埋め込みに重み付けして反対派／賛成派を分離する prototype（メインリポジトリ外）
- **ブラウザ版（kouchou-ai-serverless）** — 広聴AI をブラウザだけで動く TypeScript で書き直した別実装（`tokoroten/kouchou-ai-serverless`、2026-07 公開）。本人は「メインストリームにしたい」（2026-08 Slack）。本流化は [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) で未決。2026-11-24 に dd2030 org へ fork され、本体との適合性テストと org の Pages 公開が入った（[[serverless-integration-options-2026-11-24]]、[[serverless-implementation-2026-11-24]]）
- **farbrain** (`tokoroten/farbrain`) — UMAP+k-means+ラベリングを使ったゲーミフィケーション派生

## [[broad-listening-book]] 関連

- 書籍の主担当。出版社とのやりとりなど書籍の運営面は本 Wiki のスコープ外だが、本文は開発向けの一次資料として [[broad-listening-book-source]] / [[broad-listening-book-extractions]] で扱う
- 「民意」と「統計的世論」を分離する整理を書籍に持ち込んだ
- ナラティブアプローチ vs 要約アプローチの対比を整理（[[broadlistening]] 参照）

## Updates

- 2026-05-17: 初回作成
- 2026-05-25: `#2_開発_広聴ai_アルゴリズム開発` 2026-Q1 の短い spectral clustering メモを独立ページ化。tokoroten は TTTC を「`UMAP` の `n_neighbors` を小さめにして紐状分離を作り、それを `SpectralClustering` で切る scatter-first な系」と読んでおり、単なる `k-means` 代替というより可視化都合を含んだ理解だった。詳細は [[tokoroten-spectral-clustering-reading]]
- 2026-05-25: 2025-12 方向性議論から 2026-Q1 spectral / 新妻 thread / LLM grouping 実験までを接続し、tokoroten とのアルゴリズム議論は手法比較ではなく、散布図 product・深い分析・説明責務・運用ワークフローを分け直す議論だったと整理。詳細は [[tokoroten-algorithm-discussion-retrospective]]
- 2026-10-21: 書籍の扱いを 2026-05-21 からの方針（本文は開発向け source、スコープ外は運営面だけ）に合わせた
- 2026-11-24: ブラウザ版（kouchou-ai-serverless）の項を追加
- 2026-12-12: 2026 年の動きを [[kouchou-ai-2026-year-in-review]] の 2 節にまとめた。ブラウザ版は 2026-07-17 に Slack `#2_開発_広聴ai_アルゴリズム開発` で「Fable にぶん投げて」作ったと紹介され、2 日後に賛否スペクトラムが加わった。12-05 に、DD2030 の活動ではないが関連する試作 `tokoroten/voice-policy-gap`（相談などの声を制度・施策の文書と照らしてズレを見つける手順書と道具の一式。言語的なズレと内容的なズレを分け、件数で選ぶと落ちる小さな声を拾い直す。利用者は AI エージェントでフォルダを開き、エージェントが手順書に従って作業する）を公開した（README 版 0.2、2026-12-12 に確認）
- 2026-12-29: [#422](https://github.com/digitaldemocracy2030/kouchou-ai/issues/422) の日付を、merge された 2025-05-08（JST）に直した
