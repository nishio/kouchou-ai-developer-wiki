---
title: "テスト体系と lint 運用"
name: testing
summary: "テスト体系 — pytest / Jest / Playwright と lint (ruff / Biome) の運用"
type: concept
sources:
  - github-dev-docs.md
  - source-code.md
  - three-issues-progress-2026-09-09.md
  - next-three-issues-progress-2026-09-09.md
  - biome-lint-main-drift-2026-10-09.md
  - mutation-testing-trial-2026-11-24.md
  - mutation-testing-orchestration-aggregation-2026-11-24.md
---

## テスト層

| 層 | コマンド | 備考 |
|---|---|---|
| API unit | `cd apps/api && ADMIN_API_KEY=dummy PUBLIC_API_KEY=dummy OPENAI_API_KEY=dummy pytest tests/`（rye の venv なら `rye run pytest tests/`）。先に下の「API テストの前提」を済ませる | 前提をそろえれば CI の `server-pytest.yml` と同じ条件 |
| analysis-core unit | `cd packages/analysis-core && pytest tests/`（hatchling パッケージで rye 管理外。CI は `pip install -e ".[dev,clustering]"` 相当の環境で素の `pytest`。UMAP 系テストは `[clustering]` extra が必要） | `tests/test_pipeline_paths_integration.py` でパイプライン統合 |
| analysis-core E2E (実 LLM) | `cd packages/analysis-core && OPENAI_API_KEY=… pytest tests/e2e/ -v`（unit と同じ環境で素の `pytest`） | 使うモデルは `gpt-5.6-luna`（**約 $0.01/run** は以前の gpt-4o-mini での値で、今の費用は測っていない）。`pyproject.toml` の `norecursedirs` で既定除外、**CI 非実行**。キーが無いと全件 skip で終わる（成功したわけではない） |
| API -> subprocess -> analysis-core 手元 smoke | `cd apps/api && ADMIN_API_KEY=dummy PUBLIC_API_KEY=dummy OPENAI_API_KEY=dummy rye run pytest tests/manual/report_launcher_subprocess_smoke.py -q -s` | `tests/manual/report_launcher_subprocess_smoke.py`。`execute_aggregation()` の再集約 smoke に加えて、`launch_report_generation()` から **通常フロー全体** を本物の subprocess で起動し、`hierarchical_result.json` / `hierarchical_status.json` / `report_status.json` 更新まで確認する。full flow 側は local provider と OpenAI 互換の偽 LLM で extraction / embedding / clustering / overview まで踏む。既定収集の対象外で、明示実行専用。前提は下の「API テストの前提」の 3。[[source-code]]より |
| Frontend unit (Jest) | `apps/public-viewer/` と `apps/admin/` で `pnpm test` | |
| Browser E2E (Playwright) | `cd test/e2e && pnpm test`（UI: `pnpm run test:ui`） | 画面を dummy-server につなぐ。設定詳細は `test/e2e/CLAUDE.md` |
| 通しの E2E（広聴AI の API・分析・画面） | `test/e2e/scripts/fullstack.sh`（API キー不要） | 外部の AI だけを偽物に替えるので、利用料はかからない。手元で約 2 分半（ビルドのキャッシュあり）、CI で約 5 分。[#1367](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1367) |

### API テストの前提

1. **analysis-core を API の環境に入れる**: API のテストの一部（`tests/services/test_llm.py` / `test_parse_json_list.py`）はファイル先頭で `analysis_core` を import する。analysis-core は API の依存に入っていないので、入れないとテストの収集の段階で止まる。CI と同じにするなら `cd apps/api && pip install -r requirements-dev.lock && pip install -e ../../packages/analysis-core`（extras は不要）。rye の venv なら、`rye sync` のあとに `rye run python -m ensurepip --upgrade && rye run python -m pip install -e ../../packages/analysis-core`（rye の venv には pip が無い）
2. **必須キーを渡す**: `tests/conftest.py` が `src.config` を読み込むので、`ADMIN_API_KEY` / `PUBLIC_API_KEY` が環境変数か `apps/api/.env` に無いと conftest の読み込みで落ちる。`OPENAI_API_KEY` は無くても読み込める（PR [#1053](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1053)、2026-10-21）。CI は 3 つともダミー値を export している（上の表のコマンドと同じ）。同梱の `apps/api/.env.test` を `ENV_FILE=.env.test pytest tests/` で読ませてもよい。リポジトリ直下の `.env` は `apps/api` からは読まれない（[[local-dev-setup]]）
3. **手元 smoke はさらに 2 つ**: (a) 子プロセスは PR [#995](https://github.com/digitaldemocracy2030/kouchou-ai/issues/995)（2026-10-13）以降 `sys.executable`、つまり pytest を動かしている API 側のインタプリタで起動されるので、そのインタプリタに analysis-core を `[clustering]` 付きで入れる。(b) テストは最初に `packages/analysis-core/.venv/bin/python` で `python -m analysis_core --version` が通るかを確かめ、通らないと 2 件とも skip して exit 0 で終わる（何も検証されない）。テスト冒頭の docstring にある「子プロセスは `.venv` の python を使う」は、この変更より前の挙動の説明
4. **`make test/api` は別の条件**: API コンテナの中で `pytest tests/` を回す（`docker compose run --rm api pytest tests/`）。イメージに焼き込んだ analysis-core（ビルド時点のコピー）を使うので、analysis-core を変えたら `docker compose build api` が要る。pytest は `ENVIRONMENT=development` でビルドしたイメージにしか入らない。この経路は CI では回していないので、CI と同じ条件で確かめるときは 1・2 のネイティブ手順を使う

## Lint / format

- **Python**: `ruff` — `rye run ruff check .`、または `make lint/api-check` / `make lint/api-format`
- **TS/JS**: **Biome**（ESLint + Prettier の代替）— 各 app で `pnpm run lint` / `pnpm run format`
- **lefthook** が `pre-push` で `ruff check` + `ruff format --check` を実行。**Biome は `skip: true`** で gating されていない
- CI では `client-build.yml`（public-viewer / utils/dummy-server）と `client-admin-build.yml`（admin）が `biome ci` を実行し、全体 lint が PR の gate になっている（PR [#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963) で 0 件化と同時に導入）。それ以前は 2026-02 以降 main の全体 lint が落ちたままだった。lint gate は 0 件化と同じ PR で入れないと戻る（[[biome-lint-main-drift-2026-10-09]] の教訓）

## CI ワークフロー

`.github/workflows/` 配下は 2026-12-29 時点で 27 本。10-26 に [#1132](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1132) で入った `infra-checks.yml` は、Docker のビルドコンテキストの除外設定と、コメントコマンドの権限条件をスクリプトで検査する。テスト・lint 系の主なもの:

- Python: `server-pytest.yml`（apps/api）、`analysis-core-ci.yml`（analysis-core の pytest + coverage）、`ruff-check.yml`、`api-docker-dependency-smoke.yml`
- フロント: `client-jest.yml` / `client-admin-jest.yml`（Jest。2026-11-07 追記: `client-jest.yml`（name: Client Tests）は Jest の後に Playwright の Chromium を入れ、`playwright.viewer-states.config.ts` で API なしの viewer states も確かめる。そのため Playwright のインストール失敗でも落ちる）、`client-build.yml` / `client-admin-build.yml`（build + `biome ci`）
- E2E: `e2e-tests.yml`（Playwright）、`windows-setup-script.yml` / `windows-real-machine-e2e.yml`、`setup-scripts-env.yml`（setup スクリプトと `.env.example` の整合）
- その他: `codeql.yml`、`docs.yml`、`publish-analysis-core.yml`、`azure-deploy.yml`、Issue/assign 系 bot

本体の `docs/testing.md` は、2026-12-29 時点で workflow の表に 5 本しか載っておらず、実態とずれている（docs PR 候補）。テストの実行方法は、CI と同じ `requirements-dev.lock` と素の `pytest` に直っている。（static-site-builder は 2026-12-29 に廃止した。[[static-export-without-node-build-2026-12-29]]）

## main に入れる前の必須チェック `merge-gate`（2026-12-28 から）

[#1367](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1367) で通しの E2E と `merge-gate` を足し、main の ruleset で `merge-gate` を必須にした。それまで必須チェックは無く、CI が赤でも merge できた。

- **通しの E2E が見るもの**: CSV を選ぶ → 分析 → 公開 → 公開画面で読む → HTML に書き出して読む → 非公開に戻す、を広聴AI 自身の API サーバー・分析・管理画面・公開画面で通す。外部の AI は偽のサーバー（`test/e2e/fullstack/fake-llm.mjs`）に替え、キーもダミーなので、AI の利用料はかからない。GitHub Actions も、公開リポジトリの標準の実行環境なので無料。その代わり、本物の AI の応答の質や、提供元の仕様変更による不具合は分からない。それまでのブラウザ E2E は dummy-server が相手なので、API・分析・画面のつなぎ目が壊れても気づけなかった
- **`merge-gate` が見るもの**: 通しの E2E と、同じ commit で動いたほかの PR の workflow がすべて成功したか。テストの workflow は `paths` で絞ってあり、それぞれを必須にすると、動かなかった PR が待ち続ける。必須にするのは `merge-gate` 1 つにし、これ自体は `paths` で絞らない。文書だけの PR では通しの E2E を省く
- **赤くなることの確認**: 非公開のレポートも API が返す、分析に渡す設定の項目名を変える、管理画面が進み具合の確認をやめる、の 3 種類に壊すと、どれも狙った所で落ちた
- **見つかった不具合**: 分析の開始直後に AI の応答を複数のスレッドが同時に受け取ると、本文が失われ、分析全体が止まることがあった。30 並列の処理を 100 回ずつ動かし、修正前は 26 回、修正後は 0 回。同じ PR で直した

使うときの注意:

- 落ちた workflow だけを再実行しても `merge-gate` は赤のまま。`merge-gate` も再実行する
- `merge-gate` が付いていない古い PR は、main を取り込むと付く（2026-12-28 に [#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322) で確かめた）
- Organization の admin は必須チェックも迂回できる。承認なしの admin merge をするときは、先に `merge-gate` が緑かを見る（[[gotchas]]）
- merge queue は使っていない。別々に緑だった PR どうしの組み合わせで壊れた場合は、merge 後の main の CI で分かる
- 複数の PR を続けて入れた後は、main の最後の commit の Merge Gate を見る。main への push では、最後が文書だけの変更でも通しの E2E が動くので、全部を重ねた状態を確かめられる。ただし、main への push の `merge-gate` はほかの workflow の結果を待たないので、API や分析のテストは別に見る。最後の commit で動かなかったテストは、それが動いた最後の commit まで遡る。dummy-server を相手にする E2E Tests は、PR と毎日の定時実行だけで動く
- 落ちた理由は、直す前にどの step で落ちたかを見る。2026-12-29 の [#1405](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1405) では、ruff の workflow が checkout で `github.com` の名前を引けずに落ちていて、ruff 自体は動いていなかった。コードは変えず、その workflow、`merge-gate` の順に再実行して通った

見ていないもの: AI の答えの質、OpenAI 以外の接続先、LLM 直接グルーピング、スプレッドシート・Polis・プラグインからの入力、Azure。

## Playwright + Next.js のコツ

`skills/kouchou-ai-testing/SKILL.md` より：

- `page.goto` 後は必ず `await page.waitForLoadState("networkidle")`
- Server Components は実 HTTP を投げるので **dummy server を立てる**
- ハンドメイドの dummy より、本番形のフィクスチャを使うべし

## 既知の歴史的事故

- [[meeting-minutes]] 2025-10: import-order を ruff の lint がエラーにし続け、無関係 PR が全部ブロックされた → PR [#708](https://github.com/digitaldemocracy2030/kouchou-ai/issues/708) で **import-order チェックを無効化**してすべての既存違反を一括修正
- [[meeting-minutes]] 2025-09 / PR [#553](https://github.com/digitaldemocracy2030/kouchou-ai/issues/553): テストデータ汚染インシデント
- Devin がリント自動修正できないものを無限ループした事例も同時期（→ [[coding-agents]]）

## 現在の運用判断

- `analysis-core` の `hierarchical_clustering` は、PR [#829](https://github.com/digitaldemocracy2030/kouchou-ai/issues/829)（2026-05-19 merge）以降、既定では UMAP / KMeans に seed を渡さない。そのため、seed を固定していた頃にテストで出ていた `umap-learn` の `UserWarning`（`random_state` 固定で並列性が制限される旨。2026-05-17 時点では既知として許容していた）は、既定の設定では出ない。代わりに、同じ入力でも再実行するとクラスタ番号・境界・散布図の座標が変わる。結果をそろえて比べたい時は、CLI の設定 `hierarchical_clustering.random_seed`（LLM 直接グルーピングの散布図は `llm_grouping.random_seed`）で固定できる（PR [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254)、2026-11-25）。[[gotchas]] / [[seed-reproducibility-history]] / [[umap-seed-history]]より

## v5 移行期のテスト責務

2026-05-18 時点の計画では、9 月までに **v4 の既存機能が壊れていないことをテストで保証しつつ、発展性の高い v5 へ移行する** ことが重視されている。[[book-release-development-plan-2026-09]]より

したがって移行期のテストは、単に `main` が green かを見るだけでなく：

- v4 で守るべきユースケースを固定する
- v5 default path でもそのユースケースが壊れていないか確認する
- unit だけでなく integration / E2E を回帰検知帯として扱う

という責務を持つ。

## Updates

- 2026-12-29: `merge-gate` の節に、続けて merge した後の main の見方と、CI の環境のせいで落ちた例を足した
- 2026-12-29: 通しの E2E にかかる費用（0 円）と、見つけられないものを書いた
- 2026-12-29: 次を今の main に合わせた。workflow は 27 本。通しの E2E は HTML の書き出しと、書き出した HTML の表示も見る（[#1377](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1377)）。API のテストに `OPENAI_API_KEY` は必須でない（[#1053](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1053)）。必要な Node は 26 以上（[#1305](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1305)）。乱数シードは CLI の設定で固定できる（[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254)）。実 LLM の E2E のモデルは `gpt-5.6-luna`。本体の `docs/testing.md` は rye 前提でなくなった
- 2026-12-29: `static-site-builder` とその CI（`static-site-builder-build.yml`）は廃止された（[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)）。下の 12-24 の節は当時の記録。HTML 書き出しは、通しの E2E が管理画面での操作から表示までを確かめている。[[static-export-without-node-build-2026-12-29]]より
- 2026-12-28: 通しの E2E と、必須チェック `merge-gate` の節を足した（[#1367](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1367)）
- 2026-12-28: Playwright の件の結末。main の E2E Tests の定時実行は 11-08 から green に戻った（11-08〜11-12 の 5 回とも success。11-13 に 1 回落ちたが、Playwright は動いてテストの途中で落ちた別の失敗で、11-14 以降は続けて success。2026-12-31 に `gh run list` で確認）。この E2E Tests（dummy-server を相手にするもの）は main への push では走らず、schedule と pull_request だけなので、main での最初の確認は次の定時実行になる。push で走るのは、12-28 に入った `merge-gate` の通しの E2E の方。あわせて、この赤のあいだに CI が赤のまま待っていた PR は、テストを中身まで一度も走らせていない。赤い job を Re-run しても、その head の古い workflow（`ubuntu-latest` + Playwright 1.57.0）のまま走って同じく落ちるので、main を取り込む（update-branch で新しい commit を作る）必要がある。[#1183](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1183) は update-branch 後の CI で、PR が足した Jest のテストが初めて実行され、green を確かめてから merge した
- 2026-11-08: Playwright の件のその後。[#1185](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1185)（Playwright 1.64.1）が 11-07 に merge（main `0fb5a408`）され、11-07 の merge 以降の main の Client Tests は 26.04 で green。[#1184](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1184)（24.04 固定）は conflict して不要になり、11-08 に close
- 2026-11-07: GitHub の Actions と照合。workflow は 23 本（10-18 時点は 22 本）。`ubuntu-latest` が Ubuntu 26.04 に移り、Playwright 1.57.0 が Chromium を入れられないため、main の E2E Tests の定時実行は 10-31 から、Client Tests（viewer states）は 11-07 の push から落ちている。手当ては shingo-ohki の PR [#1184](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1184)（ランナーを 24.04 に固定）と [#1185](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1185)（Playwright 1.64.1 に更新）で、11-07 時点で未 merge。Open Questions の「E2E は CI 非実行」に、今は CI で回っていることを書き足した
- 2026-11-07（査読を受けて）: 「CI ワークフロー」節の本数に 23 本目の `infra-checks.yml` を、`client-jest.yml` が Jest だけでなく viewer states の Playwright も回すことを書き足した（上の「Client Tests（viewer states）が落ちている」の理由）
- 2026-10-21: main `b71e0b79` と照合し、API unit・analysis-core E2E・手元 smoke の実行前提（analysis-core の導入、必須キー、`sys.executable` で起動するようになった後の smoke の skip 条件）を訂正。`make test/api` は CI と同じ条件ではないことを明記し、既定の代替として並べるのをやめた。あわせて、UMAP の warning を許容するという「現在の運用判断」を、PR [#829](https://github.com/digitaldemocracy2030/kouchou-ai/issues/829) で seed を外した後の現状（warning は出ず、再実行で結果が揺れる）に訂正
- 2026-10-18: main `083593ba` と照合。Biome CI 導入済み（[#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963)）、workflow 22 本、analysis-core は rye ではなく素の pytest、に訂正
- 2026-10-09: Biome が hook / CI のどこでも強制されておらず main の全体 lint が落ちている事実と、その由来を [[biome-lint-main-drift-2026-10-09]] に記録
- 2026-05-17: UMAP の `random_state` 由来 warning は既知で、現時点では許容する判断を追記
- 2026-05-17: 初回作成
- 2026-05-18: v5 移行期における「v4 回帰保証」のテスト責務を追記
- 2026-05-23: API の `report_launcher` が `analysis_core` を subprocess で起動する継ぎ目を、mock ではなく実 subprocess で踏む手元 smoke test (`tests/manual/report_launcher_subprocess_smoke.py`) を追加
- 2026-05-23: `launch_report_generation()` から通常フロー全体を踏む manual smoke を追加し、その実行で workflow plugin が `--input-dir` / `--output-dir` を legacy step に渡していなかったバグを発見・修正

## Updates — 2026-10-05 検証結果の保証範囲を分ける

9月9日の[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)の記録をもとに、テスト結果の読み方を整理した。今回のコード再検証ではない。[[three-issues-progress-2026-09-09]] / [[next-three-issues-progress-2026-09-09]]より。

- Server ActionからAPIへの通信はブラウザのpage.routeでは捕捉できないため、HTTP dummyで失敗応答・切断を作る。画面側の復帰動作の確認と、実プロバイダーの認証・接続確認は区別する。
- fixtureによるブラウザ試験は操作と値の受け渡し、実routerと一時ファイルの統合試験は保存・再取得を担う。設定画面では他項目の保持、不正値の拒否、取得失敗時に既定値で上書きしないことも確認する。
- Jest成功だけでは型検査成功を保証しない。[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)ではChakra Textのlabel属性がビルド時に失敗し、asChildとnative labelで修正した。CI成功・自動レビュー完了・実サービス接続成功・ブラウザエラー不存在も、それぞれ別の確認結果として報告する。

当時の Open Questions にあった「E2EはCI非実行」（2026-11-07 に除去）は、ブラウザE2E全般の現在の説明としては使わない。9月9日の[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)では全体86件、[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)では81件のブラウザE2EがCIで成功している。実LLMを使うanalysis-core E2Eとは対象を区別する。

- 2026-11-07: Open Questions から除去 — 「E2E は CI 非実行のため、回帰検知はローカル運用次第。ステージング環境ベースの代替戦略の合意は未確認」。E2EはPRとscheduleでCI実行するworkflowがある。「CI非実行」という前提は解消。ステージングでの代替保証は主張しない。（根拠: kouchou-ai upstream/main@085366779（2026-10-29） .github/workflows/e2e-tests.yml:4）。
- 2026-11-07: Open Questions から除去 — 「Biome の CI ゲーティングは PR [#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963) で導入済み（2026-10-09 時点の「無い」は解消）」。[#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963)で導入済みと問い自体に回答が残っている。（根拠: 0f2ebe6:wiki/concepts/testing.md:88（既存 Updates）；kouchou-ai 2b0079a1d）。

## Updates — 2026-11-24 ミューテーションテストで「確かめていない振る舞い」を探す

行カバレッジでは「実行はされたが結果を誰も確かめていない」行が見えない。analysis-core の 4 モジュールに mutmut をかけたところ、テストが気づいた割合は 76% で、穴は部品同士のつなぎ目に集まっていた（部品のテストが自分で正しい値を渡しているので、呼び出し側の渡し方がずれても気づけない）。見つかった 3 件は PR [#1220](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1220) でテストを足した。[[mutation-testing-trial-2026-11-24]]より。

- mutmut 3 をこの analysis-core のテスト一式で使う時は `process_isolation = "forkserver"` にする。既定の fork 方式では生存した変異が timeout と誤判定され、テストが気づいた割合が見かけ上 98% に膨らむ
- 生存した変異には実害の無いもの（ヘッダ名の大小文字、ログ文言、本番経路では同じ値に揃う二重の守りの片側など）が多く混じる。件数ではなく、1 件ずつ「本番経路で振る舞いが変わるか」を見て選ぶ
- テスト一式が重い（素で約 2 分）ので、常設するなら全体ではなく PR で変わったファイルだけを対象にする
- 対象を `core/orchestration.py` と `steps/hierarchical_aggregation.py` に広げると kill 率は 71.5%。管理画面の再集約（`--only`）、管理画面が作る config の検証、期限切れロック、結果 JSON のクラスタ ID・元コメントなど、管理画面と公開ビューアに直接響く穴が残っていた。[[mutation-testing-orchestration-aggregation-2026-11-24]]より
- 2026-12-25: LLM 直接グルーピングと意見分類など 8 ファイルにもかけた。偽の LLM が受け取った引数を確かめていないと、モデルや接続先の渡し忘れに気づけない。偽の LLM では応答だけでなく要求の中身も確かめる（[#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321)）。[[mutation-testing-llm-grouping-classification-2026-12-25]]より
- 2026-12-25: API・管理画面・公開ビューアにもかけた。気づけた割合は API 51.5%、管理画面 39.9%、公開ビューア 43% 以上で、穴は認証、画面から API へ渡す値、失敗時の表示に多かった。塞ぐテストは [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326)・[#1327](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1327)・[#1328](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1328)（merge 済み）。[[mutation-testing-api-admin-viewer-2026-12-25]]より

## Updates — 2026-11-24 判定ロジックを Lean で証明し、差分テストでコードとつなぐ

外部 API を呼ばない判定ロジック（依存解決、再実行の判定、クラスタの木の組み立て）を Lean に写して性質を証明した。証明はモデルについてしか言えないので、同じ乱数入力を本物の Python とモデルの両方に流す差分テストと組で使う。前提を定理として書き出した時点で、コードが前提を満たしていない箇所が見つかった（意見分類などを無効に戻すと古い結果が残る、spec が依存順だという前提が未検査）。[[lean-verification-trial-2026-11-24]]より。

- 証明の対象は、乱数・LLM・ファイル入出力の絡まない純粋な関数に絞る
- 「スキップしても結果は変わらない」には「工程が実際に読む設定キー ⊆ 再実行の判定キー」が要る。spec の `dependencies.params` を足し引きする時はこの対応を見る

## Updates — 2026-11-27 docker なしで Python テストを回す、mock の形に注意する

**docker なしで回す**（Makefile は `docker compose run` 前提）
- analysis-core：`cd packages/analysis-core && uv venv --python 3.12 .venv-test && source .venv-test/bin/activate && uv pip install -e ".[clustering]" pytest ruff`。`[clustering]` を入れないと、`hierarchical_clustering` に触れるテストが「optional 'clustering' dependencies」の `RuntimeError` で落ちる。これは環境の問題で、コードの不具合ではない
- api の単体テスト（例 `tests/services/test_llm.py`）だけを、api 全体の依存を入れずに回すなら `--noconftest -p no:cacheprovider` を付ける（`conftest.py` が fastapi を import するため）
- ruff の設定（`line-length=120`）はパッケージごとの `pyproject.toml` にあるので、`ruff check` / `ruff format --diff` はパッケージのディレクトリの中で実行する
- 回帰テストが修正前のコードで落ちることを確かめる時は、直したファイルを退避し、`git checkout origin/main -- <file>` で戻して実行してから、退避したファイルを戻す（共有 clone で `git stash` を使わない）

**緑でも実 SDK の経路が壊れていることがある**
- provider / SDK を呼ぶコードのテストが、実際の SDK が返さない形で応答を mock していることがある。2026-10-16 のレビューでは、Gemini の埋め込みが毎回例外を出す状態なのにテストは全部通っていた（`embed_content` を SDK が返さない dict で mock していた。修正 PR [#1015](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1015)、[[source-review-findings-2026-10-16]]）
- mock を信じる前に、lock で固定された版の SDK を入れて実際の戻り値の型を確かめる。mock は `MagicMock` でなく `types.SimpleNamespace` で実物の形に合わせる（`MagicMock` は存在しない属性も作ってしまい、確かめたい分岐を隠す）
- SDK の中で例外になる経路（OpenAI・Azure の `beta.chat.completions.parse` がスキーマ違反を `ValidationError` で弾き usage が取れない、など）は、`parse` を差し替えると原理的に検出できない。本物の `OpenAI` / `AzureOpenAI` クライアントに `httpx.MockTransport` で HTTP 応答を返すテストなら SDK の実挙動を通せる（[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128) → PR [#1154](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1154)）。api と analysis-core では lock の SDK 版が違うので両方で回す

## Updates — 2026-12-22 秘密の値がブラウザ用の JS に入らないことを確かめる（PR [#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309)）

- **ビルドの出力を検索する**。コードを grep して「クライアントのコードは読んでいない」と言うだけでは、Next.js が `NEXT_PUBLIC_*` をどこに埋め込むかまでは分からない。環境変数に目印の値（例: `LEGACYMARK7731`）を入れて `next build` し、`.next/static`（ブラウザに配る JS）を検索する。`.next/server` に入るのはサーバー側なので問題ない
- **検査が漏れを捉えられるかを、変更前の main で確かめる**。#1309 では、変更前の main で目印が 3 ファイルに出て、変更後は 0 だった。変更後の 0 だけでは、検索の仕方が間違っていても 0 になる
- **どこで読むかの規則は、単体テストでも固定する**。ビルドは CI で毎回やらないので、「環境変数を読むのは 1 つの関数だけ」「その関数を import するのは `"use server"`・`route.ts`・サーバー専用のファイルだけ」をソースを走査するテストにした（`apps/admin/app/utils/__tests__/serverEnvConfig.test.ts`）。走査の正規表現は、`process.env["X"]`・分割代入・相対パスの import も拾うようにする（CodeRabbit の指摘）
- **Server Action で投げた例外のメッセージは、本番では伏せられる**。メッセージの文言で利用者向けの案内を変えていた処理（スプレッドシート取り込みの `handleApiError`）を Server Action に移す時は、失敗を `{ ok: false, message }` の値で返し、言い換えはクライアント側に残す
- **ブラウザの呼び出しを Server Action に移すと、e2e の `page.route` で応答を差し替えられなくなる**（上の 2026-10-05 の項と同じ理由）。ダミーサーバ（`utils/dummy-server`）に E2E 専用の経路を足し、受け取った本文をテストから取り直して確かめる。dev サーバーは初回の呼び出しで経路をコンパイルするので、その直後の確認は待ち時間を延ばす（#1309 では 5 秒で落ち、30 秒で通った）
- 手元で admin の e2e を並列に回すと、毎回違うテストが 1〜2 件落ちた。落ちたものだけ回し直すと通り、CI と同じ 1 ワーカーでは全部通る。並列で落ちたものは、直列で回し直してから原因を疑う

## Updates — 2026-12-24 static-site-builder は PR の CI で検査されない

- `apps/static-site-builder` をビルド・型検査する PR の CI は無く、main への push 後のデプロイで初めてビルドされる。[#1300](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1300)（archiver 7→8）は CI がすべて緑でも、`import archiver from "archiver"` が型検査で落ちる（v8 は `ZipArchive` などの名前付き export だけ）
- このアプリの依存を上げる PR は、手元で `cd apps/static-site-builder && npx tsc --noEmit` を実行してから判断する
- 同日、[#1300](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1300) で `static-site-builder-build.yml` を足し、依存かこのアプリが変わる PR では Dockerfile と同じ `tsc` が走るようになった。上の「手元で確認する」は、この workflow が動かない場合の予備
- lock を手元で作り直すと、公開直後の版が入ることがある（Dependabot の cooldown 3 日は手元の `pnpm install` に効かない）。[#1300](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1300) では公開から 1 日未満の版が混ざり、元の PR の版に戻した。作り直した後は、増えた版の公開日を `npm view <package> time` で確かめる
- admin と public-viewer の Jest を同時に走らせると、負荷で admin がタイムアウトすることがある。落ちたら、片方だけで回し直して切り分ける

## Updates — 2026-11-26 手元の検証で別の版・別のパッケージを拾わない

[[pr-conflict-resolution-2026-11-26]]で 3 本の PR に main をマージし、手元で検証した時に踏んだこと。

- **フロントエンドは `packageManager` の版の pnpm と、`engines` を満たす Node で回す**。本体の `package.json` は `pnpm@9.15.4`、engines は `node >=26.0.0`（[#1305](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1305)、2026-12-21 merge。それまでは `>=22`）。手元の既定が Node 20 / pnpm 7 だと、`pnpm install --frozen-lockfile` が lockfile の形式違い（`ERR_PNPM_LOCKFILE_BREAKING_CHANGE`）で失敗する。nvm なら、engines を満たす Node の bin を PATH の先頭に置く（11-26 当時は Node 24 で pnpm 9.15.4 が使えた）
- **`npx biome` / `npx jest` ではなく `pnpm exec` を使う**。依存の install が失敗した状態で `npx biome check` を実行すると、npm から無関係な `biome` パッケージ（環境変数を管理する別のツール。Biome 本体は `@biomejs/biome`）を取ってきて実行してしまう。この時は空の `~/.biome` フォルダを作っただけで済んだが、install の失敗に気づかないまま「lint が通った」と読み違える。`pnpm exec` ならプロジェクトに入っている版しか使わない
- **api のテストを `uv run` で回す時は、openai の版を `requirements-dev.lock` に合わせる**。`apps/api/uv.lock` は gitignore されていて、`uv run` がその場で最新の openai（11-26 時点で 3.60.0）を解決する。CI は `requirements-dev.lock` の `openai==1.77.0`。版が違うと、`/admin/environment/verify` で残高不足（insufficient_quota）をレート制限と分類するテストが 1 件落ちる（例外のメッセージの形が変わるため）。`uv run --with "$(grep -i '^openai==' requirements-dev.lock)" --with pytest --with pytest-asyncio --with-editable ../../packages/analysis-core python -m pytest tests` で、CI と同じ 600 件が通った
- **analysis-core を editable で入れた venv を別の worktree で使うと、入れた元の worktree のコードをテストする**。テストは通っても、見ているのは違うコード。`PYTHONPATH=<いまの worktree>/packages/analysis-core/src` を付けるか、worktree ごとに venv を作る。`python -c "import analysis_core; print(analysis_core.__file__)"` で、どちらを読んでいるか分かる（2026-12-31 追記）

## Updates — 2026-12-26 Jest で見えない表示の崩れと、コンテナに渡る値の確かめ方

- **狭い画面の崩れは Jest では見つからない**。jsdom は要素の幅を計算しない。公開レポートの数値フィルターは、幅 375px で入力欄の文字の幅が 3px しか残らず、「50」が「0」のように見えていたが、値は正しく効いていたのでテストは通っていた（[#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337)）。フォームを変えたら、実ブラウザで幅 320px と 375px、並びが切り替わる境目の前後（767px と 768px）を見る。
- **変更前後を同じ条件で比べる**。変更前のコンポーネントを別名で置き、両方を出す一時ページを `app/dev/` に作ると、レポートのデータも API も要らない。入力欄の `clientWidth` から左右の余白を引いた値が、文字を表示できる幅になる。一時ページと、`next dev` が作る `AGENTS.md`・`next-env.d.ts` の変更は commit に入れない。
- **`next dev` のページを Playwright で開く時は `waitUntil: "domcontentloaded"` にし、見たい要素を待つ**。既定の `load` では、ページは 200 を返しているのに 30 秒でタイムアウトした（原因は調べていない）。
- **Docker Compose の環境変数は、本物のイメージをビルドしなくても確かめられる**。`api` のイメージを `python:3.13-slim` に、コマンドを環境変数の表示に差し替える設定ファイルを重ねる（`build`・`ports`・`volumes` は `!reset` で外す）。[#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322) では、ダミーのキーで `op run` あり・付け忘れ・従来どおりの 3 通りを確かめた。分かるのは値の受け渡しまでで、アプリがその値で動くことは別に確かめる。

## Updates — 2026-12-29 古い版で作ったレポートを、いまの main で動かして確かめる

古いレポートとの互換は、手で組んだ設定のテストだけでは本物の形とずれることがある。[#1372](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1372) では、当時の版で実際にレポートを作り、いまの API から複製して確かめた（[[merged-pr-audit-2026-12-28]]）。

- **当時の版を別の worktree に出し、当時の処理で作る**。v2.1.0 なら `server/broadlistening/pipeline` で `python hierarchical_main.py configs/<名前>.json --skip-interaction --without-html`。pandas が要る（いまの環境には入っていないので、`uv pip install --target <一時フォルダ>` で入れて `PYTHONPATH` に足す）。provider を `openai` にし、`OPENAI_BASE_URL` をローカル LLM に向けると、OpenAI のキー無しで動く。埋め込みは `is_embedded_at_local: true`
- **成果物を新しい側の `apps/api/broadlistening/pipeline/` の `inputs`・`configs`・`outputs` に置き、`apps/api/data/report_status.json` に登録して API を起動する**。設定ファイルがある場合と無い場合（結果の JSON に埋め込まれた設定から作る）で経路が違うので、両方を試す
- **修正前の commit でも同じことをする**。修正前に止まることを見て、はじめて直ったと言える
- **「抽出を再利用するはず」の複製がやり直しになったら、`hierarchical_status.json` の `plan` の `reason` を見る**。設定にプロンプトが書かれていないと、既定のプロンプトが版で変わった分だけ「変更あり」になる。管理画面から作ったレポートは、設定にプロンプトが入っているので当たらない
- **テストの出力を `| tail` に渡すと、失敗しても `set -e` で止まらない**。[#1372](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1372) では、これで落ちたテストのまま push した。`set -o pipefail` を付けるか、終了コードを別に見る

## Updates — 2026-12-29 通しの E2E を手元の確認に使う時の注意

[#1376](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1376)（編集した内容が公開画面に数分出ない不具合の修正）を、修正の有無で比べて確かめた時に分かったこと。

- **通しの E2E は「調査概要を直した直後に開かれても、集計が終われば反映される」も見る**。意見グループ名の編集は同じ完了処理を通るので、手元の画面で確かめ、E2E には足していない
- **毎回まっさらな状態から始める**。`test/e2e/scripts/fullstack.sh` は最初にボリュームを消す。`KEEP=1` で残した環境にテスト全体をもう一度流すと、前のレポートが残っていて、狙いと別の段で落ちる
- **コンテナの中の API のコードを直すと、手元のファイルも変わる**。`compose.yaml` は `apps/api` をコンテナの `/app` にマウントしていて、通しの E2E でも同じ。修正を外して比べる時は worktree で行い、終わったら `git status` を見て戻す
- **使った worktree は、`git worktree remove` だけでは消しきれないことがある**。コンテナが root で書いたキャッシュや分析の記録が `apps/api` に残り、権限のエラーになる。管理者権限で消す
- **比べる時は、直らない側にも時間の上限を決める**。修正ありは約 6 秒で反映されたので、修正なしは 90 秒で打ち切った。この測り方で言えるのは「90 秒では反映されない」までで、何分残るかは別に測る（調査概要では約 5 分 20 秒だった）
- **merge の直前に、今の main と合わせて衝突をもう一度見る**。[#1376](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1376) は CI が通った後に、同じ E2E のファイルの同じ場所に段を足した [#1377](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1377) が先に入り、merge が止まった。両方の段を残し、集計をやり直す段を後に置いた

## Updates — 2026-12-29 設定が処理まで届くかは、起動経路を通して確かめる

文書に書いてある `extraction.timeout_seconds` が、CLI の実行では黙って無視されていた（[#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380) で修正）。テストはあったが、プラグインを直接呼んでいたので、起動からプラグインまでの渡し漏れに気づけなかった。[[remaining-five-issues-design-2026-12-28]]より

- **設定のテストは起動経路から通す**。`from_config`（CLI）と `from_dict`、通常と LLM グルーピングの組み合わせで動かし、処理が受け取った値を見る。値は既定値と違うものにする（同じだと、届いていなくても通る）
- **項目の一覧は spec から取る**。`test_extraction_config_delivery.py` は、spec にある抽出の設定がすべて届くかを見る。項目を足して、テストに値を足さないと落ちる。抽出以外の工程には、まだ同じテストが無い
- **省略できる設定は workflow の項目に足さない**。`${config.…}` は、キーが無いとエラーになる。`PipelineOrchestrator` に最小の設定を直接渡す使い方が止まるので、プラグインの中で `inputs.config` から読む（`random_seed` と同じ）
- **結果ファイルからの復元も確かめる**。設定ファイルが無いレポートを Web で編集・複製すると、API は結果ファイルに埋め込まれた設定から組み立て直す。引き継ぐ項目は `apps/api/src/services/analysis_config.py` の `carry_over_embedded_fields` に 1 つずつ書いてあり、書き忘れた項目は黙って消える。`sample_seed` は、消えると「無作為に選んだ○件」が「先頭○件」という誤った説明に変わるところだった（[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394) で対応）。`test_extraction_config_delivery.py` は analysis-core だけを見るので、この漏れには気づけない。CLI 専用の設定でも、API 側のテストを足す
- **`core` から `prompts` を先頭で import しない**。`prompts` → `steps` → `core` と戻り、循環 import で起動できなくなる。関数の中で import する（[#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381) で踏んだ）

## Updates — 2026-12-29 Makefile の失敗時の動きを、docker を偽物に替えて確かめる

`make azure-build` がビルドの失敗で止まるようになったこと（[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)）を、実際のビルドも Azure への操作もせずに確かめた方法。PR の CI は Makefile のこの部分を動かさないので、手元で見る。

- **`docker` という名前の小さなスクリプトを `PATH` の先頭に置く**。受け取った引数をファイルに書き、環境変数で指定したイメージの時だけ失敗を返す。Makefile と試験用の `.env` だけを、試すたびに新しい一時フォルダに置いて `make` を動かす
- **変更前の Makefile でも同じ組み合わせを動かす**。`.env` の変更あり・なしと、失敗させるイメージを掛け合わせ、終了コード、ビルドを呼んだ回数、`.env` のハッシュが保存されたかを比べた。変更前は `make azure-build` がどの失敗でも終了コード 0 だった
- **引数の記録から、ビルドに渡る値も見られる**。`.env` に書いた公開先のパスと測定 ID が、API のビルドに渡ることをこれで確かめた
- **確かめられるのは Makefile の流れまで**。イメージが本当に作れるか、Azure で動くかは別に見る
- **シェルで失敗が消える形**：`A; B` は A が失敗しても B に進む。`A && B; C` も、A が失敗した後に C が動き、C の結果が全体の結果になる。複数のコマンドに展開される make の変数を `&&` の後に置く時は、`{ …; }` で囲む

## Updates — 2026-12-29 ビルド時に埋め込まれた値は、設定でなくビルドの出力から読む

[#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390) で、書き出す HTML に画像の URL を入れる時、公開先のパスが必要になった。このパスは画面をビルドする時に埋め込まれるので、実行時の環境変数から読むと、設定だけを変えてビルドし直していない時にずれる。

- **ビルドの出力にある値から求める**。この PR では、HTML のアイコンの指定（`/reports/meta/icon.png` など）からパスを取り出した
- **本物の出力を使うテストを 1 つ置く**。取り出し方は画面の作りに依存するので、手で書いた HTML のテストだけでは、画面が変わって読めなくなっても気づけない。shell の E2E（`test/e2e/tests/client-static/shell/metadata.spec.ts`）が、実際にビルドした画面で確かめている
- **JavaScript を切って確かめる**。クローラー向けの指定は、ブラウザで普通に開くと、後から JavaScript が足したものと区別できない。Playwright なら `javaScriptEnabled: false` で最初の HTML だけを見られる

## Updates — 2026-12-29 起動時の失敗と回復を、本物の起動処理で確かめる

[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)（main 済み）で、API が起動時に保存先を読めない場合を確かめた時のやり方。

- **`with TestClient(main.app)` で起動処理を通す**。`with` を付けないと起動処理が走らない。保存先は、メモリ上の偽の Blob（`tests/services/test_storage_restore.py`）につなぐ
- **応答と、保存先の中身の両方を見る**。503 が返ることに加え、保存先が 1 バイトも変わっていないこと、障害を解いた後に再起動なしで戻ることまでを 1 つのテストで通す
- **守りたいテストが変更前のコードで落ちるか、変えたくない動きのテストが変更前でも通るかを、分けて数える**
- **「全部の API が対象」は、API の一覧から確かめる**。`main.app.openapi()["paths"]` を回して、レポートを扱う経路がすべて 503 になるかを見る。後から足した API の漏れにも気づける。対象が 0 件でも通ってしまわないよう、件数の下限も確かめる
- **API のテスト用の環境変数を、管理画面のテストに渡さない**。同じシェルで `export ADMIN_API_KEY=dummy` をしてから admin の `jest` を回すと、鍵の期待値（`test-api-key`）が合わず 7 件落ちた。鍵を外せば通る。API のテストでは `ADMIN_API_KEY=dummy … pytest` のように、そのコマンドだけに付ける

## Updates — 2026-12-29 Makefile の Azure 手順を、Azure につながずに確かめる（PR [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)、main 済み）

- **引数だけを見るテストでは、ビルドの中の失敗は見つからない**。admin の Jest（`azureDeployEnv.test.ts`）は docker を身代わりにして引数を記録する。鍵を渡さないことや、確認で止まることは見られるが、Dockerfile がコピーするファイルの不足は分からない。[#1369](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1369) が約 11 か月残ったのは、この手順のビルドを動かす CI が無かったため
- **`scripts/check_azure_make_build.sh azure-build`（または `azure-fix-admin`）** は、`build` だけを本物の Docker に渡し、push と `az` は身代わりにする。認証は要らない。ダミーの `.env` を作るので、`.env` がある場所では止まる。別の worktree で動かす
- **CI は、関係するファイル（Makefile・Dockerfile・`.dockerignore` など）が変わった PR だけで動く**。アプリのコードや lockfile だけの変更では動かない
- arm64 の手元で buildx が無いと、`--platform linux/amd64` のビルドが失敗する。`--platform` を外す docker の身代わりを PATH の先頭に置けば手順は確かめられるが、amd64 の結果は CI で見る
- **CI に検査を足したら、直した不具合をわざと戻し、落ちることを確かめる**。通ることだけでは、検査が効いているか分からない

## Updates — 2026-12-29 LLM の送り直しのテストと、Python のテスト以外で落ちる CI（PR [#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415)、未 merge）

**送り直しのテスト**
- **回数だけでなく、誰が送り直したかを見る**。SDK と本体の共通処理（`rate_limit.py`）の両方が 429 を送り直せる。SDK 側の再試行を止める行を消しても、送信回数と待ちの回数だけを見るテストは通った。`time.sleep` を差し替え、`sys._getframe(1).f_globals["__name__"]` で待ったモジュールの名前を記録すると見分けられる
- **送り直しの上限時間をテストでは短くする**（`RATE_LIMIT_MAX_WAIT_SECONDS` を 3 秒など）。既定の 900 秒のままだと、壊れた時に失敗せず止まったように見える
- **「途中切れ → 送り直し → 別の失敗」の組み合わせで token 数を確かめる**。途中切れの後に API エラーや拒否が来ると、それまでの課金済みの token が集計から抜けていた。成功と、同じ失敗の繰り返しだけを見ていたテストでは見つからず、自動レビューの指摘で分かった

**Python のテストと ruff は通るのに落ちた CI**
- **docs のビルド**：README は `docs/repo-readmes/` に写されてからビルドされる。その時に直されるのは、`scripts/docs_hooks.py` の `LINK_TRANSFORMS` に登録したリンクだけで、文字列の完全一致で探す。新しいページへのリンクや、登録済みのページに `#見出し` を付けたリンクは直されず、strict で落ちる。登録を足すか、見出しなしでリンクして節の名前を文で書く。手元では `uv pip install -r docs/requirements.txt` した環境で `mkdocs build --strict -d <repo の外>` を回せば分かる
- **docs に写す README を増やした時**：`scripts/docs_hooks.py` の `FILE_MAPPINGS` に足したら、`.github/workflows/docs.yml` の `paths` にも、push と pull_request の両方に同じファイルを足す。忘れると `scripts/check_docs_workflow_paths.py` で落ちる。手元の `mkdocs build --strict` だけでは分からない（[#1198](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1198) で落ちた。2026-12-31 追記）
- **CodeQL の `py/clear-text-logging-sensitive-data`** は、値の中身でなく変数名にも反応する。固定の案内文を入れた定数 `BILLING_HINT` をログに出しただけで警告になった。直す前に、警告の行だけでなく列（`gh api repos/<owner>/<repo>/code-scanning/alerts/<n>` の `start_column`）で、どの式かを確かめる。行だけを見て API キーのログだと思い込み、1 回むだに直した

## Updates — 2026-12-29 設定の名前を変える時は、前回の結果との比較まで旧名で確かめる

`hidden_properties` を `hide_original_comments_where` に変えた時（[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1347)、2026-12-27 merge）に分かったこと。設定ファイルを読む所だけで旧名を直しても足りない。

- **旧名が入ってくる場所は 5 つある**。CLI の設定ファイル、`PipelineOrchestrator` に直接渡す設定、集計プラグインと集計の工程の直接呼び出し、前回の実行記録、結果ファイルに埋め込まれた設定。analysis-core では `config.py` の `rename_old_aggregation_options` を各入口で呼ぶ。API が埋め込みの設定から引き継ぐ項目（`apps/api/src/services/analysis_config.py`）と、公開用に項目を外す処理（`public_result.py`）は、新旧両方の名前を見る
- **前回の記録も直してから比べる**。直さないと、名前が変わっただけで「設定が変わった」と判定され、集計をやり直す
- **新旧の両方に違う内容が書かれていたら、始める前に止める**。どちらかを黙って採ると、隠すはずの本文が公開されうる
- **実際の CLI で確かめる**。変更前の版で旧名のレポートを作り、新しい版で開く。旧名のままでも新名に書き換えても集計をやり直さず、条件の値を変えた時だけやり直せばよい
- 新しい名前は、公開済みの古い版ではエラーになる。`hide_original_comments_where` は PyPI の analysis-core 0.4.0（2026-12-29 時点の最新）では使えない。旧名をなくす予定は決めていない

## Updates — 2026-12-29 analysis-core の全体テストを並列で回す

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 pytest -n 7 --dist worksteal
```

- `pytest-xdist` が要る。1123 件が、機械が空いていれば約 37 秒、混んでいると約 100 秒だった（2026-12-27、開発用の 1 台での値）。`-n` は CPU の数に合わせる
- スレッド数を 1 にしないと、並列に動くテストがそれぞれ計算用のスレッドを増やして CPU を取り合い、時間切れになった
- 時間切れで出力が空でも、確認の書き方によっては気づかず通ったように見える。[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1347) では、結果が空のまま push し、PR 本文に通過件数を書いてしまった（回し直して 1123 件の通過を確認した）。`N passed` の行を見てから件数を書く

## Updates — 2026-12-31 確認用のサーバーは、`fetch` が拒む番号のポートで動かさない

- 手元の偽の API を 4190 番で起動すると、`curl` では応答するのに、公開ビューアは `TypeError: fetch failed` で 500 になる。4190 番は、fetch の仕様が接続を禁じているポートの 1 つ。Node の `fetch` では、`error.cause` に `bad port` と出る（2026-12-25 に踏み、2026-12-31 に Node で確かめた）
- `fetch failed` だけでは、サーバーが落ちている時と見分けがつかない。`error.cause` を見るか、別の番号（この時は 8190 番）に変えて試す。禁じられている番号は [fetch の仕様の一覧](https://fetch.spec.whatwg.org/#port-blocking)にある

## Updates — 2026-12-31 公開ビューアの表示を変えたら、画面テストも手元で回す

散布図の下に 1 行の説明を足した [#1366](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1366) は、単体テストとブラウザでの目視は通ったのに、CI の画面テスト（viewer states）で落ちた。

- **原因**：説明を図の枠の中に置いたので、図がその分だけ縮んだ。スマホ幅で正方形のはずの図の高さが、44px 足りなくなっていた。jsdom は寸法を計算せず、目視でも気づかなかった
- **直し方**：図のまわりに足すものは、`ScatterChart` の枠の中でなく、外側の `Chart.tsx` に置く
- **手元での回し方**：`test/e2e` で `CI=1 pnpm exec playwright test -c playwright.viewer-states.config.ts`。API は要らない。`next dev` が作るファイルは commit に入れない
- スマホ幅は、最初はリスト表示になる。散布図を確かめる時は、表示を切り替えてから見る

## Updates — 2027-01-02 LLM の応答の欠落を、偽の LLM サーバーで起こして画面まで確かめる

- CLI の接続先を手元の偽のサーバーに向けると、外部の AI を呼ばずに、抽出から公開ビューアの表示まで通せる。応答を一部抜けば、欠落も起こせる。手順と注意は [[llm-grouping-unassigned-view-check-2027-01-01]]
