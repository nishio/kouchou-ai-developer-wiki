---
title: "月次報告 2026-10（10 月に済んだこと）"
name: meeting-report-2026-10
type: concept
summary: "2026-10 に済んだ作業の記録。AGPL への訂正、Issue の全件棚卸し、コードレビューと修正、API キーの漏洩の公開と v4.2.0、analysis-core 0.3.0、元コメントの表示など"
sources:
  - meeting-minutes.md
  - source-code.md
  - source-review-findings-2026-10-16.md
  - code-health-review-2026-10-18.md
  - claude-provider-experiment-output-2026-10-17.md
  - issue-backlog-audit-2026-10-12.md
  - issue-backlog-audit-2026-10-28.md
  - github-dev-docs.md
  - catchup-2026-10-05.md
  - daily-report-2026-10-12.md
  - tea-latte-public-demo-analysis-2026-10-10.md
  - tea-latte-opinion-pilot-2026-10-10.md
  - interview-analysis-request-2026-10-05.md
  - codex-session-recall-broadlistening-lineage-2026-10-05.md
  - current-open-issue-triage-2026-06-01.md
  - codex-windows-environment-memo.md
  - cli-pipeline-experiment-roadmap-2026-06-02.md
  - digital-agency-legal-rag.md
---

10 月に済んだことと、作業の記録。後半（10-18 以降）、中旬（10-12〜10-17）、前半（10-05〜10-12）の順に並べた。前の記録は [[meeting-report-2026-09]]、翌月は [[meeting-report-2026-11]] にある。

項目は、それぞれの日付の時点の記録である。月をまたいだものは、終わった月に置いた。中旬と前半は、当時の下書きをそのまま移したもので、「進行中」「未 merge」「次」はその日の時点の状態である。今も残るものは [[meeting-report-draft]] に引き継いだ。

## 10-18〜10-31 に済んだこと

- **コード健全性レビュー第 2 弾 → 5 PR（2026-10-18・2026-10-19 全件 merge 済み）**: main `083593ba` を再調査し、新規の改善点を [[code-health-review-2026-10-18]] に整理。取込ファイル名の検証（[#1027](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1027)）、async 内の同期 I/O（[#1028](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1028)）、`cluster_nums` の順序（[#1029](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1029)）、集約失敗の握りつぶし（[#1030](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1030)）、編集後のトークン数リセット（[#1031](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1031)）。2026-10-19 に nishio 指示で admin merge
- **本格コードレビュー → 10 PR（2026-10-19・全件 merge 済み）**: 8 領域＋横断フロー追跡で洗い出し、全件を反証・再現で検証。データ欠落・再実行判定・レポートのライフサイクル・LLM プロバイダ・OGP などを [#1032](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1032)〜[#1041](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1041) に分けて修正（[[deep-code-review-2026-10-19]]）。nishio 指示で admin merge。衝突した 3 本は rebase で解消してから merge。merge 後の main でもテスト green
- **第 3 弾コードレビュー → 回帰修正 5 PR（2026-10-21・全件 merge 済み）**: [#1027](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1027)〜[#1041](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1041) の merge 後の main `fca42699` を、merge 後の回帰・前回読めていなかった領域・テストや性能などの横断観点で再調査。[#1031](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1031)・[#1033](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1033)・[#1034](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1034)・[#1039](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1039) で入った、または広がった不具合 6 件を [#1043](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1043)〜[#1046](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1046) で修正（`--reuse-from` とトークン数の引き継ぎ／管理画面の「再利用」で抽出から全段やり直し／完了後もカードが「作成中」のまま／濃い意見 0 件のときの切り替え先）。2 本が合わさって落ちたテストの前提を [#1047](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1047) で直し、main の CI green を確認。nishio 指示で admin merge。CodeRabbit が付けた範囲外の指摘 2 件（複製後の再実行でのトークン上限の配分、入力を作り直した複製での抽出結果の扱い）と、残りの指摘は着手順を相談中
- **第 3 弾レビューの未報告分 → 11 PR（2026-10-21・全件 merge 済み）**: 利用上限で途中終了した調査の記録にあった候補を、1 件ずつ現行 main で再現してから直した。テスト・設定まわりが中心。
  - テストが開発者の `.env` のキーで実際に LLM へ要求を送っていた件（[#1048](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1048)、外部への接続を遮断するガードも追加）
  - api のテストが手元のレポート一覧を消す件（[#1056](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1056)）
  - pip で入れた CLI が作業ディレクトリの `.env` を読まない件（[#1049](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1049)）
  - Docker で GA を設定しても CSP に止められて動かない件（[#1057](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1057)）
  - OpenRouter の有料モデルの応答形式（[#1054](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1054)）
  - 2027 年に必ず落ちるテスト（[#1050](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1050)）
  - ほか：手順書の環境変数名（[#1051](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1051)）、タイムアウト設定の空欄（[#1052](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1052)）、OpenAI キー無しで API が起動しない（[#1053](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1053)）、CI の対象パス（[#1055](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1055)）、何も確かめていなかった E2E（[#1058](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1058)）
  - nishio が admin merge。merge 後の main で analysis-core 422 件・api 392 件のテストが通過
- **第 3 弾レビューの続き → 修正 PR 65 本（2026-10-23 作成、2026-10-24 に全件 merge 済み）**
  - 利用上限で残っていた範囲を、main `b675e032` で仕上げた。
    - 洗い出しの 4 観点：テストの質・ドキュメント・設定・規模
    - 未検証だった 43 件
  - 確定した指摘を [#1062](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1062)〜[#1126](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1126) に分けた（[[code-review-r3-continuation-2026-10-23]]）。夜には、LLM プロバイダの組み合わせ、分析結果の不変条件、旧バージョンのレポートの互換性、管理画面の本番ビルドの実ブラウザでの検査も足した。
  - 大きいもの：
    - 1 万件前後で埋め込み・クラスタリングが OOM になる件（[#1102](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1102)。3 万件で最大メモリ 4.2GB→2.0GB）
    - 公開ビューアの大規模レポートでの操作の重さ（[#1069](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1069)〜[#1071](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1071)）
    - 削除したレポートの復活（[#1067](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1067)）
    - 管理画面の再利用・複製が、Azure の手順でデプロイすると動かない件（[#1087](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1087)）
  - 次：
    - 独立レビューは実施済みで、指摘は該当する PR に反映した。
    - 2026-10-24 に、nishio の指示で CodeRabbit の指摘を確かめながら 1 本ずつ admin merge した。merge 後の main（`bdc3e469`）で全テストと CLI の通しを確認済み。
    - [#1079](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1079) は実行環境の権限判定で止まっていたため、最新の main に rebase し直してテストを確かめた後、nishio が merge した（2026-10-24、`7fff37a4`）。これで 65 本すべてが merge 済み。
    - 挙動の判断が要る PR は数本ある。
- **ユーザー API キーの漏洩の公開と修正（2026-10-26）**
  - 2026-10-18 に見つけた、ユーザー API キーが結果 JSON と status ファイルに平文で書き出され、公開ページにも埋め込まれていた問題を公開した（[[user-api-key-leak-2026-10]]）。
  - 修正は [#1136](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1136)（merge 済み）。既存レポートの確認・修正スクリプトも同梱した。
  - 影響条件：ユーザー API キーを入力してレポートを作成した場合など。再利用ページからの複製と、編集は対象外。
  - 同じ猶予期間に保留していた修正も、同日に PR にした。
    - [#1132](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1132)（インフラ）：merge 済み
    - [#1135](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1135)（公開範囲）：merge 済み
    - [#1133](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1133)・[#1134](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1134)：merge 済み
  - 保留していた残りの修正（[#1133](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1133)・[#1134](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1134)・[#1138](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1138)〜[#1141](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1141)・[#1144](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1144)）と、依存の脆弱性の解消（[#1137](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1137)）も、CodeRabbit の指摘を直したうえで merge した。
  - **v4.2.0 をリリースした**（2026-10-26）。PyPI の `kouchou-ai-analysis-core` 0.2.0 も公開した（0.1.3 にも同じ問題が含まれていた）。
  - GitHub Security Advisory（GHSA-xr6j-6w48-xh62、Moderate）を nishio が公開した。
- **YouTube プラグインが v4.2.0 の Docker イメージで動かない件（2026-10-26・merge 済み）**
  - 取り込みが「google-api-python-client is required」で失敗していた。このライブラリは旧 SDK `google-generativeai` 経由でたまたま lock に入っていただけで、google-genai への移行で落ちていた。
  - 最初は lock に `youtube` extra を入れる案にしたが、プラグインだけが使う依存を本体のイメージに入れるのは筋が悪いと nishio が指摘し、作り直した。YouTube Data API の 3 つの呼び出しを、本体の依存にある httpx で直接呼ぶ（[#1149](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1149)）。extra は削除し、lock は変わらない。API キーは URL ではなく `X-Goog-Api-Key` ヘッダーで送る。
  - 10-28 には v4.2.1 を出さないと決めたが、GPT-4 系の提供終了に合わせて 12-25 に v4.2.1 を公開した。ただし v4.2.1 にこの修正（[#1149](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1149)）は入っておらず、その次の版で出る。次：有効なキーでの取り込みの確認。
- **Next.js を 16.4.2 に上げる（2026-10-24・merge 済み）**: 10/22 公開のセキュリティ勧告への対応で [#1127](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1127)。Dependabot の alert・PR はまだ出ていないので手動で上げた。lockfile の差分は next と @next/* だけで、両アプリのビルドとテスト、CI と同じ手順の shell / static の書き出しを確認済み。CI（E2E を含む）が通った後、nishio の指示で admin merge した（main `23acd411`）
- **open Issue 全件棚卸しとスプリント方針（2026-10-28）**: 10/28 からの新スプリントの最初の作業として、open Issue 89 件を古い順に現行 main（`1028da9c`）と照合した（[[issue-backlog-audit-2026-10-28]]）。前回 10-12 以降の 167 commit で動いた件を更新。結果＝今スプリント実装候補 19 / close 候補 4（[#285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/285) [#529](https://github.com/digitaldemocracy2030/kouchou-ai/issues/529) [#558](https://github.com/digitaldemocracy2030/kouchou-ai/issues/558) [#809](https://github.com/digitaldemocracy2030/kouchou-ai/issues/809)）/ 統合 4 / 人間判断 40 / 保留 22。懐疑検証で 11 件を保守側に戻した。GitHub への書き込みは未実施。次＝第 1 群 5 件（費用概算 [#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)、課金と 429 の docs [#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292)、再試行のトークン数 [#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128)、スクロール拡縮 [#493](https://github.com/digitaldemocracy2030/kouchou-ai/issues/493)、接続チェックのエラー詳細 [#1130](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1130)）から着手する提案 → 10-29 に 4 件を PR 化（下の項目）。その後：close 候補のうち [#285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/285)（completed）・[#529](https://github.com/digitaldemocracy2030/kouchou-ai/issues/529)（not planned）・[#558](https://github.com/digitaldemocracy2030/kouchou-ai/issues/558)（completed）は 11-02 の棚卸しで close。[#809](https://github.com/digitaldemocracy2030/kouchou-ai/issues/809) は assignee の確認を経て 11-20 に close（[[stale-issue-disposition-2026-11-02]]）
- **散布図ラベルの薄表示 a/b（決着・merge 済み）**: [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) は [#1024](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1024)（薄くする）を 2026-10-26 に merge して close
- **Claude provider 接続実験（2026-10-17・branch のみ）**: in-pipeline `provider="anthropic"` とオーケストレータ形式の 2 案を実装（[[claude-provider-experiment-output-2026-10-17]]）。次＝ローカル embedding model の選択可能化と、embedding を 1 因子だけ変えた clean experiment
- **Dependabot（2026-10-29）**: high 3 件（`follow-redirects`・`zod`、どちらも devDependency の道具経由）を root の `pnpm.overrides` と lockfile だけで塞いだ（[#1153](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1153)・merge 済み）。zod は 3 系に修正版がなく、`@chakra-ui/cli` の最新版も zod 3 依存のため override で 4 系に上げ、typegen の出力が変わらないこと・`snippet`/`blocks` も動くことを確認。merge 直後に新しい alert が 2 件出た。medium 1 件（`qs`、static-site-builder の express 経由）は [#1157](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1157) で塞いだ（merge 済み）。low 1 件（jest 経由）は修正版がまだない。upstream 修正待ちは [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) で追跡
- **PyPI の analysis-core 0.3.0 を公開（2026-10-29）**: [#1168](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1168) を確かめる途中で、PyPI の 0.2.0 を今 lock なしで新しく入れると polars 2（2026-10-06 公開）に解決され、集計の `read_csv` の引数が無くなっていて毎回失敗することが分かった。httpx の宣言（[#1168](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1168)）と合わせて [#1171](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1171) で直し、[#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の新機能も入るので nishio の判断で 0.3.0 とした（[#1172](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1172)、タグ `analysis-core-v0.3.0`）。公開後、lock なし（openai 3.41・polars 2.1）で入れて動くことを確認。Web 版の Docker イメージは api の lock で固定されていて影響なし。次：lock なしで入れてテストする CI の job を足すか
- **構造化出力の検証で弾かれた応答のトークン数（2026-10-29・merge 済み）**: OpenAI・Azure の parse がスキーマ違反を `ValidationError` で弾いた回のトークン数が 0 になっていた件（[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128)）を [#1154](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1154) で修正。抽出とラベリングの送り直しで、弾かれた回と、諦めた回答の分も集計に入る（後者は CodeRabbit の指摘）。本物の SDK に HTTP 応答を返すテストで確認。[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128) は「関連して残っている点」が未着手のまま、11-02 の棚卸しで close（completed）した（[[stale-issue-disposition-2026-11-02]]）。2026-11-07 追記: 残っていた 2 点のうち、JSON の形で返る拒否が形式不正として送り直される件は 11-03 に Issue [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) として切り出された。finish_reason を専用の例外にする件は [#1141](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1141)・[#1150](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1150) で大部分が済んでいると [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) の本文にある（[[sprint-group1-prs-2026-10-29]]）
- **wiki 保守（2026-10-21）**: living ページ（concepts / entities / gotchas / open-decisions / index など）の古い・誤った記述 約 70 件を main と GitHub に照合して訂正。#NNN 一括リンク化で壊れたリンク（入れ子・広聴AI 以外の番号への誤リンク）を修復し、スクリプトを冪等にしてテストを追加。公開境界と編集メモの残りを除去
- **wiki 保守（2026-10-18）**: concept ページの事実の古さ（static-site-builder の技術スタック、パイプラインのステップ列、CI 構成など）を main と照合して訂正。公開境界違反（未修正 alert のパッケージ名）を除去
- **[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) 元コメントの表示 → PR [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155)（2026-10-29・merge 済み）**: 10/28 の shingo-ohki の再要望を受け、公開可否を「作成者が作成時に明示 ON」で扱う第一段階を実装（config `enable_original_comments`、既定 OFF）。ON のレポートだけ散布図ホバーと階層リストに元コメント本文が出る。per-comment の再頒布可否フラグは別段階（[[issue-56-original-comments-opt-in-2026-10-29]]）。データ構造の設計変更（同一意見の束ね・多対多・serverless との契約統一・`comment_id` の型揃え）は nishio 判断で [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) に切り出し済み。CodeRabbit の指摘 2 件（再利用画面で flag が落ちる・ホバー文の二重エスケープ）を直してから 10/29 に nishio が squash merge。[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) は 11-02 の棚卸しで close（completed）。close コメントで残件（多対多、per-comment の再頒布可否フラグ）を [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) に案内した

## 10-18〜10-31 の日ごとの記録

下書きに書き足してきた記録。「進行中」「未 merge」は、その日の時点の状態である。

- 2026-10-29: スプリント第 1 群の PR 4 本（[#1161](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1161)〜[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164)）を「そのまま読む用」に追加

- 2026-10-29: [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) の PR [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) を「そのまま読む用」に追加し、議題候補の [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) を merge / close 判断に書き換え

- 2026-10-29: [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の merge を反映（「そのまま読む用」を merge 済みに、議題候補は close 判断と返信だけに、[#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166) の rebase 要を追記）

- 2026-10-28: open Issue 全件棚卸し（89 件）の結果とスプリント提案を追加。議題候補の「open Issue の整理提案」を 10-28 の判定に置き換え、散布図ラベル a/b は決着として更新

- 2026-10-28: 議題候補に 2026-10 の振り返りと残った 2 論点（可視化 2 つ、tokoroten の 2 手法）を追加

- 2026-10-21: 完了済みの PyPI 訂正（Issue [#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979)）を議題候補から外し（記録は [[meeting-report-2026-10-18]] にある）、「そのまま読む用」の日付と注記を中身に合わせた

- 2026-10-18: 2026-10-12〜10-17 の堆積を [[meeting-report-2026-10-18]] へ退避し、進行中・判断待ちだけに整理

## 10-12〜10-17 の報告

主な内容: analysis-core の AGPL 再ライセンス、Issue 全件棚卸し、[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)–[#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988) ラウンドの merge、[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515) UMAP 使い回し（CLI 先行）、[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 指定カテゴリ分類（CLI）、docs 改善 Tier 0、Azure deploy の OIDC 移行、Dependabot 対応、ソースコードレビュー確定 10 件と [#1015](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1015)–[#1022](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1022) の merge。

### そのまま読む用（次回定例向け・2026-10-12 時点）

下は 2026-10-10 定例以降の live な現在地。詳細は各 analysis / daily-report へ送る。merge 済みか進行中かを明記する。

- **ライセンス**: analysis-core の MIT 表記は誤記（TTC 由来で AGPL が正）と確定。[PR #970](https://github.com/digitaldemocracy2030/kouchou-ai/pull/970)（AGPL 訂正＋利用者向け `license.md`＋CLI 出力 HTML へ案内/表示ソース同梱）は **2026-10-12 に main merge 済み**。残る live 残件は **PyPI の訂正版公開**（`pyproject.toml` は version 0.1.2 据え置き＝再公開には bump＋`analysis-core-vX.Y.Z` tag push が必要）と、公開済み 0.1.0/0.1.2（MIT 表記）の扱い（**nishio 判断で yank に決定**＝誤情報の撤回を優先）。**Issue [#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979)** で tracking、実行順序は ①bump → ②AGPL 訂正版 publish → ③旧版 yank（yank 先行だと `pip install` が壊れるため順序固定）。①②③すべて完了し **[#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979) は close 済み**（[#981](https://github.com/digitaldemocracy2030/kouchou-ai/issues/981) merge `055b8824` → タグ `analysis-core-v0.1.3` で **PyPI に 0.1.3/AGPL を公開**、検証グリーン → nishio が **旧 0.1.0/0.1.2 を yank**、`simple` index/per-version JSON で yanked:true を確認）。repo（[#970](https://github.com/digitaldemocracy2030/kouchou-ai/issues/970)）→ version bump（[#981](https://github.com/digitaldemocracy2030/kouchou-ai/issues/981)）→ PyPI publish → yank の end-to-end 訂正が完結。堅牢性 follow-up の Issue [#978](https://github.com/digitaldemocracy2030/kouchou-ai/issues/978)（資源欠如時に `report.html` 生成が hard-fail する件）は、link-only degrade を実装した [PR #980](https://github.com/digitaldemocracy2030/kouchou-ai/pull/980) を **main merge 済み**（`478cd1a0`）で **[#978](https://github.com/digitaldemocracy2030/kouchou-ai/issues/978) close 済み**。[[analysis-core-license-intent-2026-10-12]]より [[agpl-output-and-plugin-boundaries-2026-10-12]]より。
- **Issue 棚卸し（完了・判断待ち更新 2026-10-12 夜）**: open Issue 全 105 件を current main に照合済み。nishio 判断で **[#573](https://github.com/digitaldemocracy2030/kouchou-ai/issues/573)/[#519](https://github.com/digitaldemocracy2030/kouchou-ai/issues/519)/[#417](https://github.com/digitaldemocracy2030/kouchou-ai/issues/417)/[#871](https://github.com/digitaldemocracy2030/kouchou-ai/issues/871)/[#577](https://github.com/digitaldemocracy2030/kouchou-ai/issues/577)/[#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104)/[#474](https://github.com/digitaldemocracy2030/kouchou-ai/issues/474) を close**（偽陰性 [#953](https://github.com/digitaldemocracy2030/kouchou-ai/issues/953)/[#956](https://github.com/digitaldemocracy2030/kouchou-ai/issues/956) は PR マージで自動 close、[#577](https://github.com/digitaldemocracy2030/kouchou-ai/issues/577) はシルエット方式が本番撤去で obsolete、[#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104) は中央集約テレメトリ当面見送り、[#474](https://github.com/digitaldemocracy2030/kouchou-ai/issues/474) は bonsai 純粋調査）。**[#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255)** は政治利用 FAQ の `docs/user-guide/faq.md` 追記案を Issue に投稿（文面確定・法務確認は残）、**[#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471)** は普通PC前提に再定義する scoping＋再利用ベンチハーネスを用意（実機 x86 測定・モデル選定・閾値決定が残）。残る方針会議候補 = [#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255)（FAQ 文面・法務）/ [#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464)（API キー PO 確定）/ [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)（ブラウザ版本流化）/ [#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227)（濃いグループ設定の粒度・デザイン）。実機/外部成果物依存 = [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)（aarch64 実機）/ [#517](https://github.com/digitaldemocracy2030/kouchou-ai/issues/517)（役割・スライド）/ [#529](https://github.com/digitaldemocracy2030/kouchou-ai/issues/529)（説明画像）。[[daily-report-2026-10-12]]より [[issue-backlog-audit-2026-10-12]]より。
- **PR 状況（2026-10-12）**: [#961](https://github.com/digitaldemocracy2030/kouchou-ai/issues/961)（全画面粒度）/ [#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963)（Biome gate）/ [#970](https://github.com/digitaldemocracy2030/kouchou-ai/issues/970)（license）は **main merge 済み**。**[#980](https://github.com/digitaldemocracy2030/kouchou-ai/issues/980)（[#978](https://github.com/digitaldemocracy2030/kouchou-ai/issues/978) の link-only degrade）** も **merge 済み**（`478cd1a0`・[#978](https://github.com/digitaldemocracy2030/kouchou-ai/issues/978) close）。残る open は **[#975](https://github.com/digitaldemocracy2030/kouchou-ai/issues/975)（[#971](https://github.com/digitaldemocracy2030/kouchou-ai/issues/971)）** と Draft の [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)。[#976](https://github.com/digitaldemocracy2030/kouchou-ai/issues/976)（[#972](https://github.com/digitaldemocracy2030/kouchou-ai/issues/972)）は **CLOSED**（未 merge・別対応かを要確認）。本日は open PR を一斉処理し 10 件 merge・3 件 issue 化。[[daily-report-2026-10-12]]より。
- **切り出し済み残件 Issue**: [#974](https://github.com/digitaldemocracy2030/kouchou-ai/issues/974)（Docker Hub 429 の認証 pull 恒久化・他ビルド横展開）/ [#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977)（README 見出しアンカー直リンクの root cause＝安定リンク/リンク切れ CI）/ [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973)（[#871](https://github.com/digitaldemocracy2030/kouchou-ai/issues/871) の read-back 確認・docs 明記）。
- **一部解決 Issue の残件を並列実装→code-review→6 PR 投入（2026-10-12 夜）**: 棚卸しの「一部解決」A群（engine 済→統合）・C群（局所 UI 修正）を 8 並列 subagent で実装し、6 件を並列 code-review 後に PR 化（**全 CI green・各 issue に self-assign・未 merge**）。**[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)**([#143](https://github.com/digitaldemocracy2030/kouchou-ai/issues/143) クラスタ品質評価ハーネスの再現可能化)/ **[#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983)**([#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52) 散布図のクラスタ選択連動)/ **[#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984)**([#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) 埋め込みモデルの独立選択)/ **[#985](https://github.com/digitaldemocracy2030/kouchou-ai/issues/985)**([#537](https://github.com/digitaldemocracy2030/kouchou-ai/issues/537) OpenRouter 無料モデル向け structured outputs fallback)/ **[#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986)**([#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) 散布図の操作ヒント＋濃い意見グループの帰属可視化)/ **[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)**([#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 作成 UI から LLM 直接グルーピングを選択)。code-review で [#537](https://github.com/digitaldemocracy2030/kouchou-ai/issues/537) の CI breaker（test の `import httpx2` typo）/ [#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) の凡例とフィルタ除外の色不整合 / **[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) の config 書き戻し破損（`ReportConfig` 拡張の副作用、`prune_config_for_mode` 共通ヘルパ＋実 `validate_config` 回帰テストで修正）** を発見・修正。**[#55](https://github.com/digitaldemocracy2030/kouchou-ai/issues/55) は PR [#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946) で既に解消済み**（admin の閾値初期値編集 UI）。**保留（未 PR）**= [#364](https://github.com/digitaldemocracy2030/kouchou-ai/issues/364)（per-report パスワード＝brute-force/secret/失効のセキュリティ残件）/ [#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515)（UMAP 使い回し＝frontend 未検証・別データ投影 UI 未）。次の一手＝人間レビュー→merge 判断。[[issue-backlog-audit-2026-10-12]]より。
- **[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515)（UMAP 使い回し）を CLI 先行で実装→[#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988) merged・[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515) close・WebUI 残件は [#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) へ（2026-10-12〜13）**: 方針＝高度/実験的機能は WebUI を作り込む前に **core/CLI で実行可能にする**（nishio）。保留中の旧ブランチ（admin checkbox＋API 複製）は **end-to-end で壊れていた**＝`reuse_umap_model` が analysis-core の spec options 未登録で `validate_config` が "Unknown option" で CLI/API 両経路を落としていた（step 直呼びテストが素通りで見逃し）。**[#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988)**（`codex/issue-515-umap-reuse-cli`、**analysis-core のみ**＝spec 登録＋`transform` 投影＋CLI パス解決＋docs）を **admin override で squash merge（main `8990fa2e`）**。使い方＝config に `hierarchical_clustering.reuse_umap_model: "<元レポート名>"` → `kouchou-analyze`。全テスト 282 passed・実 CLI 受理、review HIGH なし（LOW 3 修正済み）。**[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515) は close**（CLI 解決）、**WebUI 導線（別データ投影の本丸）は [#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) に切り出し**。[[issue-backlog-audit-2026-10-12]]より。
- **6 PR（[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)–987）の code-review ラウンドと [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) 追修正（2026-10-12）**: 6 本を 6 並列 subagent で correctness 中心にレビュー。**5/6 は nits のみで merge 可**、blocker は **[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) のみ**。[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) は先の `prune_config_for_mode`（73756f21、model_dump の value-filled セクション漏れ＝"Unknown field" を防ぐ facet）では塞ぎ切れておらず、**active mode 自身の `None` セクション残留**という残存 blocker が発覚（llm_grouping レポートを編集→再集計で analysis-core `validate_config` が `for key in None` → `TypeError` で crash）。prune で active mode の null/空セクションも落とすよう修正＋回帰テスト（llm_grouping の `update_json` round-trip）を追加し、**commit `8a09108e` を PR [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) ブランチへ push**（旧 prune で TypeError 再現・新 prune で validate 通過を隔離 venv で確認、CI 10 green）。**[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) は nishio 指示で admin squash merge 済み（merge commit `c33d264a`・2026-10-12）**。ただし **Issue [#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) は OPEN のまま**（PR 本文に closing keyword なし＝「一部解決」スライド。残スコープの完了判断は別途）。merge 順は「①[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)/[#985](https://github.com/digitaldemocracy2030/kouchou-ai/issues/985) → ②ペアB [#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983)→[#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986) rebase → ③ペアA [#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984)→[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)」。**①の [#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)（`9410636`）/ [#985](https://github.com/digitaldemocracy2030/kouchou-ai/issues/985)（`490a0bd3`）と ③の [#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)（`c33d264a`）は admin squash merge 済み**（いずれも nishio 指示）。**[#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983)（`88c592a1`）も admin squash merge 済み**。**[#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984) は main（[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987) 込み）へ rebase 済み（`28dd78f1` を force-push・MERGEABLE・CI 実行中）**。rebase の衝突は useAISettings.ts / test_report_launcher.py の「both-added」2 箇所のみで両採用、`report_launcher.py` は auto-merge が意味的に正しく、**embedding config が共通枝に残り llm_grouping + embedding 併用でも温存される**ことを隔離 venv の `validate_config` で実証（API 56 tests pass）。admin 側 tsc/jest は CI で確認。残 open は **[#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984)（rebase 済・CI 待ち）/ [#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986)（[#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983) 済なので rebase→merge 可）**。[#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986) rebase 時は凡例色の parity に注意。[[pr-982-987-review-round-2026-10-12]]より。
- **[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)–987 ラウンドの払い出し完了（2026-10-13）**: nishio 指示でマージ可能な PR を順次 admin squash merge。**[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)/[#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983)/[#985](https://github.com/digitaldemocracy2030/kouchou-ai/issues/985)/[#987](https://github.com/digitaldemocracy2030/kouchou-ai/issues/987)** に続き、本日 **[#975](https://github.com/digitaldemocracy2030/kouchou-ai/issues/975)（意見ごとの侮辱・ヘイト/政策提案ラベルの任意ステップ, analysis-core, `1e7fdae5`）/ [#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984)（[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) 埋め込みモデル独立選択, `8f402d2e`）** を merge。残 open PR は **[#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986)（[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) 散布図）** と **[#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)（Windows スタンドアロン・Draft・2026-06 から停滞）** のみ。**[#986](https://github.com/digitaldemocracy2030/kouchou-ai/issues/986) は 2026-10-13 に現 main へ rebase（`onSelectCluster`〈[#983](https://github.com/digitaldemocracy2030/kouchou-ai/issues/983)〉と `showParentAttribution`〈[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306)〉の both-added を両採用、ローカル biome/tsc/jest green）→ CI 全 9 green 後に admin squash merge（`c1c9e917`）**。Issue [#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) は一部解決につき OPEN 維持。**これで [#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)–987 ラウンド＋独立 [#975](https://github.com/digitaldemocracy2030/kouchou-ai/issues/975) は全 merge 完了**、残 open PR は **[#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)（Windows スタンドアロン・Draft）のみ**。[[pr-982-987-review-round-2026-10-12]]より。
- **[#982](https://github.com/digitaldemocracy2030/kouchou-ai/issues/982)–987 対応 6 Issue の完了棚卸し＆残件移管（2026-10-13）**: 6 PR 全 merge 後、対応 Issue を audit baseline×レビュー結果×現 main で照合し、**[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176)/[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450)/[#143](https://github.com/digitaldemocracy2030/kouchou-ai/issues/143)/[#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52)/[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306)/[#537](https://github.com/digitaldemocracy2030/kouchou-ai/issues/537) を本文追記つきで全 close**（満たした範囲／残件／対象外を各本文へ日付記録）。棚卸しで [#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52) の件数反映・[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) wishlist 全項目が現 main で充足済みと確認、[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) は方向性(1) のみ達成で方向性(2) が未実装と判明。**[#537](https://github.com/digitaldemocracy2030/kouchou-ai/issues/537) は fallback 機構([#985](https://github.com/digitaldemocracy2030/kouchou-ai/issues/985))済・残る実 API 検証を新 [TEST] [#991](https://github.com/digitaldemocracy2030/kouchou-ai/issues/991) へ移管**（当初候補 [#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912)/[#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913) は GPT/Gemini 専用で不適合と判明し新設）。[[pr-982-987-review-round-2026-10-12]]より。
- **[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 方向性(2)「所与カテゴリへの意見分類」を CLI 実装（2026-10-13・進行中 PR [#996](https://github.com/digitaldemocracy2030/kouchou-ai/issues/996)）**: [#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 残件を **[#994](https://github.com/digitaldemocracy2030/kouchou-ai/issues/994)** 起票（CLI-first・「その他」必須）→ self-assign し実装。analysis-core の LLM grouping に supervised モードを追加（`llm_grouping.predefined_groups` 指定で枠の自動発見をスキップし割当のみ LLM）。**「その他」受け皿をシステムが必ず自動付与**（非該当意見を押し込めない・枠過不足のシグナル、nishio 原則／シン東京2050 事例）。specs/plugin/docs も対応、analysis-core 325 tests pass・ruff clean・CLI validate-config/dry-run で受理を確認。WebUI 統合は別 Issue。**PR [#996](https://github.com/digitaldemocracy2030/kouchou-ai/issues/996) を admin squash merge 済み（`42bba8ea`、2026-10-13 nishio 指示）**。Issue [#994](https://github.com/digitaldemocracy2030/kouchou-ai/issues/994) は CLI スコープ達成につき OPEN 維持（WebUI 統合は別 Issue 化を判断待ち）。[[pr-982-987-review-round-2026-10-12]]より。
- **停滞 Draft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)（Windows スタンドアロン）の知見を救出（2026-10-13）**: 2026-06 以降停滞の Draft PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)（tokoroten・embeddable Python で広聴AI を Windows スタンドアロン化）を評価。本体は 130 commits 遅れ・現 main と 4 競合・CLA 未同意で**そのままマージは非現実的**だが、検証記録 FINDINGS.md に再利用価値の高い知見（embeddable Python 方針成立＝numba/UMAP/FastAPI 単一ランタイム完走・torch を LM Studio 委譲で ~650MB、admin は Server Actions で純静的化不可＝Node 必須の設計分岐）。マージ可否と独立に、source [[windows-standalone-embeddable-poc-2026-06-01]] 化＋[[gotchas]] 登録で救出し、現 main に残存の2バグを issue 化（**[#992](https://github.com/digitaldemocracy2030/kouchou-ai/issues/992)** `report_launcher` の `"python"` ハードコード→`sys.executable`、**[#993](https://github.com/digitaldemocracy2030/kouchou-ai/issues/993)** `open`/`json.load` の encoding 未指定→日本語 Windows cp932 クラッシュ）。PR の継続（rebase 再挑戦 or close）は作者 tokoroten の意思確認待ち。**残存2バグは PR [#995](https://github.com/digitaldemocracy2030/kouchou-ai/issues/995) で修正・main merge 済み**（`a570d689`・[#992](https://github.com/digitaldemocracy2030/kouchou-ai/issues/992) `sys.executable`・[#993](https://github.com/digitaldemocracy2030/kouchou-ai/issues/993) `encoding="utf-8"` 明示、[#992](https://github.com/digitaldemocracy2030/kouchou-ai/issues/992)/[#993](https://github.com/digitaldemocracy2030/kouchou-ai/issues/993) とも自動 close、API 318/analysis-core 321 tests pass）。
- **ローカル LLM 忠実性（知見蓄積済み）**: 小型ローカルモデルの意見抽出は「動く≠意味を保つ」。主体逆転・極性反転・「〜すべき」への強めが型。受け入れ条件に忠実性を入れる。[[local-llm-extraction-faithfulness-2026-10-05]]より [[extraction-faithfulness-public-models-2026-10-08]]より。
- **本体 docs 改善の方針確定と Tier 0 着手（2026-10-13〜14・進行中 PR [#998](https://github.com/digitaldemocracy2030/kouchou-ai/issues/998)）**: 本体 docs（mkdocs + README）の方針系譜と現在地監査を踏まえ、「何がどうなると良いか」を 4 層 roadmap に一本化（[[kouchou-ai-docs-improvement-roadmap-2026-10-13]]）。nishio が ①-⑤ に go：**①[#876](https://github.com/digitaldemocracy2030/kouchou-ai/issues/876) を additive slice / 破壊的 rename に分割可**、**②managed service（spine tier 2-a）は現状なし**（提供者が現れる余地は残す）→ spine tier2 = managed なし/仲介者=現 route/self-host に確定、**③WebUI docs 非 stale 化ゲート可**（非ブロッキング）、**④[#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977) anchor 棚卸し**＝fragile deep-link は実質 1 本（`ReporterContent.tsx` → README#メタデータ…）、**⑤nav rot-gate を拡張前に**。**docs 大掃除（Tier 0 + T1）完了・`v4.1.0` 発行**。4 本の PR を 2026-10-13 に squash merge：**[PR #998](https://github.com/digitaldemocracy2030/kouchou-ai/pull/998)**（Tier 0＝nav 未登録 6 ページ登録 + `validation.nav.omitted_files: warn` の rot-gate + CLI の `embedding.model` 明記/[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) 追従）、**[PR #999](https://github.com/digitaldemocracy2030/kouchou-ai/pull/999)**（T1-b＝how-to-use に [#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 分析方式・[#961](https://github.com/digitaldemocracy2030/kouchou-ai/issues/961)/[#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52)/[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) の「散布図の操作」節）、**[PR #1000](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1000)**（T1-a＝index.md に demo-first 目的別ガイド、managed=現状なしを正直表示、[#876](https://github.com/digitaldemocracy2030/kouchou-ai/issues/876) additive first slice）、**[PR #1001](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1001)**（T1-c＝WebUI 変更時に how-to-use 更新を促す非ブロッキング reminder + PR テンプレ 1 行）。strict build green とゲート発火をローカル検証し、merge 後に docs サイト再デプロイ green を確認。**今回の docs 大掃除＋v4.0.0 以降の feature wave を [`v4.1.0`](https://github.com/digitaldemocracy2030/kouchou-ai/releases/tag/v4.1.0) として release 発行**（main `6ad727ee`）。残るは **[#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542) 責任所在**と **Tier 3**。
- **content gap 対応（2026-10-14・PR [#1002](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1002)/[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1003)/[#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004) merged・deploy済み）**: v4.1.0 後に **7 ペルソナ docs レビュー**（[[docs-persona-review-2026-10-13]]）を実施し、content gap を 3 PR で起票。**[#1002](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1002)**（quick fix: import-quickstart の KeyError 修正・nav ラベル是正・model-catalog 注記）、**[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1003)**（閲覧者「レポートの読み方」/「導入を検討する方へ」〈費用・PII・相談先〉/「信頼性と責任の所在」〈責任3レイヤー〉新設・FAQ 刷新・目的別ガイド拡充）、**[#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004)**（[#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542): footer 2コピー＋README 免責に責任3レイヤー）。responsibility は AI が案を出し、人が承認した **3 レイヤー**（OSS 開発者／サービス運営者／レポート作成者）に基づく。**要 org signoff**＝責任3レイヤー文面（[#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004)/[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1003)）と費用・PII 記述（[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1003)）。マージ順＝[#1002](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1002)→[#1003](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1003)（mkdocs 重複）、[#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004) は独立。Tier 3（[#876](https://github.com/digitaldemocracy2030/kouchou-ai/issues/876) rename＝mkdocs-redirects／[#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977) anchor）は content gap の後。
- **Azure デモ環境の自動デプロイを復旧＋OIDC 移行完了（2026-10-13）**: `Azure Deployment` workflow が認証情報の期限切れで約 2 か月失敗し続けていた（docs-only の push でも赤くなっていた）のを特定して復旧し、恒久策として認証を OIDC（federated credential）へ移行した。PR [#1011](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1011) merge 済み・本番デプロイ green 確認済みで、期限切れによる全停止は構造的に起きなくなった。tracking issue [#1007](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1007)（大木さん起票）は受け入れ条件を満たして close 済み（2026-10-13）。デプロイ実環境の詳細（resource 名 / ID / 認証情報 / URL / 具体手順）は公開境界に従い Google Drive「広聴AI-Azureデモ環境」で管理し、本ページには載せない。
- **Dependabot: 新規 open alerts 3 件 → 2 件を PR 化（2026-10-14・進行中 PR [#1013](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1013)）**: [#950](https://github.com/digitaldemocracy2030/kouchou-ai/pull/950) が 2026-10-05 に 0 件化した後、**2026-10-12 に新規 3 件**（critical/high/medium 各 1、すべてフロントエンド lockfile）。追跡は依存保守 Issue [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)（OPEN・nishio assign）。**upstream 修正版のある 2 件**（proxy-addr 2.0.8 / source-map-js 1.2.2、いずれも build/tooling 依存で実運用露出は限定的）を `pnpm.overrides` 範囲 pin で固定する [PR #1013](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1013) を作成（**未 merge・CI / レビュー待ち**、lockfile diff は対象 2 件のみ、admin/public-viewer jest・3 app build・biome ローカル green）。**残り 1 件は upstream 修正版未公開**で [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) 継続追跡。脆弱性詳細は GitHub Security 管理で非転記。[[dependabot-alerts-2026-10-14]]より。
- **developer-wiki サイトの閲覧性改善（2026-10-14, wiki main）**: 公開 wiki（Quartz）の Explorer（左サイドバー）を **ABC 順 → 更新新しい順**に変更（フォルダは配下の最新更新日で代表、同点は辞書順）。あわせて別作業の**全ページ日本語 title 付与**・**フォルダ見出し日本語化**でサイドバーが読みやすくなった。実装は wiki repo の `quartz.layout.ts` / `contentIndex.tsx`。Explorer の sort/map/filter は client で `.toString()`→`new Function` 再評価される作りで、date を index に残す必要があることと、inner named 関数が esbuild の `__name` 注入で壊れる落とし穴は [[quartz-site-presentation]] に記録（将来 Explorer を触る人向け）。
- **ソースコードレビュー棚卸し→2 PR 投入（2026-10-16・進行中 PR [#1015](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1015)/[#1016](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1016)）**: main `eb38328d` の freshest コード（[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450)/[#996](https://github.com/digitaldemocracy2030/kouchou-ai/issues/996)/[#306](https://github.com/digitaldemocracy2030/kouchou-ai/issues/306) 周辺）を多エージェント＋敵対的検証でレビューし確定 10 件。**HIGH＝Gemini 埋め込みが全断**（統合 google-genai の `embed_content` は `.embeddings`(複数) を返すが `extract_embedding_values` が単数 `.embedding`/`dict` しか解釈せず常に `RuntimeError`＝[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) で足した Gemini 埋め込み選択が実質無効）を **PR [#1015](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1015)** で修正（実 SDK 型 introspect で確定・回帰テスト追加・CI green）。**指定カテゴリ分類の再実行漏れ**（[#996](https://github.com/digitaldemocracy2030/kouchou-ai/issues/996) の `predefined_groups`/`other_group_label` が `dependencies.params` 未登録で、増分再実行時にカテゴリ変更が "nothing changed" 判定＝古い分類のまま）を **PR [#1016](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1016)** で修正。残り 8 件（report duplicate の埋め込み欠落／admin 埋め込み検証の非接続／Azure reasoning の temperature／ローカル埋め込みの batch 単位 swap／from_dict の cluster_nums／create slug 未検証／status.json の race／散布図の薄表示 no-op）は nishio 判断待ち backlog。詳細は [[source-review-findings-2026-10-16]]。次＝[#1015](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1015)/[#1016](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1016) のレビュー・merge 判断（人間 attention 操作は明示指示時のみ）と backlog の採否。
- **レビュー backlog 6 件を追加 PR 化（2026-10-16・PR [#1017](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1017)〜[#1021](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1021)）**: 2026-10-16 のソースレビュー確定 10 件のうち、nishio go で backlog 6 件を実装（6 worktree 並列＋各回帰テスト付き、隔離 venv で独立再実行、CI green）。**[#1017](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1017)**＝[#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) 後始末（複製時に埋め込みモデルを引き継ぐ＋admin 作成時の埋め込み検証をゲート接続, A+B 同梱）、**[#1018](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1018)**＝Azure 推論モデルに temperature を送らない（OpenAI 経路のガードを Azure にミラー, C）、**[#1019](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1019)**＝from_dict の `cluster_nums` 既定を None に揃え hierarchical クラッシュを防止（E）、**[#1020](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1020)**＝create_report の `report.input` を slug 検証しパストラバーサル防止（F）、**[#1021](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1021)**＝report_status.json の読み書きを lock＋atomic 保存で保護（G）。**D** は nishio 指摘（次元混在は silent 破損でなく crash／全失敗は設定外モデルで silent 完走）を受け、silent swap をやめ **fail-fast 化**で [#1022](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1022)。**H**（散布図の薄表示）は「そもそも薄くすべきか」の design 判断が要るため、**Issue [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) で質問**し両案を候補 PR（[#1024](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1024) 薄くする / [#1025](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1025) 元の色維持, 択一）で用意した。→ **確定 10 件すべて対応着手済み**。詳細 [[source-review-findings-2026-10-16]]。次＝全 PR（[#1015](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1015)/[#1016](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1016)/[#1017](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1017)–[#1022](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1022)）のレビュー・merge と Issue [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) の採否（人間 attention 操作は明示指示時のみ、現状未実施）。
- **レビュー backlog の独立 8 PR を admin merge（2026-10-17・nishio 明示指示）**: nishio から「CI が通っている PR は admin merge」の明示指示を受け、CI 全 green の独立 8 件を squash で admin merge した（[#1015](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1015) Gemini 埋め込み `.embeddings` 複数形式の解釈 / [#1016](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1016) 指定カテゴリ変更時の llm_grouping 再実行 / [#1017](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1017) [#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450) 後始末 / [#1018](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1018) Azure 推論に temperature を送らない / [#1019](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1019) from_dict の cluster_nums / [#1020](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1020) create slug 検証 / [#1021](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1021) report_status.json の lock+atomic / [#1022](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1022) ローカル埋め込み失敗の fail-fast）。全件 branch protection の required-review だけで BLOCKED だったため admin override。**[#1024](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1024)/[#1025](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1025)（散布図ラベル薄表示の択一候補）は merge せず OPEN 保留**＝Issue [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) が未決（nishio は「今は決めない」）で、両案を同時 merge すると矛盾するため。→ 確定 10 件のうち 8 件が main 反映、残 design 判断 1 件（a/b）が [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) で継続。詳細 [[source-review-findings-2026-10-16]]。次＝Issue [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) の a/b 決定待ち。
- **情報鮮度**: Slack mirror は 2026-10-12 05:33 UTC 同期まで、議事録 txt は先頭 7/27。最新確認なしの断定は避ける。

### 議題候補（次回定例向け）

- 公開済み PyPI 0.1.0/0.1.2（MIT 表記）は **yank 完了**（nishio・2026-10-12、誤情報の撤回を優先）。①version bump（PR [#981](https://github.com/digitaldemocracy2030/kouchou-ai/issues/981) merge `055b8824`）→ ②公開（タグ `analysis-core-v0.1.3` → **PyPI 0.1.3/AGPL 公開**）→ ③**旧 0.1.0/0.1.2 を yank**（確認済み）が全完了し、**Issue [#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979) は close 済み**。PyPI の公開配布物のライセンス情報は AGPL-3.0 に揃い、MIT 誤表記版はデフォルト解決から外れた。
- Issue 棚卸しの残り方針会議候補 [#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255)（FAQ 文面・法務）/ [#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464)（API キー PO）/ [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)（ブラウザ版本流化）/ [#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227)（濃いグループ設定の粒度）の決定（[#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104)/[#474](https://github.com/digitaldemocracy2030/kouchou-ai/issues/474)/[#577](https://github.com/digitaldemocracy2030/kouchou-ai/issues/577) は 2026-10-12 に close 済み、[#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471) は scoping＋ベンチハーネス用意で実機測定待ち）。
- [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) ブラウザ版本流化は戦略会議（Polimoney は 10/24 確定、広聴AI/いどばたは 10/17-25 調整中）の意思決定事項。
- **Sign in with ChatGPT (SIWC) を API キー不要ルートの候補として観測**（nishio 発案・Slack `#2_開発_広聴ai` 2026-10-12）。ユーザが自分の ChatGPT プランでサインインし、その plan 枠（Codex の weekly limit）で推論を回す OAuth 機能。nishio の仮説＝「定額プランの**未消化 weekly quota を切り替え間際に転用すれば実質無料**で分析できる」。自治体の決済制約（[[llm-providers]]）を緩める候補になりうるが、現時点は **feasibility アイデアとして観測**。要注意 caveat＝① **embedding は SIWC 対象外（Responses API 限定）** なのでクラスタリング中核は別キー/別プロバイダが必要で「pipeline 全体が無料」にはならない、② preview 機能・OpenAI ロックイン、③ hosted デモには不適合でユーザ端末 local 配布向け、④ weekly quota が自治体スケール（数千〜数万コメント）に耐えるか未確認。[[openai-siwc-token-sharing-docs-2026-10-12]]より。

### 2026-10-12 ライセンス案内の設計判断をfile back

- [[agpl-output-and-plugin-boundaries-2026-10-12]]より、利用者に手作業を求めずCLIが案内と対応ソースを付ける方針、画面は短い表記とリンクにする方針を整理。PR [#970](https://github.com/digitaldemocracy2030/kouchou-ai/issues/970)のmain反映と最終ガイドを再確認した。
- 開発者向け入口にも反映。次に見る公開版の状況は既存の[#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979)で追跡し、資源欠如時フォールバックと通常公開の説明を混同しない。

### 後からの訂正と追記

- 2026-10-14（ヘルスチェック追記）: [#542](https://github.com/digitaldemocracy2030/kouchou-ai/issues/542) / [#876](https://github.com/digitaldemocracy2030/kouchou-ai/issues/876) / [#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977) は 2026-10-13 に PR [#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004)–[#1010](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1010)（v4.1.0 の後、v4.2.0 に収録）で **CLOSED**。managed service は「現状なし（提供者が現れる余地は残す）」で確定。最新の総括は [[kouchou-ai-docs-overhaul-2026-10]]。
- 2026-10-21: 「レビュー backlog の独立 8 PR を admin merge（2026-10-17・…）」の merge は、実際には 2026-10-16（JST 21:26）。8 本の PR で確定 9 件を反映した（[#1017](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1017) が 2 件を同梱）。停滞 Draft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) は、知見を救出した同じ 2026-10-13 に作者が merge せずに close した
- 2026-10-21: デプロイの認証まわりの記述を、公開境界に合わせて抽象化した
- 2026-12-29: [#1004](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1004)〜[#1010](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1010) は v4.1.0 でなく v4.2.0 に入ったので直した（v4.1.0 のタグは [#1001](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1001) の merge）。10-12 に残っていた open PR に Draft の [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) を足した

## 10-05〜10-12 の記録

直近（2026-10-05 以降）の主な内容は、catchup 後の現在地確認、依存保守・公開前リンク・非コード貢献・静的viewer・Azure接続案内・密度設定などの PR を順次 main 反映、外部コントリビュータの Ollama ポート PR [#952](https://github.com/digitaldemocracy2030/kouchou-ai/issues/952)、自治体 PC での WSL2 起動報告、CLI HTML 出力の `report_dir` バグ（[#953](https://github.com/digitaldemocracy2030/kouchou-ai/issues/953)/[#955](https://github.com/digitaldemocracy2030/kouchou-ai/issues/955)）と setup `.env` 欠落（[#956](https://github.com/digitaldemocracy2030/kouchou-ai/issues/956)/[#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957)）、Biome lint の main drift（[#962](https://github.com/digitaldemocracy2030/kouchou-ai/issues/962)/[#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963)）、取材由来の機能要望 4 件、古い Issue 棚卸し、Docker Hub 429 対策 [#969](https://github.com/digitaldemocracy2030/kouchou-ai/issues/969)、小粒 PR 4 件 merge、README 直リンク root cause [#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977) など。2026-10-12 当日の Issue 棚卸し全体は [[daily-report-2026-10-12]] に、ライセンス議論は [[analysis-core-license-intent-2026-10-12]] に分離している。

### 2026-10-05 そのまま読む用

- **取材対応**: 韓国からの取材に向けてデータ分析を試す。公開共有はこの概要までとし、詳細は非公開で管理する。[[interview-analysis-request-2026-10-05]]より。

以下が今回再確認した現在地。6 月 30 日版（[[meeting-report-2026-06]]）と 9 月の逐次記録（[[meeting-report-2026-09]]）は過去の観測であり、未merge / CI待ちをそのまま現在へ持ち越さない。[[current-status-2026-10-05]]より。

- **本体**: mainは9月9日の`751e2c8`から変更なし。shell基盤・hydration修正・title/noindexとFlex対応はmain済み。次は残る変更と通常staticのReact [#418](https://react.dev/errors/418)を区別して確認する。
- **進行中**: [#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)〜[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)（`codex/issue-130-contributing` / `codex/issue-518-static-artifact` / `codex/issue-395-error-e2e` / `codex/issue-393-publication-links` / `codex/issue-592-azure-errors` / `codex/issue-55-density-settings`）はCI成功・未merge・必須レビュー待ち。draft [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)は競合あり。既存6PRのレビューと反映判断が残る。
- **Serverless**: [#22](https://github.com/tokoroten/kouchou-ai-serverless/pull/22)〜[#26](https://github.com/tokoroten/kouchou-ai-serverless/pull/26)は9月9日にmain済み。過去の承認待ち記録を更新した。現在は依存更新[#29](https://github.com/tokoroten/kouchou-ai-serverless/pull/29) / [#30](https://github.com/tokoroten/kouchou-ai-serverless/pull/30) / [#31](https://github.com/tokoroten/kouchou-ai-serverless/pull/31) / [#33](https://github.com/tokoroten/kouchou-ai-serverless/pull/33)がbuild失敗で、原因調査が次の候補。
- **保守（進行中）**: [#947](https://github.com/digitaldemocracy2030/kouchou-ai/issues/947)をnishioが担当し、GitHubの非公開脆弱性報告機能を有効化。報告ボタンと通知購読を確認した。SECURITY.md・貢献ガイドの案内は[#948](https://github.com/digitaldemocracy2030/kouchou-ai/issues/948)（`codex/issue-947-security-policy`）で未merge、ローカルstrict build・CI文書build・CodeQL成功。次はPRレビュー・CLA本人確認と通知の実運用確認。[[catchup-2026-10-05]]より。

- **製品判断**: [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)のブラウザ版本流化、Flexの標準処理への自動切替は未決。北見の高校授業の報告など、分析から対話へつなぐ利用観測を判断材料にする。high priorityは[#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) / [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)。
- **情報鮮度**: Slackは10月5日06:10 JST同期まで、議事録は今日txt/htmlを再取得しても先頭7月27日。今回の確認範囲と固定snapshotは [[catchup-2026-10-05]] に記録した。
- **復帰文脈 / Wiki保守**: 直前にやっていたのは実装ではなく、国内 broad listening 事例と TTTC→広聴AI lineage の wiki filing-back。次は [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) 公開事例ページの schema / 掲載候補 / 読み方ガイド整理が自然だが、6月30日のopen PR/issue観測は古いので [[current-status-2026-10-05]] を先に読む。加えて wiki lint の孤立13件を、過去の issue/PR判断、Windows実機メモ、ラベル評価依頼、行政RAG調査へ接続して復旧した。[[codex-session-recall-broadlistening-lineage-2026-10-05]]より [[current-open-issue-triage-2026-06-01]]より [[codex-windows-environment-memo]]より [[cli-pipeline-experiment-roadmap-2026-06-02]]より [[digital-agency-legal-rag]]より。

#### 2026-10-05 依存保守

- **進行中**: nishio担当の[#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)について、依存更新・互換性対応を[#950](https://github.com/digitaldemocracy2030/kouchou-ai/issues/950)（`codex/issue-949-dependency-updates`）へ提出、未merge。単体テスト・本番build・ブラウザ回帰はローカル成功。[[catchup-2026-10-05]]より。
- CIの単体テスト・全build・CodeQL・全体E2Eが成功。21:30追記: 関数説明の警告を `5fd6e50` で修正し、CodeRabbit再レビューも指摘なし。通常マージは必須承認1件未充足で拒否され、承認後のマージを継続確認中。上流修正版待ちの残件は[#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)で追跡し、main反映後に再評価する。[[catchup-2026-10-05]]より。

#### 2026-10-05 21:45 PRレビュー・マージ

- **main反映済み**: 明示されたadmin merge許可に基づき、レビュー・CI成功の[#950](https://github.com/digitaldemocracy2030/kouchou-ai/issues/950)（依存保守）と[#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)（公開前リンク案内）をマージ。[#948](https://github.com/digitaldemocracy2030/kouchou-ai/issues/948)（非公開報告案内）もMERGEDを確認。残件は[#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)で継続。[[catchup-2026-10-05]]より。
- **進行中**: [#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)・[#942](https://github.com/digitaldemocracy2030/kouchou-ai/issues/942)の競合を解消し、[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)も最新mainへ追従。CodeRabbitのSUCCESSに利用上限による未実行が混ざっていたため、本文と対象commitを確認して再レビュー中。更新後CIは成功し、15分間隔でレビュー・修正・許可済みadmin mergeを継続確認する。[#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)はDraft・競合ありで対象外。

#### 2026-10-05 22:06 静的viewer成果物

- **main反映済み**: [#942](https://github.com/digitaldemocracy2030/kouchou-ai/issues/942)は最新HEADのCodeRabbit指摘なし・CI成功を確認し、`d504147` でマージ。[#518](https://github.com/digitaldemocracy2030/kouchou-ai/issues/518)には常設URL公開などの残件を残してopen維持。[[catchup-2026-10-05]]より。
- **進行中**: [#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)は再レビュー中。[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)は利用枠回復後に再要求する。古いSUCCESS表示だけではマージしない。

#### 2026-10-05 22:18 非コード貢献案内

- **main反映済み**: [#941](https://github.com/digitaldemocracy2030/kouchou-ai/issues/941)を最新HEADの再レビュー・CI成功後に `dd17964` でマージ。[#130](https://github.com/digitaldemocracy2030/kouchou-ai/issues/130)もCLOSED。感想・質問・事例共有などの入口が反映された。[[catchup-2026-10-05]]より。
- **進行中**: 残る[#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)・[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)は利用枠回復後のレビュー待ち。22:48以降に順次確認する。

#### 2026-10-05 23:04 エラー復帰E2E

- **main反映済み**: [#943](https://github.com/digitaldemocracy2030/kouchou-ai/issues/943)は最新HEADのCodeRabbit指摘なし・CI成功後に `a0a5bb4` でマージ。[#395](https://github.com/digitaldemocracy2030/kouchou-ai/issues/395)はSpreadsheet・AI詳細設定の残件を記録しopen維持。[[catchup-2026-10-05]]より。
- **進行中**: 残る[#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)・[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)のレビューを順次再要求する。

#### 2026-10-05 23:19 Azure接続案内のレビュー対応

- **進行中**: [#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)のCodeRabbit実レビューは実装指摘なし、関数説明の警告があったため `4c2d3c1` で説明を追加。Biome・Ruff成功、動作変更なし。最新HEADのCI・再レビュー後にマージ判断する。[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)もレビュー待ち。[[catchup-2026-10-05]]より。

#### 2026-10-06 00:06 Azure接続案内を反映

- **main反映済み**: [#945](https://github.com/digitaldemocracy2030/kouchou-ai/issues/945)を修正後レビュー・CI成功後に `fedf67a` でマージ。[#592](https://github.com/digitaldemocracy2030/kouchou-ai/issues/592)は解析パイプライン全体の例外処理等を残してopen維持。[[catchup-2026-10-05]]より。
- **進行中**: 残る[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)のCodeRabbitレビューを00:06に再要求した。

#### 2026-10-06 00:26 旧密度設定の互換性

- **進行中**: [#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)のレビュー指摘を `ec3f98b` で修正。旧設定の不正な密度値だけを補い、他の表示設定とファイルを保持する。関連API51テスト・lint成功、最新CIと再レビュー待ち。[[catchup-2026-10-05]]より。

#### 2026-10-06 00:37 密度割合の表示を修正

- [[catchup-2026-10-05]]より、[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)の追加レビュー指摘を受け、割合表示の丸め誤差を修正。UI12テストが成功し、指摘スレッドも解消確認済み。
- `codex/issue-55-density-settings` の `2a90f9e` は未merge。利用枠回復後の最新HEAD全体の再レビューとCI完了を確認する。

#### 2026-10-06 21:30 外部PR [#952](https://github.com/digitaldemocracy2030/kouchou-ai/issues/952) Ollamaポート変更

- 初参加の外部コントリビュータによる [#952](https://github.com/digitaldemocracy2030/kouchou-ai/issues/952) を main `73ce8df` へ反映し、[#951](https://github.com/digitaldemocracy2030/kouchou-ai/issues/951) はCLOSED。`compose.yaml` のollamaホスト側ポートを `OLLAMA_HOST_PORT`（既定11434）で変えられるようにした。アプリはコンテナ間の `ollama:11434` で接続するため設定変更は不要。
- `docs/index.md` のポート表への追記は main `a12d68e` へ直接反映済み。初回コントリビュータのPRはワークフロー承認まで CodeQL が走らない点もレビュー時に要確認。

#### 2026-10-06 自治体PCでのWSL2起動報告

- 大木さんが自治体内で流用可能な Windows 11 PC で、Docker Desktop を使わず WSL2 + `./start_linux.sh` で広聴AIを動かせたと Slack で報告。自治体は Docker Desktop の規約上、規模に関係なく有料になる。
- 推奨案（Windows ガイド冒頭で個人・小規模はDocker Desktop / 自治体・大組織はWSL2+Docker Engineへ分岐、政府機関は有料と明記）を大木さんに伝えた。進行中（未起票）。大木さんの手順共有と反応を待って issue / docs PR 化する。詳細は [[windows-distribution-options]]。

#### 2026-10-07 CLIのHTML出力が最後で失敗する不具合（[#953](https://github.com/digitaldemocracy2030/kouchou-ai/issues/953) / PR [#955](https://github.com/digitaldemocracy2030/kouchou-ai/issues/955)）

- **進行中（PR [#955](https://github.com/digitaldemocracy2030/kouchou-ai/issues/955)、未merge・CI/レビュー待ち）**: 既定のCLI実行（HTML出力あり）が、可視化の段階で `report_dir` 未定義となり失敗する（[#953](https://github.com/digitaldemocracy2030/kouchou-ai/issues/953)）。main `a12d68e` で再現。npmビルド時代の参照が残っていたのが原因。Web UIは常に `--without-html` なので影響なし。参照を削除し回帰テストを追加（branch `fix/cli-visualization-report-dir`、analysis-core 257テスト成功）。
- **別Issue [#954](https://github.com/digitaldemocracy2030/kouchou-ai/issues/954)（未着手・方針未決）**: CLIクイックスタートが案内する `report_url_pattern` / `report_html_title` が、設定検証で弾かれ、ワークフロー経由でもプラグインに届かない。トップレベルに置くか、`hierarchical_visualization` の中に置くかの判断が要る。

#### 2026-10-07 セットアップスクリプトの .env 欠落（[#956](https://github.com/digitaldemocracy2030/kouchou-ai/issues/956) / PR [#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957)）

- WSL2 の件の調査中に見つかったバグ。`setup_linux.sh` / `setup_mac.sh` / `setup_win.ps1` が作る `.env` に `CLIENT_STATIC_BUILD_BASEPATH` と `REVALIDATE_SECRET` がなく、スクリプトで入れた環境では静的版ダウンロードが必ず HTTP 500 になり、表示更新の依頼が 401 で拒否されていた（反映が最大 5 分遅れる）。開発者は `cp .env.example .env` を使うので気づかれていなかった。Docker で修正前後を再現して確認した。
- 進行中: PR [#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957)（`fix/issue-956-setup-env`、未merge）。3 スクリプトに 3 行を追加し、`.env.example` との抜けを CI で検出するチェックを付けた。CI は全て通過、CodeRabbit のレビュー待ち。既存の利用者は `.env` への追記かスクリプトの再実行が必要。

#### 2026-10-09 Biome lint が main で落ちている件（調査のみ）

- **何をしたか**: PR [#961](https://github.com/digitaldemocracy2030/kouchou-ai/issues/961) の「全体 lint は main 時点から落ちている」注記を調査。viewer 7 件 / admin 7 件 / dummy-server 9 件が main に残り、viewer は 2026-02 の [#769](https://github.com/digitaldemocracy2030/kouchou-ai/issues/769) / [#798](https://github.com/digitaldemocracy2030/kouchou-ai/issues/798) / [#811](https://github.com/digitaldemocracy2030/kouchou-ai/issues/811) と 9 月の [#935](https://github.com/digitaldemocracy2030/kouchou-ai/issues/935) が持ち込んだ。[[biome-lint-main-drift-2026-10-09]]より。
- **なぜ**: lefthook の Biome は導入初日から `skip: true`、CI に Biome workflow は一度も無く、CI 化の [#264](https://github.com/digitaldemocracy2030/kouchou-ai/issues/264) は実装なしで close。以後は「触ったファイルだけ clean」で PR が通る慣行になった。
- **次に見るか**: 一括修正（tsconfig.json は Next.js が書き換えるので ignore）→ build workflow に `biome ci` を足す順序で入れるか。[#700](https://github.com/digitaldemocracy2030/kouchou-ai/issues/700)（Devesh36 assign のまま open）の扱いも要判断。
- **進行中（同日追記）**: 上記の順序で実施することにし、[#962](https://github.com/digitaldemocracy2030/kouchou-ai/issues/962) を起票、[PR #963](https://github.com/digitaldemocracy2030/kouchou-ai/pull/963)（`fix/biome-lint-zero-and-ci`、未merge）を作成。3 ディレクトリとも Biome 0 件、CI 全成功・CodeRabbit 指摘なし。必須承認待ち。マージ後は以後の PR で全体 lint が gate になる。
- **整理済み（同日追記）**: [#700](https://github.com/digitaldemocracy2030/kouchou-ai/issues/700)「Biome 設定の調整」は、要件が pnpm workspace 移行で解消済みか [#962](https://github.com/digitaldemocracy2030/kouchou-ai/issues/962) に引き継ぎ済みのため、理由を書いて close した。
#### 2026-10-09 取材で受けた機能要望 4 件を実装（1 本 PR、2 本は会社側で継続）

- 取材の中で出た 4 件の要望（ヘイト表現の比率 / 政策提案だけの地図 / 全画面のまま粒度切替 / 全画面のまま日英韓切替）を 3 つの topic branch で実装した。`feat/opinion-speech-classification`（意見ごとの侮辱・政策提案ラベルを属性に載せ、既存の属性フィルタで絞る。pytest 282）、`feat/fullscreen-cluster-level`（全画面ツールバーに全体⇄詳細の切替。Jest 132）、`feat/fullscreen-language-switch`（結果 JSON の `translations` と最小辞書で ja/en/ko 切替、翻訳 CLI 追加。[#323](https://github.com/digitaldemocracy2030/kouchou-ai/issues/323) に沿う。Jest 153 / pytest 270）。
- 進行中: 粒度切替は実ブラウザ確認と E2E 追加のうえ Issue [#960](https://github.com/digitaldemocracy2030/kouchou-ai/issues/960) / PR [#961](https://github.com/digitaldemocracy2030/kouchou-ai/issues/961) として提出済み（CI・レビュー待ち。全画面での切替は PC 前提とし、スマホ幅は対象外）。残る 2 branch（分類、言語切替）は会社側の Claude Code へ渡して観察中（PR 化は西尾が中身を見てから）。判断待ちはヘイトの作業定義の説明と、意見本文まで翻訳するか。既存 Biome エラーは [#962](https://github.com/digitaldemocracy2030/kouchou-ai/issues/962) / PR [#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963) で別途対応中。詳細は [[interview-feature-requests-2026-10-08]]。

#### 2026-10-11 古いIssue先頭10件の棚卸し（調査のみ）

- 古い順 open Issue の先頭 10 件（[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)/[#44](https://github.com/digitaldemocracy2030/kouchou-ai/issues/44)/[#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52)/[#55](https://github.com/digitaldemocracy2030/kouchou-ai/issues/55)/[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)/[#60](https://github.com/digitaldemocracy2030/kouchou-ai/issues/60)/[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)/[#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104)/[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121)/[#143](https://github.com/digitaldemocracy2030/kouchou-ai/issues/143)）を current main `c297bc97` にコード照合した。判定: 未解決 6（[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)/[#44](https://github.com/digitaldemocracy2030/kouchou-ai/issues/44)/[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)/[#60](https://github.com/digitaldemocracy2030/kouchou-ai/issues/60)/[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)/[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121)）、一部解決 3（[#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52)/[#55](https://github.com/digitaldemocracy2030/kouchou-ai/issues/55)/[#143](https://github.com/digitaldemocracy2030/kouchou-ai/issues/143)）、要件再確認 1（[#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104)）。GitHub の更新・close・実装はしていない。
- 要点: [#52](https://github.com/digitaldemocracy2030/kouchou-ai/issues/52) は階層図の説明連動が PR [#927](https://github.com/digitaldemocracy2030/kouchou-ai/issues/927) で main 反映済み（散布図側の選択連動は未）。[#55](https://github.com/digitaldemocracy2030/kouchou-ai/issues/55) は viewer 読込済みだが admin の閾値編集 UI が無い（PR [#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946) は未 merge）。[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11)/[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79) は作成前確認パネルに費用/時間欄の枠はあるが `目安なし` 固定で、[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79) は価格 infra が既にあるため小さい。
- 次に見る: [#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)/[#11](https://github.com/digitaldemocracy2030/kouchou-ai/issues/11) を [#884](https://github.com/digitaldemocracy2030/kouchou-ai/issues/884) の first PR で「粗い帯」として入れるか。次 batch 候補は [#170](https://github.com/digitaldemocracy2030/kouchou-ai/issues/170)/[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172)/[#173](https://github.com/digitaldemocracy2030/kouchou-ai/issues/173)/[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176)/[#186](https://github.com/digitaldemocracy2030/kouchou-ai/issues/186)（自動着手しない）。詳細は [[issue-backlog-audit-2026-10-11]] / [[issue-audit-2026-10-11-batch1]]。

#### 2026-10-12 CI の Docker Hub 429 対策 PR [#969](https://github.com/digitaldemocracy2030/kouchou-ai/issues/969) を merge（残件 [#974](https://github.com/digitaldemocracy2030/kouchou-ai/issues/974)）

- **main 反映済み**: Copilot bot 作成の PR [#969](https://github.com/digitaldemocracy2030/kouchou-ai/issues/969) を admin merge（squash, merge commit `4faaf256`）。client-build（public-viewer）のベースイメージ `node:22-alpine` 取得が Docker Hub の匿名 pull レート制限（HTTP 429）で落ちる件に、ECR Public へのフォールバック（1回目 Docker Hub→失敗で ECR Public を待機付き再試行）で対処。Dockerfile に `ARG REGISTRY=""` を追加し後方互換。CI 全 green を確認して反映。
- **評価**: 有効な火消しだが対症療法。429 は匿名 pull 制限で、根本は認証 pull。ECR Public も匿名制限を持つため保証ではない。対象も client-build のみで、同じ `node:22-alpine` を Docker Hub 直取得する `apps/admin` / `apps/static-site-builder` の Dockerfile と `azure-deploy.yml` / `api-docker-dependency-smoke.yml` が未対応。
- **次に見る**: 残件を **Issue [#974](https://github.com/digitaldemocracy2030/kouchou-ai/issues/974)** に切り出し済み（①認証 pull の恒久化 ②他ビルドへの横展開 ③リトライ設計の見直し）。着手は自動では進めない。

#### 2026-10-12 小粒 PR 4件を main 反映（[#955](https://github.com/digitaldemocracy2030/kouchou-ai/issues/955)/[#965](https://github.com/digitaldemocracy2030/kouchou-ai/issues/965)/[#967](https://github.com/digitaldemocracy2030/kouchou-ai/issues/967)/[#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957)）

- **main 反映済み**（diff + main 照合レビュー後に admin squash merge）: [#955](https://github.com/digitaldemocracy2030/kouchou-ai/issues/955) CLI の `report_dir` 未定義エラー修正（回帰テスト付き）/ [#965](https://github.com/digitaldemocracy2030/kouchou-ai/issues/965) 抽出プロンプト例の「すべき」→「必要がある」（意味の強め過ぎを抑制、admin/Python 同期）/ [#967](https://github.com/digitaldemocracy2030/kouchou-ai/issues/967) 抽出プロンプトの実測調整例を docs 追加（既定は不変）/ [#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957) setup `.env` の3キー欠落修正 + `check_setup_env.py` の CI ガード。
- いずれも correctness 問題なし。[#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957) のみ留意として `setup_mac.sh` を ubuntu CI で実行（env 生成は同一なので許容）。
- 次に見る: 残 open の [#970](https://github.com/digitaldemocracy2030/kouchou-ai/issues/970)（AGPL・規模大）/ [#963](https://github.com/digitaldemocracy2030/kouchou-ai/issues/963)（Biome gate）/ [#961](https://github.com/digitaldemocracy2030/kouchou-ai/issues/961)（全画面切替）/ [#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)（濃いクラスタ初期値・滞留）/ [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891)（Draft）。

#### 2026-10-12 README 直リンク依存の root cause を Issue [#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977) に（PR [#968](https://github.com/digitaldemocracy2030/kouchou-ai/issues/968) レビュー）

- **PR [#968](https://github.com/digitaldemocracy2030/kouchou-ai/issues/968)（外部: shingo-ohki）**: [#966](https://github.com/digitaldemocracy2030/kouchou-ai/issues/966) で英語化された `README.md` を日本語に戻し、切れた `README.md#<日本語見出し>` 直リンクを復旧する当座対応。未 merge・CI green・承認待ち。
- **nishio 判断**: そもそも README の見出しアンカーに外部資料・UI から直リンクするのが構造的におかしい。見出しの言い回し変更・絵文字・並べ替えでも静かに切れ（404 にならず README トップ着地で気づきにくい）、[#968](https://github.com/digitaldemocracy2030/kouchou-ai/issues/968) を merge しても再発し得る。
- **次に見る**: root cause 対応（安定リンクを docs の固定 URL へ寄せる／リンク切れ検出の CI 導入）を **Issue [#977](https://github.com/digitaldemocracy2030/kouchou-ai/issues/977)** に切り出し、[#968](https://github.com/digitaldemocracy2030/kouchou-ai/issues/968) にもコメント済み。[#968](https://github.com/digitaldemocracy2030/kouchou-ai/issues/968) 自体は [#966](https://github.com/digitaldemocracy2030/kouchou-ai/issues/966) 作者との意図合意を確認のうえ当座 merge 可。


### 2026-10-05 Wiki公開検査の修正

- 同じGitHub Pages origin上の別サイトへのリンクを内部リンク違反とする誤検出を修正し、5件の回帰テストを追加。相対リンク逸脱・内部リンク切れ・asset逸脱の検出は維持した。[[current-status-2026-10-05]]より。

### 2026-10-05 9月9日の実装知見をfile back

- [#944](https://github.com/digitaldemocracy2030/kouchou-ai/issues/944)〜[#946](https://github.com/digitaldemocracy2030/kouchou-ai/issues/946)の実績記録に、設定取得失敗時の保護とテストごとの保証範囲、CI成功とレビュー完了の区別を追記した。[[next-three-issues-progress-2026-09-09]] / [[testing]]より。
- 今回は記録整理のみ。実装・マージ・再テストは行っておらず、次の判断では対象PRの最新状態を確認する。


### 2026-10-09 20:07 抽出プロンプトの上流 PR 状態

- **進行中**: [#967](https://github.com/digitaldemocracy2030/kouchou-ai/issues/967)（`docs/extraction-prompts-measured-example`）は実測付きの調整例を docs に追加する PR。CI成功・競合なしだが、必須承認待ちで未merge。[[extraction-faithfulness-public-models-2026-10-08]]より。
- CodeRabbit の軽微な未解決指摘は、事実だけの文の抽出方針と機械合格基準の説明の2件。既定の入出力例を直す [#965](https://github.com/digitaldemocracy2030/kouchou-ai/issues/965) も未merge。次は指摘対応と、Wiki / PR 間の実測値の照合。

### 2026-10-09 20:34 分析から開発への経緯の振り返り

- 実験記録と作業ログを照合し、既存の公開ページに、抽出品質の発見・追試・機能要望の実装への導線を追記した。[[local-llm-extraction-faithfulness-2026-10-05]]より。
- 詳細は非公開で保存。今回は経緯の整理であり、新しい実装・再実験・merge確認ではない。次は追試の集計値の照合と、個別の成果物・PRの到達点を分けて確認する。

### 2026-10-09 20:47 エージェント利用者向け解説の構成

- 解説の焦点を、人間が使ったエージェント・モデル、実際の指示、結果を見た次の指示へ絞った。[[coding-agents]]より。
- 経緯の全件列挙を避け、基本的な分析と成果物作成の流れを非公開の下書きにした。具体例の外部公開範囲は未確定。

### 2026-10-09 所在確認

- **取材対応の所在確認**: 分析成果物・開発の継続先・検証報告の場所を再確認し、非公開の所在表を保存した。[[interview-analysis-request-2026-10-05]]より。
- コピー間に記録の鮮度差があるため、作業再開時は継続先の最新記録を参照する。

### 2026-10-09 送付前確認用の資料

- **取材対応**: 人間が確認する非公開の資料を一つの入口に集約し、画像・地図・言語照合を辿れるようにした。送付・公開とは区別している。[[interview-analysis-request-2026-10-05]]より。
- **画面の補正（進行中・未PR）**: `codex/korea-review-preview` で全画面の翻訳漏れと英語ラベルの改行を修正。関連Jest 6件とbuildが成功。次は人間による内容確認と、補正を上流へ戻す範囲の判断。[[interview-feature-requests-2026-10-08]]より。

### 2026-10-10 紅茶の好みを題材にした意見収集

- 公開検索から195投稿をlocal/privateに保存し、二商品の比較・両方への評価49件を抽出。[[tea-latte-opinion-pilot-2026-10-10]]より。
- 政治的立場を扱わない教材候補として、甘さ・濃さ・後味などの評価軸を観察できた。分析は未実施。次は曖昧な比較の確認と、[[tea-latte-opinion-dataset-feasibility-2026-10-10]]の条件で小規模な構造分析。

### 2026-10-10 14:39 紅茶データの追加収集

- 前回195件を公開検索の追加読み込み・表記揺れ14クエリで1,485件に拡張し、二商品の比較・両方への評価も49件から98件に増やした。[[tea-latte-opinion-pilot-2026-10-10]]より。
- 味・好みの語がある候補550件は未精査として区別。次は98件での構造分析、または単品意見候補の選別。原文の外部公開やpipeline実行はしていない。

#### 2026-10-10 紅茶の意見を公開デモ化

- [[tea-latte-public-demo-analysis-2026-10-10]]より、公開投稿候補548件を広聴AIで処理し、15要約修正・8意見除外後の377意見で紹介ページと標準ビューアを作成した。コード本体の変更はない。
- [[tea-latte-public-demo-lessons-2026-10-10]]に、人数比より好みの理由を見せる判断と、旧商品・未飲用・種類補完の誤抽出を記録。次は人間による精度確認と読者の探索体験を見る。X紹介文・画像を準備したが投稿は未送信。

#### 2026-10-10 紅茶デモの初見導線を改善

- 地図で何をすべきかわからないという人間の指摘を受け、感想カード → 話題別の読み送り → 任意の地図表示へ紹介画面を修正。[[tea-latte-public-demo-lessons-2026-10-10]]より。
- PC・スマホとキーボードの操作を確認。分析結果は同じ377意見で、次は初見の人が自力で読み進められるかを確認する。

#### 2026-10-10 紅茶から広聴AIの活動へ案内

- [[tea-latte-public-demo-lessons-2026-10-10]]より、別の商品を選ぶ人の共通点と、同じ商品を肯定する人の甘さへの要望の違いを、本文照合済みの4件で紹介。
- 二項対立の先の理由を聴くという政治への導入と、デジタル民主主義2030の公式紹介へのリンクを追加。次は読者が趣旨を理解し、公式紹介へ進めるかを見る。

### 2026-10-10 個別意見の言語照合

- **取材用の非公開確認資料**: 群名・概要だけでなく、抽出意見そのものも日英韓で読めるように追加。元の投稿と抽出文の翻訳は別欄にし、同じ意見IDで照合する。[[interview-feature-requests-2026-10-08]]より。
- 次は人間による訳と分類の内容確認。外部送付・公開はしていない。

### 2026-10-10 取材資料の目次

- **取材用の非公開資料**: 読者向けの3言語目次を作成し、確認用入口と区別した。分類意見・原文・地図への導線を絞り、比率は文章表示にした。[[interview-feature-requests-2026-10-08]]より。
- 次は人間による内容・見せ方の確認。送付と公開は未実施。

- **取材資料の見せ方を更新**: 目次に地図画像と既存レポートの言語別一覧を追加。全文確認は補助リンクにした。[[interview-feature-requests-2026-10-08]]より。次は人間による閲覧確認。

- **取材記録の読解補助**: 取材前後のメモと参照ページを、文字起こしの時刻に対応づけた。固有名詞の候補と音声確認待ちを区別して保存。[[interview-feature-requests-2026-10-08]]より。次は録音に基づく校正。

#### 2026-10-10 紅茶デモに散布図の段階的なガイドを追加

- [[tea-latte-public-demo-lessons-2026-10-10]]より、具体例の2点をA・Bで強調し、共通点 → 違い → 全377件の順で広げる導線を追加。同じ座標のまま読む観点を変える。
- PC・スマホ、元の地図との座標一致、個別意見と出典、全画面への遷移を確認。次は初見の人が自力探索へ進めるかを見る。

- **取材の追加依頼を整理**: 確認資料の案内メールはユーザー報告で送付済み。新たな色分け・除外前後比較・テーマ別集計の依頼を受け、必要データと未対応範囲を整理した。[[interview-feature-requests-2026-10-08]]より。次は対応範囲・分類条件・掲載方針の確認。

#### 2026-10-10 古いIssueの調査を別環境へ引き継ぐ準備

- [[issue-backlog-audit-2026-09-09]]に、未解決103件・うち2025年以前作成83件の一覧再確認を追記。Claude Codeで古い順10件から再開する調査指示を準備した。
- 完了候補・残件・統合候補を現行コードとPRで照合し、更新案と再開キューを返す範囲。個別の再判定やGitHub更新は未実施で、次は受け手の調査結果を確認する。

#### 2026-10-10 別環境のIssue調査もWiki起点へ統一

- [[wiki-driven-workflow]]より、委譲先でもdeveloper-wikiをcloneし、`work/kouchou-ai/`で実装を確認する形へ調査指示を修正。Wikiを任意の参考資料にしていた点を訂正した。
- source/analysis・定例報告・作業ログとWikiへのcommit/pushを完了条件に追加。次はキュー投入時に、この作業起点と成果参照を引き継ぐ。

#### 2026-10-10 古いIssue調査の依頼を受信側へ届けた

- [[issue-backlog-audit-2026-09-09]]より、前回はWikiへの記録のみで調査キューに届いていなかった点を修正。依頼のpush、受信側の台帳・一覧表示、同一指示文とdeveloper-wikiの取得を確認した。
- 状態は投入済み・起動待ち。次に確認するのは実際の調査開始と、10件分の根拠・判断・更新案がWikiへ共有されること。

#### 取材向け追加分析の確認資料（2026-10-10）

- [[interview-feature-requests-2026-10-08]]より、出典属性の色分け・同一座標での除外前後比較・群別集計・暫定主題整理を非公開の確認資料に追加。元の対応表で出典を検証し、三言語の画像・照合CSV・全文表示を確認した。
- 既存分類の再検証と今回の主題整理を区別し、外部の原文確認で修正できる形にした。次はユーザーの内容確認と相手方の検証・公開条件確認。追加資料の送付・公開は未実施。

#### 2026-10-12 analysis-coreのMIT表記の経緯

- 大木さんの10月11日の質問を調査。MIT表記は1月19日の雛形作成で入り、既存コード移植・PR [#746](https://github.com/digitaldemocracy2030/kouchou-ai/issues/746)・PyPI 0.1.0 / 0.1.2に継承された。[[analysis-core-license-history-2026-10-12]]より。
- 独立配布の意図は明確だがMIT化の合意は未確認。[[analysis-core-license-intent-2026-10-12]]より、次は当時の意図と表記・配布物の扱いを整理する。調査のみで、本体変更やSlackへの回答は未実施。

#### 2026-10-12 analysis-coreのAGPL訂正PR（進行中）

- 西尾さんがAGPLを正と確認。[PR #970](https://github.com/digitaldemocracy2030/kouchou-ai/pull/970)（`fix/analysis-core-agpl-license`）でMIT表記を訂正し、LICENSE本文の配布物同梱と旧表記の訂正説明を追加。[[analysis-core-license-history-2026-10-12]]より。
- sdistからwheelをビルドし、両方のAGPL metadata・LICENSE一致・twine check成功を確認。未merge・PyPI未更新で、次はPRのmergeと新版リリース。

#### 2026-10-12 生成データとプラグインのライセンス境界

- [[agpl-output-and-plugin-boundaries-2026-10-12]]より、データだけの掲示は原則としてAGPLによるソース提供義務を生まない。一方、コード入りHTML・結合プラグイン・改造版サービスは別に判断する。
- 条文と現行loader/HTML生成を確認。プラグインの独立性や互換ライセンスの選択を整理したが、例外許諾や新方針は未決。次は利用者向けFAQの範囲を検討する。

- 2026-10-12（AGPL議論の補足）: [[agpl-output-and-plugin-boundaries-2026-10-12]]より、「本体と一体」というだけでソース公開義務は生じない。私的ローカル実行と、プログラムの配布・改造版のネットワーク利用提供を分けて説明する。

- 2026-10-12（利用者向け文書の調査）: [[agpl-output-and-plugin-boundaries-2026-10-12]]より、mainのREADME/利用ガイド/プラグインガイドにケース別のライセンス解説は見当たらない。GNU日本語FAQは参考になるが、広聴AI固有の利用例を示す案内は未整備。

- 2026-10-12（HTML公開の説明案）: [[agpl-output-and-plugin-boundaries-2026-10-12]]より、HTMLを「分析結果＋表示プログラム」と説明する。利用者負担を減らすため、ライセンス案内と対応ソース導線を生成HTMLへ自動付与する案を記録（未実装）。

#### 2026-10-12 CLIレポートの案内自動付与とやさしい解説（進行中）

- [[agpl-output-and-plugin-boundaries-2026-10-12]]より、[PR #970](https://github.com/digitaldemocracy2030/kouchou-ai/pull/970)（`fix/analysis-core-agpl-license`、`d09976e`）で利用者向けガイドと、出力HTMLへのAGPL全文・対応表示ソースZIPの自動同梱を実装。通常利用者は案内を残して公開する形にした。
- 16テスト、ZIPからの同一HTML再生成、wheel/sdistのライセンス・実行確認、docs buildに成功。未merge・未リリースで、次はレビューと新版リリース。Web版静的出力は今回の対象外。

- 2026-10-12（案内を簡潔化）: [[agpl-output-and-plugin-boundaries-2026-10-12]]より、PR [#970](https://github.com/digitaldemocracy2030/kouchou-ai/issues/970)のレポート画面へのライセンス全文表示を削除。短い表記とAGPL本文・表示ソースへのリンクに変更し、全文のコピーはZIP内に維持。生成16テスト・Ruffに成功、未merge。

#### 2026-10-12 open Issue 全棚卸し（105件、close実行0）

- [[issue-backlog-audit-2026-10-12]]より、open Issue 全105件を current main `c297bc97` に照合する全棚卸しを実施（今回95件を10シャード並列調査、残10件は2026-10-11分を再利用）。今回95件の内訳は未解決47/一部解決31/要件再確認13/解決済(close候補)3/不明1。
- 今回のclose実行は0件。close候補だが未closeが4件（[#417](https://github.com/digitaldemocracy2030/kouchou-ai/issues/417) コードレビュー効率化=CodeRabbit運用で足りるか、[#519](https://github.com/digitaldemocracy2030/kouchou-ai/issues/519) エネルギー庁レポート公開状況、[#573](https://github.com/digitaldemocracy2030/kouchou-ai/issues/573) PLaMo-1B実験完了、[#871](https://github.com/digitaldemocracy2030/kouchou-ai/issues/871) Azure Blob health check切替）。いずれもコードの完了条件が無い実験型・外部成果・プロセス系で、closeに人間の確認が要る。次に見るのはこの4件のclose可否と「要件再確認」13件の方針会議化。

#### 2026-10-12 棚卸し後の判断・close と人間への判断依頼

- 何を確認: open Issue 全105件の棚卸し＋未解決53件の再検証（[[daily-report-2026-10-12]] / [[issue-backlog-audit-2026-10-12]] / [[issue-audit-2026-10-12-sweep]]）。機械で確定できる分は処理済み（close 計5件、事実整理コメント多数、ラベル整理）、残りは人間・チーム判断が必須と確定。
- 何が決まった（nishio判断）: [#213](https://github.com/digitaldemocracy2030/kouchou-ai/issues/213)=案3（矢印廃止・方向非含意の併記、good first issue 再募集）/ [#308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/308)=blocked・needs-evidence（`wontfix`→`question`）/ [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289)=exe は選択肢・実装は [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) に集約（`wontfix` 除去）/ [#577](https://github.com/digitaldemocracy2030/kouchou-ai/issues/577)=obsolete で close。
- **次に見る＝人間に求めたい判断**（優先度順）:
  1. [#474](https://github.com/digitaldemocracy2030/kouchou-ai/issues/474) bonsai 検証のゴール（採用検討 or 純粋調査の記録のみ）。純粋調査なら検証メモ link を添えて close 可。
  2. [#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471) 推奨スペックのスコープ再定義（GPUサーバ前提か、自治体の普通PC/CPU/NPU 前提か）。
  3. [#255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/255) OpenAI 使えないケアの FAQ: 事実整理を FAQ 化して進めるか、法務/専門家確認を先行か。
  4. [#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104) 利用状況把握: 運用者横断の opt-in テレメトリを設計検討するか、当面 GA4 のみで見送るか（プライバシー方針）。
  5. [#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227) 濃い意見グループ設定: 粒度を選択式(2/5/10/25/50/100)に戻すかのデザイン/PO 判断＋閉じボタン文章被りの目視。
  6. [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) aarch64: Apple Silicon 実機で docker compose→レポート生成完走の確認（実機＋実LLM課金）。取れれば close。
  7. [#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464) OpenAI APIキー確保の3択（確保/無料LLM/廃止）と PO 確定・repo secret 設定。
  8. [#517](https://github.com/digitaldemocracy2030/kouchou-ai/issues/517) 募集役割の確定＋ウェルカムMTGスライド（repo外）への反映。
  9. [#529](https://github.com/digitaldemocracy2030/kouchou-ai/issues/529) 「ブロードリスニングとは？」説明画像の修正後案をデザイナーが制作・確定。
  10. [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) ブラウザ版（serverless）を本流とするかの戦略会議での意思決定。
  11. [#519](https://github.com/digitaldemocracy2030/kouchou-ai/issues/519)（close済）の分析レポート公開 URL があれば Issue に追記。
- メモ: [#366](https://github.com/digitaldemocracy2030/kouchou-ai/issues/366) の限定公開/unlisted は PR [#500](https://github.com/digitaldemocracy2030/kouchou-ai/issues/500) で別途解決済み（更新案に注記）。[#954](https://github.com/digitaldemocracy2030/kouchou-ai/issues/954) は report_url_pattern/html_title の設定仕様決定が残る。[#507](https://github.com/digitaldemocracy2030/kouchou-ai/issues/507) は互換コードを残すかの判断待ち。in-flight PR [#960](https://github.com/digitaldemocracy2030/kouchou-ai/issues/960)/[#962](https://github.com/digitaldemocracy2030/kouchou-ai/issues/962)/[#964](https://github.com/digitaldemocracy2030/kouchou-ai/issues/964)/[#971](https://github.com/digitaldemocracy2030/kouchou-ai/issues/971)/[#972](https://github.com/digitaldemocracy2030/kouchou-ai/issues/972) はマージで各 Issue 解決見込み。


### 後からの訂正と追記

- 2026-12-29: [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) が漏れていた未解決の件数を 5 から 6 に直した（[[issue-backlog-audit-2026-10-11]]）。[#507](https://github.com/digitaldemocracy2030/kouchou-ai/issues/507) の「ver3.0 待ちで着手不可」は誤りだった。v3.0.0 は 2025-05-30 にリリース済みで、[#507](https://github.com/digitaldemocracy2030/kouchou-ai/issues/507) は 2026-11-02 に not planned で close した
