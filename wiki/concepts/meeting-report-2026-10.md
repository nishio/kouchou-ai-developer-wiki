---
title: "月次報告 2026-10（10-18〜10-31 に済んだこと）"
name: meeting-report-2026-10
type: concept
summary: "2026-10-18〜10-31 に済んだ作業の記録。3 回のコードレビューと修正、API キーの漏洩の公開と v4.2.0、analysis-core 0.3.0、open Issue 89 件の棚卸し、元コメントの表示など"
sources:
  - meeting-minutes.md
  - source-code.md
  - source-review-findings-2026-10-16.md
  - code-health-review-2026-10-18.md
  - claude-provider-experiment-output-2026-10-17.md
  - issue-backlog-audit-2026-10-12.md
  - issue-backlog-audit-2026-10-28.md
---

10 月の後半に済んだこと。10-17 までの分は [[meeting-report-2026-10-18]]、翌月の分は [[meeting-report-2026-11]] にある。

項目は、それぞれの日付の時点の記録である。月をまたいだものは、終わった月に置いた。「次」と書いたことのうち、今も残るものは [[meeting-report-draft]] に引き継いだ。

## 済んだこと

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

## 日ごとの記録

下書きに書き足してきた記録。「進行中」「未 merge」は、その日の時点の状態である。

- 2026-10-29: スプリント第 1 群の PR 4 本（[#1161](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1161)〜[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164)）を「そのまま読む用」に追加

- 2026-10-29: [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) の PR [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) を「そのまま読む用」に追加し、議題候補の [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) を merge / close 判断に書き換え

- 2026-10-29: [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の merge を反映（「そのまま読む用」を merge 済みに、議題候補は close 判断と返信だけに、[#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166) の rebase 要を追記）

- 2026-10-28: open Issue 全件棚卸し（89 件）の結果とスプリント提案を追加。議題候補の「open Issue の整理提案」を 10-28 の判定に置き換え、散布図ラベル a/b は決着として更新

- 2026-10-28: 議題候補に 2026-10 の振り返りと残った 2 論点（可視化 2 つ、tokoroten の 2 手法）を追加

- 2026-10-21: 完了済みの PyPI 訂正（Issue [#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979)）を議題候補から外し（記録は [[meeting-report-2026-10-18]] にある）、「そのまま読む用」の日付と注記を中身に合わせた

- 2026-10-18: 2026-10-12〜10-17 の堆積を [[meeting-report-2026-10-18]] へ退避し、進行中・判断待ちだけに整理
