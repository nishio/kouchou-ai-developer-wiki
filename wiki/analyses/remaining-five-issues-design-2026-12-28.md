---
title: 残り 5 件の設計と順番（パブコメ・束ね・無作為抽出・Anthropic・実行記録）2026-12-28
type: analysis
summary: "方針が決まっていた 5 件（パブコメ用の設定、同じ意見の束ね、無作為に選ぶ設定、Anthropic 対応、実行記録の要約）の設計。同一文面の束ねは手元のデータでほとんど効かないため最後に回し、件数の言葉を 5 つにそろえる"
sources:
  - pubcom-table-trial-2026-12-20.md
---

# 残り 5 件の設計と順番（2026-12-28）

[[issue-triage-2026-12-28]] で方針が決まり、まだ作っていなかった 5 件を設計した。AI が 1 件ずつ設計し、別の AI が反証し、もう 1 つが 5 件の重なりを見た。コードは main の `710976f9` で確かめた。まだ何も実装していない。

## 結論

5 件の方針どうしに矛盾は無い。順番は次のとおり。

| 順 | 内容 | 最初の PR |
|---|---|---|
| 0 | [#1354](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1354) → [#1355](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1355) → [#1362](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1362) を merge する | （作成済み） |
| 1 | 抽出の待ち時間の設定が効かない不具合を直す | `extraction.timeout_seconds` を抽出まで届ける。設定の渡し漏れを見つけるテストを足す |
| 2 | [#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) パブコメ用の設定 | CLI の設定 `purpose: public_comment`。質問を落とさない抽出プロンプトに切り替え、CSV 出力も有効にする |
| 3 | [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) 無作為に選ぶ | `extraction.sample_seed`（乱数の種）を足す。件数は今の `extraction.limit` を使う |
| 4 | [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) 実行記録の要約 | 手元で要約を表示するコマンド `kouchou-usage-summary`。通信はしない |
| 5 | [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156)・[#345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/345) 同じ意見の束ね | `extraction.merge_identical`（既定は無効） |
| 並行 | [#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042) Anthropic | CLI だけ。[#1354](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1354)・[#1355](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1355) の後ならいつでもよい |

どれも CLI だけに足し、既定の動作は変えない。

## 検討で分かったこと

- **完全一致の束ねは、手元のデータではほとんど効かない。** 入力の完全一致は 0〜0.22%、抽出後の意見でも最大 0.68% だった。このうち入力の 4 種類（788・400・342・42 件）は別に数え直し、どれも 0 件だった。効くのは、同じ文面がそのまま大量に届いた時だけである。書き換えた大量投稿には効かないので、[#345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/345) は閉じない。
- **大量に届いた時の害は大きい（合成実験）。** 1,000 件の実データに 1 件の複製を足して 300 件にすると、その文面が「濃い意見」の上位 10% に毎回入った。
- **`extraction.timeout_seconds` は、書いても抽出に届かない。** docs は使えると書いているが、`workflows/hierarchical_default.py` の抽出の設定に項目が無い。
- **`prompt_file` は、書いても何も起きない。** 設定の検証は通るが、読む処理が無い。
- **Anthropic の試作は、CLI から使えない。** 起動時の検証が `anthropic` を知らず、止まる。今の main とも衝突するので、試作を直すより新しく書く。
- **v4.2.1 の Web 版では、段ごとの処理時間がすべて 0 と記録される。** 実行記録を募集できるのは、時間を記録する版（analysis-core 0.4.0 以降）から。

## 件数の言葉

「分析した件数」の数え方が、5 件の案の間で食い違っていた。次の 5 つに分ける。

1. 入力の回答：CSV の全行（今の `comment_num`）
2. 空でない回答
3. 分析した回答：件数の上限や無作為抽出で選ばれたもの。意見が 0 件だった回答も含む
4. 意見が出た回答
5. 意見：束ねた後の数

順序は「空を除く → 選ぶ → 束ねる → LLM」に固定する。出典の数は投稿の数であり、人数ではない。

## 設計で割れた点

- **回答数を公開 JSON に足すか**：足さない。各意見の出典 ID から数えられ、使う画面もまだ無い。
- **選び方の記録を結果ファイルに足すか**：足さない。概要文に「一部だけの結果」と書けば足りる。実行記録の要約では、件数を「入力の行数」と明記する。
- **Claude に拒否された回答**：その回答だけ除いて続け、件数と ID を残す。コンテンツフィルタの扱いと同じ。

## Open Questions

- パブコメ用のプロンプトは、3 件・1 モデルでしか試していない。意見を細かく分けすぎることがある（袖ケ浦市は、公表 5 件に対して 18 件）。
- Claude の実 API での動作と、日本語の品質は未確認。

## Updates

- 2026-12-28：設定名は `purpose` に決まった（西尾）。順番の 1 と 2 を PR にした（どちらも未 merge）。
  - [#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380)：`extraction.timeout_seconds` が届くようにした。workflow の項目に足すと、その項目の無い設定を直接渡す使い方が止まる。`random_seed` と同じく、プラグインが元の設定から読む。抽出の設定項目がすべて届くことを確かめるテストも足した。
  - [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381)：`purpose: public_comment`。苫小牧市の 42 件を gemma-4-31B で各 1 回抽出すると、意見が 1 件も出なかった提出は 3 件から 0 件に、疑問の形で残った疑問文は 19 件中 3 件から 19 件になった。疑問文は機械的に数えたので、以前の試行の 18 件とは数え方が違う。
- 2026-12-29：[#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380)・[#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381) は 2026-12-28 に merge された。上の「未 merge」は当時の記録。[#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) は公表表などが残るので open のまま。次は [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)（無作為に選ぶ設定）で、前提はそろった。
  - Open Questions から「設定名を `purpose` にしてよいか」を除いた（決定済み）。
  - 後の設計への申し送り：[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) と [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) が足す抽出の設定も、workflow の項目に足さず、プラグインが元の設定から読む。spec の `options` に足すと、`test_extraction_config_delivery.py` が値の追加を求めて落ちるので、そこで届くことを確かめる。
- 2026-12-29：順番の 3、[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) の最初の PR [#1394](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1394) を出した（未 merge）。`extraction.sample_seed` で、分析する回答を無作為に選ぶ。抽出・調査概要の件数・外れた回答の一覧は `select_comments` を共有する。[#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) と [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) で「分析した回答」を数える時も、この関数を使う。
  - 設計に無かった点：設定ファイルが無く、結果ファイルから設定を復元するレポートでは `sample_seed` が落ち、集計の文が「先頭○件」と誤るので、API の引き継ぎにも足した。
- 2026-12-29：[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394) が main に入った。[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) は残りの項目があるので open のまま。次は順番の 4
- 2026-12-29：[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394) の確認結果と、次の設計への申し送り。
  - **実走**：苫小牧市の公開資料 42 件から 12 件を、gemma-4-31B で分析した。シード 42 の 2 回は、選ばれた 12 件がすべて一致した。シード 7 とは 3 件だけ重なった。動作の確認であり、選び方で結果の質がどう変わるかは見ていない。
  - **選び方の性質**：シードと回答 ID のハッシュの順に選ぶ。CSV の行を並べ替えても選ばれる回答は変わらない。同じシードで `limit` を増やすと、前に選んだ回答をすべて含む。ただし、抽出は最初からやり直しになり、前の結果は使い回さない。
  - **シードを使わない人への影響**：`limit` で一部だけを分析したレポートは、集計をやり直すと、調査概要に「先頭○件だけの結果です」の文が入る。翻訳つきなら調査概要の訳が外れるので、翻訳をやり直す。CLI の `report.html` にも調査概要が出るようになった。管理画面から作るレポートは全件を分析するので、この文は入らない。
  - **[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) に残るもの**：管理画面で一部だけ試すことと、プロンプトを変える前後の比較。
  - **[#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) への申し送り**：抽出の設定を足す時に確かめる場所は [[testing]] の「設定が処理まで届くか」の節にまとめた。`merge_identical` も同じ場所を通る。
- 2026-12-29：順番の 4、[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) の最初の PR [#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401) を出した（未 merge）。`kouchou-usage-summary <出力ディレクトリ>` が、工程ごとのモデル・時間・token 数を丸めて表示する。保存も送信もしない。設計から変えた点：
  - 失敗したレポートの要約は出さない。失敗した工程の時間も token も記録に無く、モデル選びの材料にならない。
  - 「分析した回答」は数えない。結果ファイルに記録が無いので、入力の行数（上限で絞った時は上限の件数）を出し、空の回答を含むと書いた。`select_comments` は使っていない。
  - 前の実行から残る工程は、モデル名を伏せる。工程の記録に provider が無く、名前の形を判定できない。
  - 次：このコマンドを含む analysis-core を PyPI に公開してから、募集の Issue を立てる（立てるのは人の判断）。
- 2026-12-29：[#1042](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1042) の最初の PR [#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) を出した（未 merge）。CLI で `provider: anthropic` を指定すると、抽出・ラベル・要約を Claude で行い、埋め込みは手元で計算する。実際の Anthropic の API では一度も動かしておらず、確認は [#1414](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1414) でお願いしている。テストは、本物の SDK に偽の応答を返している。設計から変えた点と、分かったこと：
  - 一番上の `model` にも Claude の ID を必須にした。設計の見直しでは、全工程に個別のモデルを書けば省略できる案だった。省略すると、レポート冒頭の文に既定の GPT のモデル名が出て、使っていないモデルを公開してしまう。
  - スキーマに合わない応答は、既存の `ValidationError` に token 数を持たせて返す。新しい例外 `LLMMalformedResponseError` は、途中切れなど SDK が例外にしない場合だけに使う。
  - `kouchou-translate` は翻訳の失敗を例外の種類でしか表示しない。SDK・鍵・モデルの不足は、翻訳を始める前に確かめて直し方を出す。
  - 429 を送り直す回数のテストは、SDK と共通処理のどちらが待ったかまで見ないと、SDK 側の再試行が残っていても通る（実装を壊して確かめた）。
  - 自動レビューで直した点：工程の `model` が空のままでも開始できた。送り直しの途中で API エラーや拒否になると、それまでの token が集計から抜けた（OpenAI など既存のプロバイダにもあった）。確かめ方は [[testing]]、Anthropic の API の違いは [[llm-providers]] にまとめた。
- 2026-12-30：[#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) を点検し、merge を止める不具合は見つからなかった。最新の main・[#1399](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1399)・[#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401) と合わせても衝突せず、関係するテスト 165 件が通った。実際の API では動かしていない。工程ごとの止まり方の違いは [[llm-providers]]。2026-12-31 03:28 時点で、[#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) も [#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401) も未 merge。残ること：
  - **[#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401) の利用状況の要約は `anthropic` を知らない**。`usage_summary.py` の `PROVIDERS` と `_MODEL_NAME_PATTERNS` に無いので、Claude のモデル名が「非表示」になる。衝突もテストの失敗も起きないので気づきにくい。2 本のうち、後から merge する側で足す。
  - **[#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) を merge したら、確認のお願い [#1414](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1414) の本文を直す**。merge するとブランチが消え、今の手順では clone できなくなる。直すのは 4 か所：「作っています」を「main に入りました」に、「PR のブランチを使います」を「main を使います（PyPI の版にはまだ入っていません）」に、`git clone` から `-b feat/1042-anthropic-cli` を外す、CLI クイックスタートへのリンクを `blob/main` にする。
- 2027-01-01：[#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401) と [#1399](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1399) を merge した。[#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) が後から入る側になったので、`usage_summary.py` に `anthropic` を足すのは [#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) の仕事になる。
