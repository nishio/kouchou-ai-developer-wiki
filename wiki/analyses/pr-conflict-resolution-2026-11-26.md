---
title: open PR の整理・コンフリクト解消・CodeRabbit の指摘対応（2026-11-26）
type: analysis
summary: 2026-11-26 に open PR 8 本を観測し、方針が逆の PR を閉じ、コンフリクト 3 本に main をマージし、CodeRabbit の指摘 3 件を直した記録。衝突しやすいファイルと、レポートの config.name / config.question の取り違えを残す。
sources:
  - testing.md
---

# open PR の整理・コンフリクト解消・CodeRabbit の指摘対応（2026-11-26）

2026-11-26 時点の観測。その後の merge の状況は [[meeting-report-draft]] にある（[#1271](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1271)・[#1270](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1270)・[#1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268)・[#1267](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1267) は 11-27、[#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252) は 12-01 に main に入った）。

## 観測したこと

- open PR は 8 本で、すべて nishio の PR。CI はすべて通っていたが、人のレビューは 0 件。マージ可能 4 本、コンフリクト 4 本
- [#1260](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1260)（散布図の輪郭を初期表示で隠す）と [#1271](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1271)（輪郭を表示したまま重なる部分を分割する）は、同じ [#1259](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1259) への逆向きの方針だった。#1271 の本文が「隠す案から分ける案へ切り替える」と書いていたので、nishio の判断で #1260 を閉じた。ブラウザ版（kouchou-ai-serverless#14）の扱いは #1259 で追う
- 同じ時刻にまとめて出した親 Issue [#1261](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1261) の子 3 本（[#1266](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1266)・#1267・#1268）は、CodeRabbit の回数制限でレビューが付いていなかった。`@coderabbitai review` で起動すると、#1267・#1268 にはレビューが付き、#1266 は再び回数制限にかかった。頼み直す時の注意は [[coding-agents]] の CodeRabbit の節にある

## コンフリクトの解き方

main をマージする形で解いた（rebase して force push はしない）。

- **利用ガイド `docs/user-guide/how-to-use.md`**：8 本のほぼ全部が変えていた。1 本入るたびに残りが衝突しやすい。#1266 では、main 側の LLM 直接グルーピングの説明を採り、PR が足した節を「CSV 出力モード」の説明の後ろに移した（元の位置のままだと、CSV 出力モードの説明がその節の見出しの下に入る）
- **公開ビューアの `ClientContainer.tsx` / `Chart.tsx`**：[#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252)（狭い画面の散布図）の時点で、main 側は表示モードの選び方（`chartPreference` と `resolveChartSelection`）と、ツリーマップの密度切り替えを作り直していた。衝突箇所を 1 つずつ選ぶのでなく、main のファイルを土台にして PR 自身の差分（`git diff <merge-base> HEAD -- <file>` で取り出したもの）を載せ直した。散布図・グループ名の表示を変える PR は、この 2 ファイルで互いに衝突する
- **管理画面の作成ボタン**（[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)）：PR 側のスマホ向けの幅指定と、main 側の「グルーピング設定が不正なら押せない」を両方残した

前日（2026-11-25）に、溜まっていた PR 12 本を続けて入れた時に分かったこと（2026-12-31 追記、会話記録による）：

- **`git checkout --theirs <file>` は、衝突した箇所だけでなくファイル全体を相手側に置き換える**。[#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249) の `Chart.tsx` でこれを使うと、衝突していなかった PR 自身の追加まで消えた。型検査で気づいた。`git checkout -m <file>` で衝突の印が付いた状態に戻し、衝突箇所だけを選び直す。戻した後の印の名前は `HEAD` / `origin/main` でなく `ours` / `theirs` になるので、印を文字列で探すスクリプトは合わなくなる
- **入れる順は、捨ててよい worktree で決める**。main から切り離した worktree に PR の head を 1 本ずつ `git merge` し、衝突したら記録して `git merge --abort` で飛ばす。衝突しない 9 本と、main を取り込み直す 3 本に分けられた。重ねた状態で analysis-core と公開ビューアのテストを 1 回回してから、順に入れた

手元で型検査・Jest・Biome、#1266 は API のテスト 600 件も通し、push 後の CI も 3 本すべて成功した。手元の検証で踏んだ版の違いは [[testing]] の 2026-11-26 の Updates にある。

## CodeRabbit の指摘から分かったこと

- **レポートのタイトルは `config.question`**。`config.name` は入力データの識別名（例 `town-survey`）で、`apps/api/src/services/report_launcher.py` が `"name": report_input.input`、`"question": report_input.question` と詰めている。公開ビューアのページタイトルや概要も `config.question` を使う。#1268 の PowerPoint 書き出しは表紙に `config.name` を出していて、CodeRabbit の指摘で `question` 優先に直した。名前から想像すると取り違えやすいので、新しい書き出し・表示を作る時に注意する
- **PowerPoint（PptxGenJS）は開いた時点で文字を自動縮小しない**。#1268 の論点の見出しは、改行を含むもの・改行のない長いもの（26pt でおよそ 32 文字超）が枠からはみ出していた。枠に収まる文字サイズ（26〜16pt）を先に計算し、収まらない分は省略するようにした。実際に PowerPoint で開いた見え方は確かめていない
- **「既定値は初めて有効にした時だけ」**。#1267 で、重み 0 のまま属性を切り替えると `settings[kind] || 5` で 5 に戻っていた。`||` で既定値を入れると 0 が消える

## Open Questions

- 利用ガイドの 1 ファイルを多数の PR が同時に変える状態は、今後も衝突を生む。機能ごとにページを分けるか、マージ順を決めて残りを取り込み直すかは決めていない
