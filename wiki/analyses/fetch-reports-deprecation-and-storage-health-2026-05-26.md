---
title: "fetch_reports 廃止とストレージ健全性確認 2026-05-26"
type: analysis
summary: "`fetch_reports.py` はストレージ機能が無かった時期の移行用バックアップとしては理解できるが、2026-05-26 時点の current main では Azure Blob sync/download が本線になっており、deploy 前バックアップの常設手段として残すより storage health check へ置き換える方が筋がよい"
sources:
  - source-code.md
  - github-dev-docs.md
---

## 問い

`tools/scripts/fetch_reports.py` は、現在でも Azure deploy 前の常設バックアップ手段として必要か。それとも、外部ストレージ同期が main line として機能しているなら、migration 由来の一時措置として退役させ、代わりに **storage health check** を用意すべきか。[[source-code]]より

## 結論

2026-05-26 時点の `origin/main@e5ed74380b6a18bb3d1e7d5f6408c7f4b3b55381` を見る限り、後者の理解が妥当である。`fetch_reports.py` は「サーバをアップデートしたらローカルファイルが消える」時代の回収策としては理解できるが、current main では `ReportSyncService` と `initialize_from_storage()` が **inputs / configs / outputs / status を Azure Blob と同期する本線** になっている。にもかかわらず deploy workflow だけが旧来の「API から public reports を引き剥がしてローカルへ退避する」発想に留まっており、非公開機能追加後に契約破綻を起こしている。したがって、`fetch_reports.py` を deploy 前バックアップの常設手段として直すより、**migration / 緊急救済専用へ降格** し、代わりに「storage が正しく読める・書ける」ことを軽く確認する health check を用意する方が筋がよい。[[source-code]]より [[github-dev-docs]]より

## Findings

### deploy workflow では今も `fetch_reports.py` が deploy 前バックアップとして呼ばれている

`.github/workflows/azure-deploy.yml` では、`Azure環境のデプロイ` step の冒頭で `python3 tools/scripts/fetch_reports.py --api-url https://$API_DOMAIN` を実行してから image build に進んでいる。つまり current deploy は、いまなお「まず既存 API からレポートを吸い出して守る」前提で組まれている。[[source-code]]より

### しかし `fetch_reports.py` は public API contract に依存しており、private/unlisted を救えない

`tools/scripts/fetch_reports.py` は `PUBLIC_API_KEY` を使って `GET /reports` と `GET /reports/{slug}` を叩く。一方 `apps/api/src/routers/report.py` の `/reports` は `report.is_publicly_visible` な `READY` レポートしか返さず、private report は `404` にする。したがって、この script は current contract 上、public に見える report しか回収できず、non-public backup 手段としては壊れている。[[source-code]]より

### current main の本線は API scrape ではなく storage sync / download である

`apps/api/src/services/report_sync.py` には `sync_report_files_to_storage()` `sync_input_file_to_storage()` `sync_config_file_to_storage()` `sync_status_file_to_storage()` があり、生成後の成果物を `outputs/` `inputs/` `configs/` `status/` として外部ストレージへ同期する。さらに `initialize_from_storage()` は起動時に status / reports / configs / inputs をストレージから戻す。これは設計上、「API から scrape し直す」のではなく「ストレージが canonical backing store である」ことを意味する。[[source-code]]より

### 生成後同期の call site も current 本線に乗っている

`apps/api/src/services/report_launcher.py` では process 完了後に `ReportSyncService` を使って report / input / config / status を storage に同期している。したがって、少なくとも code path 上は「レポート生成が成功したなら、成果物は storage に載る」前提で動いている。`fetch_reports.py` はこの本線に乗らない別系統の救済策である。[[source-code]]より

### 既に storage 接続確認用の補助 script は存在するが、deploy health check にはなっていない

`apps/api/scripts/test_storage.py` は `get_storage_service()` で storage を初期化し、テストファイルを upload できるか確認する script である。これは current deploy workflow にはまだ組み込まれておらず、また「status / outputs が実際に読み戻せるか」までは見ていないが、少なくとも **storage health check へ寄せる入口** は既に repo 内にある。[[source-code]]より

## 判断

したがって、`#629` の対処を「限定公開・非公開も含めて `fetch_reports.py` を強化する」とだけ考えるのは半分正しく、半分ずれている。短期には issue を止血するため script 修正があり得るが、長期の正しい構えは、`fetch_reports.py` を **migration 時だけ使う非常手段** と位置づけ直し、通常の deploy safety は

- storage へ write できる
- storage から status / reports を read できる
- 必要なら private/unlisted report も canonical storage 側には存在する

ことを軽く検証する health check に移すことである。つまり論点の本体は「backup script が visibility を見落としている」だけでなく、**canonical store を API scrape と Blob storage のどちらに置くのかの整理不足** にある。current code では後者が既に本線なので、workflow もそれに揃えるべきである。[[source-code]]より

## Open Questions

- storage health check の導入は完了。status / report artifact の read-back と判断理由の docs は [#871](https://github.com/digitaldemocracy2030/kouchou-ai/issues/871) の残件として [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) に分離された。[#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) の目的は「更新・再起動でレポートの一覧を失わない」に書き直され、API 側の [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)（2026-12-29 時点で未 merge）で直す。[[report-status-overwrite-risk-2026-12-29]]
- storage を canonical と言い切るなら、deploy 前 backup の発想そのものを docs から外し、「起動時 restore が通ること」を保証対象に切り替えるべきか

## Updates

- 2026-05-26: 初版作成。`fetch_reports.py` の歴史的位置づけを migration 手段として読み直し、current `ReportSyncService` / `initialize_from_storage()` 本線とのズレを整理
- 2026-05-26: GitHub 上で旧 issue `#629` を close し、論点を `#870 fetch_reports.py を migration / 緊急救済専用へ降格` と `#871 Azure deploy の safety を Blob Storage health check に切り替える` の 2 件へ分解した

- 2026-11-07: Open Questions から除去 — 「短期修正としては、`fetch_reports.py` を admin endpoint ベースに直すべきか、それとも workflow から外して storage health check へ即置換すべきか」。admin endpointへの修繕ではなく、fetch_reportsを通常workflowから外しstorage health checkを加えた。（根拠: kouchou-ai f2646ad69 / 862edb215 / 0c294dafb（2026-05-29、[#875](https://github.com/digitaldemocracy2030/kouchou-ai/issues/875)））。
- 2026-11-07: Open Questions の現状を更新 — 「health check は `apps/api/scripts/test_storage.py` の upload 確認だけで足りるか、それとも status / report artifact の read-back まで確認すべきか」。storage health check自体は導入済み。status/artifact read-backと理由のdocsは [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) に分離された。（根拠: wiki git 2e116be:wiki/log.md:14（2026-10-12 18:45、[#871](https://github.com/digitaldemocracy2030/kouchou-ai/issues/871) closeと [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) 切出し））。
- 2026-12-29: 導入済みの health check は、`STORAGE_TYPE` が渡らず `local` で動き、例外が出ても終了コード 0 だったので、Blob Storage を確かめていなかった。[#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) の read-back と合わせて [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) で直す（未 merge）。一覧（`report_status.json`）が無い時は、レポートの出力も無い場合だけ新しい環境とみなす
- 2026-12-29: 「デプロイ前の health check で守る」という方針そのものを見直す案を書いた。API が一覧を読めないまま起動すると、次の保存で保存先の一覧を上書きすることを再現した。[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) では防げない。直し方は未決。[[report-status-overwrite-risk-2026-12-29]]
- 2026-12-29: 直し方が決まった。[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) は手動の確認用のスクリプトの修正に縮め、デプロイの workflow からは確認の step を外す。一覧の上書きは API 側の [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391) で防ぐ（どちらも未 merge）。[[report-status-overwrite-risk-2026-12-29]]
- 2026-12-29: 上の [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) と [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391) は、どちらも main に入った
- 2026-12-29: [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) を close した。main の CI とデプロイは成功。実際の Azure での 503 の確認、上書き前の版を残す設定（案 C）、条件つきの書き込み（案 B）は [#1398](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1398) に引き継いだ
