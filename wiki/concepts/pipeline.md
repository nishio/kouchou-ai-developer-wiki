---
title: "解析パイプライン(抽出から可視化まで)"
name: pipeline
summary: "解析パイプライン — extraction → embedding → 階層クラスタリング → ラベリング → 可視化"
type: concept
sources:
  - github-dev-docs.md
  - meeting-minutes.md
  - pr-827-llm-grouping-capabilities-plan-2026-05-18.md
  - slack-kouchouai-algorithm-dev.md
  - slack-dev-kouchouai-2026-q1.md
  - broad-listening-book-source.md
  - source-code.md
---

# 解析パイプライン（抽出 → 埋め込み → 階層クラスタリング → ラベリング → 可視化）

## 配置（重要：canonical な場所は移動済み）

**2026 時点での canonical 実装は `packages/analysis-core/src/analysis_core/steps/`**。全ステップがここにある（既定ワークフロー 11 ステップ＋`llm_grouping` / `hierarchical_layout_generation`）。

2026-05-23 の legacy cleanup merge（PR [#865](https://github.com/digitaldemocracy2030/kouchou-ai/issues/865)）後、`apps/api/broadlistening/pipeline/` に旧 Python 実装は残っておらず、実行コードの canonical path は `analysis-core` に一本化された。詳細は [[refactoring-status]]。

ただしディレクトリ自体は今も使われている。`pipeline/configs/`・`inputs/`・`outputs/` は API サーバの `settings.CONFIG_DIR`・`INPUT_DIR`・`REPORT_DIR`（`apps/api/src/config.py`）で、レポート作成時の設定 JSON・入力 CSV・成果物の置き場になっている。git 管理下にあるのはサンプル（config 4 件・入力 CSV 2 件・出力例 `outputs/example-hierarchical-polis/`）だけで、実データは `apps/api/broadlistening/.gitignore` で除外される。docker compose は `./apps/api` をコンテナにマウントするので、ローカル Docker でも実データは checkout 内のこのディレクトリにたまる。不要な旧ディレクトリと誤解して消したり移したりしないこと。

- エントリポイント（推奨）: `python -m analysis_core` または `kouchou-analyze`（[[cli]]）

## ステップ列

既定（`specs/hierarchical_specs.json`）:

1. `extraction` — 生コメントから「意見」を LLM で抽出（コスト最大）
2. `opinion_classification` — 各意見に独立した yes/no ラベル（誹謗中傷・政策提案など）を付与。`opinion_classification.enabled: true` の時だけ実行され、無効時は skip（aggregation は依存として扱う）
3. `opinion_stance` — 各意見に、対象（既定はレポートの問い）への賛否スコア（-1.0〜+1.0）を LLM で付与。`opinion_stance.enabled: true` の時だけ実行
4. `embedding` — 各意見を埋め込みベクトル化
5. `opinion_novelty` — 各意見に、ほかの意見からどれだけ離れているか（新規性スコア）を埋め込みから計算して付与。LLM は使わない。`opinion_novelty.enabled: true` の時だけ実行
6. `hierarchical_clustering` — 階層クラスタリング（一層目／二層目）
7. `hierarchical_initial_labelling` — 各クラスタに初期ラベル
8. `hierarchical_merge_labelling` — 上位ラベル統合
9. `hierarchical_overview` — 全体サマリ
10. `hierarchical_aggregation` — 集約レポート生成（`hierarchical_result.json` と、公開用の `public_result.json`）
11. `hierarchical_visualization` — `report.html` 出力（`--without-html` で skip）

`analysis_mode=llm_grouping`（`specs/llm_grouping_specs.json`）では `extraction → embedding → llm_grouping → hierarchical_overview → hierarchical_aggregation → hierarchical_visualization` の 6 ステップになる。`hierarchical_layout_generation`（散布図の追加レイアウト生成）は step / plugin として存在するが `register_all` の登録対象外。

## 実行モード

`analysis_core.PipelineOrchestrator` の入口は `run_default()` で、`analysis_mode` に合う workflow を選んで `run_workflow()` で実行する。CLI も、CLI を起動する API サーバもここを通る。工程の関数を直接呼ぶ旧経路 `run()` は、2026-11-25 に削除された（PR [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240)、[[refactoring-status]]）。

利用者視点では、これは [[usage-modes]] にある **CLI モード** のコアにあたる。Web UI モードでも計算自体はこのパイプラインを共有するが、表示経路は `public-viewer` 側で分かれる。

## LLM grouping 系 LLM 分類をどう差し込む想定だったか

[[slack-dev-kouchouai-2026-q1]] 2026-02-11 週では、近い将来の案として **`extraction, embedding` の後に LLM ベースのクラスタリングへ分岐する枝** が語られている。これは理論上の最適形ではなく、まずは **既存のパイプラインや可視化と両立する形で分析切り替え部分を検証する** ための互換性優先案。

同 source 2026-02-25 週では、embedding 後に分岐するのは「実装の楽さ」「後での可視化」のためであり、論理的に embedding が必須なわけではないとも整理されている。  
要するに、**近い枝は `embedding` を足場に使うが、長期的には分類基準そのものを距離空間から分類ツリーへ移す余地がある**。

## 出力物の場所とスキーマ

`{output_base_dir}/{report_id}/` 配下（CLI の `--output-dir` で指定。API サーバは `settings.REPORT_DIR` = `apps/api/broadlistening/pipeline/outputs/`）：

- `args.csv` — 抽出された意見一覧（`arg-id`, `argument`。`arg-id` は `A{comment-id}_{連番}` 形式）
- `relations.csv` — 意見と元コメントの対応（`arg-id`, `comment-id`）。1 コメントから複数の意見が出る。別のコメントから出た同じ文面は別の `arg-id` になる（PR [#1032](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1032) 以降）。`hierarchical_aggregation` が必ず読む（`comment-id` は文字列として読む）ので、独自の抽出ステップを書くときも出力が要る
- `embeddings.pkl` — **元の埋め込みベクトル**（UMAP 後 2D ではない）
- `hierarchical_clusters.csv` — クラスタ階層
- `hierarchical_result.json` — 統合結果の正本。管理用の設定も含む
- `public_result.json` — 正本から、公開してよい項目だけを写した公開用の結果（[[embedding-public-results]]）。公開 API はこのファイルを読まず、同じ関数で正本から毎回作って返す
- `final_result_with_comments.csv` — `config.is_pubcom=true` のとき出力。`arg_id` / `category_id`（元は `cluster-level-1-id`）だけが snake_case に改名され、同じ CSV でも `comment-id` / `original-comment` は kebab-case のまま（混在）。他の CSV の ID 列（`arg-id`, `comment-id`, `cluster-level-*-id`）は kebab-case ([[gotchas]])

詳細スキーマは `docs/development/plugin-output-data-structures.md`。

## 主要な hidden assumption と落とし穴

- **Slack では `embeddings.pkl` が UMAP 後 2D と誤認された形跡がある** ([[slack-dev-kouchouai-2025-q4]]) が、`main@3809a7a` のコードでは `embedding` ステップが元の埋め込みベクトルを `embeddings.pkl` に保存し、`hierarchical_clustering` ステップがそれを読んでから UMAP で 2D に落としている（[[source-code]]）
- **`comment-id` の自動採番が経路依存**: Web CSV アップロードとスプレッドシート取り込みは自動生成するが、CLI／プラグイン／直接 CSV ではプラグイン側で `comment-id` を出す責任がある。重複した ID の扱い（画面は振り直す、CLI は止める）は [[gotchas]]
- **`propertyMap`** (`hierarchical_result.json`): `args.csv` に対応する列がないと `hierarchical_aggregation` が落ちる
- **CSV 列名の case 不一致**: `is_pubcom=true` 経路の `final_result_with_comments.csv` では `arg_id` / `category_id` だけが snake_case（`comment-id` / `original-comment` は kebab-case のまま）
- **E2E パイプラインテストは課金**: 使うモデルは `gpt-5.6-luna`。約 $0.01/run は以前の gpt-4o-mini での値で、今のモデルでの費用は測っていない。`pyproject.toml` の `norecursedirs = ["tests/e2e"]` で既定 `pytest` から除外、CI でも実行されない

## クラスタ数のデフォルト問題

[[meeting-minutes]] 2026-05-18 見出しで再浮上：`docs/user-guide/cli-quickstart.md` の例が `[3, 6]`。これを Claude Code がそのまま使い、300 件規模のデータでも `3 → 6 → 12 → 24` のような粗いまとめになる。  
2026-05-18 の `Issue #830` / `PR #832` では、`cluster_nums` を optional にし、未指定時は extraction 後の `argument` 数から cube-root rule で自動算出する方向が具体化し、その後 merge された。`argument_count=1000` なら `[10, 100]` を返し、small dataset 側も `2 -> [2]`, `3 -> [2, 3]` へ補修されている。[[issue-830-pr-832-auto-cluster-defaults-2026-05-18]]より

過去にも [[other-contributors|kitaro]] が silhouette-score ベースの自動選択を PR [#567](https://github.com/digitaldemocracy2030/kouchou-ai/issues/567) で実装したが embedding エラーの誘発で [#579](https://github.com/digitaldemocracy2030/kouchou-ai/issues/579) で revert。今回の変更はその再試行ではなく、**Admin 側に既にある単純な推奨値ルールを CLI / `analysis-core` に揃える修正** と理解する方が正確。[[issue-830-pr-832-auto-cluster-defaults-2026-05-18]]より

## なぜ UMAP→クラスタリングなのか（既知の理論的弱点）

[[meeting-minutes]] 2025-10-08: 研究的には HDBSCAN を高次元で直接掛けるほうが精度が高いと知られているが、人間が高次元を見られない以上、散布図の可読性とのトレードオフで現状の構成を維持。代替を試したい場合は [[plugin-system|解析 plugin]] として実装する方針。

加えて [[slack-kouchouai-algorithm-dev]] では、2025-05 から 2026-03 にかけて

- UMAP 軸に意味を読み込ませやすい
- 2D に落としてから `k-means` すると精度が落ちる
- 同一トピック内の賛否が近くに置かれやすい

という批判が継続している。したがって現行構成は「理論的に妥当だと信じられている」のではなく、**可視化都合を優先した暫定形** と読むべき。

書籍 13.2.4 ([[broad-listening-book-source]]) も同様に、UMAP→クラスタリング順を「機械学習の標準的な作法とは異なる選択であり、設計上の妥協を含んでいる」と明示している。出版可能形の確定版設計判断として外部に説明する際の引用元になる。同 13.5 では LLM コンテキストウィンドウ拡大を受けた **散布図タイプ vs Long Context タイプ** の二アーキ比較が整理されており、[[pr-827-llm-grouping-capabilities-plan-2026-05-18]] の `analysis_mode` 戦略と整合する。詳細は [[broad-listening-book-extractions]]。

## 軽量化と CLI 静的出力（2026-05）

[[meeting-minutes]] 2026-05-18 見出し / PR [#825](https://github.com/digitaldemocracy2030/kouchou-ai/issues/825)：

- 従来は「サーバを立てて `npm run build`」する必要があったが、AI コーディングエージェントは「サーバ無しで HTML を出して静的ホスト」したい
- Python から直接静的 HTML を吐く実装を追加。デフォルトをこちらにする方針
- 旧サーバ経路との見た目は 100% 同一ではない — 「実験的ビューを試しやすい」副産物がある
- ただし current プロダクトの主経路はなお、API が `hierarchical_result.json` から作る公開用の JSON を `public-viewer` で描画する形で、`report.html` は CLI 向け観察用HTMLとして理解する方が正確

## PR [#827](https://github.com/digitaldemocracy2030/kouchou-ai/issues/827) が何を具体化したか

[[pr-827-llm-grouping-capabilities-plan-2026-05-18]] では、Slack 上で構想されていた **「`embedding` 後に LLM 分類を差し込む互換枝」** を、より具体的な移行計画として言語化している。

- 短期は `analysis_mode=llm_grouping` を追加しつつ `embedding` を残し、`x/y` と `cluster-level-*` を従来フォーマットで出して viewer 互換を維持する
- 長期は `analysis_capabilities` を実データから自動導出し、可視化 mode の可否を `requirements` で判定する

これは「まず既存のパイプラインや可視化と両立する形で分析切り替えを試す」という [[slack-dev-kouchouai-2026-q1]] の意図と整合する。一方で、この第 2 モードを **LLM 直接グルーピングのもの** と具体化して考えると、短期互換案そのものが「scatter-compatible な形へ一旦射影する暫定措置」にすぎないことも見えてくる。LLM grouping 系の本来の出力は tree / taxonomy / stance grouping であり、散布図は自然な主成果物ではない可能性が高い。したがって長期の本丸は mode 数を増やすことではなく、**散布図を前提にしない analysis mode でも product が成立する capability contract を作ること** である。2026-05-18 時点の `main` ではその production 実装は未着手と見るのが妥当。

> **Update（2026-10-12）**: その後、engine レベルでは出荷済み。`analysis_mode=llm_grouping` を指定すると `get_workflow_for_mode()` が `LLM_GROUPING_COMPATIBLE_WORKFLOW`（`extraction → embedding → llm_grouping → ...`）を選択する（PR [#866](https://github.com/digitaldemocracy2030/kouchou-ai/issues/866)。merge commit `6e9e60ee` で 2026-05-29 JST ＝ 2026-05-28 UTC に main 入り。実装 commit `4f893ab5` は 2026-05-25 に作られた PR ブランチ上の commit）。builtin plugin も `register_all` が `llm_grouping` を含む 12 個（2026-12-29 時点。`opinion_stance` と `opinion_novelty` は 2026-11-07 に追加）を登録する。engine 出荷当時（2026-05-29）は admin / `apps/api` が `analysis_mode` を渡さずユーザ到達は未だったが、**[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) の統合 PR [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) が 2026-10-12 に merge され（kouchou-ai main `c33d264a`）、`apps/admin` の作成フローと `apps/api`（`admin_report` / `report_config` / `analysis_config`）に `analysis_mode` の受け渡しが入り、プロダクト到達も main 入り**。残るは「散布図を前提にしない mode を first-class にする visualization / capability 契約」の設計。[[wiki-self-audit-2026-10-12]]

## Open Questions

- `extraction.skip: true` オプションの実装（複数回希望されているが未着地、議事メモ 2026-05-18 見出し時点）
- 散布図の維持／削除：「散布図を見て満足する時代ではない」(ken-san, 2025-10-01) vs [[nishio]]「少なくとも 2026-09 書籍版リリース時点までは温存し、より良い可視化が見つかれば併用→デフォルト切替も可」（2026-05 時点の見込み。2026-12-25 時点では発売日は未定）。未決（詳細は [[open-decisions]] A1）

## Updates

- 2026-10-30: `embeddings.pkl` を 2D とする誤認が、チームみらい 2025 データセットの Drive README（2025-10）と HF カードにも入っていたことを確認。実物は 21,348 × 1536 で、誤認を理由に作り直したベクトルと実質同じだった（[[team-mirai-2025-open-dataset-2026-10-30]]）
- 2026-10-21: main `b71e0b79` と照合し、次を訂正。`apps/api/broadlistening/pipeline/` は旧実装こそ無いが API の実行時データ置き場（CONFIG_DIR / INPUT_DIR / REPORT_DIR。git 管理はサンプルのみ）であること。出力物の列（`args.csv` は `arg-id` / `argument`、コメントとの対応は `relations.csv`、final CSV は snake_case と kebab-case の混在）。PR [#866](https://github.com/digitaldemocracy2030/kouchou-ai/issues/866) の main 入りは 2026-05-29 JST（merge commit `6e9e60ee`）で、2026-10-12 の項の「2026-05-25」は PR ブランチ上の commit `4f893ab5` の作成日との取り違え（[[meeting-report-2026-05-25]] では当日は draft PR、[[open-pr-pipeline-step-observation-2026-05-28]] では 5/28 時点で open）
- 2026-10-18: main `083593ba` と照合し、ステップ列を既定 9 ステップ（`opinion_classification` を含む）＋ `llm_grouping` モード 6 ステップに訂正。`register_all` は 10 個
- 2026-05-17: 初回作成
- 2026-05-17: `#2_開発_広聴ai` ログ由来の LLM grouping 系 LLM 分類導入意図を追記
- 2026-05-17: `embeddings.pkl` を UMAP 後 2D とする記述を撤回し、Slack 発言と `main@3809a7a` のコード実装を分離
- 2026-05-18: PR `#827` を参照し、LLM grouping 系 LLM 分類の互換枝が plan PR として具体化したことを追記
- 2026-05-18: `#2_開発_広聴ai_アルゴリズム開発` を source に追加し、UMAP→クラスタリングへの継続的批判を補足
- 2026-05-21: 書籍 13 章を [[broad-listening-book-source]] / [[broad-listening-book-extractions]] として ingest し、設計判断の出版可能形を相互リンク
- 2026-05-24: `work/kouchou-ai/main@e5ed743` を確認し、旧 `apps/api/broadlistening/pipeline/` 実装削除後の current path に合わせて配置と実行モードの説明を更新
- 2026-05-25: 散布図維持側の [[nishio]] スタンスを「顧客がいる」から「2026-09 書籍版までは温存、より良い可視化があれば併用→切替も可」という時間軸ベースの表現に訂正
- 2026-10-12: `analysis_mode=llm_grouping` engine が 2026-05-25（[#866](https://github.com/digitaldemocracy2030/kouchou-ai/issues/866) / `4f893ab5`）に main 入りした事実を LLM grouping 節の Update として追記（本文 L108 は「2026-05-18 時点」の dated 観測として残置）。到達はまだ admin/api 未対応（[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) / PR [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)）。あわせて Open Questions の「レポート再利用（Issue [#19](https://github.com/digitaldemocracy2030/kouchou-ai/issues/19)）現状確認が必要」を解決として除去（`apps/api/src/services/report_duplicate.py` 実装済み、[[open-decisions]] 2026-05-17 確認）。[[wiki-self-audit-2026-10-12]]
- 2026-10-12: 上記の数時間後に [#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 統合 PR [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) が merge（kouchou-ai main `c33d264a`）。`analysis_mode` 受け渡しが `apps/admin` / `apps/api` に入りプロダクト到達も main 入りしたため、LLM grouping 節の Update を「到達は未」→「到達も main 入り」に訂正。[[wiki-self-audit-2026-10-12]]
- 2026-10-15: API キー無しで `embedding ＋ 階層クラスタリング`だけを step 関数直呼びで回す経路（extraction / labelling を飛ばす）を [[offline-local-clustering]] に切り出し。未着地の `extraction.skip`（上記 Open Questions）は、入力が論点要約済みなら 1 コメント = 1 argument として step 関数直呼びで事実上回避できる。ただし CLI の canonical `hierarchical_result.json` は labelling → overview → aggregation が LLM 依存のためキー無しでは作れない。

- 2026-11-07: Open Questions から除去 — 「LLM grouping 系 LLM 分類を `embedding` 後の互換枝として入れるのか、`embedding` 自体を省く独立 workflow にするのか」。embeddingを残す互換workflowとして出荷し、[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)でUI/APIからも利用できるようになった。（根拠: kouchou-ai upstream/main@085366779（2026-10-29） packages/analysis-core/src/analysis_core/workflows/llm_grouping_compatible.py:20；0f2ebe6:wiki/concepts/pipeline.md:142（既存 Updates））。
- 2026-11-24: `opinion_classification` のラベルを利用者が定義できるようになった（PR [#1232](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1232)、main `a775d3d2`）。`labels` に `id`・`name`・`includes`（任意で `excludes`）のオブジェクトを書け、既定のラベル ID と混ぜられる。プロンプトが空か既定のままなら定義から組み立て、誤りは `validate_config` で抽出の前に止まる。経緯は [[municipal-workshop-issues-triage-2026-11-24]]
- 2026-11-24: 非推奨の `run()`（工程の関数を直接呼ぶ旧経路）と `run_step` / `termination` を削除する PR [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240) を出し、2026-11-25 に main に merge（`03d07295`）。`run_default()` だけが入口になった。経緯は [[mutation-testing-orchestration-aggregation-2026-11-24]]
- 2026-12-29: 既定のステップを 9 個から 11 個に直した。PR [#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165)（2026-11-07 merge）で `opinion_stance` と `opinion_novelty` が入り、どちらも既定では無効。`register_all` が登録する plugin は 12 個。実行の入口を `run_default()` だけに直し（PR [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240)）、公開用の `public_result.json` を出力物に足した（PR [#1179](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1179)・[#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)）
- 2026-12-31（lint）: 散布図の維持／削除の「2026-09 書籍版リリース」が当時の見込みであることを書き足した
