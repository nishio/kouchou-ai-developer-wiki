---
title: open Issue 58 件の棚卸しと、その判断の根拠（2026-12-28）
type: analysis
summary: "2026-12-28 に open Issue 58 件を AI が読み、5 件を閉じ、13 本の PR を出した記録。判断ごとに根拠へのリンクを付け、AI どうしで割れた所、人が決めた所、確かめていない所を分けて示す"
sources:
  - source-code.md
---

## このページの読み方

2026-12-28 に、open Issue 58 件の全文とコメントを AI が読み、コメント・close・実装をした。1 つの AI が判定し、投稿や実装をするものは、別の AI が反証を試みた。

このページは結論だけでなく、**判断の根拠、割れた所、確かめていない所**を見せるために書いている（[civic.ai の Pack 1](https://civic.ai/1/#p18) にある、主張ごとに出典へつなぎ、不一致に印を付ける考え方）。違うと思う判断があれば、その Issue にコメントしてほしい。閉じた Issue も、開き直せばよい。

## 人が決めたこと

nishio が決めたのは次の範囲。

- AI が「判断が要る Issue」をまとめて示した推奨に、「推奨どおりで進めて」と答えた。**個々の推奨への意見は付いていない**ので、下で「AI の推奨」と書いたものは、広く議論して決めた結論ではない。
- [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) への返信は、文面を読んだうえで投稿を決めた。

## 58 件を通して見えた 4 つの問い

棚卸しの途中で nishio から、個々の Issue を「どうするか」でなく、もっと抽象度高く考えるほうがよい、という指摘があった。それを受けて AI が 58 件をまとめ直したもの。**AI の仮説で、チームの決定ではない。**

1. **どこで動くか**：国内完結、Bedrock、NPU、Docker なし、ブラウザ版
2. **誰の観点で見るか**：パブコメ、会議の分析、指定カテゴリ、自分で決めるラベル、少数の重要な意見
3. **結果から何を言ってよいか**：意見数と人数の違い、軸の意味、同じ意見の束ね、説明文の根拠
4. **使われた後に何が起きたか**：活用事例、処理時間、実費、実機での確認

共通するのは、広聴AI が何を引き受け、何を引き受けないかが、まだ言葉になっていないことだと AI は読んだ。

前提を見直すと、複数の Issue がまとめて動くことがある。[#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197) は、管理画面のキーをサーバー側に隠す（[#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547)）か、Node をなくしてブラウザから直接呼ぶ（[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)）かを選ぶ Issue だった。Web の管理画面と Windows 版を 1 つのコードベースで両立させる、という前提を外すと、この衝突はなくなった。その後 3 件とも閉じた。Windows 向けの配布そのものはまだ実現しておらず、検討は [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) に引き継がれている。

[civic.ai の Pack 1](https://civic.ai/1/#p18) の「主張ごとに出典へつなぎ、不一致に印を付け、みんなで直せる形で見せる」という考えは、広聴AI の出力と開発の進め方の両方に当てはまる、というのが nishio の見方。

## 閉じた Issue

| Issue | 閉じた理由 | 根拠 | 決め方 |
|---|---|---|---|
| [#454](https://github.com/digitaldemocracy2030/kouchou-ai/issues/454) 古い Issue の自動 close | 11-02 に決めた期限（11-16）までに反応がなかった | [コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/454#issuecomment-8126540199) | 既存の決定どおり |
| [#1205](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1205) レポート内の検索 | 残っていた検索欄が、起票者の返答の後に main に入った | [コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1205#issuecomment-8126541295) | 要件を満たした |
| [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) 依存保守の追跡 | 修正待ちの alert が 0 件になった | [コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949#issuecomment-8126548813) | AI の推奨 |
| [#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) 別のレポートの散布図の平面を使い回す画面 | CLI 専用の機能とし、管理画面には作らない | [コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989#issuecomment-8126550607) | AI の推奨 |
| [#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197) 管理画面のサーバー層 | 管理画面はサーバー経由の形を保つ | [コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197#issuecomment-8126548188)、[[admin-api-key-threat-model-2026-11-11]] | 11-11 の整理を踏まえた AI の推奨 |

## 出した PR

この記録の時点で、すべて未 merge。

| Issue | PR | 内容 | 残ること |
|---|---|---|---|
| [#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464) | [#1353](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1353) | 動いていなかった Issue 自動レビューを廃止 | カンバン更新の実動作は未確認 |
| [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) | [#1354](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1354) | JSON の形で返る拒否を、送り直さず拒否として記録 | `{}` の扱い |
| [#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592) | [#1355](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1355) | Azure の設定違いを疑う失敗に、確認先を案内 | 実際の Azure の応答は未確認 |
| [#556](https://github.com/digitaldemocracy2030/kouchou-ai/issues/556) | [#1356](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1356) | 公開ビューアに読み上げ用の名前と本文の範囲を付ける | 色の濃さ、見出しなど |
| [#1225](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1225) | [#1357](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1357) | 属性フィルタに分類ラベルの名前を出す | なし（この PR で閉じる） |
| [#1204](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1204) | [#1358](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1358) | 会議の文字起こしを CSV にする手順 | 音声の直接入力 |
| [#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190) | [#1359](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1359) | Azure OpenAI を国内で処理する設定の案内 | 「国内」の意味の決定。実環境は未確認 |
| [#1012](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1012) | [#1360](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1360) | Docker Desktop を使えない場合の始め方 | README のスリム化 |
| [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) | [#1361](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1361) | 公式サイトの活用事例へのリンク | 使った後の経過を集める |
| [#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) | [#1362](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1362) | 意見が取り出されなかった回答を、理由つきの CSV に残す | 設定の名前と既定値 |
| [#1304](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1304) | [#1363](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1363) | 転送が始まった Gemini 2.5 Flash を選べなくする | 更新の検知の仕組み。2027-01-01 以降に 3.8 Flash の単価を直す |
| [#997](https://github.com/digitaldemocracy2030/kouchou-ai/issues/997) | [#1364](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1364) | 指定カテゴリ分類の枠を API で受け取る | 管理画面の入力欄 |
| [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) | [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1365)（ドラフト） | デプロイ前のストレージ確認が、失敗しても成功扱いになるのを直す | merge の前に権限の確認が要る |

## AI どうしで割れた所

反証した側が元の判定を変えたもの。採ったのは、どれも反証した側の案。

- **[#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)：実装 → コメントだけ。** 最初の AI は、処理区分や推論トークンの記録を足す計画を立てた。反証した AI は、Issue が決めた進め方（まず既存の明細で補う）に無いこと、[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) の設計を先に決めてしまうことを挙げて止めた。記録を足すかは未決のまま、[コメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131#issuecomment-8126551238)で尋ねた。
- **[#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310)：コメント → 何もしない。** 案の中身は、Issue が「作業の前に数え直す」と指示している検索の結果で、作業の時にはまた古くなる。
- **コメント案の誤り。** [#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) の貢献者は 21 人でなく 22 人、[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) の「抽出だけを試す方法はない」は CLI では誤り、[#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169) の「まだ誰も確認していない」は言い過ぎだった。投稿の前に直した。

判定は割れなかったが、実装のレビューで扱いが変わったものが 1 つある。

- [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) の確認は `local` で動いていて、Blob Storage につながらないまま成功と出ていた。直すと、権限が無い場合にデプロイが止まるので、PR をドラフトにした。

## AI の推奨のまま進める方針

まだ実装していない。異論があれば、着手の前に Issue へ。

- [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)：Docker の版とブラウザ版の両方をメンテし、ブラウザ版は一人で試す入口、サーバ版はチームでの継続利用とする。**定例で確かめるまで決定としない**
- [#1212](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1212)：散布図の下に、読み方を一行で常に出す（2026-12-28 に [#1366](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1366) で main 済み。点と距離の説明は書きすぎとして外し、出すのは「縦軸・横軸に意味はありません」だけになった）
- [#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302)：パブコメ向けの設定は、CSV を出す設定と分ける（2026-12-28 に、設定 `purpose` を足す [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381) が main 済み。Issue は公表用の表などが残り open）
- [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156)・[#345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/345)：同じ文面の回答は、完全に一致するものだけを束ね、意見の数と回答の数の両方を持つ
- [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)：無作為に選ぶ設定を CLI に作る
- [#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042)：Anthropic はチャット専用・CLI から・任意の依存として入れる
- [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308)：実行記録は自動で送らず、利用者が自分で貼る形で始める

## 新しいコメントを付けた Issue

[#1214](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1214)・[#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169)・[#991](https://github.com/digitaldemocracy2030/kouchou-ai/issues/991)・[#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)・[#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156)・[#1261](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1261)・[#1211](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1211)・[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)・[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)・[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)・[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)・[#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)・[#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190)・[#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564)・[#556](https://github.com/digitaldemocracy2030/kouchou-ai/issues/556)、返信は [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885#issuecomment-8126793163)。

## 新しく書くことが無いとしたもの

棚卸しの判定が「何もしない」だった 29 件。[#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464) と [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) は、この後の nishio の判断で動かした。

[#44](https://github.com/digitaldemocracy2030/kouchou-ai/issues/44)・[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172)・[#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227)・[#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255)・[#266](https://github.com/digitaldemocracy2030/kouchou-ai/issues/266)・[#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289)・[#308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/308)・[#345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/345)・[#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464)・[#470](https://github.com/digitaldemocracy2030/kouchou-ai/issues/470)・[#496](https://github.com/digitaldemocracy2030/kouchou-ai/issues/496)・[#880](https://github.com/digitaldemocracy2030/kouchou-ai/issues/880)・[#882](https://github.com/digitaldemocracy2030/kouchou-ai/issues/882)・[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)・[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)・[#974](https://github.com/digitaldemocracy2030/kouchou-ai/issues/974)・[#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042)・[#1170](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1170)・[#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178)・[#1196](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1196)・[#1208](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1208)・[#1209](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1209)・[#1210](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1210)・[#1212](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1212)・[#1213](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1213)・[#1215](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1215)・[#1216](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1216)・[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308)・[#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310)

## 確かめていないこと

- 実際の LLM・Azure・Gemini・Blob Storage での動作は、どの PR でも確かめていない。テストは代役の応答による
- docs の 4 本（[#1358](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1358)〜[#1361](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1361)）は、別の AI によるレビューを通していない
- 反証は 1 回だけで、「何もしない」とした 29 件には反証をかけていない。見落としは、この中にありうる
- 数えたのは件数だけで、起票した人の困りごとが解消したかは、返答を待たないと分からない

## Open Questions

- [#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255) の内容を誰に確かめるか
- 実 API での検証（[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)・[#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)・[#991](https://github.com/digitaldemocracy2030/kouchou-ai/issues/991)・[#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)・[#1261](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1261)）に使うアカウントと費用の上限
- [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) を確かめられる Apple Silicon の実機があるか

## Updates

- 2026-12-28: [#1212](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1212) の一行を [#1366](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1366) で実装した（同日に main 済み）。起票者の「1 人が操作する画面を大画面に映して見ていた」という返答から、全画面でも出す形にした
- 2026-12-28: 未着手だった 5 件の設計と順番を [[remaining-five-issues-design-2026-12-28]] にまとめた
- 2026-12-29: 出した 13 本のうち 12 本（[#1353](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1353)〜[#1364](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1364)）が main に入った。残りは [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365)（ドラフト）
- 2026-12-29: [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) のレビューで、`report_status.json` が無いだけで「新しい環境」とみなして成功する点を直した。レポートの出力があるのに一覧が無ければ失敗にする。模擬サーバー（Azurite）とテストで確かめた。本物の Azure では未確認。merge は環境側の準備の後
- 2026-12-29: [#1363](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1363) で確かめた Gemini 3.8 Flash の単価は、2027-01-01 に上がる。カタログの単価は 2026-12-31 までの期限つきなので、直すまで料金は「不明」と出る。更新の Issue はまだ無い
- 2026-12-29: [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) は、merge より先に、そもそも採るかを決める。一覧を失う経路が API の側にあり、この PR では防げないと分かった。[[report-status-overwrite-risk-2026-12-29]]
- 2026-12-29: 上の Gemini 3.8 Flash の単価は [#1392](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1392) で直した（main 済み）。次の単価を `next_price` に書いておくと、`valid_until` の翌日から切り替わる。いつ merge しても正しい単価になる。切り替わった後に `next_price` の内容を `price` へ移す片付けが残る
- 2026-12-29: 新しい単価の表示の確認と、`next_price` の片付けを [#1396](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1396) にした（2027-01-01 以降に着手）
- 2026-12-29: [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1365) の扱いが決まった。閉じずに、手動の確認用のスクリプトを直すだけに縮めた。デプロイの workflow からは確認を外すので、デプロイ用の権限の確認は要らなくなった。一覧を失わないための API 側の修正は [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1391) で行う。どちらもドラフト（[[report-status-overwrite-risk-2026-12-29]]）
- 2026-12-29: [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) と [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391) が main に入り、出した 13 本はすべて merge 済みになった
- 2026-12-31: 棚卸しの途中で AI がまとめた「4 つの問い」の節を足した。[#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197)・[#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547)・[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) の状態は、同じ日に GitHub で確かめた
- 2026-12-31: 上の「定例で確かめるまで決定としない」（[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)）は、毎週の会が今は続いていないので、待っていても進まない。どこで確かめるか（Slack、Issue、戦略会議など）は未決。論点は [[meeting-report-draft]] の「相談の候補」にある
