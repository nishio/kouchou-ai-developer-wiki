---
title: "LLM grouping 400件実験の tree-label corpus 台帳 2026-06-02"
type: source
summary: "LLM grouping 400 件実験の既存 artifact を `raw/experiments/2026-06-02-llm-grouping-400-tree-label-corpus/` に台帳化した source。5 tree run、10 labelling run、5 judge run、4 observation を保存し、tree-label matrix bundle を作成した"
sources:
  - codex-log-label-preference-bundle-2026-06-03.md
  - human-pairwise-label-preference-experiment-2026-06-02.md
  - nishio-human-pairwise-label-preference-before-judge-2026-06-02.md
  - nishio-one-factor-experiment-principle-2026-06-02.md
  - one-factor-experiment-principle-2026-06-02.md
  - llm-grouping-experiment-output-2026-05-25.md
  - remaining-experiment-artifacts-snapshot-2026-05-29.md
  - experiment-result-storage-policy-2026-06-02.md
  - clustering-labeling-comparison-corpus-2026-06-02.md
---

## Context

2026-05-25 の LLM grouping 400 件実験 artifact を、比較コーパスとして `raw/experiments/2026-06-02-llm-grouping-400-tree-label-corpus/` に整理した。元 artifact は `work/kouchou-ai-remaining-experiment-artifacts` の branch `codex/remaining-experiment-artifacts-2026-05-29`、commit `b56ac9b019417b819b07b70573c57d8a812cdbee` に退避済みのもの。[[remaining-experiment-artifacts-snapshot-2026-05-29]]より

この整理は、[[experiment-result-storage-policy-2026-06-02]] の `raw/experiments/<experiment_id>/` 方針と、[[clustering-labeling-comparison-corpus-2026-06-02]] の dataset / tree / labelling / observation / judge 分離を、既存実験に適用した first corpus である。

## Saved Corpus

保存先は gitignored raw artifact:

```text
raw/experiments/2026-06-02-llm-grouping-400-tree-label-corpus/
```

主なファイル:

- `manifest.json`
- `datasets.jsonl`
- `tree_runs.jsonl`
- `labelling_runs.jsonl`
- `human_observations.jsonl`
- `judge_runs.jsonl`
- `artifacts/configs/`
- `artifacts/datasets/`
- `artifacts/runs/`
- `artifacts/judges/`
- `bundles/tree_label_matrix.md`
- `bundles/tree_label_matrix.html`

コピー対象は比較に必要な CSV / JSON / TXT に絞った。`embeddings.pkl` と `report.html` は重いためコピーせず、元 worktree / branch snapshot 側を参照する。raw corpus 全体は約 6.3MB、114 files。

## Records

`manifest.json` の record 数:

| type | count |
|---|---:|
| datasets | 1 |
| tree_runs | 5 |
| labelling_runs | 10 |
| human_observations | 4 |
| judge_runs | 5 |

tree run:

- `llm_grouping_k8`
- `hierarchical_k8`
- `llm_grouping_k20`
- `hierarchical_k20`
- `hierarchical_8_40`

labelling / refinement run:

- 上記 5 tree run の direct / merge labelling
- `hierarchical_8_40_refine_none`
- `hierarchical_8_40_refine_setwise`
- `hierarchical_8_40_refine_short`
- `hierarchical_8_40_refine_contrast`
- `hierarchical_8_40_refine_balanced`

## Bundle

`bundles/tree_label_matrix.md` / `.html` には次を入れた。

- run summary: tree process、params、top-level label count、平均 label 長、上位 cluster size
- run ごとの top-level label 一覧
- `[8,40]` refinement matrix: `none / setwise / short / contrast / balanced` の横比較
- judge summary
- human observation slots

この bundle により、judge 改善の入力を「どの tree のどの labelling output を見ているか」へ戻せる。

## Observations Preserved

既存 source の主要 observation を `human_observations.jsonl` に 4 件保存した。[[llm-grouping-experiment-output-2026-05-25]]より

- `K=8` では scatter geometry は hierarchical が強く、label semantics は LLM grouping が強い。単一 winner に潰さない。
- cluster 平均 judge と label set direct judge で winner が繰り返し割れた。judge 粒度を分ける必要がある。
- `[8,40] level1` は代表性と網羅性が強いが、UI heading としては長くなりやすい。
- refinement は、`none` が個別 cluster 平均点で強く、`setwise` が一覧 readability で強く、`short` は情報不足寄りだった。

## Interpretation Boundary

この corpus は、既存 artifact を整理した retrospective / exploratory corpus である。current `main` から 1 要素だけ変えた clean experiment ではないため、方式採用の直接根拠にはしない。価値は、tree / labelling / judge / human observation を横並びにして、次に 1 要素だけ変える実験を設計する材料を作った点にある。[[nishio-one-factor-experiment-principle-2026-06-02]]より

また、この corpus は当初 blind A/B の human preference を持っていなかった。2026-06-03 に first slice として、`hierarchical_8_40` tree を固定し、`none` vs `setwise` の label variants から 24 件の pending question を `human_preference_questions.jsonl` に生成した。この時点では人間回答は入っておらず、`human_preferences.jsonl` は空だった（その後の回答は末尾の Updates）。[[codex-log-label-preference-bundle-2026-06-03]]より

## Open Questions

- この raw corpus を複数人で共有する場合、Google Drive / GitHub release artifact / 別 repo のどこに置くか。
- `tree_label_matrix.html` をそのまま人間 review UI として使うか、次に dedicated comparison viewer を作るか。
- `human_observations.jsonl` の schema を今の narrative 形式のまま進めるか、severity / failure_type / affected_label_id を必須にするか。
- judge v1 はこの corpus の 4 observation を最小 calibration set として使えるか。
- 次の clean experiment は、tree 固定で labelling process だけを変えるか、label output 固定で judge rubric だけを変えるか。

## Updates

- 2026-06-03: [[codex-log-label-preference-bundle-2026-06-03]] を追加。`human_preference_questions.jsonl` 24 件、空の `human_preferences.jsonl`、schema、blind A/B Markdown / HTML bundle を生成したことを反映した。
- 2026-06-02: [[human-pairwise-label-preference-experiment-2026-06-02]] を追加。現 corpus はまだ human preference を持たない探索 corpus であり、次の clean slice で label variants と `human_preferences.jsonl` を追加する境界を追記した。
- 2026-06-02: [[one-factor-experiment-principle-2026-06-02]] を追加。既存 artifact から作った corpus は exploratory として扱い、採用判断用の clean experiment ではないことを明記した。

- 2026-11-07: Open Questions から除去 — 「A/B preference bundle は、この corpus の `bundles/tree_label_matrix.html` を拡張して作るか、別の comparison UI を作るか。」。既存matrixを直接拡張するだけでなく別の blind A/B bundle を生成する first slice を実施済み。（根拠: 0f2ebe6:wiki/sources/llm-grouping-400-tree-label-corpus-2026-06-02.md:116（既存 Updates））。
- 2026-11-07: Open Questions から除去 — 「生成済み label_preference_ab.html をそのまま human review に使うか、回答入力 UI を別に作るか。」。HTMLに回答フォームとJSONL出力を追加し、完成回答だけ出力する操作確認も完了。（根拠: 0f2ebe6:wiki/sources/codex-log-label-preference-bundle-2026-06-03.md:90（既存 Updates）；0f2ebe6:wiki/sources/codex-log-label-preference-bundle-2026-06-03.md:91（既存 Updates））。
- 2026-12-29: `none` vs `setwise`（v1）には、2026-06-03 に 7 件の人間回答が入り、7 件とも `setwise` が勝った。回答は `archives/v1_none_vs_setwise_refine_2026-06-03/` に分けて保存し、bundle は `setwise` vs `short`（v2）に組み替えた。[[labelling-prompt-few-shot-template-confound-2026-06-03]]
