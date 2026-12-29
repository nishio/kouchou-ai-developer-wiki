---
title: "Jigsaw Sensemaker(LLM grouping の一例)"
type: entity
summary: "Jigsaw Sensemaker は、広義には LLM grouping に属する外部ツール / 分析アプローチとして扱う。LLM grouping 全体を Jigsaw と呼ぶと、一般カテゴリと固有名詞が混ざって混乱する"
sources:
  - sensemaker-comparison-2026-12-29.md
  - nishio-llm-grouping-terminology-correction-2026-06-02.md
  - llm-grouping-background-history.md
  - slack-dev-kouchouai-2025-q4.md
  - slack-dev-kouchouai-2026-q1.md
  - slack-kouchouai-algorithm-dev.md
  - meeting-minutes.md
  - meeting-cartographer-idobata-boundary-2026-06-30.md
  - public-web-civic-ai-6pack-of-care-2026-11-24.md
---

## 概要

Jigsaw Sensemaker は、この wiki では **広義の `LLM grouping` に属する外部ツール / 分析アプローチ** として扱う。ここでいう `LLM grouping` は、embedding 空間や 2D 散布図を主成果物にするのではなく、LLM による直接的な分類・整理・論点構造化を中心に置く分析様式である。[[nishio-llm-grouping-terminology-correction-2026-06-02]]より [[llm-grouping-background-history]]より

ただし、`Jigsaw Sensemaker` は固有名詞であり、`LLM grouping` 全体の一般名ではない。したがって、`analysis_mode=llm_grouping` や LLM 直接グルーピング一般を `Jigsaw` と呼ぶと、外部ツールそのものの話なのか、広聴AI 内の分析 mode の話なのか、LLM grouping という方法カテゴリの話なのかが混ざる。[[nishio-llm-grouping-terminology-correction-2026-06-02]]より

> **2026-12-29 時点**：Jigsaw Sensemaker は 2026-04-24 に Python のパイプラインへ置き換わり、自由記述のアンケートを主な入力にしている。今の作りと広聴AI との比較は [[sensemaker-comparison-2026-12-29]]。合意を集めそうな文の作り方は [[sensemaker-common-ground-method-2026-12-29]]、それを踏まえた考察は [[common-ground-statement-design-2026-12-29]]。

## なぜ混乱するか

混乱の原因は、議論の階層が 3 つあること。

1. **一般カテゴリ**: `LLM grouping` / `LLM 直接グルーピング`
2. **具体的な外部ツール / 先行例**: `Jigsaw Sensemaker`
3. **kouchou-ai の実装 mode**: `analysis_mode=llm_grouping`

この 3 つをまとめて `Jigsaw` と呼ぶと、kouchou-ai に外部ツールを接続する話なのか、同じ発想の分析 mode を実装する話なのか、単に LLM grouping の一般論を話しているのかが曖昧になる。特に `PR #827` 以降の文脈では、実装対象は `analysis_mode=llm_grouping` と viewer capability contract であり、特定外部ツールそのものではない。[[llm-grouping-background-history]]より [[llm-grouping-implementation-plan]]より

## この wiki での呼び分け

- 一般カテゴリ: `LLM grouping` / `LLM 直接グルーピング`
- kouchou-ai の実装 mode: `analysis_mode=llm_grouping`
- 外部ツールや先行例そのもの: `Jigsaw Sensemaker`

つまり、Sensemaker について書く時は固有名詞として `Jigsaw Sensemaker` と呼ぶ。一方で、kouchou-ai の第2分析モードや、LLM による直接分類一般について書く時は `LLM grouping` を使う。[[nishio-llm-grouping-terminology-correction-2026-06-02]]より

## 関連する設計論点

Jigsaw Sensemaker が議論に出てきた背景は、現行の embedding + 散布図方式が、賛否や対立軸、分類木のような深い構造を自然に表しにくいという問題意識だった。2025 4Q から 2026 Q1 にかけて、LLM による直接分類や taxonomy-guided な整理は、散布図中心の現行方式とは別の分析様式として検討されていた。[[slack-dev-kouchouai-2025-q4]]より [[slack-dev-kouchouai-2026-q1]]より [[slack-kouchouai-algorithm-dev]]より

そのため、現在の設計上の本題は「Jigsaw Sensemaker と同じ名前のものを入れるか」ではない。散布図を自然に出さない LLM grouping 系 mode を、kouchou-ai の product / viewer / capability contract の中でどう first-class に扱うかである。[[llm-grouping-background-history]]より

## Data Fit

> この節は、TypeScript 版だった 2025 年の議事録に基づく見立て。今の版は自由記述が主な入力なので、当てはまらない（[[sensemaker-comparison-2026-12-29]]）。

議事録では、Jigsaw Sensemaker は Polis 型の agreement / disagreement data に強く、広聴AIで扱うような自由記述 survey data には `tttc-light-js` の方が素直ではないか、という見立てが出ている。つまり、Sensemaker は「LLM grouping の先行例」ではあるが、広聴AIの自由記述 corpus にそのまま置けばよい、という話ではない。[[meeting-cartographer-idobata-boundary-2026-06-30]]より

また、対立軸発見は政治的に重要な problem setting として議事録・Slack の両方に出ているが、現行 kouchou-ai の default capability として断定しない方がよい。大規模 corpus から自動的に対立構造を見つけるなら、embedding + 2D scatter に sentiment を足すより、LLM long context / 直接分類 / tree-native route の設計論点として扱う方が自然である。[[meeting-cartographer-idobata-boundary-2026-06-30]]より [[slack-algorithm-themes]]より

## 開発している人の移り変わり

[公開リポジトリ](https://github.com/Jigsaw-Code/sensemaking-tools)のコミットを 2026-12-29 に数えた。マージを除き、同じ人の別名義はまとめた。Python 版に置き換わった 2026 年 4 月の前後で、中心の人はほぼ入れ替わっている。

| 名前 | 2026 年 1 月まで | 2〜4 月 | 5 月以降 |
|---|---:|---:|---:|
| Alyssa Chvasta | 107 | 0 | 0 |
| Nijat Zeynalov | 19 | 7 | 0 |
| Aleksei Loginov | 10 | 0 | 0 |
| Peter Wiegand | 0 | 7 | 60 |
| Jeffrey Sorensen | 0 | 3 | 33 |
| Christopher Small | 4 | 5 | 32 |
| Audrey Tang | 0 | 0 | 17 |
| Wei Duan | 0 | 8 | 7 |
| 「Jigsaw」（共通名義） | 127 | 20 | 4 |

ほかに、自動更新の dependabot と、4 件以下の人がいる。1 月までの半分近くは共通名義で、誰が書いたか分からない。公開コミットに出る名前の変化であり、担当替えの有無や理由は確かめていない。

## Audrey Tang の貢献

2026-12-29 に公開リポジトリの PR・レビュー・コミットと、本人の発言録を確かめた。コードでの参加は 2026 年 10 月からで、中心は「LLM に文章を書かせていた判定を、確率を返す判定専用モデルに任せられるようにした」こと。

| PR | 内容 | 状態（2026-12-29） |
|---|---|---|
| [120](https://github.com/Jigsaw-Code/sensemaking-tools/pull/120) | 話題・意見への割り当て、採点、模擬陪審の賛否、同じ意味の文の判定を、判定専用モデル（System One 型。Clef、Jev、Mercury Decide など）に送る設定。既定では無効 | 2026-10-27 にマージ |
| [124](https://github.com/Jigsaw-Code/sensemaking-tools/pull/124) | 引用を LLM に書かせず、原文の範囲を抜き出す設定 | open、レビューなし |
| [125](https://github.com/Jigsaw-Code/sensemaking-tools/pull/125) | 「店をやっている」のような回答中の自己紹介から、根拠の引用つきで属性の列を作る | open、レビューなし |
| [126](https://github.com/Jigsaw-Code/sensemaking-tools/pull/126) | 対応モデルの追加と、長い入力への対応。vTaiwan の UberX の投票データ（2015 年）で模擬陪審を試した結果つき | open、レビューなし |

- 話題や意見の名前付け、引用の抽出、レポートの文章、提案文の作成、模擬陪審の順位付けは、120 の後も文章を生成するモデルが担う。
- 126 の説明には、模擬陪審を実際の投票と比べた数字がある。128 票のうち当たったのは、参加者ごとに聞く形で 92〜94。全部「賛成」と答えると 87、本人のグループの多数派を知っていて答えると 103。1 つの会話での作者自身の測定で、Sensemaker の既定の設定（Gemini）の精度ではない。
- 最初の版（2024 年末）や、2026 年 4 月の Python 版への置き換えに、本人のコミットは見当たらない。
- 本人は 2025 年 9 月の [Oxford のポッドキャスト](https://civic.ai/podcast/)で、Jigsaw と "quite closely" に仕事をしていると述べている。中身は語っておらず、Sensemaker の設計への助言や正式な役職は、確認できなかった。

## civic.ai での利用

2026-12-29 に、Audrey Tang らの [civic.ai](https://civic.ai/) のサイトとリポジトリ（[commit `264b6db`](https://github.com/audreyt/civic.ai/tree/264b6db1452552bcfe2c4d33d694a397978b68f4)）を調べた。サイトの要約は [[public-web-civic-ai-6pack-of-care-2026-11-24]]。

- **使ったと見られるもの**：[Bloom Civic AI Report](https://civic.ai/sensemaker/)。2026 年 3 月の Civic AI Conference の Polis の意見（20 件・627 票）を話題別にまとめたページ。Jigsaw 製とは書かれておらず、文面からの推定である。本文の "15 subtopics of discussion emerged. These 5 had the most statements submitted." が、Jigsaw の旧 TypeScript 版の[定型文](https://github.com/Jigsaw-Code/sensemaking-tools/blob/caef92fb52603a6f03880710ed09a675f10daa8f/library/src/tasks/summarization_subtasks/top_subtopics.ts#L33)とほぼ一致する。そのまま動かしたのか、手直ししたのか、元にした別のツールなのかは分からない。
- **名前が似ている別物**：[会議の正式レポート](https://civic.ai/conference/report/)を作る、リポジトリ内の `sensemaker/`。Polis のデータから小さなローカルモデル（Qwen2.5-1.5B-Instruct）で説明文を作る独自のプログラムで、README に Jigsaw への言及はない。
- **言及だけ**：[マニフェスト](https://civic.ai/manifesto/)の 2 か所。台湾の熟議で使った言語モデルを「Google Jigsaw の Sensemaker に似たツール」と説明し、意見の橋渡しをする地図の例として Polis と並べている。

## Open Questions

- Jigsaw Sensemaker 自体の公開仕様と、kouchou-ai が実装する `analysis_mode=llm_grouping` の差分をどこまで明示するべきか。
- 外部ツール名が source に出ている時、summary / page title / log でどの程度まで固有名詞を残すべきか。
- Polis 型 data と自由記述 survey data の違いを、公開 docs / demo / experiment design のどこで説明するか。

## Updates

- 2026-12-29: civic.ai での利用（会議の意見をまとめたレポート 1 本、文面からの推定）を足した。
- 2026-12-29: 判定専用モデルを広聴AI の割り当てに使えるかを測った。[[decision-model-assignment-2026-12-29]]
- 2026-12-29: Audrey Tang の貢献（マージ済みの PR 1 本と open の PR 3 本）を足した。
- 2026-12-29: 開発している人の移り変わりを足した。
- 2026-12-29: 今の版（Python、自由記述が主な入力）を [[sensemaker-comparison-2026-12-29]] で調べた。「Polis 型 data に強い」は TypeScript 版の時の見立てだと注記した。
- 2026-06-30: [[meeting-cartographer-idobata-boundary-2026-06-30]] を反映し、Sensemaker は Polis 型 data に強い先行例であり、自由記述 survey では `tttc-light-js` / kouchou-ai 系の data fit と分けて見ると追記。
- 2026-06-02: 初版作成。Jigsaw Sensemaker を LLM grouping の一例として位置づけ、LLM grouping 全体を Jigsaw と呼ぶ混乱を避けるための呼び分けを整理。
