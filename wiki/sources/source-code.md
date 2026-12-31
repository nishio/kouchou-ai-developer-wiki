---
title: "kouchou-ai ソースコード本体(一次参照)"
name: source-code
summary: "kouchou-ai リポジトリのソースコード本体 — docs だけでは見えない実装ギャップを取るための一次参照"
type: source
url: https://github.com/digitaldemocracy2030/kouchou-ai
sources:
  - init.txt
---

## What it is

[[github-dev-docs]] が指すのと同じリポジトリだが、こちらは **コード本体** を一次ソースとして扱う宣言ページ。docs と meeting minutes が「こうなる予定」と語ることと、main の実装の間には継続的なギャップがあり、コードを読まないと判別できないことが多い。

snapshot は `raw/kouchou-ai-snapshot/` に保存（gitignored）。作業用 clone の正位置は `work/kouchou-ai/`。検証用の worktree は `work/kouchou-ai-<topic>/` に置く（`/tmp` は容量が限られるので使わない）。

この配置は単なる便宜ではなく、**Wiki repo で文脈整理しながら本体 repo の local clone を一次参照する** 運用を前提にしている。全体像は [[wiki-driven-workflow]] を参照。

## Refresh protocol

コード由来のページを更新する前に、まず `work/kouchou-ai/` で `git fetch origin && git pull --ff-only` を実行し、参照した commit を `log.md` または当該ページの `## Updates` に残す。[[deepwiki-kouchou-ai]] や `docs/` は読み筋の補助には使えるが、**実装断定の根拠は local clone** とする。

## このソースで判明した重要事実（2026-05-24 snapshot, main tip `e5ed743`）

- **パイプライン本体は既に `packages/analysis-core/` に移動済み**。`apps/api/broadlistening/pipeline/` に旧 Python 実装は残っておらず、`configs/` / `inputs/` が runtime data として残る
- **`PluginRegistry` という名前のクラスが 2 つ存在** — `apps/api/src/plugins/registry.py` (input) と `packages/analysis-core/src/analysis_core/plugin/registry.py` (analysis)。互換性なし
- **CLI は `kouchou-analyze` ／ `python -m analysis_core`**（[[cli]] 参照）。API サーバは subprocess でこれを呼ぶ
- **`PipelineOrchestrator.run_default()` が canonical** — current `main` では `run_default()` が `run_workflow()` を呼び、`run()` は deprecated direct-step fallback（この snapshot の時点。`run()` は 2026-11-25 に [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240) で削除された）
- **`--skip-interaction` はなお argparse 上で False に戻せない**。一方 `--without-html` は `PR #825` で default `False` へ修正済み
- **PR [#825](https://github.com/digitaldemocracy2030/kouchou-ai/issues/825) は main に merge 済み**。ただし得られる `report.html` は CLI 向け観察用HTMLであり、Web の主経路は依然 `hierarchical_result.json` + `public-viewer`
- **source tree 上の refactoring phase docs は整理済み** — `docs/refactoring/phase0_investigation.md` / `phase2_5_plan.md` / `phase3_plan.md` は current tree から除去され、履歴は wiki 側で管理する前提になった
- **`embeddings.pkl` は元の埋め込みベクトルを保存**。UMAP による 2D 化は `hierarchical_clustering` ステップ側で行う

詳細は [[refactoring-status]]。

## 読むべき key ファイル

- `packages/analysis-core/pyproject.toml` — パッケージ定義、entry point
- `packages/analysis-core/src/analysis_core/__main__.py` — CLI
- `packages/analysis-core/src/analysis_core/orchestrator.py` — `run_default()` / `run_workflow()`
- `packages/analysis-core/src/analysis_core/plugin/{interface,registry,decorator,loader}.py` — analysis plugin 機構
- `packages/analysis-core/src/analysis_core/plugins/builtin/` — builtin plugin（`register_all` が 12 個を登録。`hierarchical_layout_generation` はモジュールだけで未登録）
- `packages/analysis-core/src/analysis_core/core/orchestration.py` — 実行計画（`decide_what_to_run`）、status 更新（`update_status`）、`--reuse-from` での成果物の複製
- `packages/analysis-core/src/analysis_core/workflow/{engine,definition,resolver}.py` — workflow engine
- `packages/analysis-core/src/analysis_core/workflows/{hierarchical_default,llm_grouping_compatible}.py` — 既定と LLM 直接グルーピング（`analysis_mode=llm_grouping`）の workflow 定義
- `packages/analysis-core/src/analysis_core/specs/` — ステップ列と各ステップの既定 options（`hierarchical_specs.json` / `llm_grouping_specs.json`）
- `apps/api/src/plugins/{base,registry,youtube}.py` — input plugin 機構（別系統）
- `apps/api/src/services/report_launcher.py` — subprocess で CLI を呼ぶ層
- `docs/refactoring/naming_convention.md` — source tree に残る refactoring 由来ドキュメント

## `#221` 系で読んだ facts (2026-05-29, main tip `0c294da`)

- `apps/admin/app/create/page.tsx` は CSV / spreadsheet / plugin 入力を送信前に `comments` へ組み立て、`comments.length < clusterLv2` の時だけ `window.confirm` で続行確認している（2026-09-08 から、どの入力でも確認パネル `CreateReportConfirmation` を通る。[#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884)）
- `apps/admin/app/create/components/EnvironmentCheckDialog/` と `apps/api/src/routers/admin_report.py` の `/admin/environment/verify` で API 接続チェックは実装済み。選んだプロバイダに軽い chat request を投げ、エラーを認証エラー、残高不足、rate limit に分類する
  - ただし `0c294da` の時点でこの分類が働いていたのは、OpenAI SDK の例外を投げる経路（OpenAI / Azure / OpenRouter）だけだった。Gemini のエラーは `google.api_core.exceptions` の `Unauthenticated` / `ResourceExhausted` で判定していた。しかし Gemini の呼び出しは google-genai への移行（2026-02）以降、`google.genai.errors.ClientError` を投げる（429 の再試行を使い切ると `RuntimeError`）。さらに `google-api-core` は API の依存にも無かった。そのため Gemini では、無効なキーもレート制限も「不明なエラー」（`unknown_error`）になっていた
  - PR [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038)（2026-10-19 merge）で、`APIError.code` を見る分類（400 の `API_KEY_INVALID`・401・403 → 認証エラー、429 と再試行切れの `RuntimeError` → rate limit）に直った。Gemini には今も残高不足の区別は無い。[[deep-code-review-2026-10-19]]より
- `apps/admin/app/create/parseCsv.ts` は `chardet` / `iconv-lite` / `papaparse` を使い、`apps/admin/app/create/utils/columnScorer.ts` はコメント列を推定する
- `apps/admin/app/create/hooks/useClusterSettings.ts` はコメント数から推奨クラスタ数を自動設定する
- `apps/api/src/services/llm_pricing.py` と ReportCard 側の `TokenUsage` は実行後の token usage / estimated cost 表示を支えているが、作成前見積もりにはまだ使われていない（2026-11-07 の [#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164) で、作成前の費用の目安が入った）
- `apps/admin/app/_components/ReportCard/DuplicateReportDialog/`、`apps/admin/app/reuse/[slug]/page.tsx`、`apps/api/src/services/report_duplicate.py`、`docs/user-guide/reuse-report.md` により、レポート再利用と中間成果物 reuse は current main に入っている

## ラベル入力 sampling / UI 表示の facts (2026-05-30, main tip `0c294da`)

- 管理画面/API 経由の通常レポート作成では、`apps/api/src/services/report_launcher.py` が `hierarchical_initial_labelling.sampling_num = 30` と `hierarchical_merge_labelling.sampling_num = 30` を設定する
- analysis-core の config 変換（`normalize_config`。`PipelineOrchestrator.from_dict` 経由）と builtin plugin の fallback では、initial / merge とも `sampling_num` default は `10`。ただし CLI（`kouchou-analyze` / `python -m analysis_core`）は `from_config` → `initialization()` を通り、`specs/hierarchical_specs.json` の options（`sampling_num: 3`）が未指定のキーに先に入る。そのため CLI で `sampling_num` を書かない場合の実際の既定は `3` で、10 は使われない
- 実際の抽出方法は、initial が `cluster_data.sample(n=sampling_num)`、merge が `current_cluster_data.sample(n=sampling_num)` で、どちらも seed なしの Polars random sample。最大被覆 / FPS / k-medoids / label coverage ではない
- `hierarchical_aggregation` は `hierarchical_result.json` に全 arguments をそのまま入れる。ここで representative arguments は選んでいない
- public-viewer の `HierarchyListChart` は deepest-level cluster だけ `argumentList.filter(arg.cluster_ids.includes(cluster.id))` で argument を持たせ、展開時に `maxDisplay=10` の default で `argumentsList.slice(0, maxDisplay)` を表示する。順序は `hierarchical_result.json` の `arguments` 配列順で、ラベル適合度やクラスタ中心性による代表例選定ではない

## hierarchical_clustering の baseline (2026-06-30, main tip `d5c9ece6e3b3`)

`packages/analysis-core/src/analysis_core/steps/hierarchical_clustering.py` では、`embeddings.pkl` から元 embedding を読み、`UMAP(n_components=2, n_neighbors=n_neighbors)` で 2D 座標 `umap_embeds` を作る。その `umap_embeds` を `hierarchical_clustering_embeddings()` に渡し、最大 cluster 数で `sklearn.cluster.KMeans` を fit する。

階層化は、KMeans の `cluster_centers_` を `scipy.cluster.hierarchy.linkage(..., method="ward")` に掛け、`fcluster(..., criterion="maxclust")` で粗い level の label へ merge する。つまり current main の baseline は、**元 embedding → 2D UMAP → sklearn KMeans → ward merge** である。

この事実は、Spherical K-means / Faiss K-means / 15D〜25D UMAP などの実験を設計する時の baseline として使う。詳細な実験候補は [[spherical-kmeans-experiment-scope-2026-06-30]]。

## Windows setup facts (2026-06-30, main tip `d5c9ece6e3b3`)

Windows setup の current main は、`setup_win.bat` が ASCII-only launcher、`setup_win.ps1` が日本語 GUI dialog / non-interactive mode を持つ本体という分担になっている。`.bat` は PowerShell を起動するだけで、codepage 差による日本語 parsing 破綻を避けている。

`setup_win.ps1` は Docker Desktop の起動確認、OpenAI / Gemini API key 入力、prefix warning、`.env` 生成、`docker compose up -d --build` を担う。`--non-interactive`、`--skip-docker-start`、`--skip-api-key-validation`、`--openai-api-key`、`--gemini-api-key` も持つ。

Windows CI は 2 層に分かれている。`.github/workflows/windows-setup-script.yml` は hosted `windows-latest` 上で `.bat` の ASCII-only check、Docker 未起動時 path、非対話 `.env` 生成を確認する。一方、`.github/workflows/windows-real-machine-e2e.yml` は `workflow_dispatch`、`github.actor == 'nishio'`、self-hosted Windows runner で、Docker Desktop + `setup_win.bat` + localhost 到達まで見る重い手動 E2E である。

この構成に対し、`docs/self-hosting/windows-setup.md`（2026-10-13 に `getting-started/` から改称）は、2026-09-08 の PR [#929](https://github.com/digitaldemocracy2030/kouchou-ai/issues/929) で、対象環境と失敗時の分岐（組織 PC は IT 管理者へ確認、Docker Desktop / WSL2 が使えなければ別環境や serverless 版）と「API キーはどちらか一方でよい」ことを示すようになった。[#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877) の PR scope は [[issue-877-docs-pr-slice-2026-06-30]]。

## Web UI Node runtime facts (2026-06-30, main tip `d5c9ece6e3b3`)

`apps/admin` は `next.config.ts` で `output: "standalone"`、`serverActions.bodySizeLimit: "100mb"`、`async headers()` による CSP 付与を持つ。`app/page.tsx` は Server Component で `/admin/reports` を `cache: "no-store"` 付きで fetch しており、static export の阻害点として読める。

admin の `"use server"` は 11 ファイルにある。create/report/edit/delete/visibility/config/plugin/environment check 系に加え、`apps/admin/app/_components/ReportCard/ActionMenu/csvDownloadCommon.ts` と `jsonDownload.ts` も `"use server"` で、API から取得した CSV / JSON を `Buffer.from(...).toString("base64")` で返している。PR [#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) の inventory docs では、この download 系 server actions を含めるか、対象外理由を書くと後続の admin export 化で迷いにくい。

`apps/public-viewer` は `NEXT_PUBLIC_OUTPUT_MODE=export` で `output: "export"`、`basePath`、`assetPrefix`、`distDir` を切り替える。export build 時は server fetch が build-time fetch へ倒れる一方、通常 runtime では `connection()`、ISR / `revalidateTag` route、OGP route など Next server 機能が残る。

（static-site-builder は [#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)、2026-12-29 merge で廃止され、HTML の書き出しは API が組み立てる形になった。[[static-export-without-node-build-2026-12-29]]。以下は 2026-06-30 時点の記録）`apps/static-site-builder/src/index.ts` は Express の `POST /build` で `pnpm run build:static` を子プロセス実行し、`apps/public-viewer/out` を zip 化して返す。`package.json` の `dev` script は存在しない `src/server.ts` を指し、実体は `src/index.ts` である。この runtime build が残る限り、public-viewer が export mode を持っていても単一 exe には Node / pnpm / Next build 環境が戻る。[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) の次 scope は [[issue-885-node-runtime-next-scope-2026-06-30]]。

## Docs public-entry facts (2026-06-30, main tip `d5c9ece6e3b3`)

本体 docs の `docs/index.md` は、広聴AIをブロードリスニングのためのソフトウェアとして説明し、主な機能を CSV アップロード、濃いクラスタ抽出、階層的クラスタリング、予定機能としてパブリックコメント用分析 / 多数派攻撃防御に分けている。クイックスタートは OS 別セットアップへの導線が中心で、技術・ツール紹介の 1 枚説明はまだ薄い。

`docs/user-guide/how-to-use.md` は、レポート作成者と閲覧者を分け、admin では CSV アップロード、AI 詳細設定、CSV 出力モード、管理者向けレポート一覧からのダウンロードを説明している。public-viewer 側は、クラスタリング可視化、クラスタ説明、処理・データの詳細、分析実行者情報で構成され、可視化方法は全体図、濃いクラスタ、階層図の 3 種類として説明されている。

`docs/user-guide/cli-quickstart.md` は、`kouchou-ai-analysis-core[embeddings,clustering]` を入れて `kouchou-analyze` を実行する CLI 入口を説明している。output として `hierarchical_result.json`、CLI ローカル確認用 `report.html`、`hierarchical_overview.txt`、各種 CSV / pickle / status を案内し、`report.html` は Web canonical ではなくローカル確認用補助 HTML と明記している。

`docs/development/plugin-guide.md` は、入力プラグイン、分析プラグイン、可視化プラグインの 3 種を説明している。横浜型ブロードリスニングの「収集」文脈へ接続するなら、現時点では input plugin / data collection docs の候補として扱うのが自然だが、current docs は開発者向け plugin guide であり、利用者向けの収集手法説明ではない。

## Report disclaimer / responsibility facts (2026-06-30, main tip `d5c9ece6e3b3`)

`apps/public-viewer/components/Footer.tsx` は footer に「レポート内容はレポーターに帰属します」と表示し、免責 dialog では「このレポート内容に関する質問や意見はレポート発行責任者へお問い合わせください」という趣旨の文言を出している。その直後に、LLM のバイアス、信頼性の低い結果、保証なし、重要判断時の検証必要性を説明している。

`README.md` と `docs/index.md` の免責事項は、LLM バイアス、保証なし、重要判断時の検証必要性が中心であり、個別レポートの発行主体と OSS / DD2030 側の責任境界は public-viewer footer ほど明示されていない（[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1003)、2026-10-13 merge より前の状態。今は README の免責事項と `docs/user-guide/reliability-and-responsibility.md` に、発行者・運営者・提供元の責任の区別がある）。

`apps/api/public/meta/default/metadata.json` は `reporter`、`message`、`webLink`、`privacyLink`、`termsLink`、`brandColor` を持つ。`termsLink` は `null` で、report schema の `Meta` 型も `reporter` / `message` / links / brand color までで、責任主体や問い合わせ先を分けた専用 field はまだない。

このため [#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542)（2026-10-13 に close）は、2026-06-30 時点の main では「footer に責任所在を単純追加する」より、「README / docs / public-viewer / 公開事例ページで、個別レポートの発行主体、OSS の保証範囲、図とラベルの読み方を揃える」問題として扱うのが正確である。文言案は [[report-reading-guide-minimum-wording-2026-06-30]]。

## Updates

- 2026-12-29: main `c6c0f571` と照合し、builtin plugin の数（12 個）、作成前確認パネルと費用の目安、static-site-builder の廃止、責任の所在の docs について、当時の記述に今の状態を注記した。`PipelineOrchestrator.run()` は [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240) で削除されたので一覧から外した
- 2026-10-21: kouchou-ai main（`c57e0bfa`）と照合し、次の 3 点を訂正した。「読むべき key ファイル」の「8 つの builtin plugin」を `register_all` の 10 個に直し、`core/orchestration.py`・`workflow/`・`workflows/`・`specs/` を足した。ラベル入力 sampling の CLI 既定は spec の 3 件で、10 件になるのは `from_dict` と builtin plugin の fallback だけ（2026-05-30 と 2026-06-02 の行にある「CLI/default では 10 件」「built-in plugin と compat config は default 10」も、CLI については同じ誤り）。Windows setup docs の記述を、PR [#929](https://github.com/digitaldemocracy2030/kouchou-ai/issues/929) と `docs/self-hosting/` への改称の後の状態に直した
- 2026-10-21: 「`#221` 系で読んだ current facts」の API 接続チェックの項を訂正。`0c294da` の時点でも Gemini の認証エラー・レート制限は分類できず「不明なエラー」になっていたこと（`0c294da` のコードで確認）と、PR [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038) での修正（main `c57e0bfa` で確認）を追記
- 2026-06-30 19:15 JST: `work/kouchou-ai/main@d5c9ece` が origin と一致し、19:15 JST 時点でも main tip は PR [#899](https://github.com/digitaldemocracy2030/kouchou-ai/issues/899) merge のままと確認
- 2026-06-30: `work/kouchou-ai/main@d5c9ece6e3b3` の `README.md` / `docs/index.md` / `apps/public-viewer/components/Footer.tsx` / `apps/api/public/meta/default/metadata.json` / `packages/report-schema/src/index.ts` を確認し、レポート責任所在と免責文言の current facts を追記
- 2026-06-30: `work/kouchou-ai/main@d5c9ece6e3b3` の `docs/index.md` / `docs/user-guide/how-to-use.md` / `docs/user-guide/cli-quickstart.md` / `docs/development/plugin-guide.md` を確認し、8/2 イベント向け技術・ツール入口 draft の根拠になる current docs public-entry facts を追記
- 2026-06-30: `work/kouchou-ai/main@d5c9ece6e3b3` を確認し、Web UI Node runtime facts として admin の server fetch / server actions / CSP、public-viewer export mode、static-site-builder runtime `pnpm run build:static` と dev script mismatch を追記
- 2026-06-30: `work/kouchou-ai/main@d5c9ece6e3b3` を確認し、Windows setup が ASCII-only `setup_win.bat` launcher + GUI/non-interactive `setup_win.ps1` 本体、hosted script test + self-hosted Windows E2E の 2 層になっていることを追記
- 2026-06-30: `work/kouchou-ai/main@d5c9ece6e3b3` を確認し、`hierarchical_clustering.py` の current baseline が「元 embedding → 2D UMAP → sklearn KMeans → ward merge」であることを追記
- 2026-06-02: `work/kouchou-ai/main@3c5d1f026757` を再確認し、ラベル付け sampling の前提が残っていることを確認。API 経由は `apps/api/src/services/report_launcher.py` で initial / merge とも `sampling_num=30`、analysis-core built-in plugin と compat config は default `10`。`apps/public-viewer/components/charts/HierarchyListChart.tsx` の個別データ表示も `maxDisplay=10` の配列先頭表示で、representative selection ではない
- 2026-05-30: `work/kouchou-ai/main@0c294da` を確認し、ラベル付け時の sampling が API 経由では最大 30 件、CLI/default では 10 件で、選択は seed なし random sample であること、UI の「個別データ」表示は representative selection ではなく deepest-level cluster の配列先頭 10 件であることを追記
- 2026-05-29: `work/kouchou-ai/main@0c294da` を確認し、`#221` 系の current facts として、作成画面の送信前 `window.confirm`、API 接続チェック、CSV parse / column scoring、推奨クラスタ数、実行後 token/cost 表示、再利用機能の実装状況を追記
- 2026-05-24: `work/kouchou-ai/main@e5ed743` を確認し、legacy pipeline Python 実装と source tree 上の phase docs が除去された current state へ更新
- 2026-05-17: 初回 ingest（リファクタ／plugin／CLI／pip 化のコードリーディング）
- 2026-05-17: AI コーディングエージェント向けの作業用 clone 置き場を `work/kouchou-ai/` に統一
- 2026-05-17: `work/kouchou-ai/` を `git fetch origin` で確認。`main` / tip `3809a7a` は origin と一致
- 2026-05-17: local clone を一次参照、DeepWiki を補助ソースとする refresh protocol を追記
- 2026-05-17: `embeddings.pkl` は元 embedding 保存、UMAP 2D 化は後段というコード上の事実を追記
- 2026-05-20: `work/kouchou-ai/main@b4d4bcf` と open PR `#840` を見比べ、Phase 3b は main では dormant だが branch 上では blocker 解消が進行中と追記

## Updates — 2026-10-05

本体をfetch / pull --ff-onlyしてmain `751e2c88be26c7a73f2d3e059a53ab4e2497493a`を確認。9月9日の[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)以後にmainの変更はない。open PRは[#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)〜[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)とdraft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)。Serverlessのorigin/main `f4bb032`では[#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22)〜[#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)が反映済み。詳細は [[catchup-2026-10-05]] / [[current-status-2026-10-05]]。
