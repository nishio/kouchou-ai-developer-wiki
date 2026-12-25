---
title: LLM 直接グルーピングと意見分類のミューテーションテスト 2026-12-25
type: analysis
summary: "前回（2026-11-24）以降に変わった analysis-core の 8 ファイル・1,767 変異に mutmut をかけ、テストが気づいた割合は 77.1%。生存 404 件は LLM 直接グルーピングに 245 件と偏り、グループ数の決定・LLM への要求の中身・割当の検証・クラスタ表が未検証だった。PR #1321 のテストで 250 件を塞ぎ、91.3% になった"
sources:
  - source-code.md
  - mutation-testing-trial-2026-11-24.md
  - mutation-testing-orchestration-aggregation-2026-11-24.md
---

# LLM 直接グルーピングと意見分類のミューテーションテスト 2026-12-25

対象: kouchou-ai main `5fac5c58`（[#1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318) merge 後）。[[source-code]]より

ミューテーションテストは、コードを 1 か所ずつ機械的に壊し、既存のテストが気づくかを数える手法。手法の説明と mutmut の設定は [[mutation-testing-trial-2026-11-24]]、前回の結果は [[mutation-testing-orchestration-aggregation-2026-11-24]] にある。

## 結果

前回以降に変わったファイルのうち、まだかけていなかった 6 つと、かけた後に変わった 2 つ（`public_result.py`・`resolver.py`）を選んだ。`orchestration.py` と `hierarchical_aggregation.py` も変わっているが、時間がかかるので今回は外した。

| ファイル | 変異 | 生存 | テスト追加後の生存 |
|---|---|---|---|
| `steps/llm_grouping.py` | 792 | 245 | 66 |
| `steps/opinion_classification.py` | 273 | 82 | 31 |
| `steps/opinion_labels.py` | 204 | 39 | 31 |
| `public_result.py` | 293 | 13 | 3 |
| `workflow/resolver.py` | 88 | 10 | 10（追加なし） |
| `steps/opinion_attributes.py` | 51 | 10 | 10（追加なし） |
| `opinion_sources.py` | 53 | 5 | 3 |
| `source_url.py` | 13 | 0 | 0 |
| 計 | 1,767 | 404（検出 77.1%） | 154（検出 91.3%） |

timeout は 0 件。

## 見つかった穴

本体の不具合ではなく、「壊れてもテストが気づけない」箇所。

- **グループ数の決定**：管理画面で指定したクラスタ数の 1 階層目を使う経路が、丸ごと未検証だった。壊れると指定が無視される
- **LLM への要求の中身**：モデル・プロバイダ・接続先・応答スキーマ・タイムアウトを渡し忘れても、テストは通っていた。偽の LLM が、受け取った引数を見ずに決まった応答を返していたため
- **割当の検証**：全件一括の割当で、重複・知らない意見 ID・知らないグループを 1 つずつ拒否することを確かめていなかった
- **クラスタ表**：件数・密度の順位と、座標を意見 ID で対応づける処理
- **意見分類**：接続設定と利用者のキーの受け渡し、失敗ログの伏せ字、進捗の書き込み、前置きつき・改行入りの JSON 応答の読み取り。伏せ字は現行コードで正しく動いている
- **公開用の対立軸**：使えない軸の後ろにある正しい軸を残すこと、スコアの上下限、`conflicts` の絞り込み

これらを塞ぐテストを [#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) にした（本体のコードは変更なし）。生存した変異のうち 384 件を新しいテストに流し、250 件が落ちることを確かめた。

残る 154 件は差分を読んで判断した。大半は、エラーやプロンプトの文面だけの変化、結果が同じになる変化、本番では必ず値が渡る既定値だった。

## 次に使える知見

- **偽の LLM は、受け取った引数も確かめる**。応答だけを差し替えると、要求の組み立てが壊れても気づけない。生存が最も多かったのはこの型
- mutmut は `mutants/` に複製して走るので、`Path(__file__).parents[3]` で repo のルートを見るテストの参照先が 1 段ずれる。実験用の worktree の `packages/` に `scripts` と `utils` への symlink を置くと揃う
- テストを足した後は、mutmut を全部回し直さなくてよい。`PYTHONPATH=mutants/src` と環境変数 `MUTANT_UNDER_TEST=<変異の名前>` を付けて、足したテストだけを流す。1 つのプロセスの中で変異を切り替えると、404 件が 5 並列で 1 分半で済んだ

## Open Questions

- `orchestration.py` と `hierarchical_aggregation.py` は前回の後に変わっている。変わった関数だけをかけ直すか
- API（`apps/api`）と、管理画面・公開ビューアの TypeScript にはまだかけていない

## Updates

- 2026-12-25: [#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) を merge した（main `f5e597c9`）。直前に入った [#1319](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1319)（既定モデルの変更）と合わせた状態で 1072 passed、merge 後の main でも Analysis Core CI・Server Tests・CodeQL が success
- 2026-12-25: Open Questions の 1 つ目に答えるため、`orchestration.py` と `hierarchical_aggregation.py` のうち、前回の計測（main `2a924af6`）以降に変わったか新しくできた 16 関数だけをかけ直した（main `f5e597c9`、1,534 変異、生存 237 件、検出率 84.5%）。塞ぐテストを [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) にした（未 merge）。15 件が落ち、検出率は 85.5%
  - 新しく分かった穴: 複数の出典を持つ意見の代表（最初の出典）、`enable_source_link` の無い設定で出典 URL を出さないこと、任意工程を使った古いレポートの再集計の判定、分類結果の無い意見の後ろにラベルが付くこと、数字だけのラベルの読み取り、config に書いた `reuse_from`。本体の不具合は見つかっていない
  - 残る 222 件は、前回の仕分けで実害なし・軽微とした行と、文面だけの変化が中心。前回から変わっていない行は、改めて 1 件ずつ検証していない
  - 変わった関数だけに絞るには、`mutmut run` に `analysis_core.core.orchestration.x_<関数名>__mutmut_*` の形で名前を渡す
- 2026-12-25: [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) を merge した（main `1bbcca6d`）。残る候補は、まだかけていない API（`apps/api`）と TypeScript 側
- 2026-12-25: 残る候補だった API・管理画面・公開ビューアにもかけた。結果は [[mutation-testing-api-admin-viewer-2026-12-25]]
