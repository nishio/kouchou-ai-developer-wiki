# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-04 17:29] filing-back | ブラウザ版の輪郭分割（PR #17）を merge

- 本体の分割方式の移植を org 版 main に入れた（`7ee94fc2`）。本体・ブラウザ版とも、輪郭を表示したまま重なりを分ける。[[scatter-cluster-contours-2026-11-25]]・[[meeting-report-draft]]
- 本体の `#1259` は残件が無くなったが、close はまだしていない

## [2026-12-04 17:27] filing-back | Dependabot 対応の `#1278` が main に入った

- 12-01 の 2 件は fixed。同日に新しい open alert が 5 件出た（詳細は公開境界により書かない）。うち 3 件は override の固定先が更新を止める、12-03 と同じ型。[[security-maintenance]]・[[meeting-report-draft]]

## [2026-12-04 17:23] filing-back | 12-01 の作業で見つかった教訓を書き戻す

- main を取り込んだ直後の CodeRabbit の範囲外チェックの誤検知を [[gotchas]] に
- ブラウザ版の `known-divergences.json` が廃止済みであることを [[serverless-integration-options-2026-11-24]] ほか 2 ページに
- 試作ブランチを別環境に置いたまま wiki に名前だけ書いた件（Polis の CLI 試作）から、push か再現手順を残すルールを AGENTS.md に

## [2026-12-04 17:22] filing-back | `#1279` が main に入り、`#1276` が閉じた

- nishio が `#1279` を merge。残る `#1278`（Dependabot）は main と衝突しない（承認待ちのまま）。[[meeting-report-draft]]

## [2026-12-04 03:05] filing-back | lint で古くなった記述 2 か所に印

- 機械 lint は無検出。12-03〜12-04 の更新を見て、`#1277` を「未 merge」と書いたままの [[pstack-trial-2026-12-03]] の Updates に merge の記録を足した
- [[meeting-report-draft]] の「そのまま読む用」の見出しが「最終更新 2026-11-07」のまま 12-04 までの項目を含んでいるので印を付けた（見出しの日付は rotate の日として残した）

## [2026-12-04 01:27] filing-back | `#1277` が main に入り、`#1275` が閉じた

- nishio が `#1277` を merge。残る `#1278`・`#1279` は main と衝突しない（承認待ちのまま）。[[meeting-report-draft]]

## [2026-12-03 18:05] filing-back | `#1276` を PR `#1279` で直し、Dependabot の 2 件を PR `#1278` にした

- 描画のエラーを「API接続エラー」と表示しない修正を `#1279` に（本番ビルドで確認、未 merge）。[[pstack-trial-2026-12-03]]・[[meeting-report-draft]]
- Dependabot の 2 件は以前の範囲 override の固定先が原因で、固定先を修正版に上げる `#1278` を出した。[[security-maintenance]]
- 3 本とも CI 成功・互いに衝突なし。`#1279` は CodeRabbit の無料枠切れでレビュー待ち

## [2026-12-03 17:46] filing-back | 旧形式のレポートの表示エラー（`#1275`）を PR `#1277` で直した

- `comment_num` が無いときはコメント数の欄を出さない形にし、テストと実アプリで確認（未 merge）。[[pstack-trial-2026-12-03]]・[[meeting-report-draft]]
- push 時に Dependabot の open alert が 2 件あると表示された（12-01 に出たもの、詳細は公開境界により書かない）。[[security-maintenance]]

## [2026-12-03 17:05] filing-back | 公開ビューアの不具合 2 件を本体の Issue にした

- 旧形式の出力で画面全体がエラーになる件を `#1275`、描画のエラーを「API接続エラー」と表示する件を `#1276` にした（nishio の指示）。[[pstack-trial-2026-12-03]]・[[meeting-report-draft]]

## [2026-12-03 16:42] filing-back | エージェント用ワークフロー集 pstack の試用

- 起動時の自動ルーティングを切り、この clone の中だけで導入。merge まで進める手順と英語向けの文章系スキルは使わない。[[pstack-trial-2026-12-03]]
- `create-verification-skill` で、本物の API と公開ビューアを動かす検証スキルを本体向けに生成（実験ブランチ、未 push）。3 本の操作が通った
- 旧形式の出力で画面全体が「API接続エラー」になる不具合を見つけ、[[meeting-report-draft]] の議題候補に書いた

## [2026-12-01 21:21] filing-back | ブラウザ版の輪郭分割の PR と Polis の参加者地図の試用版

- ブラウザ版 PR #14（隠す案）を閉じ、本体の分割方式の移植をブラウザ版 PR #17 にした。[[scatter-cluster-contours-2026-11-25]]
- Polis の参加者地図を、誰でも試せる 1 ファイル HTML として個人 repo に作った（未公開）。[[polis-participant-map-design-2026-11-25]]・[[meeting-report-draft]]

## [2026-12-01 21:10] filing-back | #1226 の決定と v5.0.0 の時期を記録

- `#1226` を既定の案（会議に固有の見せ方は本体の外で試作）で決めて close。[[municipal-workshop-issues-triage-2026-11-24]]
- v5.0.0 は今は出さず、中身を綺麗にしてから書籍の発売に合わせる（nishio）。[[long-term-strategy-2026-11-02]]・[[book-release-reader-readiness-2026-11-25]]・[[meeting-report-draft]]

## [2026-12-01 10:53] filing-back | ドラフトだった #1252 を main に入れた

- 狭い画面の散布図 `#1252` をドラフトから外し、main を取り込んで CI 通過を確かめてから admin merge。`#121` は close
- 本体の open PR は Polis の `#1248` だけ（CLI での試用を先に行うため保留、`#1272` の merge で main と衝突）。[[meeting-report-draft]]・[[current-status-2026-11-28]]

## [2026-11-30 19:35] filing-back | 残りの本体 PR 4 本を main に入れ、Dependabot を 0 件にした

- `#1274`（Next.js・image-size）・`#1273`・`#1272`・`#1266` を、CI・CodeRabbit 対応・相互の衝突を確かめてから nishio の admin merge で main へ。merge 後の CI は全部成功
- Dependabot の 30 件は `#1274` で全部 fixed。「Dependabot Updates」の失敗理由も分かった。[[security-maintenance]]・[[current-status-2026-11-28]]・[[meeting-report-draft]]

## [2026-11-28 03:57] filing-back | 定期メンテナンス（catchup）の初回：現在地を 11-28 時点で観測

- `skills/catchup/SKILL.md` の手順で初めて回した。[[current-status-2026-11-28]] を作り、[[current-status-2026-11-26]] を superseded にした
- 11-27 に本体 PR 4 本が main 済み、残る 5 本は競合なし・承認待ち。研究会の運営者の回答を [[municipal-workshop-issues-triage-2026-11-24]] に、Slack の続きを [[serverless-read-compatibility-contract-2026-11-26]] に、輪郭の一本化を [[scatter-cluster-contours-2026-11-25]] に追記
- Dependabot の open alert が 30 件に増えていて対応 Issue・PR が無いことを [[security-maintenance]] と [[meeting-report-draft]] の議題候補に書いた

## [2026-11-27 18:07] filing-back | open PR 4 本を main に入れ、#1203・#1207 を PR にした

- `#1271`・`#1270`・`#1268`・`#1267` を 11-27 に main へ（CodeRabbit の指摘を直してから）。`#1266`・`#1252`・`#1248` は修正・競合解消済みで、レビューか CI 待ち
- `#1203` は PR `#1272`、`#1207` は PR `#1273`。区画クリックの要否は `#1207` で起票者に確認中。[[meeting-report-draft]]

## [2026-11-27 18:06] filing-back | 運用ルールを AGENTS.md に移し、現在地の観測を定期メンテナンスとして手順化

- 運用ルールの正本を `AGENTS.md` にした（`CLAUDE.md` は `@AGENTS.md` の 1 行）。Codex など Claude Code 以外のエージェントも同じルールを読む
- PR・Issue・CI・Dependabot・ブラウザ版・Slack・議事録を前回の current-status 以降の差分で読む手順を `skills/catchup/SKILL.md` に。開始は人が決める。[[wiki-driven-workflow]]、[[kami-pattern-for-this-wiki-2026-11-27]]

## [2026-11-27 18:02] filing-back | 機能設計の方針を 1 ページにまとめた

- 個別の Issue で示されてきた 4 つの方針（高度な機能は CLI から先に、plugin の依存を本体に入れない、Web 版と Windows 版を 1 つの実装で両立させない、指定カテゴリ分類に「その他」）を、理由・判断の例・当てはめ方つきで [[design-principles]] にまとめた
- index.md の「設計判断」と CLAUDE.md から辿れるようにした

## [2026-11-27 17:59] filing-back | AI への訂正を手元の記憶から CLAUDE.md と wiki に移した

- どの環境のエージェントにも効く訂正（wiki の書き方、log.md のリンク、共有 clone での commit、subagent への委譲、merge の一括指示の範囲、検証のお願い Issue、実験の基準入力など）を CLAUDE.md に移した
- テストの回し方と mock の注意は [[testing]]、脆弱性の告知の書き方は [[security-maintenance]] に追記。[[kami-pattern-for-this-wiki-2026-11-27]] の応用案 2

## [2026-11-27 17:54] filing-back | 公開境界を push 前に機械で検査する

- `scripts/check_public_boundary.py` と push 前の git hook を追加。鍵の形・Azure の host 名の形と、手元の一覧（期限つきで伏せる語を含む）で、push する commit の追加行とメッセージを止める。期限後も止めたまま知らせる
- 有効化は `git config core.hooksPath scripts/hooks`（CLAUDE.md のオンボーディングに追記）。[[kami-pattern-for-this-wiki-2026-11-27]]

## [2026-11-27 17:52] filing-back | Kami の骨組みでこの wiki の運用を点検

- civic.ai の Kami（既存モデル＋指示＋メモを人が確かめ・直し・止める単位）を wiki の保守に当てた。出典必須と書き戻しは重なる。公開境界が指示だけ、訂正が作業機の手元だけ、モデル更新後の確認なし、読者の異議の経路なし、が欠け。[[kami-pattern-for-this-wiki-2026-11-27]]
- 次：公開境界の push 前検査（期限つきの禁止を含む）
