# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-31 16:49] filing-back | 今日足された記述が本文に届いていなかった所を 11 ページで直した

- [[meeting-report-2026-12]]：使わなくなった API キーは、2026-12-30 に失効と設定の削除が済んでいる（website #170 の返信で確かめた）
- [[code-health-review-2026-10-18]]：未着手の backlog の照合が 2 つに分かれていたので、1 つにまとめた。「確定・修正済みの 10 件」は、修正済み 9 件と、当時判断待ちの 1 件だった
- [[gotchas]]・[[pipeline]]：同じ comment-id が重複した時の扱い（画面は番号を振り直す、CLI と Polis の取り込みは止める）を、自動採番の説明に足した
- [[design-principles]]：方針 5〜7 は判断の例が 1 件ずつなので、「繰り返し使われてきた」をやめた
- [[admin-api-key-threat-model-2026-11-11]]：#885 の計画が出たのは、担当を引き受けた翌日の 10-23（日本時間）
- [[issue-triage-2026-12-28]]・[[sensemaker-comparison-2026-12-29]]・[[issue-backlog-audit-2026-10-12]]・[[versioning-strategy]]・[[kami-of-kouchou-ai-charter-2026-12-20]]：後の PR や頁末の訂正に合わせた
- 本体のコードは見ていない。PR と Issue の本文・返信だけで確かめた

## [2026-12-31 15:09] filing-back | 頁末でだけ訂正されていた「ラベル付けに渡す件数の既定は 10 件」を、5 ページの本文でも直した

- CLI の既定は 3 件、管理画面/API は 30 件。main `0c294da`（当時）と手元の写し `a12d68e2` の `specs/hierarchical_specs.json` で、どちらも 3 と確かめた。10 件になる経路は [[label-quality]] のとおり
- 直したページ：[[label-quality-redesign-reset-2026-05-30]]・[[label-quality-rubric-evaluation-2026-05-29]]・[[remaining-issue-priority-2026-05-29]]・[[meeting-report-2026-06-01]]・[[slack-label-algorithm-improvement-2026-05-30]]
- [[code-health-review-2026-10-18]]：#1022 の merge を 2026-10-16 に直した（GitHub で確かめた）

## [2026-12-31 11:54] filing-back | lint の続き：残りの analysis と主な source を読み、後の記録に追い越された所を 50 ページ直した

- 多くは、PR の merge や Issue の close の後も、本文・summary・Open Questions が前のままだった所。決着した問いは Open Questions から外し、結末を Updates に書いた。PR・Issue の状態は 2026-12-31 に GitHub で確かめた
- 今の使い方に関わる直し：[[llm-grouping-supervised-classification]]（人が決めたカテゴリは API でも受け取る）、[[extraction-faithfulness]]（パブコメ用の抽出と、意見が取り出されなかった回答の一覧）、[[team-mirai-local-llm-quality-2026-11-10]]（比べた相手は今の既定モデルではない）、[[label-coverage-policy-2026-05-29]]（CLI の既定の件数）
- 方針の頁：[[long-term-strategy-2026-11-02]] の「11〜12 月に v5.0」は、もう予定ではないと足した
- 読み切れていない：issue-backlog-audit の大きい 2 ページの表、stale-issue-disposition と other-issue-candidates の一部、event-2026-08-02 の事例の一覧、source の一部。`work/kouchou-ai` の写しが 2026-10-06 で止まっているので、コードは GitHub の main を直した所だけ見た

## [2026-12-31 10:53] filing-back | lint の続き：前の 2 回で通して読んでいない analysis 61 ページを読み、後の記録に追い越された所を 11 ページ直した

- 直した：[[crux-upper-groups-prototype-2026-12-29]]、[[crux-pair-check-2026-12-29]]、[[fetch-reports-deprecation-and-storage-health-2026-05-26]]、[[mutation-testing-llm-grouping-classification-2026-12-25]]、[[mutation-testing-api-admin-viewer-2026-12-25]]、[[fork-adoption-review-2026-12-29]]、[[sensemaker-comparison-2026-12-29]]、[[kouchou-ai-place-in-civic-ai-2026-12-28]]、[[pubcom-table-trial-2026-12-20]]、[[public-comment-process-and-kouchou-ai]]、[[github-permission-narrowing-2026-12-29]]。多くは、Updates に結果があるのに本文・summary・Open Questions が前のままだった所
- パブコメ用の抽出の設定（#1381）が、パブコメの手続きのページに届いていなかった。Issue の Status を更新するジョブが #1382 の後も動いていることは、GitHub の実行ログで確かめた
- 残りの 50 ページは直していない。Issue・PR の状態は、直した所に関わるものを GitHub で確かめた。本体のコードとは照合していない
- 読んでいない：月次・current-status・daily-report・issue-backlog-audit、label-quality、team-mirai、event-2026-08、long-term-strategy、serverless-implementation、kami の憲章、code review と pr-* の系統の analysisなど、source と月次報告の本文

## [2026-12-31 10:46] filing-back | Polis の地図の PCA の精度は、コメントの並び順で変わると分かった

- 公開 20 会話で 3 通りの並びを比べ、第 2 軸の一致度の最低は 0.9983〜0.99998。共通回答 0 件の割合への影響は最大 0.26 ポイント。[[polis-participant-map-design-2026-11-25]] の Updates に

## [2026-12-31 10:44] filing-back | 本体の gotchas を 6 件足し、作業ログから消えていた 2 件を戻した

- [[gotchas]]：Server Action の本文のもう 1 つの上限、リダイレクトで作成が失敗する件、emotion の hydration エラー、API の 1 プロセスの前提、Azure に渡る鍵、2 つの lock。[[cli]]：翻訳の訳の持ち方
- [[meeting-report-draft]]：済んだ website の API キーの返信待ちを外した
- `log.txt`：2026-05-28 12:45 と 2026-10-16 20:52 の見出しを git の履歴から戻した。どちらも、次の entry を足した commit で見出しごと消えていた

## [2026-12-31 10:39] filing-back | 2026-10 のレビューとリリースの作業から、書き残していなかった事実を足した

- [[llm-providers]]・[[versioning-strategy]]・[[security-maintenance]]：ローカル LLM の鍵の送り先、PyPI の版の決め方、alert が遅れる件
- [[code-review-r3-continuation-2026-10-23]]・[[post-review-direction-issues-2026-10-29]]：「後日出す」の結末と、ギャラリーに残っている「準備中」

## [2026-12-31 10:38] filing-back | 作業の会話に残っていた、Gemini 2.5 Pro の終了などの 3 点を足した

- [[llm-providers]]：Gemini 2.5 Pro も 2026-12-01 に終了して別モデルへ転送されるが、本体で選べなくしたのは 2.5 Flash だけ
- [[kami-of-kouchou-ai-charter-2026-12-20]]：Devin から短く頼む入口は、まだ実際に試していない。週 1 回のチェックの起動方法の候補
- [[long-term-strategy-2026-11-02]]：返答を 2 か月待った計画が、返答の約 6 時間後に PR になった例
- 次：2.5 Pro を選べなくするかを決める

## [2026-12-31 10:38] filing-back | 10 月の会話記録の読み直しから、設定項目の足し方と、出どころ・原因の誤りの訂正を書いた

- [[gotchas]]：analysis-core の工程に設定項目を足す時の登録場所。spec の `options` と `dependencies.params` の漏れは、工程を直接呼ぶテストでは見つからない
- [[code-health-review-2026-10-18]]：未着手の一覧を今の main と照合し、済んだものと残るものを分けた
- [[docs-persona-review-2026-10-13]] ほか 2 ページ：免責の 3 レイヤーは AI が出して人が承認した案、と出どころを訂正
- [[issue-backlog-audit-2026-10-12]]：#988 の merge が 1 回目に通らなかった理由の誤りを取り消した

## [2026-12-31 10:38] filing-back | 11 月の作業の会話から、経緯と罠の書き漏れを足した

- [[llm-providers]]：LocalLLM には出力の上限を送っておらず、繰り返しと例文の写しへの手当てが本体にまだ無いこと。[[team-mirai-local-llm-quality-2026-11-10]]：26B-A4B は測り直さないと決めていたこと、10 月のハーネスは残っていないこと
- [[pr-conflict-resolution-2026-11-26]]：`git checkout --theirs` で PR の追加が消えた件と、入れる順の決め方。[[testing]]：docs に写す README を増やす時の `docs.yml`。[[wiki-driven-workflow]]：見出しの時刻を後で直すと `log.txt` の古い entry が消える件

## [2026-12-31 10:37] filing-back | 機能設計の方針を 2 つ足し、画面テストと wiki 全体の点検の進め方を書いた

- [[design-principles]]：入力の問題は CLI では止め、画面では直して続ける。図の読み違えを注意書きの追加で防ごうとしない
- [[testing]]：公開ビューアの表示を変えたら、viewer states の画面テストを手元で回す
- [[coding-agents]]：446 ページの整合性チェックの進め方。[[takeaway-grounding-prototype-2026-12-28]] に「支える」の件数が多めに出ることを足した
- 次に見ること：[[issue-triage-2026-12-28]] のブラウザ版の役割分担を、会が無い中でどこで確かめるか

## [2026-12-31 09:52] filing-back | lint の続き：前回読まなかったページの「open」「未 merge」「進行中」を、後の記録と GitHub の状態に合わせた

- 本文が後の追記や merge に追い越されていた所を直した：[[plugin-system]]、[[cli]]、[[architecture-overview]]、[[local-dev-setup]]、[[pipeline]]、[[thinking-targets]]、[[gotchas]]、[[open-decisions]] の A7・A14、[[source-code]]、[[dd2030]]、[[issue-939-shell-metadata-2026-09-09]]、[[civic-ai-6pack-docs-mapping-2026-11-24]]、[[verification-opportunities-2026-11-25]]、[[book-release-reader-readiness-2026-11-25]]。PR・Issue の状態は 2026-12-31 に GitHub で確かめた
- 全ページから、PR・Issue の番号と状態の言葉が同じ文にある所をスクリプトで拾い、GitHub の状態と比べた。日付つきの当時の記録は直していない
- 読んだ：concept の主なページ（usage-modes、deployment、analysis-stance、contributing、design-principles、testing、security-maintenance、wiki-driven-workflow、experiment-methodology、embedding-public-results など。長い行は途中までの所がある）と、主な entity。一部だけ読んだ：coding-agents、extraction-faithfulness、label-quality、状態を書いている analysis 約 30 ページ
- 読んでいない：残りの analysis と source の本文、月次報告の本文（スクリプトで拾った所だけ見た）。本体のコードとの照合は、直した所に関わる数か所だけ

## [2026-12-31 08:49] filing-back | lint：12-24 以降に変わったページを照合し、後の記録に追い越された記述を直した

- [[refactoring-status]]（`static-site-builder` の廃止）、[[open-decisions]] の A15 と [[usage-statistics-collection-2026-12-22]]（要約コマンドの PR が出ていること）、[[meeting-report-2026-12]]（#1365・#1395 は main 済み）、[[meeting-report-draft]] の節の名前
- 機械的 lint の「AGENTS.md の『1 ページ』」は、頁数でなく「1 ページにまとめず」を拾った誤検知。直していない
- 通して読んだ：open-decisions、refactoring-status、versioning-strategy、v5-stable-release-readiness、remaining-five-issues-design、issue-triage-2026-12-28、llm-providers、meeting-report-draft、index。一部だけ読んだ：gotchas、testing、thinking-targets、deployment、meeting-report-2026-12 など。PR の「未 merge」と「main 済み」の食い違いは、番号が #1201 以降で両方の記述があるものだけ、全ページからスクリプトで拾って見た
- 読んでいない：上のほかの 12-24 以降の変更ページの本文と、それより前のページ。GitHub の今の状態と本体のコードとは照合していない

## [2026-12-31 04:35] filing-back | 12 月の作業の報告から、まとめに入っていなかった事実を足した

- [[mutation-testing-api-admin-viewer-2026-12-25]]：直していない画面の動き 3 件、使われていない部品、テストがまだ見ていない所
- [[testing]]：`fetch` が拒むポート番号。[[polis-participant-map-design-2026-11-25]]：共通回答の目安の根拠と計算時間。[[pstack-trial-2026-12-03]]：エラーの見分け方の理由と、試用の判断がまだなこと

## [2026-12-31 03:30] filing-back | 古いレポートの編集・複製で落ちる設定が残っていることを足した

- [[gotchas]]・[[mutation-testing-api-admin-viewer-2026-12-25]]：設定ファイルの無いレポートでは、意見の分類・`random_seed`・工程ごとのモデルなどが警告なしに落ちる。どこまで引き継ぐかは未決

## [2026-12-31 03:29] filing-back | Claude を足す PR の点検結果と、Kami の仕事の順番の変更を足した

- [[llm-providers]]：拒否された回答だけを除いて続けるのは意見の抽出だけで、賛否の工程は 1 件の拒否で分析全体が止まる。1 回の応答は 16,000 token まで
- [[remaining-five-issues-design-2026-12-28]]：#1401 の要約は `anthropic` を知らないので、後から merge する側で足す。#1415 の merge の後に、#1414 の本文を 4 か所直す
- [[kami-of-kouchou-ai-charter-2026-12-20]]：返事や対応を待っている人を先にする変更、一度通した結果、idobata-bot の意見の読み方

## [2026-12-31 03:25] filing-back | Issue 58 件の棚卸しから見えた 4 つの問いを足した

- [[issue-triage-2026-12-28]]：どこで動くか、誰の観点で見るか、結果から何を言ってよいか、使われた後に何が起きたか。AI の仮説で、チームの決定ではない

## [2026-12-31 03:13] filing-back | リリースの比較と不具合の原因の書き方のルールを足した

- AGENTS.md に、前の版との比較は同じデータと照合してから書くことと、原因の要約で「なぜ気づきにくかったか」を落とさないことを足した
- AGENTS.md に、`linkify_github_refs.py` には自分のファイルだけを引数で渡すことを足した

## [2026-12-31 03:12] filing-back | 修正版用のブランチで CI を通すのに要った手当てを足した

- [[versioning-strategy]]：`release/4.2` では、対象ブランチの追加、Action の SHA 固定、`ubuntu-24.04` への固定の 3 つが要った。1 つ目は、main から新しく切る時にも要る

## [2026-12-31 03:12] filing-back | 公開 docs の URL は末尾に / を付けると 404 になることを足した

- [[gotchas]]：docs へのリンクは拡張子なしで書く。main `6cc85b90` の README 3 言語に 404 のリンクが 1 本ずつある

## [2026-12-31 03:05] filing-back | Node 26 では corepack が使えないことと、editable の venv の罠を足した

- [[local-dev-setup]]・[[npm-vs-pnpm]]・[[architecture-overview]]：pnpm は npm で入れる
- [[testing]]：別の worktree の venv を使い回すと、違うコードをテストする

## [2026-12-31 02:44] filing-back | 新しい可視化を本体に入れるときに足りない公開項目を足した

- [[new-visualization-axes-2026-11-11]]：賛否の対象と新規性の測り方は、本体 main `6cc85b90` の公開設定の許可リストに無く、公開ファイルに出ない。「要約から落ちた声」は `opinion_novelty` で代用できる見込み

## [2026-12-31 02:32] filing-back | ミューテーションテストの道具がそのまま使えなかった点と回避策をまとめた

- StrykerJS は遅く、mutmut は FastAPI のルートを飛ばす。変異を作るところだけを使い、テストは自作の仕組みで流した。[[mutation-testing-api-admin-viewer-2026-12-25]] に足した

## [2026-12-31 00:41] filing-back | Playwright の CI の赤の結末と、静的出力の OGP 除外の修正

- 12-28 に書いて main に入っていなかった 2 件を、今の main と照合して載せた。赤のあいだに待っていた PR は Re-run でなく update-branch が要る、を [[testing]] の Updates に
- [#1183](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1183)（OGP ルートの除外をファイル単位に）を [[public-viewer-build-behavior]] の Updates に

## [2026-12-30 23:35] filing-back | Polis の参加者地図の「共通回答 0 件」の割合を公開 20 会話に広げた

- 11-30 の計算を [[polis-vote-map-experiment-2026-11-25]] に足し、近傍の組数だけを別のコードで数え直した。PCA では 2.3%〜41.8%。[[polis-participant-map-design-2026-11-25]] にも要点を書いた

## [2026-12-30 11:10] filing-back | 脆弱性ごとの Issue は、非公開 repo を作ってから始めることにした

- 非公開 repo は 2027-01-01 以降に作る予定（nishio）。[[zenn-ubie-security-factory-2026-12-21]] と [[security-maintenance]] に反映した
- 次：repo ができたら、置き場所と見せる相手を確かめて始める

## [2026-12-30 10:58] ingest | Ubie の Security Factory（脆弱性対応を自律的に回す仕組み）の記事を取り込んだ

- [[zenn-ubie-security-factory-2026-12-21]] を追加し、[[security-maintenance]] と照合した。手作業の lockfile 更新には、公開から 3 日待つ設定が効かないと分かった
- 次：pnpm を上げて `minimumReleaseAge` を設定するか、alert の件数の確認だけを自動で回すかを決める

## [2026-12-29 23:53] filing-back | 争点を探す CLI はいったん試作として扱うことにした

- #1419 は draft のまま置き、analysis-core には入れない（nishio の判断）。再検討の期限や条件は決めていない。[[crux-upper-groups-prototype-2026-12-29]]

## [2026-12-29 22:57] filing-back | 争点を探す CLI の試作を draft PR にした

- PR は #1419。analysis-core に入れるか、試作のまま置くかを相談する。[[crux-pair-check-2026-12-29]]

## [2026-12-29 22:56] filing-back | 法則との照合で見つけた残りの 3 件を起票した

- 意見の訳のテスト [#1416](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1416)、クラスタの表が欠けても集計が止まらない件 [#1417](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1417)、`public-result.md` の食い違い [#1418](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1418)。[[bend2rattle-survey-2026-12-27]] を更新
- 次：文書だけで直せる [#1418](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1418) から着手するかを決める

## [2026-12-29 22:55] filing-back | 設定の名前を変える時の確かめ方と、全体テストの並列実行をまとめた

- [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1347) で分かったことを [[testing]] に足した。旧名は前回の実行記録や結果ファイルからも入ってくるので、設定ファイルを読む所だけ直しても足りない
- 次：`hide_original_comments_where` を PyPI から使えるようにする、analysis-core の次の版を出すかを決める

## [2026-12-29 22:54] filing-back | Anthropic の API の違いと、送り直しのテスト・CI で落ちた点をまとめた

- [[llm-providers]] に、構造化出力・拒否・429 の扱いなど、ほかのプロバイダとの違いを足した。
- [[testing]] に、送り直しのテストで見る点と、docs のビルド・CodeQL で落ちた原因を足した。
- 次：#1415 の CI と merge。merge したら [[llm-providers]] の表に Anthropic を足す

## [2026-12-29 22:52] filing-back | 広聴AI の Kami に、余ったトークンを使う手順を足した

- [[kami-of-kouchou-ai-charter-2026-12-20]] に、手順の要点と、範囲・置き場所・持ち運び・数え方で直したことを書いた。
- 次は、実際に 1 回頼んで、選ぶところから報告まで通すこと。

## [2026-12-29 22:52] filing-back | Polis を手元で動かして連携を確かめる手順をページにした

- [[polis-local-testing]] を追加。起動の設定と、取り込みに失敗しても成功と表示されるなどのつまずいた点を書いた
- [[common-ground-statement-design-2026-12-29]] に、試作を取り込むかの 3 条件と期限（2027 年 3 月末）を足した

## [2026-12-29 22:51] filing-back | fork から取り入れた 6 本の PR の、merge 後の CI の結果を記録した

- [[fork-adoption-review-2026-12-29]]：6 本を重ねた main で、通しの E2E まで通った。レビューは受けていない。
- [[testing]]：続けて merge した後に main のどの結果を見るかと、CI の環境のせいで落ちた時の見分け方を足した。

## [2026-12-29 22:50] filing-back | 割り当ての欠落の頻度を、比較ページと PR 1399 に反映した

- [[sensemaker-comparison-2026-12-29]] の「確かめていないこと」を測定結果で更新し、PR 1399 にも結果をコメントした。
- [[sensemaker-common-ground-method-2026-12-29]] に、模擬陪審を実際の投票と比べた数字を足した。次は PR 1399 のレビュー。

## [2026-12-29 22:49] filing-back | 争点から両立する意見を外す確認を試し、外す用途には使えないと分かった

- Polis の別の 17 会話で、外した 20 件のうち 18 件は投票でも割れている本物だった。ぶつかる意見の組を根拠として見せる用途に変えた。[[crux-pair-check-2026-12-29]]
- 次：`feat/cruxes` を PR にするかの判断

## [2026-12-29 22:33] filing-back | main では新機能を全部表示してよいことにした

- [[v5-stable-release-readiness-2026-12-25]] の未決の案を、nishio の判断に置き換えた。表示と既定値は、v5.0 の線引きの時に見直す。
- GitHub の M5 の期限も 2027-03-31 に変更済み。

## [2026-12-29 22:31] filing-back | CLI で Claude を使えるようにする #1042 の最初の PR を出した

- PR は #1415（未 merge）。実際の API では未確認で、確認のお願いを #1414 に切り出した。設計から変えた点は [[remaining-five-issues-design-2026-12-28]]
- 次：#1415 の merge と、API キーを持つ人による確認

## [2026-12-29 22:30] filing-back | 投票候補の CSV を手元の Polis に取り込んで確かめた

- 最初の版は `original_id` が UUID でないため 1 件も入らず、画面には成功と出ていた。`comment_text` だけに直し、全件の表示・投票・書き出しを確かめた。[[common-ground-statement-design-2026-12-29]]
- 次：小さな投票で試す場探し（2027 年 3 月末が期限）

## [2026-12-29 22:27] filing-back | v5.0 に向けた収束フェーズをやめ、実験的に実装するフェーズにした

- [[v5-stable-release-readiness-2026-12-25]] の「進める順番」を直した。安定版と実験的機能の線引きは、v5.0 の時期の目処が立ってから行う。M5 の期限は仮に 2027-03-31。
- 次は、GitHub の M5 の期限の変更と、線引きまでの間の表示と既定値の約束を決めること。

## [2026-12-29 22:18] filing-back | fork から取り入れた 7 件が main に入った

- PR 1402〜1407 の 6 本。[[fork-adoption-review-2026-12-29]] と定例の下書きを main 済みに直した。
- 次は、使ってよい AI プロバイダをサーバー側で制限する設定を作るかの判断。

## [2026-12-29 22:01] filing-back | civic.ai で Jigsaw Sensemaker が使われているかを調べた

- [[jigsaw-sensemaker]] に節を足した。会議の意見をまとめたレポート 1 本は、定型文の一致から使ったと見られる（明記はない）。
- 会議の正式レポートを作る `sensemaker/` は、名前が似ているだけの独自のプログラムだった。

## [2026-12-29 18:03] filing-back | 判定専用モデルを意見の割り当てに使えるか測った

- [[decision-model-assignment-2026-12-29]]：clef-flash は 196 件中 190 件の正解で、今の方式（196 件）に届かず、入れない。
- gemma では割り当ての欠落や誤りの聞き直しが 6 回中 4 回で起き、PR 1399 の修正がすべて回収した。次はそのレビュー。

## [2026-12-29 18:00] filing-back | 上位の意見グループから争点を探す CLI を試作した

- [[crux-upper-groups-prototype-2026-12-29]] を追加。本体のブランチ feat/cruxes にある。最大の対立は見つかり、賛否の取り違えも無かったが、大づかみな文が見かけの対立を作る
- 次：両立する意見の組を外す確認を足すかの判断

## [2026-12-29 17:58] filing-back | fork から取り入れる 7 件を PR にした

- 本体の PR 1402〜1407（未 merge）。対応は [[fork-adoption-review-2026-12-29]] の Updates
- 次：merge と、AI プロバイダをサーバー側で制限する設定を作るかの判断

## [2026-12-29 17:48] filing-back | Sensemaker の比較に、模擬陪審と実際の投票を比べた数字を反映した

- [[sensemaker-comparison-2026-12-29]] の「比較を確認できず」を、128 票中 92〜94 票（全部「賛成」なら 87 票）に改めた。採らない判断は同じ。

## [2026-12-29 17:41] filing-back | Sensemaker への Audrey Tang の貢献を調べた

- [[jigsaw-sensemaker]] に節を足した。判定専用モデルに対応する PR が 1 本マージ済み、関連する 3 本が open。
- 模擬陪審を実際の投票と比べた数字が、open の PR の説明にある。設計への助言や役職は確認できなかった。

## [2026-12-29 17:41] filing-back | fork 全件を見直し、本体に取り入れるとよいものを選んだ

- [[fork-adoption-review-2026-12-29]] を追加。小さな修正 5 件と docs 2 件を薦め、方針の判断が要るものを 7 件に分けた
- 次：薦める 7 件を Issue や PR にするかの判断

## [2026-12-29 17:36] filing-back | 隠す設定を変えても集計がやり直されない場合があった件から、落とし穴と法則の書き方を残した

- [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347)（main 済み）のレビューで見つかった、`true` と `1` を同じと見る再実行の判定を [[gotchas]] に書いた。変異 19 件で見えなかった理由と、残りの未着手の項目は [[bend2rattle-survey-2026-12-27]] の Updates
- 次：意見の訳のテストと、`docs/development/public-result.md` の食い違いを Issue にするかを決める

## [2026-12-29 17:29] filing-back | 処理時間と token 数の要約を表示するコマンドの PR を出した

- [#1401](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1401)（[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308) の一部、未 merge）。設計から変えた点を [[remaining-five-issues-design-2026-12-28]] に、要点を [[meeting-report-draft]] に書いた
- 次：merge と、PyPI への公開後の募集

## [2026-12-29 17:25] filing-back | 投票で確かめたい文の候補を書き出す CLI の draft PR を出した

- 本体の PR 1400。[[common-ground-statement-design-2026-12-29]] と定例の下書きの状態を直した
- 次：analysis-core に入れるかと、実際に投票で試す場があるかの判断

## [2026-12-29 14:57] filing-back | 投票で確かめたい文の候補を書き出す CLI を試作した

- 本体のブランチ feat/vote-candidates に作り、結果を [[common-ground-statement-design-2026-12-29]] に足した。代償を付けた文は役に立ちそうで、違うグループをつなぐ文は弱かった
- 次：PR にするかと、実際に投票で試す場があるかの判断

## [2026-12-29 14:56] filing-back | Talk to the City の争点抽出を日本語のパブコメで試した

- [[t3c-crux-japanese-trial-2026-12-29]] を追加。賛否の振り分けは正確だが、規制派と推進派が別の話題に分かれ、最大の対立が争点に出ない
- 出力言語の設定が、今のコードでは LLM に届かないことも分かった
- 次：広聴AI で、上位のまとまりを単位に争点を探す試作をするかの判断

## [2026-12-29 14:41] filing-back | 合意を集める文の作り方を、Polis の本物の投票で確かめて考察した

- [[common-ground-statement-design-2026-12-29]] を追加。LLM の予測で選んだ文は、無作為と区別できなかった。LLM は候補作りまで、選ぶのは人の投票、代償を書いた文も聞く形を勧める
- [[sensemaker-common-ground-method-2026-12-29]] の「抽象的な文ほど票が集まる」を弱め、[[jigsaw-sensemaker]] に開発者の移り変わりを足した
- 次：「投票で確かめたい文」の候補を書き出す試作をするかの判断

## [2026-12-29 14:15] filing-back | Talk to the City の現状を調べた

- [[talk-to-the-city-status-2026-12-29]] を追加。旧版は archived、後継は公開中だが、新機能の開発は 2026-06 以降ほぼ止まっている。[[talk-to-the-city]] の要約も直した
- 次：争点の抽出を日本語のデータで試すかの判断

## [2026-12-29 11:12] filing-back | 合意を集めそうな文の作り方に実例を足し、LLM 直接グルーピングの割り当て欠落を直す PR を出した

- [[sensemaker-common-ground-method-2026-12-29]] に、文を書かせる指示の中身と、サンプルで作らせた例を追加。模擬陪審は、一番あいまいな文を一番支持し、反対は 100 票中 0 だった
- 本体 Issue 1397 の修正を PR 1399 に出した（未 merge）。欠けた 25 件は、聞き直しですべて決まった
- 次：PR 1399 のレビュー

## [2026-12-29 05:44] filing-back | Jigsaw Sensemaker が合意を集めそうな文を作る方法を調べた

- [[sensemaker-common-ground-method-2026-12-29]] を追加。LLM が候補の文を多めに作り、参加者ごとの賛否を LLM に予測させ、投票理論の方法で選ぶ。最後は人の投票で確かめる設計
- 付属の検査は満点だったが、架空の 18 人全員が同じ投票で、人ごとの違いを予測できるかは測れない
- 次：実際の投票と比べた研究ノートが公開されたら読む

## [2026-12-29 05:42] filing-back | Jigsaw Sensemaker の今の版を調べ、広聴AI と動かし比べた

- [[sensemaker-comparison-2026-12-29]] を追加。2026-04-24 から自由記述が主な入力の Python 版になっていたので、[[jigsaw-sensemaker]]・[[talk-to-the-city]]・[[thinking-targets]] の「Polis 型データ向き」に注記した
- 比較中に、LLM 直接グルーピングで 25 件が先頭のグループに落ちるのを確認（[#1397](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1397)）
- 次：[#1397](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1397) の修正と、意見の文で書くラベルを試すかの判断

## [2026-12-29 05:41] filing-back | 無作為に選ぶ設定の確認結果と、設定を足す時の見落としやすい場所を書いた

- [#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394)（main 済み）の実走の結果、選び方の性質、シードを使わない人への影響を [[remaining-five-issues-design-2026-12-28]] に足した
- 結果ファイルから設定を復元する経路で、新しい設定が黙って消えることを [[testing]] に書いた。[[cli]]・[[meeting-report-draft]] も更新
- 次：実行記録の要約（[#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308)）

## [2026-12-29 05:41] filing-back | v5.0 のリリースノートに書く変更と、PR をまとめて merge する手順を残した

- [[v5-stable-release-readiness-2026-12-25]] に、利用者から見える動きが変わる [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)・[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394) と、CodeRabbit が未レビューの 3 本を監査で見ることを足した。まとめて merge する時の確かめ方は `AGENTS.md`
- 次：v5.0 のリリースノートを書く時に、この 2 件を入れる

## [2026-12-29 05:40] filing-back | レポート一覧を失わないための Issue を閉じ、残りを新しい Issue にまとめた

- [#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) を close し、残る 3 点（Azure での確認・前の版の保存・同時書き込みの防止）を [#1398](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1398) に引き継いだ。main `a315e0ae` の CI とデプロイの成功も確かめた。[[report-status-overwrite-risk-2026-12-29]]・[[meeting-report-draft]] を更新
- 次：[#1398](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1398) の 3 点。互いに独立しているので、別々に進められる

## [2026-12-29 05:40] filing-back | 報告を月ごとに分ける時の決まりと、通しの E2E の費用を書いた

- 溜まった報告は月ごとに分け、移した行を照合する。「本物の API」のような二通りに読める語は、対象の名前で書く（どちらも `AGENTS.md`）
- 通しの E2E は外部の AI を呼ばないので、利用料はかからない。[[testing]]

## [2026-12-29 05:21] filing-back | 6 月〜10-17 の過去の報告も月ごとに分けた

- [[meeting-report-2026-06]]・[[meeting-report-2026-09]] を作り、10 月前半は [[meeting-report-2026-10]] に足した。7・8 月は下書きに記録がない
- 元の [[meeting-report-2026-10-10]]・[[meeting-report-2026-10-18]] は、移動先の案内だけにした

## [2026-12-29 05:18] filing-back | 12 月分にまとめていた報告を、10・11・12 月に分けた

- [[meeting-report-2026-10]]（10-18 以降）・[[meeting-report-2026-11]]・[[meeting-report-2026-12]]。月をまたいだ項目は、終わった月に置いた
- 12 月分に抜けていた v4.2.1 と analysis-core 0.4.0 の公開を足した

## [2026-12-29 05:15] filing-back | open PR 5 本が main に入ったことを反映した

- [#1388](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1388)・[#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)・[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394)・[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365)・[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)（main `a315e0ae`）。[[meeting-report-draft]] の進行中から済んだことへ移し、[[report-status-overwrite-risk-2026-12-29]]・[[gotchas]]・[[testing]] などの「未 merge」を直した
- 次：main の CI とデプロイの結果、[#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) を閉じるかの判断、実際の Azure での 503 の確認

## [2026-12-29 02:08] filing-back | 報告を月 1 回の区切りに変え、済んだ項目を 12 月分へ移した

- 毎週の会が続いていないため（nishio の判断）。10-18〜12-29 に済んだことを [[meeting-report-2026-12]] に移し、[[meeting-report-draft]] は進行中・これから確かめること・相談の候補だけにした。決まりは `AGENTS.md`
- 次：12-30・31 に済んだことを、1 月の初めに 12 月分へ足す

## [2026-12-29 02:00] filing-back | 毎週の開発の会が今は続いていないことを反映した

- nishio に確かめた。[[contributing]]・[[glossary]]・[[meeting-minutes]]・[[other-contributors]] で、今もあるように読める記述を直した
- 次：会を前提にした [[meeting-report-draft]] の使い方をどうするか

## [2026-12-29 01:55] filing-back | 説明文と OGP を戻した版のデプロイが成功した

- [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)（main `c6c0f571`）の全チェックとデプロイの成功を確かめ、[[static-export-without-node-build-2026-12-29]] の「まだ」に残る確認を書いた。AGENTS.md に、worktree を消す前の注意を足した
- 次：デモ環境で書き出した HTML と、SNS での表示を見る（任意）

## [2026-12-29 01:54] filing-back | 今の main や Issue の状態と食い違う記述を、Wiki 全体で直した

- 主な訂正：Ollama の既定は `gemma4:e4b`、CLI の `random_seed` で乱数を固定できる、LLM 直接グルーピングのサンプルは既定 200 件、既定のワークフローは 11 ステップ、最新の版は v4.2.1。merge・close 済みなのに未完了と書いていた箇所と、決着した Open Questions も直した
- [[llm-providers]]・[[pipeline]]・[[label-quality]]・[[gotchas]]・[[versioning-strategy]]・[[meeting-report-draft]] など。Slack の `mirror/` は 75 日分だと `AGENTS.md` に反映
- 次：[[issue-backlog-audit-2026-10-28]] を [[issue-triage-2026-12-28]] で置き換え済みとするかの判断

## [2026-12-29 01:53] filing-back | Azure 手順のビルドが linux/amd64 で通ったことと、その確かめ方を記録した

- [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)（未 merge）。[[testing]] に検査スクリプトの使い方と限界を、[[merged-pr-audit-2026-12-28]] に結果を足した。[[meeting-report-draft]] を更新
- 次：[#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395) の merge と、Azure 上での確認（[#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383)）

## [2026-12-29 01:52] filing-back | Gemini 3.8 Flash の単価の切り替え後にやることを Issue にした

- [#1396](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1396)。表示の確認、料金ページとの照合、カタログの片付け。[[meeting-report-draft]]・[[issue-triage-2026-12-28]] を更新
- 次：2027-01-01 以降に着手する（サーバーが UTC なら、切り替わりは日本時間の 9:00）

## [2026-12-29 01:47] filing-back | レポート一覧を読めない件から、設計方針・落とし穴・テストのやり方を残した

- [[design-principles]] に方針 5「読めていないを無いと扱わない」、[[gotchas]] に SDK の再試行と死活確認の関係、404 が公開画面のキャッシュを消すこと、[[testing]] に起動時の失敗と回復の確かめ方を追加
- 次：[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391) と [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) の merge の判断。公開画面のキャッシュが 503 の間も残ることは、動かして確かめる

## [2026-12-29 01:46] filing-back | HTML 書き出しの作り替えで得た知見を、手順とテストのページに書き戻した

- [[gotchas]]：デプロイ中の操作は失敗することがある。[[deployment]]：使わなくなったサービスは、止めて試してから消す。[[testing]]：ビルド時に埋め込まれた値は出力から読む
- AGENTS.md：人に画面の操作を頼む時の書き方と、環境の変更は結果を確かめてから記録すること

## [2026-12-29 01:46] filing-back | 貢献者ページの候補調べを記録した

- Slack の公開チャンネルと GitHub の候補を突き合わせ、漏れは 5 人だった。集める仕組みは作らない。[[contributor-candidates-survey-2026-12-29]]
- CodeRabbit の指摘がレビュー本文にだけ載る場合の確認方法を [[contributing]] に追記
- 次：`CONTRIBUTORS.md` の作成と、リリース直前の差分調べ（[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)）

## [2026-12-29 01:42] filing-back | レポート一覧を読めないときの動きを、起動を止める形から 503 を返して読み直す形に変えた

- [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)（ドラフト）を作り直した。「読めていない」を「0 件」と扱わない。理由と、起動を止める案をやめた経緯は [[report-status-overwrite-risk-2026-12-29]]。[[meeting-report-draft]] を更新
- 次：merge の判断。その前に、デモ環境の一覧が正しく読める状態かを確かめる

## [2026-12-29 01:41] filing-back | リリース前の監査を v5.0 の確認項目に入れ、Azure 手順のビルドを見る CI の PR を出した

- [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)（未 merge）。[[v5-stable-release-readiness-2026-12-25]]・[[merged-pr-audit-2026-12-28]]・[[meeting-report-draft]] を更新
- 次：CI の PR のレビューと merge

## [2026-12-29 01:40] filing-back | 回答を無作為に選んで試す設定を PR にした

- [#1394](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1394)（[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221) の一部、未 merge）。[[remaining-five-issues-design-2026-12-28]] と [[meeting-report-draft]] を更新
- 次：レビューと merge、その後に [#1308](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1308)

## [2026-12-29 01:38] filing-back | #885 を閉じた結果を関連ページに反映し、Issue を閉じる時の確認を 1 つ足した

- [[node-runtime-free-windows-exe-2026-05-31]]・[[admin-api-key-threat-model-2026-11-11]]・[[meeting-report-draft]] の、進行中のままだった記述を更新
- `AGENTS.md` に、検討の集約先になっている Issue は、参照元へ未決の点を書き戻してから閉じることを足した

## [2026-12-29 01:37] filing-back | Gemini 3.8 Flash の新しい単価への切り替えが main に入った

- [#1392](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1392)（main `c5cf6dad`）。デプロイの成功を確かめた。[[meeting-report-draft]]・[[issue-triage-2026-12-28]] を更新し、[[gotchas]] に「確認は、守りたいものと同じ ID・経路で動くか」を足した
- 次：2027-01-01 以降に、管理画面で新しい単価が出るかを見る。その後 `next_price` を `price` に移す

## [2026-12-29 01:37] filing-back | 書き出す HTML に説明文と OGP 画像の指定を戻す PR が main に入った

- [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)（main `c6c0f571`、[#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385) は close）。[[static-export-without-node-build-2026-12-29]]・[[deployment]]・[[meeting-report-draft]] を更新
- 次：実際の SNS での表示を見る

## [2026-12-29 01:36] filing-back | GitHub の権限を絞る時の考え方をまとめた

- 非公開 repo は organization の Owner から隠せないこと、置き場所の選び方、workflow の権限の書き方を [[github-permission-narrowing-2026-12-29]] に書き、[[security-maintenance]] からつないだ
- 次：Issue の Status を更新するジョブが、[#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382) の後も動くかを見る

## [2026-12-29 01:36] filing-back | 貢献者ページの決定と、名前の載せ方の変更を記録した

- 開始から今までの全員を `CONTRIBUTORS.md` に載せる（[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)）。公開の場での貢献は事前の同意取りをしない（[#1393](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1393)、merge 済み）。[[contributing]]・[[meeting-report-draft]]・[[kouchou-ai-v4-1-0-release-2026-10]] を更新
- 次：ページの作成と、リリース直前の候補の追加

## [2026-12-29 01:26] filing-back | Node をなくす Issue（#885）を閉じ、Windows 版の検討を #289 に引き継いだ

- 見直した完了条件を main のコードと照らし、満たしたことを確かめて閉じた。元の目的（Windows で実行ファイル 1 つ）は残るので、未決の点を [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) に書いた
- [[static-export-without-node-build-2026-12-29]]・[[windows-distribution-options]]・[[meeting-report-draft]] を更新。次：Windows 版をどの形で試すかの判断

## [2026-12-29 01:14] filing-back | レポート一覧を読めないときに起動を止める PR を出した

- [#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)（ドラフト）で API 側を直し、[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365)（ドラフト）は手動の確認用に縮めた。[#973](https://github.com/digitaldemocracy2030/kouchou-ai/issues/973) の目的も書き直した。[[report-status-overwrite-risk-2026-12-29]]・[[meeting-report-draft]] を更新
- 次：2 本の merge の判断。merge 後のデプロイで、API が起動し一覧が見えることを確かめる

## [2026-12-29 01:13] filing-back | Makefile の失敗時の動きの確かめ方と、Azure の設定の説明を足したことを記録した

- docker を偽物に替えて `make` を動かす方法を [[testing]] に、直っていた Makefile の不具合と [#1389](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1389)（merge 済み）を [[static-export-without-node-build-2026-12-29]] に足した
- 次：[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) を閉じられるかの判断

## [2026-12-29 01:00] filing-back | 1Password 対応のレビューで見つけた、設定が効かない場合を記録した

- `.env` と環境変数の優先順位が経路で違うことと、workflow の `paths` の抜けを [[gotchas]] に追加。[[meeting-report-draft]] を更新。[#1348](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1348)・[#1349](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1349)・[#1352](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1352) は 2026-12-28 に merge 済み
- 次：説明を足す [#1388](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1388) の merge、本物の 1Password での確認（[#1387](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1387)）

## [2026-12-29 01:00] filing-back | 書き出す HTML に説明文と OGP 画像の指定を戻す PR を出した

- [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)（未 merge、[#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)）。[[meeting-report-draft]] に追記
- 次：CI の確認と merge の判断。merge したら [[static-export-without-node-build-2026-12-29]] と [[deployment]] の「減ったもの」を直す

## [2026-12-29 00:58] filing-back | レポート一覧を読めないまま起動すると保存先の一覧が消えることを再現し、直し方を考えた

- [[report-status-overwrite-risk-2026-12-29]] を追加。[[fetch-reports-deprecation-and-storage-health-2026-05-26]]・[[issue-triage-2026-12-28]]・[[meeting-report-draft]] を更新
- 直前の記録の「[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) を merge する」は、先に採るかどうかを決めることに変えた
- 次：直し方の判断。決まったら、再現した失敗を本体のテストに足す

## [2026-12-29 00:56] filing-back | 棚卸しで出した PR のレビュー結果と、確認の step の落とし穴を残した

- 13 本のうち 12 本が main に入った。残る [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) は、一覧だけが失われた状態を見逃す点を直し、ドラフトのまま。[[gotchas]]・[[issue-triage-2026-12-28]]・[[fetch-reports-deprecation-and-storage-health-2026-05-26]]・[[meeting-report-draft]] を更新
- 次：環境側の準備をしてから [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) を merge する。2027-01-01 に変わる Gemini 3.8 Flash の単価の更新

## [2026-12-29 00:51] filing-back | 使わなくなった static-site-builder のコンテナを削除した

- 止めたままでも HTML 書き出しができることを見てから、nishio がデモ環境から削除した。途中の失敗 1 回は、別のデプロイと重なったためと推定。[[static-export-without-node-build-2026-12-29]] と [[meeting-report-draft]] を更新
- 次：説明文と OGP を戻す [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)

## [2026-12-29 00:39] filing-back | 古いコンテナを止める作業の中で、HTML 書き出しが 1 回失敗した

- 削除はまだ。原因は確認中。[[static-export-without-node-build-2026-12-29]] と [[meeting-report-draft]] を更新
- 次：書き出しをもう一度試す。説明文と OGP を戻す [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)、[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) を閉じられるかの判断

## [2026-12-29 00:37] filing-back | Azure でも HTML 書き出しができることを確かめた

- [[static-export-without-node-build-2026-12-29]] と [[meeting-report-draft]] の「未確認」を書き換えた。nishio がデモ環境の管理画面で操作し、「HTML書き出し完了」と出た
- 次：使わなくなった `static-site-builder` のコンテナの削除

## [2026-12-29 00:33] filing-back | CLA.md の冒頭を直した PR が merge されたことを反映した

- [#1386](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1386) を main で確認した。冒頭の案内だけの変更で、条項は変えていない。[[contributing]]・[[meeting-report-draft]] を更新
- 次：[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) の範囲の決定

## [2026-12-29 00:30] filing-back | パブコメ用の設定と待ち時間の修正から得た知見を残した

- [[testing]] に「設定が処理まで届くかは起動経路を通して確かめる」を、[[pubcom-table-trial-2026-12-20]] に 42 件の再抽出の結果を、[[remaining-five-issues-design-2026-12-28]] に merge 済みと次の設計への申し送りを足した
- AGENTS.md に、サイトの公開がフォントの取得で落ちた時のやり直し方を足した
- 次：[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)（分析する回答を無作為に選ぶ設定）

## [2026-12-29 00:25] filing-back | HTML 書き出しの一本化（#1384）を merge 後に見直した

- 差分を読み、差し戻すような問題は無かった。ビルドの失敗で `make build`・`make azure-build` が止まることを、docker を偽物に替えた実行で変更前と比べて確かめた
- 定例の下書きの #1384 の項目に結果を足し、merge 済みの #1380・#1381 に残っていた「次：レビューと merge」を消した
- 次に見ること：Azure 上の管理画面からの書き出し（未確認）

## [2026-12-29 00:20] filing-back | 通しの E2E を手元の確認に使う時の注意を残し、デモ環境での反映確認を保留にした

- [[testing]] に、まっさらな状態が前提であること、コンテナ内の変更が手元のファイルに及ぶこと、修正の有無の比べ方を追記
- PR 1376 の、結果の保存に時間がかかる環境での確認は保留。[[kouchou-ai-place-in-civic-ai-2026-12-28]]・[[meeting-report-draft]] に反映

## [2026-12-29 00:14] filing-back | HTML 書き出しの作り替えと static-site-builder の廃止を解説するページを作った

- [[static-export-without-node-build-2026-12-29]] を追加（[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)、main `2b4caf67`）。[[architecture-overview]] を 4 サービスに改め、[[deployment]]・[[local-dev-setup]]・[[testing]]・[[glossary]]・[[kouchou-ai]]・[[meeting-report-draft]] も更新
- 次：Azure 上での書き出しの確認と、説明文・OGP を戻す [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385)

## [2026-12-29 00:05] filing-back | 1Password などからキーを渡す設定が main に入ったことを反映した

- [#1322](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1322)（main `e2748f53`）。main の `merge-gate` と、この変更を含むデプロイの成功を確かめた。続けて merge すると途中のデプロイが `cancelled` になることを [[gotchas]] に書いた。[[testing]]・[[meeting-report-draft]] を更新
- 次：本物の 1Password で Docker 版を確かめる

## [2026-12-29 00:05] filing-back | merge 済みの PR 56 本の見直しを、分析ページにまとめた

- [[merged-pr-audit-2026-12-28]] を追加。古い版で作ったレポートを、いまの main で確かめる手順を [[testing]] に足した。[[meeting-report-draft]] からリンク
- 次：リリース前の監査を手順に入れるかを決める

## [2026-12-29 00:01] filing-back | GitHub Actions の権限を明記する PR が main に入った

- [#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382)（main `51e3fd1c`）。docs の公開とデプロイの成功を確かめ、[[meeting-report-draft]] を更新
- 次：Issue の Status の更新が動くかを見る

## [2026-12-28 18:36] filing-back | GitHub Actions の権限を明記する PR を出した

- [#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382)（未 merge、CI 通過）。[[meeting-report-draft]] に追記
- 次：merge 後に docs の公開・デプロイ・Issue の Status 更新が動くかを見る

## [2026-12-28 18:34] filing-back | 古いレポートの複製を最後まで通し、Azure の検証のお願いを出した

- [#1372](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1372)：v2.1.0 で作った分類つきのレポートで、修正前は止まり、修正後は最後まで通ることを確かめた。[[meeting-report-draft]] を更新
- 次：[#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383)（Azure 上での `make azure-fix-admin`）への報告を待つ

## [2026-12-28 18:30] filing-back | 貢献の考え方の PR が merge されたことを反映した

- [#1379](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1379) を main で確認し、[[contributing]] の正本を本体の `CONTRIBUTING.md` にした。[[meeting-report-draft]] も更新
- 次：[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) の範囲の決定と、`CLA.md` の冒頭を直すかの判断

## [2026-12-28 18:29] filing-back | HTML 書き出しを API に切り替えられる PR が main に入った

- [#1377](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1377)（main `40d21c0c`、[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) の計画 2）。[[meeting-report-draft]] に追記し、同 Issue の「返答待ち」の記述に回答済みと補った
- 次：計画 3（既定の切り替えと static-site-builder の退役）

## [2026-12-28 17:23] filing-back | 見直しで出した修正 PR 2 本が main に入った

- [#1371](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1371)（main `d5a968cb`）と [#1372](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1372)（main `14a46f86`）。[[meeting-report-draft]] を更新
- 次：Azure 上での `make azure-fix-admin` と、LLM を呼んで最後まで通す複製の確認

## [2026-12-28 17:22] filing-back | 調査概要のひな形と、集計後のキャッシュ消去が main に入った

- PR 1374・1376 が merge され、Issue 1375 が閉じた。[[meeting-report-draft]]・[[kouchou-ai-place-in-civic-ai-2026-12-28]] の状態を更新
- 次に見るもの：Azure のように結果の保存に時間がかかる環境での反映（未確認）

## [2026-12-28 16:40] filing-back | パブコメ用の設定 purpose と、抽出の待ち時間の修正を PR にした

- [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381) と [#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380)（どちらも未 merge）。設定名は西尾が `purpose` に決めた。[[remaining-five-issues-design-2026-12-28]] と [[meeting-report-draft]] を更新
- 次：2 本のレビューと merge、その後に [#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)

## [2026-12-28 16:36] filing-back | コード以外の活動も貢献だという方針を記録した

- [[contributing]] に「貢献の考え方」を足し、CLA への同意が必要なのは PR のマージの時だと訂正した。本体の PR は [#1379](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1379)（未 merge）。[[meeting-report-draft]] も更新
- 次：PR のレビューと merge、[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) の範囲の決定

## [2026-12-28 16:08] filing-back | 意見グループ名の編集でも、集計後のキャッシュ消去が効くことを画面で確かめた

- 第 1・第 2 階層とも、修正ありは約 6 秒で反映、修正なしは 90 秒たっても古いまま。PR 1376 の本文と [[kouchou-ai-place-in-civic-ai-2026-12-28]]・[[meeting-report-draft]] を更新
- 次に見るもの：PR のレビューと merge

## [2026-12-28 16:02] filing-back | how-to-use リマインダーが止まった原因と修正 PR を記録した

- GitHub が 12-02 から公開リポジトリの `pull_request_target` を既定で止めたため。[#1378](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1378)（12-28 merge 済み）で `pull_request` に変えた。[[meeting-report-draft]] を更新
- 次：merge 後、画面を変える PR でコメントが出るか

## [2026-12-28 14:36] filing-back | 編集直後に古い本文が残る不具合を起票し、修正 PR を出した

- [#1375](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1375)・[#1376](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1376)（未 merge）。[[meeting-report-draft]]・[[kouchou-ai-place-in-civic-ai-2026-12-28]] を更新
- 次：CI とレビュー

## [2026-12-28 14:24] filing-back | 通しの E2E と必須チェック merge-gate を記録した

- [#1367](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1367) を merge し、main の ruleset で `merge-gate` を必須にした。admin は迂回できる
- 更新: [[testing]]・[[gotchas]]・[[long-term-strategy-2026-11-02]]・[[kami-of-kouchou-ai-charter-2026-12-20]]・[[meeting-report-draft]]

## [2026-12-28 14:12] filing-back | 調査概要の文例を公開画面で確かめ、文例を直した

- [#1374](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1374)（未 merge）。[[kouchou-ai-place-in-civic-ai-2026-12-28]] に結果と、編集直後に古い本文が残る不具合を記録
- 次：不具合を Issue にするかを決める

## [2026-12-28 13:48] filing-back | 調査概要に書くことのひな形を docs に足す PR を出した

- [#1374](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1374)（未 merge）。[[kouchou-ai-place-in-civic-ai-2026-12-28]]・[[meeting-report-draft]] を更新
- 次：レビューで、4 項目が発行者に書ける量かを見る

## [2026-12-28 13:37] ingest | 広聴AI・Talk to the City・散布図への外部の声を日本・英語圏・台湾から集めた

- [[public-web-voices-broadlistening-2026-12-28]]（声 43 件の台帳）と [[external-voices-needs-2026-12-28]]（考察）を追加。活用事例ではなく、開発者以外の意見と要望を集めた
- 国をまたいで重なったのは、位置に意味を読む、賛否が分かれない、少数の重要な指摘が埋もれる、の 3 つ。X と YouTube は未収集
- 散布図の下に注意書きを足す案は、書きすぎになるので取り下げた

## [2026-12-28 13:31] filing-back | Civic AI の枠組みの中での広聴AI の居場所と方向を考えた

- [[kouchou-ai-place-in-civic-ai-2026-12-28]] を追加。「聞く」段の部品と位置づけ、根拠と対立の表示・返事の支援・投稿者への控え・聞けていない人の明記を方向に挙げた（AI の叩き台）
- [[civic-ai-6pack-docs-mapping-2026-11-24]]・[[public-web-civic-ai-6pack-of-care-2026-11-24]] の「安野・Talk to the City への言及はない」を訂正
- 次：調査概要に書く 4 項目のひな形を docs に足すかを決める

## [2026-12-28 13:16] filing-back | merge 済みの PR 56 本を見直し、修正 PR を 2 本出した

- [#1369](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1369)（PR [#1371](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1371)）と [#1370](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1370)（PR [#1372](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1372)）。どちらも未 merge。[[meeting-report-draft]] を更新
- 次：CI とレビュー、Azure 上での `make azure-fix-admin` の確認

## [2026-12-28 13:09] filing-back | 方針が決まっていた 5 件の設計と順番をまとめた

- [[remaining-five-issues-design-2026-12-28]] を作成。[[issue-triage-2026-12-28]]・[[meeting-report-draft]] を更新
- 次：設定名 `purpose` の確認と、先に入れる PR の merge

## [2026-12-28 04:25] filing-back | 散布図の読み方を一行で常に出す PR を出した

- [#1212](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1212)・[#1366](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1366)（未 merge）。[[issue-triage-2026-12-28]]・[[meeting-report-draft]] を更新
- 次：CI とレビューを見て、merge するかを決める

## [2026-12-28 03:57] filing-back | クラスタ説明文の根拠を見る試作を公開した

- [[takeaway-grounding-prototype-2026-12-28]] を追加し、[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172) に報告した。根拠のリンクだけでは対立が隠れるので、意見どうしの対立も探す形にした。[[team-mirai-2025-open-dataset]]・[[extraction-faithfulness]]・[[meeting-report-draft]] などを更新
- 次：[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172) の反応を見て、対立を先に見つけて説明文に書かせる形を試すかを決める

## [2026-12-28 03:20] filing-back | open Issue 58 件を棚卸しし、5 件を閉じて PR を 13 本出した

- [[issue-triage-2026-12-28]] を追加。判断ごとの根拠、AI どうしで割れた所、確かめていない所を分けて書いた。[[meeting-report-draft]]・[[security-maintenance]]・[[admin-api-key-threat-model-2026-11-11]]・[[civic-ai-6pack-docs-mapping-2026-11-24]] を更新
- 次：PR の CI とレビュー、定例で [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の役割分担を確かめる

## [2026-12-27 18:20] filing-back | hidden_properties の改名が main に入った

- [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347) を merge（`c6d0b659`）、[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は閉じた。隠す値を `true` と `1` の間で書き換えても集計をやり直さない不具合も、同じ PR で直した。[[meeting-report-draft]]・[[v5-stable-release-readiness-2026-12-25]] を更新
- 次：analysis-core の次の版を PyPI に出すかを決める

## [2026-12-27 14:51] filing-back | 同じ comment-id の回答が消える不具合の修正が main に入った

- [#1351](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1351) を merge（`8681a9c2`）、[#1350](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1350) は閉じた。[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347)（未 merge）を main に載せ直した。[[meeting-report-draft]]・[[bend2rattle-survey-2026-12-27]] を更新
- 次：管理画面のブラウザでの表示を確かめ、[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347) を merge するかを決める

## [2026-12-27 14:27] filing-back | 同じ comment-id の回答が消える不具合の修正 PR を出した

- [#1350](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1350)・[#1351](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1351)（未 merge）。CLI は止め、管理画面は番号を振り直して続ける。[[meeting-report-draft]]・[[bend2rattle-survey-2026-12-27]] を更新
- 次：CI とレビューの指摘を見て、merge するかを決める

## [2026-12-27 13:29] filing-back | 法則の候補 3 つを analysis-core のテストと照合し、同じ comment-id の回答が消える不具合を再現した

- 変異 19 件のうち 17 件を既存のテストが検出。詳細は [[bend2rattle-survey-2026-12-27]] の Updates
- 入力 CSV に同じ `comment-id` の行があると、前の行の回答が警告なしに消える（main `a128a77a`、未修正）
- 次：分析前のエラーにするかを決め、Issue にする

## [2026-12-27 13:18] filing-back | bend2rattle を調べ、広聴AI が借りられる検証の考え方をまとめた

- [[bend2rattle-survey-2026-12-27]] を追加。導入は勧めず、LLM の周りの判定に法則を書く、変異ごとに捕まえるべき検査を指定する、未確認を決まった欄に残す、の 3 点を提案。手元では動かしていない
- 次：法則の候補のうち、既存のテストが確かめているものを調べる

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
