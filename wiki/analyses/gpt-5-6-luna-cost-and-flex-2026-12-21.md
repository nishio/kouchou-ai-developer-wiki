---
title: gpt-5.6-luna の費用と精度、Flex への送られ方 2026-12-21
type: analysis
summary: gpt-5.6-luna は実 API で完走することだけ確かめていて、精度（出力の質）は測っていない。費用は通常単価なら gpt-4o-mini の約 1.7 倍、Flex 単価（通常の半額）なら約 0.84 倍。OpenAI に直接送る時はモデル名で自動的に Flex になり、混雑時は標準処理に切り替える。混雑のエラーコードの判定が公式ガイドと食い違っていたので PR 1307 で直した。費用は通常単価で見積もるので、切り替えても見積もりを超えない
sources:
  - https://github.com/digitaldemocracy2030/kouchou-ai/issues/912
  - https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307
  - https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131
  - https://developers.openai.com/api/docs/pricing
  - https://developers.openai.com/api/docs/guides/flex-processing
---

# gpt-5.6-luna の費用と精度、Flex への送られ方

2026-12-21 に「gpt-5.6-luna の精度は調べたか」「費用はどう変わるか」と聞かれて調べた記録。本体のコードは main `99d6d293`（修正後は `617e4165`）、OpenAI の料金ページと Flex ガイドは 2026-12-21 に取得したものを見た。

## 精度：測っていない

- 実 API で確かめたのは、レポートが最後まで作れるかだけ（[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912)、2026-10-24 の記録、10-26 close）。49 行の入力 1 本を、gpt-4o-mini / gpt-4o / gpt-5.6-terra / gpt-5.6-luna の 4 モデルで回した。4 モデルとも、抽出・初期ラベル・統合ラベル・概要が完了し、最終 JSON の構造検査は問題 0 件だった。これを根拠に、モデル一覧の `verified` を true にした（[#1129](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1129)）
- 検証記録には「ラベル品質の優劣までは検証対象に含めていません」とある。品質に関係しそうな数字は、抽出された意見の数（4o-mini 51 件、Luna 50 件）と統合ラベルの数（全モデル 20 個）だけで、どちらも品質の指標にはならない
- 4 モデルの出力は、実行した環境にしか残っていない。この wiki から後で比べることはできない
- 測るなら、同じ入力で gpt-4o-mini と Luna を回し、ラベルの blind A/B（AGENTS.md の「実験設計の切り分け」）と、抽出の忠実性の挑戦セット（[[extraction-faithfulness-public-models-2026-10-08]]）に Luna を足すのが近い

## 費用：通常単価なら約 1.7 倍、Flex 単価なら約 0.84 倍

[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) の 49 行の記録の token 数から計算した。単価は 100 万 token あたり（入力 / 出力）。

| モデル | 通常処理の単価 | Flex の単価 | 49 行の費用（通常処理） | 49 行の費用（Flex） | 4o-mini 比 |
|---|---|---|---:|---:|---:|
| gpt-4o-mini（当時の既定） | $0.15 / $0.60 | Flex 非対応 | $0.0090 | — | 1.0 |
| gpt-5.6-luna | $0.20 / $1.20 | $0.10 / $0.60 | $0.0152 | $0.0076 | 1.7（Flex なら 0.84） |
| gpt-5.6-terra | $2.00 / $12.00 | $1.00 / $6.00 | $0.144 | $0.072 | 16.0（Flex なら 8.0） |
| gpt-4o | $2.50 / $10.00 | Flex 非対応 | $0.149 | — | 16.6 |

- 広聴AI は入力が大半を占める（49 行で入力約 42,000 token、出力約 4,500〜5,700 token）。そのため Luna の通常単価は、入力の 1.33 倍がほぼそのまま効く。Luna は出力 token が 4o-mini より 26% 多かったが、入力 1 本だけなので偶然かどうかは分からない
- 通常単価での額は、記録に残っている推定額と一致した。本体の `model_catalog.json` の単価は通常処理のもの
- Flex は Batch と同じ単価（公式ガイド「Tokens are priced at Batch API rates」）。料金ページでは、Luna・Terra とも通常処理のちょうど半額
- 規模の目安：見積もりの基準にしている実測は、パブコメ 2,916 件・gpt-4o-mini で $0.87（`apps/admin/app/create/utils/costEstimate.ts` のコメント）。49 行の比を当てると、Luna は通常単価で約 $1.5、Flex 単価で約 $0.74。入力の再利用（prompt caching）の割引と、埋め込み（embedding）の費用は入れていない

## Flex に送られる仕組み

`packages/analysis-core/src/analysis_core/services/llm.py`、設計の説明は本体の `docs/development/openai-flex-processing.md`。Flex の自動適用は [#934](https://github.com/digitaldemocracy2030/kouchou-ai/issues/934)（2026-09-09 merge、レビューは [[pr-934-flex-review-2026-09-09]]）で入った。

1. provider が `openai` の時だけ（`request_to_openai`）。Azure・OpenRouter・Gemini・ローカル LLM には付かない
2. `_should_use_openai_flex` がモデル名で決める。環境変数 `OPENAI_USE_FLEX` があればそれに従い、無ければ「`gpt-5` か `gpt-6` で始まり、`-` で区切った部分に `pro` / `chat` / `codex` / `realtime` / `audio` などを含まない」か、`o3` / `o4-mini` なら Flex。gpt-5.6-luna / terra は対象、gpt-4o 系は対象外。管理画面に切り替えは無い
3. リクエストに `service_tier: "flex"` を付け、timeout を 900 秒以上に延ばす（`OPENAI_FLEX_TIMEOUT_SECONDS`）
4. Flex が混んでいる時の 429 だけ、同じリクエストを `service_tier: "default"` ですぐ送り直す。`auto` だと再び Flex になりうるので `default` を明示する。Flex の混雑で断られた分は課金されない
5. それ以外の 429（通常の rate limit）は切り替えない。送り直しは `services/rate_limit.py` の `call_with_rate_limit` だけが行い、1 リクエストあたり最長 900 秒まで待ちながら送り直す。同時に送る数も半分に下げる
6. 実際に Flex で処理されたかは記録していない。応答の `service_tier` を読んでも保存してもおらず、切り替えた時は warning のログが 1 行出るだけ（成功したレポートでは `analysis.log` も残らない）。照合は [#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)

## 直したバグ：混雑のエラーコードの名前

- 公式ガイドでは、Flex の混雑時の 429 のコードは `flex_unavailable`。コードは `resource_unavailable` しか見ていなかった（#934 当時の名前）
- 実 API が `flex_unavailable` を返すと、標準処理に切り替わらず通常の rate limit として扱われる。その結果、Flex のまま最長 900 秒送り直し、同時に送る数も半分に下がる。900 秒以内に空かなければその工程は失敗する
- PR [#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307) で両方のコードを受け付けるようにした（2026-12-21 に nishio が admin merge、`617e4165`）。直す前のコードに戻すと、新しいテストのうち `flex_unavailable` を使う 4 件が落ちることを確かめた。docs にあった「最大 3 回リトライ」の古い説明も直した

## 決まったこと：混雑時はすぐ標準処理に切り替える方針のまま

- 公式ガイドは、混雑時は安さを保つため Flex のまま `retry-after` に従って再試行し、標準処理に切り替えるなら呼び出し元の承認を取るよう勧めている
- nishio の判断（2026-12-21）：今の方針のままでよい。費用は通常単価で見積もっているので、Flex で処理されれば見積もりより安く、標準処理に切り替わっても見積もりどおりになる。どちらでも見積もりを超えない
- 見積もりを超えうるのは Flex とは別の所で、埋め込みの費用と、累積入力 272,000 token 超の長文料金（モデル一覧の注記では、この場合の推定額は「不明」になる）

## Open Questions

- Luna の精度（出力の質）は未測定。2026-12-25 に既定のモデルは Luna に替わったが、理由は GPT-4 系の提供終了で、品質を比べた結果ではない（[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303)）
- 実 API が今 `flex_unavailable` と `resource_unavailable` のどちらを返すかは未確認（混雑を手元で起こせない）。両方を受け付けるので切り替えは動く
- Flex は縮小予定。公式ガイドの冒頭に、ベータを縮小すること、GPT-6.2 Astra / Sol では使えず今後のモデルにも付けないことがある。終了日は 2026-12-21 時点で未発表。発表されたら `_should_use_openai_flex` の対象を見直す
- 実際の処理区分・推論 token・請求額と推定額の照合は [#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)（2026-12-24 時点で open、コメント 0 件）

## Updates

- 2026-12-29: OpenAI の既定のモデルは、2026-12-25 に gpt-4o-mini から gpt-5.6-luna に替わった（[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303)）。GPT-4 系の提供が 2027-01-14 に終わるため。精度は未測定のまま。[[v5-stable-release-readiness-2026-12-25]]
