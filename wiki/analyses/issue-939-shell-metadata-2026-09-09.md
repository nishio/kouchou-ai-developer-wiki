---
title: "Issue #939 shell HTML の title/noindex 対応 2026-09-09"
type: analysis
summary: "#939のshell配布HTMLにtitle/noindexを反映するPython組立処理と画面遷移更新を#940で実装。CI・E2E81件成功、#940マージ済み"
sources:
  - https://github.com/digitaldemocracy2030/kouchou-ai/issues/939
  - https://github.com/digitaldemocracy2030/kouchou-ai/pull/940
  - https://github.com/digitaldemocracy2030/kouchou-ai/pull/935
---

## 対応と出典

2026-09-09 17:33 JST観測。[Issue #939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939)より、[#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935)作者が挙げた共通shellのレポート別title・unlisted noindexの制約への対応。[[pr-935-shell-hydration-fix-2026-09-09]]でIssue化した後、ユーザーの実装指示を受け、assigneeなしを確認してnishioへassignした。

[PR #940](https://github.com/digitaldemocracy2030/kouchou-ai/pull/940)、branch `codex/issue-939-shell-metadata`、commit `adbb6cc`。main `679ee9e`から実装し、未マージ。今回の指示は実装であり、マージは行っていない。

## 設計判断

- Python標準ライブラリのみの`apps/api/src/services/shell_export.py`を実際の組立処理とする。共通assetsと公開API形式のJSONを入力し、レポート追加時のNodeビルドを不要にする。
- HTML parserでheadのtitle/robotsだけを置換し、タイトルをescapeする。本文・RSC・共通JavaScriptは再生成しない。unlistedは初期HTMLにnoindexを含め、一覧からも除外する。
- shellのgenerateMetadataからtitleの所有を外し、クライアントのhookが画面遷移時に同じtitle/robotsを更新する。読み込み中は配布時の値を保持し、公開ページへの遷移ではnoindexを解除する。
- 出力は新規ディレクトリのみとし、private、不整合、slug衝突を拒否する。過去の配布データを再利用して削除済みのレポートを残すことを避ける。

上記は[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)の実装より。従来の`/build`は変更せず、FastAPIのダウンロード経路への接続は[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)の後続作業。CLI利用手順でローカルHTTP閲覧とWeb配置を説明している。OGP生成は範囲外。

## 検証

- 本番shellビルド成功。生HTML、タイトルescape、状態判定、assets再利用、site-packagesなしのCLIを含むPythonテスト10件成功。
- Chromium shell E2E8件成功。JavaScript無効でも公開／限定公開のメタデータを確認し、直接表示・一覧遷移・再読み込み・pageerrorなしを確認。
- viewer Jest12 suites / 123件成功。Ruff lint / format、変更TSのBiome、diff check成功。
- 従来の「配布HTMLに質問がない」テストは、新仕様に合わせ「共通テンプレートと配布後の本文・RSCに質問がなく、titleにのみ入る」検証へ更新。

## Open Questions

- OGP の生成は [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385) で扱い、2026-12-29 に [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390) で main に入った

## Updates — 2026-09-09 17:40 CI結果

[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)のHEAD `adbb6cc`で全体E2E81 passed / 3 skipped、通常・shellビルド、API / viewer単体テスト、Ruff、CodeQL、ドキュメントbuildが成功。上記Open QuestionsのCI確認は解消した。CodeRabbitの自動レビューはこの時点では実行中で、PRはOPENのまま。

## Updates — 2026-09-09 18:08 main反映

ユーザー指示で[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)を`751e2c8`としてマージ、[#939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939)のCLOSEDを確認。[[pr-937-940-review-2026-09-09]]より。配布経路への接続は引き続き[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)の後続作業。

- 2026-11-07: Open Questions から除去 — 「[#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940)のCI結果とマージ判断。ローカルではshellに絞ったE2Eを実行し、通常の全体E2EはCIで確認する。」。全体CI成功と [#940](https://github.com/digitaldemocracy2030/kouchou-ai/issues/940) merge、[#939](https://github.com/digitaldemocracy2030/kouchou-ai/issues/939) close が同ページに追記済み。（根拠: 0f2ebe6:wiki/analyses/issue-939-shell-metadata-2026-09-09.md:40（既存 Updates）；0f2ebe6:wiki/analyses/issue-939-shell-metadata-2026-09-09.md:44（既存 Updates）；kouchou-ai 751e2c8）。
- 2026-12-29: 配布経路への接続は済んだ。管理画面の HTML 書き出しは API が組み立てる形になり（[#1377](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1377)・[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)、2026-12-28〜29 merge）、[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) は close。範囲外だった OGP は [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)（open）。[[static-export-without-node-build-2026-12-29]]
- 2026-12-31（lint）: 上の [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)（open）は、2026-12-29 に [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390) の merge で close した。書き出した HTML に説明文と OGP 画像の指定が付く。[[static-export-without-node-build-2026-12-29]]より
