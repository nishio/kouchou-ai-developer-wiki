---
title: "Idobata(AI 1-on-1 深掘り interview OSS)"
name: idobata
summary: "AI との対話で意見を集める OSS。テーマへの意見から論点を抽出する「いどばたビジョン」と、施策案への改善提案を GitHub の PR にする「いどばた政策」の 2 モジュール。広聴AIとは収集・深掘りと分析・可視化の役割を分け、theme discovery や提案 / PR データで接続する"
type: entity
sources:
  - meeting-minutes.md
  - meeting-cartographer-idobata-boundary-2026-06-30.md
  - idobata-and-idobata-bot-repos-2026-12-11.md
---

## What

**いどばた (idobata)** は [[dd2030]] 配下の OSS で、AI を介した 1-on-1 の深掘り interview / dialogue を実現する。GitHub: `digitaldemocracy2030/idobata`。「集まった自由記述を分析・可視化する」[[kouchou-ai]] と対をなす、「対話で集める / 深く聴く」側のツールとして整理する。[[meeting-cartographer-idobata-boundary-2026-06-30]]より

「ブロードリスニング」という語は、相手によって kouchou-ai のような大量自由記述の地図化を指す場合と、idobata のような interactive な聴取を指す場合がある。公開 docs では、いどばたを広聴AIの機能名として扱わず、収集・深掘り lane と分析・可視化 lane を分ける。[[meeting-cartographer-idobata-boundary-2026-06-30]]より

## 2 つのモジュール

本体は、テーマへの意見をチャットで集めて論点を抽出する**いどばたビジョン**と、施策案への改善提案を GitHub の PR にする**いどばた政策**の 2 つでできている。広聴AIに渡るデータの形も違い、ビジョンは意見と論点、政策は文書のどこをどう変えるかが付いた長めの提案になる。

いどばた自体の詳しい記述（モジュール、本家の保守の現状、fork と派生の系譜、依存更新の記録）は、2026-12-21 に **[いどばた開発者Wiki](https://nishio.github.io/idobata-developer-wiki/)** へ移した。このページには広聴AIとの関係だけを残す。

## kouchou-ai との接続

- kouchou-ai で大きな theme / 論点を見つけ、それを idobata の follow-up / 深掘り質問へ渡す接続が想定されている。[[meeting-minutes]]より
- idobata で集めた提案 / PR データを kouchou-ai が解析するパイプラインも想定されている。ただし idobata 由来の提案 / PR は AI が生成・整形した長文になりやすく、通常の短い自由記述 survey と同じ挙動を前提にしない方がよい。[[meeting-cartographer-idobata-boundary-2026-06-30]]より
- kouchou-ai と idobata の bridge は議事録上で必要性が出ているが、owner が明確でないまま止まりやすい論点として残っている。[[meeting-minutes]]より

## Cartographer

派生プロトタイプ **Cartographer** は、自動追加質問生成や会議・調査設計の理解補助に使われている。議事録上では、自治体向けアンケート案を Cartographer に読ませ、対象部署、担当役割、自治体規模など、調査設計側の抜けを浮かび上がらせる使い方が確認できる。[[meeting-cartographer-idobata-boundary-2026-06-30]]より

これは、広聴AIの標準 analysis mode ではなく、収集前・収集中・理解補助の lane として扱うべきである。公開説明では「広聴AIに Cartographer 機能が入っている」と読ませない方がよい。

## 関連バリアント

- **Cartographer** — いどばた系の派生プロトタイプ。追加質問生成・理解補助・調査設計の抜け検出に寄る
- **[[idobata-bot]]** — [[kuboon]] の後継の試作。GitHub を使わずに文書へ意見を集める
- 公開 fork・wakayama 版・系譜は [いどばた開発者Wiki の系譜のページ](https://nishio.github.io/idobata-developer-wiki/sources/idobata-lineage-2026-12-20)。広聴AIに関係する fork の観察は [[idobata-forks-lessons-for-kouchou-ai-2026-12-20]]

## Updates

- 2026-12-21: いどばた自体の記述を [いどばた開発者Wiki](https://nishio.github.io/idobata-developer-wiki/) へ移し、このページは広聴AIとの関係に絞った
- 2026-12-20: 初代（2025-01〜03 の Discourse + AI）から今の本家、fork、作り直した派生までを樹形図にした（[[idobata-lineage-2026-12-20]]）
- 2026-12-20: 公開 fork の観測（[[idobata-forks-observation-2026-12-20]]）を関連バリアントに追記。広聴AIに関係する点（少人数で書き手が当たる、「その他の意見」、手法の再実装、管理 API の中継）は [[idobata-forks-lessons-for-kouchou-ai-2026-12-20]]
- 2026-12-20: 本体の Dependabot alert 246 件を [PR 513](https://github.com/digitaldemocracy2030/idobata/pull/513) でまとめて解消した（nishio が merge、open 0 件）。mongoose 9 などのメジャー更新と、見つけた既存の不具合 2 つ（[Issue 514](https://github.com/digitaldemocracy2030/idobata/issues/514)・[Issue 515](https://github.com/digitaldemocracy2030/idobata/issues/515)）の記録は [[idobata-dependabot-fix-2026-12-20]]
- 2026-12-11: 本体 README（main `390ea722`）から、いどばたビジョン / いどばた政策の 2 モジュールを追記。関連バリアントに [[idobata-bot]] を追加
- 2026-10-21: wakayama 版の記者会見を、予定から実施済み（2026-05-23）に更新
- 2026-06-30: [[meeting-cartographer-idobata-boundary-2026-06-30]] を反映し、いどばた / Cartographer は収集・深掘り lane、kouchou-ai は分析・可視化 lane として分けて説明する方針を追記。
- 2026-05-17: 初回作成
