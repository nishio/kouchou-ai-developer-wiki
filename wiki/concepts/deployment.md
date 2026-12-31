---
title: "デプロイの方針と公開境界"
name: deployment
summary: "デプロイ — 公開 wiki では方針・課題・PR/issue の粒度に留め、Azure デモ環境の詳細は organization の非公開 repo で管理する"
type: concept
sources:
  - github-dev-docs.md
  - meeting-minutes.md
  - pr-887-production-deploy-observation-2026-06-01.md
  - azure-demo-visibility-thread-resolution-2026-06-05.md
---

## Azure（デモ環境・本番運用）

Azure デモ環境の運用詳細は公開 wiki に書かない。実環境 URL、resource 名・サイズ、revision / run の詳細、ログ、具体手順、secret / access 周辺の情報は、非公開の場所に置く。デプロイ詳細の一次置き場は、organization の非公開 repo。読めるのは Owner と、招待された運用担当だけ。2027-01-01 に Google Drive「広聴AI-Azureデモ環境」から移した。`AGENTS.md` より

公開 wiki に残すのは次の粒度に限定する。

- どの issue / PR がデプロイ運用に影響したか
- どの設計判断が公開コードや docs に反映されたか
- どの未解決課題を次に見るべきか
- 非公開詳細を参照すべき場合の置き場

2026-06-01 の `PR #887` 本番反映では、デプロイ成功判定と実際の反映状態にズレが出うること、また `public-viewer` の起動時 build が運用リスクになることが共有された。公開 wiki では詳細ログや実環境値は扱わず、恒久策の要点だけを残す。build / serve の責務分離（[#888](https://github.com/digitaldemocracy2030/kouchou-ai/pull/888)）と、デプロイ後に新しい版の準備完了と画面の表示を確かめる検査（commit `272459bf`、2026-06-02）は、どちらも実装済み。[[pr-887-production-deploy-observation-2026-06-01]]より [[meeting-minutes]]より

2026-06-05 に viewer 公開 + admin 共用への動線拡張方針が [[azure-demo-public-visibility-proposal-2026-06-04]] / [[azure-demo-visibility-thread-resolution-2026-06-05]] で着地した。実施前提として、デモ環境の API キーの扱いを、利用者が自分のキーを入れて使う形にそろえる必要がある（現在のキー構成やその挙動は公開 wiki には書かず、organization の非公開 repo で扱う）。公開時の明示文言は「共用環境」「個人情報・未公開情報・機微情報を入れない」「データ保存や継続稼働は保証しない」の 3 点。

`public-viewer` の起動時 `next build` は、初期 Docker 化で「API 起動後に build したい」という設計から入った。その後の monorepo / pnpm workspace / shared package 化で runtime build の依存が増えたため、container 起動時 build をやめる方向が改善軸になり、2026-06-01 の `73b28cbd` で起動時 build は廃止された（現在の `entrypoint.sh` は `pnpm run start` のみで、build は image build 時に行う）。詳細な実環境観測ではなく、設計上の経緯は [[public-viewer-runtime-build-history-2026-06-01]] に整理する。

## 静的サイト書き出し (GitHub Pages 等)

書き出し方は 2 つある。

- **管理画面の「HTML書き出し」**: API が、事前にビルドした画面とレポートの JSON から ZIP を組み立てる。書き出しは軽いが、レポートの本文は最初の HTML に入らない（JavaScript で読み込む）。共有した時の画像を出すには、公開先の URL を `NEXT_PUBLIC_SITE_URL` に設定する（[#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)）
- **`make client-build-static`**: 公開ビューアをビルドし、レポートの内容を HTML に埋め込む。本文も HTML に入れたい場合や、GitHub Pages の手順で使う

```bash
make client-build-static
# out/ を任意のホスト先へ
```

管理画面の方式が変わった理由と影響は [[static-export-without-node-build-2026-12-29]]。

サブパス配信時は `NEXT_PUBLIC_STATIC_EXPORT_BASE_PATH` を設定（[[gotchas|GitHub Pages サブパスで画像 404 になった歴史]]：PR [#709](https://github.com/digitaldemocracy2030/kouchou-ai/issues/709)）。

非エンジニアが静的書き出した HTML をホストする手段は **長年の未解決課題**（[[meeting-minutes]] 2025-04 〜 2026-05 で繰り返し議論）。候補：

- SaaS ホスティング `kouchou-ai.dd2030.org`（体制不足で先送り）
- 埋め込み fetch 型 HTML
- 認証付きクラウドホスティング

## 使わなくなったサービスを片付ける

サービスを廃止する PR を merge しても、デプロイ済みのコンテナは自動では消えず、費用がかかり続けることがある。[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384) の後は、次の順で片付けた。

1. 新しい版のデプロイが終わってから、置き換えた機能が動くかを試す
2. 古いコンテナを**止めて**、もう一度試す。止めただけなら、失敗してもすぐ戻せる
3. 止めたまま動いたら削除し、一覧から消えたことを見る

1 だけでは、古いコンテナがまだ使われていないとは言い切れない。2 を挟むと、消す前にそれを確かめられる。[[static-export-without-node-build-2026-12-29]]より

## CLI からの静的 HTML 出力（2026-05 〜）

PR [#825](https://github.com/digitaldemocracy2030/kouchou-ai/issues/825) で Python が直接自己完結型 `report.html` を吐けるようになり、**AI コーディングエージェントから「サーバ無しで広聴 AI で分析」が可能に** なった。  
ただしこれは CLI 向けの観察用HTMLであり、現行の Web 配信主経路はなお、API が `hierarchical_result.json` から作る公開用の JSON を `public-viewer` が描画する構成。詳細は [[pipeline]] の「軽量化と CLI 静的出力」節と [[analysis-core-and-web-ui]]。

つまり deployment を考えるときは、[[usage-modes]] のうち **Web UI モードの配信** と **CLI モードの成果物持ち運び** を分けて考える方が事故が少ない。

## PyPI リリース (`kouchou-ai-analysis-core`)

2026-05-19 時点では、`analysis-core` の PyPI publish は **`analysis-core-v*` tag push で GitHub Actions が発火する自動運用** に移行した。発火条件の要約は [[pypi-release-trigger]]、実地確認の経緯は [[pypi-release-observation-2026-05-19]]。

`docs/development/pypi-release.md` の playbook：

1. `packages/analysis-core/pyproject.toml` の version をバンプ
2. `analysis-core-vX.Y.Z` で git tag
3. **package ディレクトリの外で build**（venv が package 内にあると `AbsoluteLinkError`）
4. tag push により `Publish analysis-core to PyPI` workflow が実行される

2026-05-18 の実観測では `analysis-core-v0.1.1` が version hardcoded test で失敗し、`analysis-core-v0.1.2` で publish success になった。つまり **tag push だけでは不十分で、workflow 内の `ruff` / `pytest` / `build` が通って初めて release される**。[[pypi-release-observation-2026-05-19]]より

## 環境変数の build 時焼き込み問題

`.env` を変えたら `docker compose down && docker compose up --build`。`Makefile` がハッシュ検出で `--no-cache` を強制（[[local-dev-setup]] 参照）。

## Open Questions

- 非エンジニアでもアクセスしやすい SaaS ホスト戦略
- 自動デプロイの kill-switch / rollback プロセスを公開可能な抽象度でどう表現するか
- Azure Deployment の success 条件をどの公開粒度で issue / PR 化するか

## Updates

- 2027-01-01: デプロイ詳細の一次置き場を、Google Drive から organization の非公開 repo に変えた
- 2026-12-29: デプロイ後の準備完了の検査は 2026-06-02 に実装済み（`272459bf`）なので、「検討する」という記述を改めた。公開 API が返すのは公開用に絞った JSON（[#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)）。運用ルールの正本の名前を `AGENTS.md` に直した
- 2026-12-29: 管理画面の HTML 書き出しが API に一本化され、`static-site-builder` が廃止された（[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)）ことを「静的サイト書き出し」に反映
- 2026-12-25（lint）: Makefile から Azure に公開する時、管理キーなどが初期値か空、または Basic 認証が空なら、始める前に止まるようになった（[#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281)、2026-12-24 merge）。GitHub Actions のデプロイには影響しない。確かめたのは docker を身代わりにしたテストだけで、実際の Azure では試していない。[[meeting-report-draft]]より
- 2026-10-21: 2026-06-05 の行に残っていたデモ環境のキー構成の具体（設定項目・設定場所）を外し、本文とあわせて「現在のキー構成は公開 wiki に書かない」抽象度にそろえた
- 2026-10-18: public-viewer の起動時 build は 2026-06-01（`73b28cbd`）で廃止済みであることを本文に反映。デモ環境のキー構成の記述を公開境界に合わせて抽象化
- 2026-05-17: 初回作成
- 2026-05-18: PyPI 自動 publish の不足要件を整理した [[pypi-auto-release-requirements]] への導線を追加
- 2026-05-18: Azure Deployment workflow の一時失敗を観測したが、公開 wiki では資格情報・権限・実環境状態の詳細に踏み込まず、「一時的な外部環境不調や権限状態の揺れも候補に残す」粒度に留める
- 2026-05-19: `analysis-core-v*` tag push 起点の自動 publish と、`0.1.1` failure / `0.1.2` success の実観測を反映
- 2026-06-01: `PR #887` 本番反映で、デプロイ成功判定と実反映状態がズレうること、public-viewer startup build が運用リスクになることを公開可能な粒度で追記
- 2026-06-01: `public-viewer` の runtime `next build` は初期 Docker 化からの API 起動待ち設計であり、以後の monorepo / Turbopack / runner stage copy 漏れ修正で温存されてきた経緯を [[public-viewer-runtime-build-history-2026-06-01]] に整理して導線を追加
- 2026-06-01: Azure デモ環境などデプロイ詳細は公開 wiki に書かず、Google Drive「広聴AI-Azureデモ環境」を一次置き場にする方針へ更新
- 2026-06-05: Azure デモ動線化が [[azure-demo-public-visibility-proposal-2026-06-04]] / [[azure-demo-visibility-thread-resolution-2026-06-05]] で着地し、viewer 公開 + admin 共用を進める方向で合意。API キーの扱いを利用者のキー前提にそろえること（構成の詳細は Google Drive「広聴AI-Azureデモ環境」側）と 3 点明示文言が前提として残る、と本文に反映
