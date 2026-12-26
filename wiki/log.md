# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-27 01:58] filing-back | hidden_properties を改名する PR を出した

- 新しい名前は `hide_original_comments_where`。[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347)（未 merge）が入ると [#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) が閉じる。[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：CI とレビューの指摘を見て、merge するかを決める

## [2026-12-27 01:53] filing-back | DD2030 の月ごとの主な動きを、根拠の週次レポートつきでまとめた

- 公式サイトの年表の [website PR #247](https://github.com/digitaldemocracy2030/website/pull/247)（未 merge）に付けた月ごとの一行要約 14 か月分と根拠を [[dd2030-monthly-activity-2025-03-2026-04]] に残した。いどばたの項目は v2.0.0 に差し替えた。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新
- 次：年表と一行要約の話題の選び方を人が確かめ、merge 後に英語版へ進む

## [2026-12-27 01:53] filing-back | リリースノートの下書きの扱い方と、PyPI 版に hidden_properties の修正が無いことを記録した

- [[versioning-strategy]] に、変更点の数え方と下書きを更新する時の注意を足した
- [[mutation-testing-api-admin-viewer-2026-12-25]] に、PyPI の analysis-core 0.4.0 は [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)・[#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) より前の版だと足した
- 次：analysis-core の次の版をいつ出すかを決める

## [2026-12-27 01:00] filing-back | 次のリリースノートの下書きに、hidden_properties と extraction.categories の修正を足した

- [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)・[#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) を「直した不具合」に書き、[#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343) の「エラーで止まることがある」という説明を消した。下書きは本体の main `a128a77a` までを含む（非公開、版は未定）
- 次：`a128a77a` より後に入った変更を足す。版を決めたら、タグ名・タイトル・変更一覧のリンクを直す

## [2026-12-27 00:59] filing-back | hidden_properties と extraction.categories の修正が main に入った

- [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) と [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) を merge。[[meeting-report-draft]]・[[mutation-testing-api-admin-viewer-2026-12-25]]・[[v5-stable-release-readiness-2026-12-25]] を main 済みに更新
- 次：[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) の改名の判断と、[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) の Apple Silicon の Mac での確認

## [2026-12-26 14:38] filing-back | hidden_properties の修正 PR に、数値の書き方の違いへの対応を足した

- [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)（未 merge）のレビューの指摘を反映し、[[mutation-testing-api-admin-viewer-2026-12-25]] に記録した
- 次：[#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) と [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) の CI を見て、merge するかを決める

## [2026-12-26 14:27] filing-back | 削除済みの extraction.categories を早めに止める PR を出した

- [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346)（未 merge）。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：[#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) と [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) の CI とレビューの指摘を見て、merge するかを決める

## [2026-12-26 14:20] filing-back | hidden_properties を「本文だけを隠す」設定と決め、修正 PR を出した

- [#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) に決定を記録し、[#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344) の修正 PR [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)（未 merge）を出した。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：設定の名前を実態に合わせて変えるかを、v5.0 までに決める

## [2026-12-26 14:16] filing-back | 次のリリースノートの下書きに、v4.2.1 より後の変更をまとめた

- 本体の main `b17b1b13` までの PR を、更新時の注意・新しくできること・直した不具合に分けて書いた（非公開の下書き、版は未定）。v4.2.1 に入っている変更と、テスト・CI は除いた
- 次：版を決めたら、タグ名・タイトル・変更一覧のリンクを直す。`b17b1b13` より後に入った変更も足す

## [2026-12-26 14:13] filing-back | hidden_properties の不具合を Issue にし、aarch64 の件に確認の手順を書いた

- [#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344) を作り、[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) に Linux での確認結果と Mac での手順をコメントした。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) で、本文だけを隠すか、意見ごと隠すかを決める

## [2026-12-26 14:12] filing-back | 古いレポートの複製で hidden_properties が消える件の修正が main に入った

- [#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343)（`b17b1b13`）。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) を Linux の aarch64（Neoverse-N1）の Docker で試した。`NUMBA_CPU_NAME=generic` の有無によらずレポート作成が通り、元のエラーは再現しなかった。次は Apple Silicon の Mac での確認

## [2026-12-26 13:58] filing-back | 古いレポートの複製で hidden_properties が消えるのを直す PR を出した

- [#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343)（未 merge）。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：`hidden_properties` を指定した新しい分析が集計でエラーになる件を、[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) と合わせてどう直すかを決める

## [2026-12-26 13:57] filing-back | 次のリリースノートの下書きを本体の GitHub Releases に作った

- 入力プラグインに有効化の設定が要ること（[#1341](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1341)）を「更新時の注意」に書いた。下書きは非公開で、タグ名は仮。[[meeting-report-draft]] を更新
- 次：リリース時に正しい版のタグ名に直し、ほかの変更点と [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178) の告知文を足す

## [2026-12-26 13:56] filing-back | website の週次レポートに見出しを付け、サイト内検索から外す PR を出した

- [website PR #249](https://github.com/digitaldemocracy2030/website/pull/249)（未 merge）。[website #246](https://github.com/digitaldemocracy2030/website/issues/246) の段階 2。検索から外す指定は、メニューやフッターの語でも当たるので、本文だけでなくページ全体に付けた。[[meeting-report-draft]] を更新
- 次：年表の [website PR #247](https://github.com/digitaldemocracy2030/website/pull/247) が入ったら、英語版（段階 3）へ進む

## [2026-12-26 13:52] filing-back | 狭い画面の崩れとコンテナに渡る値の確かめ方をテストのページに書いた

- [#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337) と [#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322) の確認で使った方法を [[testing]] に追記。[#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322) はガイドの修正が済み、merge 前に残るのは本物の 1Password での Docker 版の確認だけ。[[meeting-report-draft]] を更新
- 次：Docker 版の確認の結果を見て、[#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322) を merge するかを決める

## [2026-12-26 13:43] filing-back | テスト追加で見つかった不具合の修正がすべて main に入った

- [#1338](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1338)・[#1339](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1339)・[#1340](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1340)・[#1341](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1341)・[#1342](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1342) を merge（`aa609b9b`）し、[#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335) を閉じた。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：リリースノートに、YouTube の取り込みに有効化の設定が要ることを書く

## [2026-12-26 05:32] filing-back | テスト追加で見つかった不具合の残り 19 件に、修正 PR を 5 本出した

- [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335) の分。[#1338](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1338)・[#1339](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1339)・[#1340](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1340)・[#1341](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1341)・[#1342](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1342)（未 merge）。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：CI とレビューの指摘を見て merge するかを決める。提供終了のモデルのままの再利用を止める仕様でよいかも確かめる

## [2026-12-26 00:18] filing-back | スマホ幅の数値フィルターの修正が main に入った

- [#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337)（`07ddc335`）。[[meeting-report-draft]] を main 済みに更新
- 次：実機のスマホでの表示を確かめる

## [2026-12-26 00:14] filing-back | テスト追加で見つかった不具合 5 件の修正が本体 main に入った

- [#1329](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1329)〜[#1332](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1332)（意見グループの上書き・キー除去スクリプト・属性フィルター・散布図のホバー）と [#1336](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1336)（再利用でグループ数が変わる）を merge（`b18c4afa`）。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：残りの不具合（[#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335)）。先に見るなら、再利用でモデルが決まる前に開始できる件

## [2026-12-26 00:04] filing-back | スマホ幅で数値フィルターの入力欄がつぶれるのを直す PR を出した

- [#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337)（未 merge）。375px で入力欄の文字の幅が 3px しかなかったのを 60px にした。[[meeting-report-draft]] を更新
- 次：CI とレビューの指摘を見て merge するかを決める

## [2026-12-25 23:59] filing-back | GPT-4 系の終了に備えた既定モデルの変更を完了にした

- 完了条件 6 項目を main と公開済みの版（v4.2.1、analysis-core 0.4.0）に照らし、[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303) を閉じた。[[meeting-report-draft]] を更新
- 次：[#1322](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1322) の Docker 版を本物の 1Password で確かめる

## [2026-12-25 23:55] filing-back | 公式サイトの Issue 整理で得た教訓と、残した Issue の見立てを書いた

- Issue を閉じる前に起票のきっかけまで読むルールを AGENTS.md に足した。残した 6 件の見立てを [[website-kouchou-ai-case-live-2026-06-30]] に追記し、古くなっていた要約も直した
- 次は、[#245](https://github.com/digitaldemocracy2030/website/issues/245) のうち公開情報だけで書ける部分の PR を作るかを決める

## [2026-12-25 23:50] filing-back | テスト追加で見つかった不具合の修正 PR 4 本と Issue 3 本を出した

- 修正 PR は [#1329](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1329)〜[#1332](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1332)（未 merge）、残り 19 件は [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335)。テスト追加の [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1326)・[#1327](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1327)・[#1328](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1328) は merge 済み。[[mutation-testing-api-admin-viewer-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：4 本の merge と、再利用でグループ数やモデルが変わる件の修正

## [2026-12-25 23:43] filing-back | analysis-core 0.4.0 を PyPI に公開した

- CLI の既定モデルも `gpt-5.6-luna` になり、main の新機能を PyPI 版で試せる（[#1325](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1325)）。[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]]・[[cli]]・[[refactoring-status]] を更新
- 次：[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303) を閉じるかを決める

## [2026-12-25 22:57] filing-back | API・管理画面・公開ビューアにミューテーションテストをかけた

- 塞ぐテストを [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326)・[#1327](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1327)・[#1328](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1328) にした（未 merge）。[[mutation-testing-api-admin-viewer-2026-12-25]] を作成、[[testing]]・[[meeting-report-draft]]・[[mutation-testing-llm-grouping-classification-2026-12-25]] を更新
- 次：見つかった本体の不具合を Issue にするか、どれから直すかを決める

## [2026-12-25 22:02] filing-back | Polis の参加者の散布図と推移が本体 main に入った

- [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) を merge（`0d2890a9`）。[[polis-participant-map-design-2026-11-25]]・[[polis-export-input-2026-11-25]]・[[embedding-public-results]]・[[meeting-report-draft]] を更新
- 次：商用 API と Docker 構成での確認、公開レポートのフィルタの数値欄がスマホ幅で切れる件を直すか

## [2026-12-25 21:35] filing-back | 公式サイトの「プロジェクトの歴史」を年表にする PR を出した

- [website PR #247](https://github.com/digitaldemocracy2030/website/pull/247)（年表）と [website PR #248](https://github.com/digitaldemocracy2030/website/pull/248)（終わったサミットへのリンクをフッターから外す）。どちらも未 merge
- 立ち上げの会見は 2025-01-16、Polimoney の発表は 2025-04-19 と確かめた。[[meeting-report-draft]] を更新。次は文面の確認と [website #246](https://github.com/digitaldemocracy2030/website/issues/246) の段階 2・3

## [2026-12-25 21:25] filing-back | 公式サイトの「プロジェクトの歴史」を年表に刷新する計画を Issue にした

- [website #246](https://github.com/digitaldemocracy2030/website/issues/246) に、年表に載せる基準・最初の候補 10 件・3 段階の進め方を書いた。更新が終わったことは明記済みだが、リンク集のままで何があったか読み取れないため
- [[meeting-report-draft]]・[[website-kouchou-ai-case-live-2026-06-30]] を更新。次は、決めたいこと 3 点への異論の有無を見る

## [2026-12-25 21:13] filing-back | 公式サイトの open Issue 17 件を整理した

- 10 件を閉じ（[#4](https://github.com/digitaldemocracy2030/website/issues/4) は [website PR #244](https://github.com/digitaldemocracy2030/website/pull/244) の merge で）、About の改善案 [#245](https://github.com/digitaldemocracy2030/website/issues/245) を立てた。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新
- 次は、[#117](https://github.com/digitaldemocracy2030/website/issues/117)（プライバシーポリシーと利用規約）の文面をどう決めるか

## [2026-12-25 20:48] filing-back | 大きい作業ファイルを /tmp に置かないルールを足した

- 全セッションで共有する `/tmp` が上限に達し、コマンドの出力が失われた。clone・worktree・ビルド出力は `work/` に置くと `AGENTS.md` に書いた
- worktree はファイルシステムをまたいで `git worktree move` できない。push 済みと確かめてから消し、移した先で作り直す

## [2026-12-25 20:43] filing-back | 週次更新をやめて不要になった API キーを、発行者に知らせた

- 失効の判断は発行した大木さんに任せた（[website #170 のコメント](https://github.com/digitaldemocracy2030/website/issues/170#issuecomment-8064988262)）。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新
- 次は、大木さんの返信を見る

## [2026-12-25 20:21] filing-back | Polis の取り込みから公開レポートまでを実際の AI で通した

- [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（ドラフト）で、UBI の公開データ 70 件のレポートを作り、票数の絞り込みまで確かめた。[[meeting-report-draft]] を更新
- 次：ドラフトを外すか。公開レポートのフィルタの数値欄がスマホ幅で切れる件は未対応

## [2026-12-25 20:14] filing-back | 公式サイトの「プロジェクトの歴史」の終了と技術解説への動線を website のページに反映した

- [[website-kouchou-ai-case-live-2026-06-30]] で open のままだった website の [#135](https://github.com/digitaldemocracy2030/website/issues/135) を直し、定期更新をやめる時はほかのページの案内も直す、という気づきを足した
- 次は、[website PR #239](https://github.com/digitaldemocracy2030/website/pull/239) の再開（2026-12-31 より後）

## [2026-12-25 19:55] filing-back | CLI は main から analysis-core 0.4.0 を出すことに決まり、PR を作った

- 新機能を CLI で試せるようにするため。版上げは [#1325](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1325)（未 merge）。[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：実 API で確認し、タグを push して PyPI に公開

## [2026-12-25 19:48] filing-back | 公式サイトの使わなくなった週次更新の workflow を削除した

- [website PR #243](https://github.com/digitaldemocracy2030/website/pull/243) を merge し、デプロイの成功を確認した。[[meeting-report-draft]] を更新
- 次は、PR 本文の「merge 後に人が行うこと」の片付け

## [2026-12-25 19:44] filing-back | v4.2.1 を公開した

- GPT-4o 系の提供終了（2027-01-14）に備え、[v4.2.1](https://github.com/digitaldemocracy2030/kouchou-ai/releases/tag/v4.2.1) を最新版として公開。[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]] を更新
- 次：CLI 向けに PyPI の analysis-core を出す

## [2026-12-25 19:44] filing-back | 「プロジェクトの歴史」の更新終了を公式サイトに反映し、workflow を削除する PR を出した

- [website PR #241](https://github.com/digitaldemocracy2030/website/pull/241) を merge し、[#177](https://github.com/digitaldemocracy2030/website/issues/177) を閉じた。[[meeting-report-draft]] を更新
- 次は、[website PR #243](https://github.com/digitaldemocracy2030/website/pull/243)（未 merge）

## [2026-12-25 19:43] filing-back | Polis のグループ別の票数を属性の候補から外した

- 個人の投票が分かる場合があるため、[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（ドラフト）で属性に選べないようにした。[[polis-participant-map-design-2026-11-25]]・[[meeting-report-draft]] を更新
- 次：実際の AI でのレポート作成の確認と、ドラフトを外すか

## [2026-12-25 19:40] filing-back | 公式サイトの週次更新の Issue を閉じた

- 更新を終えたため、website の [#168](https://github.com/digitaldemocracy2030/website/issues/168)・[#170](https://github.com/digitaldemocracy2030/website/issues/170)・[#173](https://github.com/digitaldemocracy2030/website/issues/173) を理由を書いて閉じた。[[meeting-report-draft]] を更新
- 次は、[website PR #241](https://github.com/digitaldemocracy2030/website/pull/241) の merge と、無効化済みの workflow を消すか

## [2026-12-25 19:37] filing-back | 活用事例の更新は自動化せず、必要なときに依頼する形に決めた

- website の [#216](https://github.com/digitaldemocracy2030/website/issues/216) を、理由と次の更新のしかたを書いて閉じた。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新

## [2026-12-25 18:43] filing-back | 公式サイトのいどばたの活用事例を 8 件に増やした結果を反映した

- [website PR #242](https://github.com/digitaldemocracy2030/website/pull/242) を merge し、[#207](https://github.com/digitaldemocracy2030/website/issues/207) を閉じた。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新
- 次は、群馬県太田市のツールがいどばたをもとにしたものかの確認

## [2026-12-25 18:39] filing-back | v4.2.1 候補を実 API で確認し、1Password 対応の PR を記録した

- 既定の `gpt-5.6-luna` で 30 件の分析が 2 方式とも完走。[[v5-stable-release-readiness-2026-12-25]]・[[meeting-report-draft]] を更新
- 任意のシークレット管理ツール対応は [#1322](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1322)（未 merge）
- 次：v4.2.1 のタグと Release、#1322 の Docker 版の実機確認

## [2026-12-25 17:39] filing-back | Polis の参加者地図に共通回答の数と警告を足した

- [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（ドラフト）を main に合わせ、近い 10 人との共通回答の表と、共通回答が少ない組の割合の警告を足した。[[polis-participant-map-design-2026-11-25]]・[[meeting-report-draft]] を更新
- 次：少人数のグループ別票数の公開をどう制限するか

## [2026-12-25 17:39] filing-back | 公式サイトの「プロジェクトの歴史」に更新の終了を明記する PR を出した

- [website PR #241](https://github.com/digitaldemocracy2030/website/pull/241)（未 merge）。週次の自動化はせず、記録として残す形。[[meeting-report-draft]] に追記
- 次は、不要になる週次更新の Issue を閉じるかを人が決める

## [2026-12-25 17:16] filing-back | 公式サイトのいどばたのページを、いどばた開発者 Wiki に照らして直した

- [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239) に、意見を頼まれた人への案内、使える場面、idobata-bot を試すときの注意を足した。[website PR #240](https://github.com/digitaldemocracy2030/website/pull/240) の merge も [[meeting-report-draft]] に反映
- 次は、「いどばた2027」の意見募集（12-31 まで）の結果と文面が食い違わないかを見る

## [2026-12-25 17:12] filing-back | 公式サイトのいどばたの活用事例ページを直した結果を反映した

- [website PR #238](https://github.com/digitaldemocracy2030/website/pull/238) を merge し、[#208](https://github.com/digitaldemocracy2030/website/issues/208)・[#125](https://github.com/digitaldemocracy2030/website/issues/125) を閉じた。[[website-kouchou-ai-case-live-2026-06-30]]・[[meeting-report-draft]] を更新
- 次は、いどばたの利用事例の追加（[#207](https://github.com/digitaldemocracy2030/website/issues/207)）

## [2026-12-25 17:12] filing-back | 公式サイトのいどばたのページは v2.0 を待つことにした

- [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239) をドラフトに戻し、idobata-bot を中心にした案内に書き換えた。[[meeting-report-draft]] を更新
- 次は、v2.0 が出たら記述を合わせ、kuboon さんに載せ方を確かめる

## [2026-12-25 17:06] filing-back | 公式サイトのいどばた・広聴AIのページの案内を直す PR を出した

- [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239)（目的別の案内）と [website PR #240](https://github.com/digitaldemocracy2030/website/pull/240)（技術解説スライドへのリンク）。どちらも未 merge。[[meeting-report-draft]] に追記
- 次は、idobata-bot の載せ方を kuboon さんに確かめる

## [2026-12-25 16:29] filing-back | 公式サイトの活用事例ページの merge を反映した

- [website PR #237](https://github.com/digitaldemocracy2030/website/pull/237) を merge。[[kouchou-ai-use-cases-2026-12-25]]・[[meeting-report-draft]] を更新

## [2026-12-25 15:56] ingest | 広聴AIの活用事例を Slack と Web から集め、一覧ページを作った

- 公開資料で確かめられた 24 件を分野別・出典つきで並べた。[[kouchou-ai-use-cases-2026-12-25]]
- 公式サイトにも載せる [website PR #237](https://github.com/digitaldemocracy2030/website/pull/237) を出した（未 merge）。次は、北見市の書き方と政治の事例の扱いを人が確かめる。

## [2026-12-25 15:32] filing-back | 再計測で見つけた穴を塞ぐテストの merge を反映した

- [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) を merge（main `1bbcca6d`）。[[mutation-testing-llm-grouping-classification-2026-12-25]]・[[meeting-report-draft]] を更新

## [2026-12-25 14:44] filing-back | 再実行の判定と集計の、変わった関数だけにミューテーションテストをかけ直した

- 16 関数・1,534 変異で検出率 84.5%。塞ぐテストを [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) にした（未 merge）。[[mutation-testing-llm-grouping-classification-2026-12-25]]
- 次は [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) のレビューと merge。

## [2026-12-25 13:45] filing-back | ミューテーションテストの穴を塞ぐテストの merge を反映した

- [#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) を merge（main `f5e597c9`）。[[mutation-testing-llm-grouping-classification-2026-12-25]]・[[testing]]・[[meeting-report-draft]] を更新
- 次は、`orchestration.py` と `hierarchical_aggregation.py` をかけ直すかを決める。

## [2026-12-25 13:29] filing-back | LLM 直接グルーピングと意見分類にミューテーションテストをかけ、穴を塞ぐ PR を出した

- 前回以降に変わった 8 ファイルが対象。検出率は 77.1% で、[#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) のテストを足すと 91.3%。[[mutation-testing-llm-grouping-classification-2026-12-25]]
- 次は [#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) のレビューと merge。

## [2026-12-25 13:07] filing-back | v4.2.1 を先に出すことに決まり、PR を 2 本作った

- main 向け #1319 と、v4.2.0 から切った release/4.2 向け #1320（どちらも同日 merge、Release は未公開）。入れる修正は 3 つ。[[v5-stable-release-readiness-2026-12-25]] の Updates に記録。
- 次は、費用上限を決めて実 API で小さなレポートを確認し、タグと Release を出す。

## [2026-12-25 12:44] filing-back | v5.0 を長期の安定版にする前にやることと、実験的扱いにするものを洗い出した

- [[v5-stable-release-readiness-2026-12-25]] を追加（AI の案、未決）。GPT-4 系の提供終了（2027-01-14）は v5.0 を待たず v4.2.1 で先に直す案。[[versioning-strategy]]・[[long-term-strategy-2026-11-02]]・[[meeting-report-draft]] からつないだ。
- 次は、v4.2.1 を出すかと、「標準／実験的」の線引きを nishio が決める。

## [2026-12-25 02:27] filing-back | 点検で見つけた古い記述・食い違いの 12 件を直した

- 内訳: 古くなった記述 9、リンク 3
- 触った頁: open-decisions、polis-export-input-2026-11-25、serverless-integration-options-2026-11-24、serverless-product-direction-2026-09-08、versioning-strategy、architecture-overview、deployment、embedding-public-results、local-dev-setup、meeting-report-draft、idobata-bot
- 12-25 の夜の無人の自走で Claude の Agent が読み、起こした側の Claude が 1 件ずつ根拠の頁を開いて確かめた分を当てた

## [2026-12-25 00:26] filing-back | 実験的な出力の扱いを、本体の公開契約にも入れた

- [本体 PR #1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318) を merge した。ブラウザ版の 2 本と合わせて、案の反映は終わり。[[serverless-experimental-marker-proposal-2026-12-24]]
- 次は tokoroten の意見を聞くこと。公開用の変換は、最初の実験を足す時に作る。

## [2026-12-24 23:35] filing-back | Polis のコメントの取り込みを merge した

- [#1317](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1317)（`comments.csv` をそのまま取り込む）を merge。[#1247](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1247) は散布図などが残るので開いたまま。[[meeting-report-draft]] を更新
- 次：デモ環境で Polis の `comments.csv` から 1 本作り、公開レポートで票数の絞り込みを確かめる

## [2026-12-24 23:35] filing-back | 実験的な出力の印を、ブラウザ版の main に入れた

- [ブラウザ版 PR #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18) と [ブラウザ版 PR #19](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/19) を merge した。以後、ブラウザ版だけが足した項目は `experimental` の下に置かない限り CI で止まる。[[serverless-experimental-marker-proposal-2026-12-24]]
- 次は [本体 PR #1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318)（公開契約の docs）の merge と、tokoroten の意見を聞くこと。

## [2026-12-24 22:04] filing-back | どこからも引かれていなかったページに参照を足した

- lint の孤立 1 件（[[yandex-strike-jp-sns-bot-claim-verification-2026-10-13]]）を、X API の料金と取得条件の参照先として [[note-annotakahiro-broadlistening-resources-2025-02-05]] から引いた。広聴AI の開発とは別の話題なので、置き場を移すかは引き続き人が決める。

## [2026-12-24 22:04] filing-back | 実験的な出力の印を、ブラウザ版と本体の 3 本の PR に反映した

- [ブラウザ版 PR #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18)（検査と README）、[ブラウザ版 PR #19](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/19)（賛否スペクトラムの画面）、[本体 PR #1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318)（公開契約の docs）。いずれも未 merge。[[serverless-experimental-marker-proposal-2026-12-24]]
- 次はレビューと、印を使う側の tokoroten の意見を聞くこと。本体の PR は #18 の後に merge する。

## [2026-12-24 22:01] filing-back | KJ法のCLI試作を公開データ 1,093 枚で動かした結果

- 11 月 27 日の実行を [[kj-method-broadlistening-framing-2026-05-25]] に追記した。126 束になり、再検討 438 回のうち否決は 2 回、表札の 37 は同じ内容の言い換えだった。
- 次に見るのは、カードの言い回しを変えると表札が分かれるか。

## [2026-12-24 21:54] filing-back | ブラウザ版の実験的な出力に付ける印の案

- 公開 JSON の形を変えない実験は印なし、項目を足すだけなら `experimental` の下、既存の項目の意味を変えるなら別の形式で包む、という案を [[serverless-experimental-marker-proposal-2026-12-24]] にまとめた（未決）。
- 旗を立てるだけの方式では、サーバ版が意味の変わった値を黙って読むことを、両版のコードで確かめた。次は tokoroten と案を決める。

## [2026-12-24 21:50] filing-back | ブラウザ版の公開 JSON をサーバ版で読む検査を PR にした

- [ブラウザ版 PR #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18) で、共通契約テストに約束の向きの検査を足した。ブラウザ版だけが項目を足すと失敗することを確かめた。[[serverless-read-compatibility-contract-2026-11-26]]
- 次は PR のレビューと、experimental の印の書き方の決定。[[meeting-report-draft]] にも記録。

## [2026-12-24 21:36] filing-back | ブラウザ版の結果をサーバ版で読める約束を、両版の最新 main で確かめた

- 通常レポートは本体の検査と公開用変換を通り、`experimental` のキーは両側の変換で落ちる。賛否スペクトラムの保存ファイルは別形式で、本体では読めない。[[serverless-read-compatibility-contract-2026-11-26]]
- ブラウザ版の公開 JSON を本体のコードに渡す検査は、共通契約テストにまだない。次はこの検査を足すかと、experimental の書き方を本体の `public-result.md` に置くかを決める。
- AGENTS.md に、push しない commit を溜めないための差分確認と、分かれた時の統合のしかたを足した。

## [2026-12-24 21:30] filing-back | 11-26 の PR 整理・コンフリクト解消と、手元の検証で別の版を拾う罠

- [[pr-conflict-resolution-2026-11-26]] を追加：#1260 を #1271 に置き換えて閉じた判断、衝突しやすいファイル（利用ガイド・`ClientContainer.tsx`）、`config.name` は入力の識別名でタイトルは `config.question`
- [[testing]] の Updates に、pnpm 9.15.4 と Node 22 以上で回すこと、`npx biome` が無関係なパッケージを拾うので `pnpm exec` を使うこと、`uv run` の openai を `requirements-dev.lock` に合わせることを追記

## [2026-12-24 21:23] filing-back | Polis のコメントの取り込みだけを別の PR に分けた

- [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) から `comments.csv` の取り込みだけを [#1317](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1317) に分けて出した。散布図・推移・グループ別の票数はドラフトに残した。[[meeting-report-draft]] を更新
- 次：[#1317](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1317) のレビューと、実際の AI でのレポート作成の確認

## [2026-12-24 19:57] filing-back | 出典 URL の制限と公開前の設定の確認を merge し、Polis の PR を見直した

- [#1282](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1282)（出典 URL を http(s) に限る）と [#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281)（弱い設定のまま Azure に公開しない）を merge。[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（Polis）はドラフトのまま。[[meeting-report-draft]] を更新
- 次：[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) からコメントの取り込みだけを分けるかを nishio が決める

## [2026-12-24 18:31] filing-back | 管理キーの整理と semver・minimatch の更新を merge した

- [#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309)（管理キーをサーバー側だけで読む）と [#1315](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1315)（間接依存 2 件の更新）を merge。[[meeting-report-draft]]・[[admin-api-key-threat-model-2026-11-11]] を更新
- 次：デモ環境で、モデル一覧・進捗表示・スプレッドシートの取り込みを確かめる。旧名のキーは v5.0 でなくす（[#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310)）

## [2026-12-24 18:17] filing-back | gpt-5.6-luna の費用・精度と Flex への送られ方をまとめた

- 12-21 の問い（Luna の精度は調べたか・費用はどう変わるか・Flex にどう送られるか）の答えを [[gpt-5-6-luna-cost-and-flex-2026-12-21]] にした。精度は未測定、費用は通常単価で gpt-4o-mini の約 1.7 倍・Flex 単価で約 0.84 倍
- 混雑のエラーコードの修正（[#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307)）と、すぐ標準処理に切り替える方針のままにした判断も同じページに置いた。[[llm-providers]] と [[pr-934-flex-review-2026-09-09]] からリンク
- 次：Luna を既定の候補にするなら、ラベルの blind A/B と抽出の忠実性で測る

## [2026-12-24 18:16] filing-back | 2027 年の進め方と Kami の憲章を idobata-bot に載せた

- nishio が 2026-12-23 に「広聴AI2027」を idobata-bot に載せた。2027 年の進め方の意見を前に出し、Kami の導入をその一節に、憲章の全文を付録にした。2027-01-01 0:00 まで意見を募集
- idobata-bot は箇条書きと表を丸ごと 1 単位にするので、長い箇条書きは段落に分けて載せた。[[kami-of-kouchou-ai-charter-2026-12-20]]・定例下書き・[[long-term-strategy-2026-11-02]] を更新

## [2026-12-24 17:24] filing-back | 表札のある束と単独の意見をKozanebaに渡す例

- [[kj-method-broadlistening-framing-2026-05-25]] に、架空の窓口の意見3枚を使って手で束を組み替えるためのJSON例を追加。
- Kozanebaの読み込み処理で表札と2枚の内訳、単独の1枚を確認。次は原文に戻って表札に合わない条件を探す。[[meeting-report-draft]]

## [2026-12-24 17:11] filing-back | マンダラートと付箋の試作を共有し再現手順を記録

- 本体の公開ブランチ `codex/optional-report-views` の先端が `47bb3ba2` と一致することを確認。
- 取得と試し方、本体の表示一覧の共通化を [[optional-visualization-plugins-2026-11-25]] に追記し、[[meeting-report-draft]] を更新。

## [2026-12-24 17:08] filing-back | KJ法のCLI試作を共有し再現手順を記録

- 本体 `codex/kj-bottom-up` の先端 `c808b5ae` を公開ブランチで確認。
- 取得・実行手順と保存出力の照合を [[kj-method-broadlistening-framing-2026-05-25]] に追記し、[[meeting-report-draft]] を更新。

## [2026-12-24 16:55] filing-back | 階層レポートの件数検証を公開ブランチへ保存

- 本体の検証コミット `d30e7e0c` を `codex/report-count-verification` に公開し、取得先を確認。
- 診断コマンド、Lean、ビューアの再現手順を [[verification-opportunities-2026-11-25]] に追記し、[[meeting-report-draft]] を更新。

## [2026-12-24 12:53] filing-back | 苫小牧市の公表 PDF から 42 件を取り出すスクリプトを repo に置いた

- 一時フォルダだけにあったものを `scripts/pubcom_parse_tomakomai.py` に移した。PDF から作り直して、当時の 42 件と一致した。[[pubcom-table-trial-2026-12-20]] から参照

## [2026-12-24 12:16] filing-back | 可視化設定の修正と依存更新の PR を main に入れた記録

- #1313・#1314・#1295・#1306・#1299・#1298・#1300 が merge 済み。[[meeting-report-draft]]・[[plugin-system]] の「進行中」を直した
- [[testing]]：static-site-builder の型検査が CI に入ったこと、lock を作り直す時の公開日の確認、Jest の同時実行によるタイムアウト
- 次は、実際のレポートでの静的サイト書き出しの確認

## [2026-12-24 06:19] filing-back | 点検で見つけた古い記述・食い違いの 9 件を直した

- 内訳: 古くなった記述 3、リンク 3、頁どうしの食い違い 2、索引 1
- 触った頁: issue-1156-opinion-comment-contract-2026-11-25、open-decisions、pr-934-flex-review-2026-09-09、report-generator-provenance-2026-12-19、versioning-strategy、broadlistening、extraction-faithfulness、llm-providers、index、public-comment-results-sample-2026-12-20
- 12-24 の夜に Claude が読み、別の担当が 1 件ずつ根拠の頁を開いて確かめた分だけを当てた（西尾の go の後）

## [2026-12-24 05:10] filing-back | 可視化設定の不具合を直す PR を出し、依存更新の PR 6 本を確認した

- #1312 の修正は PR #1314。[[plugin-system]] と [[meeting-report-draft]] に反映
- [[testing]]：static-site-builder は PR の CI で検査されないことを追記（#1300 は CI が緑でも型検査で落ちる）
- 次は #1313 → #1314 の順の merge と、#1300 のコード対応

## [2026-12-24 04:23] filing-back | 可視化プラグインの docs を点検し、wiki の古い記述を直した

- 本体 main `617e4165` と照合。[[plugin-system]]・[[embedding-public-results]]・[[optional-visualization-plugins-2026-11-25]]・[[open-decisions]] A14・[[design-principles]] に、対立軸ビューが本体に入ったことを反映
- 本体は docs の PR #1313、可視化設定の不具合の Issue #1312、design の Issue 3 件（#227・#266・#880）への現状コメント。次は #1313 のレビューと #1312 の修正

## [2026-12-23 04:14] filing-back | 抽出プロンプトの合格数のずれ（264・243 と 258・240）に答えた

- [[extraction-faithfulness-public-models-2026-10-08]] の Updates：同じ出力を、感謝だけの文 2 件の正解の決め方を変えて数えた差だった。120 件と 117 件は、合否に数えない 3 件を引くかどうかの違い。表の 264・243 は残し、Open Questions の行に解決の印を付けた
- 258・240 を出した設問ファイルは実験 repo に無く、記録された方針を当てると一致する、という形の確認。nishio の了承で反映

## [2026-12-22 11:33] filing-back | 管理キーの作業（#1309 / #1310）で得た知見を書き戻した

- [[testing]]：秘密の値がブラウザ用の JS に入らないことを、目印の値でビルドして確かめる方法（変更前の main と比べる）、Server Action の例外メッセージが本番で伏せられる件、e2e の経路の移し方
- [[kouchou-ai-forks-observation-2026-12-20]]：本体でも同じ方向で実装したことを Updates に足した
- AGENTS.md：リリース連動の後片付けはマイルストーンの Issue にする、`gh pr edit` が失敗する時は API で更新する

## [2026-12-22 05:37] filing-back | #547 の段階 3 を v5.0 のマイルストーンに Issue #1310 として入れた

- 旧名 `NEXT_PUBLIC_ADMIN_API_KEY` をなくす作業を忘れないよう、M5 に [#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310) を作った（消す場所のチェックリストつき）。PR #1309 と #547 からリンクした。記録は [[admin-api-key-threat-model-2026-11-11]] と [[meeting-report-draft]]

## [2026-12-22 04:36] filing-back | #547 を実装して PR #1309 を出した

- 管理キーをサーバー側の `ADMIN_API_KEY` だけで読む変更。ブラウザでキーを読んでいた 3 か所をサーバー経由にし、旧名は移行期間の予備として残した。本番ビルドで、ブラウザ用の JS にキーが入らないことを確かめた（main 3 ファイル → 0）
- 記録は [[admin-api-key-threat-model-2026-11-11]] の Updates と [[meeting-report-draft]]。次は CI とレビュー

## [2026-12-22 04:14] filing-back | #547 に管理キーの整理と fork の参考実装を書き戻した

- 11-11 の結論（キーの露出は脅威として扱わず、2 つのキーの運用整理に絞る）が #1197 にしか無かったので、nishio の「go」で [#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547) にコメントした。101ta28・KKA-KBS の fork を参考実装として添えた。記録は [[admin-api-key-threat-model-2026-11-11]] の Updates

## [2026-12-22 02:18] filing-back | 統計情報を集める仕組みの検討を analysis にまとめた

- [[usage-statistics-collection-2026-12-22]]：発端（Luna の時間・費用を試せない）、#104 との違い、`hierarchical_status.json` に既に残る項目、段階案、受け取る側のサーバと受け取り方 4 つの比較、未決の論点。Issue [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) に対応
- [[open-decisions]] の A15 と [[meeting-report-draft]] からリンクした

## [2026-12-22 02:02] filing-back | #1308 に受け取る側のサーバの論点を足した

- 自動送信には受け取る側のサーバが要る、という nishio の指摘を受けて、受け取り方 4 つ（GitHub の Issue フォーム・フォーム・自前のエンドポイント・外部の計測 SaaS）の比較を [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) の本文に足した。[[open-decisions]] の A15 と [[meeting-report-draft]] に記録

## [2026-12-22 02:00] filing-back | 統計情報を集める案を Issue #1308 に整理した

- nishio の判断で #104 は reopen せず、[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) を新しく作った（目的がモデルごとの時間・費用の比較に変わったため）。[[meeting-report-draft]] と [[open-decisions]] の A15 に記録

## [2026-12-22 01:40] filing-back | 利用者の環境から統計情報を集める案を議題に足した

- Slack（12-21）：Luna への切り替えの時間と費用を試せないため、nishio が「統計情報の送信に同意する」の採用を提案。大木は、利用者が選べること・環境の設定で送信を無効にできること（自治体の要件）を挙げた
- 前身の [#104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/104) は 10-12 に見送りで閉じている。[[meeting-report-draft]] の議題候補と [[open-decisions]] の A15 に記録

## [2026-12-21 15:40] filing-back | いどばたの記述を idobata-developer-wiki に移した

- nishio「今後ガンガン開発していくことを考えると、間借りより idobata-developer-wiki を作るべき」。[いどばた開発者Wiki](https://nishio.github.io/idobata-developer-wiki/) を作り、Quartz と Pages の仕組みとスクリプトも写した
- 移したページ: [[idobata-and-idobata-bot-repos-2026-12-11]]・[[idobata-forks-observation-2026-12-20]]・[[idobata-lineage-2026-12-20]]・[[idobata-dependabot-fix-2026-12-20]]。ここには行き先と、広聴AIに関わる要点だけを残した
- [[idobata]] は広聴AIとの関係に絞り、[[idobata-bot]]・[[kuboon]] に行き先を足した。広聴AIにとっての考察（[[idobata-bot-lessons-for-kouchou-ai-2026-12-11]]、[[idobata-forks-lessons-for-kouchou-ai-2026-12-20]]）はこちらに残す

## [2026-12-21 03:22] filing-back | Flex の混雑時の切り替えの修正を main に入れた

- PR [#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307) を nishio が admin merge（`617e4165`）。CI は全部通過、CodeRabbit は skipping でレビューなし。[[meeting-report-draft]] を main 済みに直した

## [2026-12-21 01:53] filing-back | Flex の混雑時はすぐ標準処理に切り替える方針のままにした

- nishio の判断：費用は通常単価で見積もるので、Flex でも切り替えでも見積もりを超えない。公式ガイドの「切り替えは呼び出し元の承認を取る」に合わせる必要はない。[[meeting-report-draft]] に記録

## [2026-12-21 01:51] filing-back | Flex が混んだ時の切り替えが効かないバグを直す PR を出した

- gpt-5.6-luna の費用と精度を調べる中で、Flex の混雑時のエラーコードが公式ガイド（`flex_unavailable`）とコード（`resource_unavailable`）で食い違っていると気づいた。両方を受け付ける PR [#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307) を出した
- Luna の精度は未調査、費用は Flex 単価なら gpt-4o-mini の約 0.84 倍（通常単価なら約 1.7 倍）。定例下書き [[meeting-report-draft]] に記録
- 次：PR の CI と CodeRabbit を見る。混雑時にすぐ標準処理へ切り替える方針を変えるかは相談

## [2026-12-21 01:37] filing-back | Kami の健康の診断は貢献を総体として見る、と直した

- 試し実行の診断が、本体の commit の作者の偏りを不健康とした。nishio の指摘で、ブラウザ版・書籍・現場の会話からの Issue も貢献として見る、と憲章 1.1.1 に足し、却下の記録の最初の例にした
- Kami のリポジトリに AGENTS.md を置き、Devin に「Kami として」と頼むだけで読む順番と約束が伝わるようにした
- [#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) を CodeRabbit のレビュー済みとして merge した。[[kami-of-kouchou-ai-charter-2026-12-20]] と [[coding-agents]] を更新

## [2026-12-20 16:02] filing-back | パブコメモードの案を本体の Issue にした

- 本体の Issue `#1302` を作った。試した結果と、決める必要のある点（既定値・名前）を載せた。[[pubcom-table-trial-2026-12-20]] と定例下書きに反映
- 次：既定値と名前の議論を見る

## [2026-12-20 16:02] filing-back | CodeRabbit のレビュー済みは最新の commit の check run で見分ける

- [#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) で、CodeRabbit が人の返信に答えた記録が、レビューしていない commit への pull request review として残った。success / neutral の check run なら 10 個の commit で実際と一致した
- [[kami-of-kouchou-ai-charter-2026-12-20]] と [[coding-agents]] を直した

## [2026-12-20 15:18] filing-back | パブコメモードを用途の切り替えにする案を記録した

- nishio が Slack で、csv出力モードを「意見・質問を処理する用途に合ったプロンプトと設定に切り替わるパブコメモード」にする案を出した。[[pubcom-table-trial-2026-12-20]] の Updates に記録
- 新規レポートでは csv出力モードが既定で ON なので、プロンプトまで変えるなら既定か作成時の選び方を決める必要がある

## [2026-12-20 13:55] filing-back | CodeRabbit のレビュー済みの見分け方を訂正した

- 指摘が無い時、CodeRabbit は pull request review を付けず、要約のコメントを「No actionable comments」に書き換えるだけだった。[#1285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1285)〜[#1287](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1287) は最新の commit をレビュー済みで、`full review` は要らなかった
- [[kami-of-kouchou-ai-charter-2026-12-20]] と [[coding-agents]] を直した

## [2026-12-20 13:53] filing-back | 101ta28 の監査記録の取り込みを保留にした

- nishio の判断で保留（いまのところ必要性をあまり感じない）。Issue 化も作者への提案もしない（[[audit-records-lessons-from-101ta28-2026-12-20]] の Updates）
- 要望が出てきたら、ソースの指紋など小さく取れる部品から見直す

## [2026-12-20 12:38] filing-back | 101ta28 の監査記録から本体が受け取れることを整理した

- fork の監査記録ブランチ（約 11,500 行）を main と照らした（[[audit-records-lessons-from-101ta28-2026-12-20]]）。小さく取れるのは、ソースの指紋（`#1291` の残件の答え）・実行中は入力のコピーを読む・モデルの応答のメタ情報・確認した内容をハッシュで照合して公開する手順
- 取り込みにくいのは、常に有効で消さない記録、本体の公開契約（プロンプトと source_code を公開）と逆向きの公開ポリシー、約 5,000 行の検証ビューアと署名。main とは 5 ファイルが衝突する
- 次は「誰が何を確かめたいのか」を決め、作者に分け方を提案するかを人が決める

## [2026-12-20 12:35] filing-back | いどばたの系譜を樹形図にした

- [[idobata-lineage-2026-12-20]] を作成。Discourse + AI の初代（2025-01〜03、アーカイブ済み）→ 2 つの試作を 2025-04-22 にまとめた本家 → fork 28 件の分岐点、と作り直した派生（Cartographer、idobata-bot）を mermaid と文字の木で並べた
- 2025-09 以降の fork の分岐点は本家の 5 つの merge に集まり、大きな枝は本家の古い時点から分かれたまま戻っていない。Cartographer は git の上ではいどばたの子ではない
- wakayama 版は公開 repo が見つからず、木に付けられていない

## [2026-12-20 12:29] ingest | 広聴AIの公開 fork を観測した

- fork 64 件と fork の fork 2 件の全ブランチを取り込み、本体の main・ブランチ・PR に無いコミットを数えた（[[kouchou-ai-forks-observation-2026-12-20]]）。独自のコミットがあるのは 25 件
- 本体に PR を出さずに大きく枝分かれしたのは 101ta28（Supabase で複数ユーザー化、監査記録と検証ツール）、KKA-KBS（AWS でマルチテナント化、Bedrock・S3）、BirdXplorer（X のコミュニティノート、週ごとの比較）。名前を変えて運用する fork が 2 件
- 次は、101ta28 の監査記録と BirdXplorer の Issue 8 について作者に声をかけるかを人が決める

## [2026-12-20 12:23] filing-back | いどばたの公開 fork を観測し、広聴AIに関係する点を整理した

- 直接の fork 52 件のうち push のあった 28 件の全ブランチを本家 main と比べ、kasseika と samboofficeota-hue を clone して読んだ（[[idobata-forks-observation-2026-12-20]]）。どの fork も本家に PR を出していない
- 広聴AIに関係する点を [[idobata-forks-lessons-for-kouchou-ai-2026-12-20]] に。20 人規模では抽出後の意見でも書き手が 13.3% 当たる、論点に拾われない意見を残す「その他」、広聴AIのクラスタリング手順がコードを使わず再実装されている、外部のアプリが管理 API を 1 本のキーで中継している
- [[idobata]] の関連バリアントに追記。次は、少人数で使う場合の説明を広聴AIの docs に足すかを決める

## [2026-12-20 08:47] filing-back | パブコメの公表表の型を 3 件の公表資料で試した

- csv出力モードの結果を公表表の型に並べ替える試作を、袖ケ浦市・五霞町・苫小牧市の公表から戻した入力で試した（[[pubcom-table-trial-2026-12-20]]）
- 既定の抽出は質問を落とし（42 件中 3 件）、疑問を要望に書き換え、ページ指定を消す。パブコメ用の抽出プロンプトで直るが、分ける粒度と案の項目への振り分け（一致 6 割弱）は残る
- 次は、パブコメ用の抽出と公表表の型を csv出力モードに足す案を Issue にするかを nishio が決める

## [2026-12-20 08:32] filing-back | 広聴AI の Kami の憲章草案と試し実行を analysis にした

- [[kami-of-kouchou-ai-charter-2026-12-20]] を作成。civic.ai の Kami の骨組みで、ソフトとコミュニティを健康に保つ AI の憲章 v0.3 を kami-of-kouchou-ai に置いた（合意前）。決まったこと・未決のこと・Devin の App の権限と約束の差をまとめた
- Claude と Devin の書き込みなしの試し実行で、憲章の矛盾と確認問題の誤り 2 つを直した。Devin は Slack App の招待後に履歴を読めた
- CodeRabbit に頼み直す時の注意（同時に 2 本まで、要約だけの PR には `full review`）を [[coding-agents]] に、合意待ちの議題を [[meeting-report-draft]] に足した

## [2026-12-20 08:31] ingest | 公開されているパブコメ結果を集めて csv出力モードと突き合わせた

- 県・市の実施状況一覧 285 案件と市町の結果公表 12 件を [[public-comment-results-sample-2026-12-20]] に。千葉県の行政手続条例に基づくパブコメは 81% が 0 件、1,000 件超えは全体で 1 件
- 結果公表は提出者数・意見数・概要・考え方が全件、対応区分 9 件、案の構造に沿った並び 7 件。csv出力モードは考え方・区分・案の構造に沿った並びを出せない
- 次は csv出力に「公表表の型」を足した場合の転記の手間を、実際の結果公表を入力に試す

## [2026-12-20 08:28] filing-back | いどばた本体の Dependabot alert をまとめて解消した記録を analysis にした

- [[idobata-dependabot-fix-2026-12-20]] を作成。いどばた本体の open alert 246 件を PR 513 で解消し（nishio が merge、open 0 件）、既存の不具合 2 つを Issue 514・515 にした
- mongoose 9 の pre フックは DB を使わないテストでは見つからない。npm の override はエントリを消すと子の依存が黙って欠ける。依存の配置が変わると Dockerfile が壊れる。どれも main と並べて同じ確認を流して確かめた
- [[idobata]]・[[security-maintenance]]・[[gotchas]]（`work/` の親の `node_modules` で欠けが隠れる）に追記

## [2026-12-20 08:26] filing-back | レポートの生成バージョンと日時の記録を analysis にした

- [[report-generator-provenance-2026-12-19]] を作成。変更前は版の記録が無く、日時は実行状態の混入（タイムゾーンなし）だけだった。`#1291` は 12-19 に merge（`24d1d61c`）され、結果 JSON と公開用 JSON に `generator` が入る
- [[meeting-report-draft]] の項目を main 済みに直し、[[versioning-strategy]] と [[embedding-public-results]] の Updates に追記。残りは本体のリリース番号・commit（build arg が要る）とビューアの表示

## [2026-12-20 04:15] filing-back | パブコメの件数の少なさは告知を控えた結果でもありうる、を追記した

- nishio の指摘を受けて [[public-comment-process-and-kouchou-ai]] に、件数は処理の手間に押さえられた結果でもありうる、という見方を足した。広島県の 13 件→2,549 件と合うが、募集の形式が違うので決め手にはならない
- 手間が下がれば集めに行ける、なら広聴AIの価値は「今の件数を楽に処理する」より「集めても処理できる」になる。県の実施状況一覧で件数の分布は取れるが、告知の量は別の材料が要る

## [2026-12-20 04:07] filing-back | パブコメの手続きと広聴AIが手伝える範囲を整理した

- 法的な位置づけ（国は行政手続法の義務、自治体は第 46 条の努力義務で条例・要綱が根拠）、工程ごとの労力、件数の実態を [[public-comment-process-and-kouchou-ai]] にまとめた
- 広聴AIが手伝うのは整理工程の分割・分類と csv出力モードだけ。受付・個人情報の除去・考え方の作成・公表書式は未対応で、自治体の大半を占める少件数のパブコメには散布図が効きにくい
- 次は公開されている「意見の概要と市の考え方」を 10〜20 件集め、件数分布と表の列を CSV 出力と突き合わせる
