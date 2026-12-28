---
title: "月次報告 2026-12（2026-10-18〜12-29 に済んだこと）"
name: meeting-report-2026-12
type: concept
summary: "2026-10-18〜12-29 に済んだ作業と決定の記録。鍵漏洩の修正と v4.2.0・v4.2.1、3 回のコードレビュー、Issue の棚卸し、公開用 JSON、活用事例の公開、HTML 書き出しの API への一本化など"
sources:
  - meeting-minutes.md
  - source-code.md
  - source-review-findings-2026-10-16.md
  - code-health-review-2026-10-18.md
  - claude-provider-experiment-output-2026-10-17.md
  - issue-backlog-audit-2026-10-12.md
  - issue-backlog-audit-2026-10-28.md
  - sprint-group1-prs-2026-10-29.md
  - stale-issue-disposition-2026-11-02.md
---

毎週の会が続いていないので、報告は月ごとに区切る。この回だけは、前回の [[meeting-report-2026-10-18]] より後の約 2 か月半をまとめて収める。12-30・31 に済んだことは、1 月の初めにここへ足す。進行中の作業と、これから確かめることは [[meeting-report-draft]] にある。

項目は、それぞれの日付の時点の記録である。「次」と書いたことのうち、今も残るものは下書きに引き継いだ。

## 済んだこと

- **Gemini 3.8 Flash の値上げに合わせて、推定料金を直した（[#1392](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1392)、2026-12-29 merge 済み `c5cf6dad`）**：2027-01-01 に単価が 2 倍になる（100 万トークンあたり、入力 0.75 → 1.50 ドル、出力 3.75 → 7.50 ドル）。直さないと、同じ日から「料金不明」と出るところだった。一覧に「次の単価」を書けるようにし、期限の翌日に自動で切り替える。次は、1 月 1 日以降に管理画面で新しい単価が出るかを見て、一覧を片付ける（[#1396](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1396)、未確認）
- **HTML 書き出しを API に一本化し、static-site-builder を廃止した（[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)、PR [#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)、yasumorishima、2026-12-29 merge 済み `2b4caf67`）**：書き出すたびに画面をビルドするのをやめ、事前にビルドした画面とレポートのデータを API が組み立てる。常駐するコンテナが 1 つ減った。書き出した HTML から説明文・OGP 画像の指定・本文がなくなったので、前の 2 つを戻す Issue [#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385) を立てた。必要な人は `make client-build-static` で以前の形式を出せる。あわせて、イメージのビルドに失敗しても `make build`・`make azure-build` が成功扱いになることがある不具合も直った。merge 後に差分を見直し、差し戻すような問題は無かった（main の CI も成功）。Azure の手順書に抜けていた設定の説明は、[#1389](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1389)（merge 済み）で足した。Azure のデモ環境でも、管理画面からの書き出しが完了することを確かめた（12-29）。古いコンテナは、止めたままでも書き出せることを見てから削除した。説明文と OGP 画像の指定は、[#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)（12-29 merge 済み `c6c0f571`）で戻した。画像は公開先の URL を設定した時だけ付く。[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) は、見直した完了条件を満たしたので閉じた（12-29）。Windows 向けの配布はまだ実現しておらず、残る検討は [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) に引き継いだ。[[static-export-without-node-build-2026-12-29]]
- **コード以外の活動も貢献だと明記した（2026-12-28、[#1379](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1379) は merge 済み）**：Issue や Slack への書き込み、設計文書なども貢献だという方針を `CONTRIBUTING.md` に書いた。あわせて、CLA への同意が必要なのは「PR がマージされる時」だとはっきりさせ、`CLA.md` の冒頭も同じ説明に揃えた（[#1386](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1386)、12-29 に merge 済み）。v5.0 のリリースに合わせて、開始から今までのすべての貢献者を載せた `CONTRIBUTORS.md` を作ることも決めた（[#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)）。公開の場での貢献は事前の同意取りをせず、公開されている名前で載せる（[#1393](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1393)、12-29 に merge 済み）。次は、ページの作成と、リリース直前の候補の追加。[[contributing]]
- **CI が赤い PR は main に入らないようにした（2026-12-28、[#1367](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1367) は merge 済み）**：広聴AI の API・分析・画面を通す E2E を足し（外部の AI は偽物に替えるので、API の利用料はかからない）、`merge-gate` を必須チェックにした。テスト中に見つけた、分析が開始直後に止まることがある不具合も直した。admin は今も迂回できるので、admin merge の前に `merge-gate` が緑かを見る。[[testing]]
- **外部の声を日本・英語圏・台湾から 43 件集めた（2026-12-28、AI の考察）**：散布図の位置に意味を読まれる、賛否が分かれない、少数の重要な指摘が埋もれる、の 3 つが国をまたいで重なった。無作為抽出ではなく、X は未収集。散布図の下に注意書きを足す案は、書きすぎになるので取り下げた。[[external-voices-needs-2026-12-28]]
- **編集した内容が公開レポートに数分出ない不具合（[#1375](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1375)、PR [#1376](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1376)、main 済み）**：タイトルや調査概要を直した直後に誰かが公開レポートを開くと、古い本文が約 5 分残っていた。集計が終わった後にもキャッシュを消すようにした。意見グループ名の編集でも同じ不具合が起き、同じ修正で直ることを画面で確かめた。デモ環境での反映の確認は保留中
- **Civic AI の中での広聴AI の居場所を考えた（2026-12-28、AI の叩き台）**：広聴AI は「聞く」段の部品で、使うだけでは Civic AI にならない。次に伸ばすなら、根拠と対立の表示（[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172)）と、パブコメへの返事の支援（[#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302)）を先に勧める。最初の一歩として、調査概要に書くことのひな形を docs に足す PR [#1374](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1374) を出し、main に入った。次は、方向に賛成できるかを人が見る。[[kouchou-ai-place-in-civic-ai-2026-12-28]]
- **merge 済みの PR 56 本をまとめて見直した（2026-12-28、修正 PR 2 本も同日に merge 済み）**：12-19〜12-27 の差分を通して読み、不具合を 2 件見つけた。Makefile での Azure の構築・更新が 1 月から途中で止まる件（[#1369](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1369)、PR [#1371](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1371)）と、削除済みの分類設定を持つ古いレポートを抽出からやり直す形で複製できない件（[#1370](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1370)、PR [#1372](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1372)）。複製は、v2.1.0 で作った分類つきのレポートをローカル LLM で最後まで通して確かめた。管理画面から作ったレポートには分類の設定が入らないので、影響は設定を手で書いたレポートに限られる。Azure 上での `make azure-fix-admin` は未確認で、検証のお願い [#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383) を出した。merge のたびの監査は見合わないと見て、リリース前に 1 回行うことを v5.0 の確認項目に入れた（nishio の決定）。Makefile の Azure 手順のビルドを CI で確かめる PR [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395) も出した（未 merge）。linux/amd64 のビルドは、この CI で通ることを確かめた。[[merged-pr-audit-2026-12-28]]
- **パブコメ用の抽出と、待ち時間の設定の修正（[#1381](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1381)・[#1380](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1380)、どちらも 2026-12-28 merge 済み）**：CLI の設定に `purpose: public_comment` と書くと、質問を落とさない抽出に切り替わり、CSV も出る。苫小牧市の 42 件では、落ちた提出が 3 件から 0 件になった（gemma-4-31B、各 1 回）。文書どおりに書いても効かなかった `extraction.timeout_seconds` も直した。次：無作為に選ぶ設定（[#221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/221)）
- **GitHub Actions の権限をファイルに明記する（[#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382)、2026-12-28 merge 済み）**：各 workflow の `GITHUB_TOKEN` を、必要なジョブだけが書き込める形にした。アプリの動作は変わらない。merge 後、docs の公開とデプロイは成功した。次は、Issue の担当者を変えた時などの Status の更新が動くかを見る
- **止まっていた how-to-use リマインダーを直す（[#1378](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1378)、2026-12-28 merge 済み）**：画面を変えた PR に手順書の更新を促すコメントが、12-03 から出ていなかった。GitHub が公開リポジトリの `pull_request_target` を既定で止めたため。`pull_request` に変え、コメントできないフォークの PR と Dependabot は対象から外した。次は、画面を変える PR でコメントが出るかを見る
- **散布図の読み方を一行で常に出す（[#1212](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1212)、[#1366](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1366)、2026-12-28 merge 済み）**：散布図の下に「縦軸・横軸に意味はありません」とだけ出す。3 文あった説明は、図の下に書きすぎなので縮めた（nishio の判断）。投影で見る人のため、全画面でも出す。次は、ワークショップで疑問が減るかを見る
- **説明文の根拠を見る試作（[#172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/172)、2026-12-28 公開）**：クラスタの説明文を全意見と突き合わせ、支える意見と食い違う意見を並べる[試作](https://nishio.github.io/broadlistening-visualizations/grounding/)を個人 repo で公開した。エネルギーのまとまりでは「脱原発へ」28 件と「原子力の活用を」17 件が、説明文に出てこない。本体には未着手。次は、根拠を後から付けるか、対立を説明文に書かせるかを決める。[[takeaway-grounding-prototype-2026-12-28]]
- **open Issue 58 件の棚卸し（2026-12-28）**：5 件を閉じ、PR 13 本（[#1353](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1353)〜[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1365)）を出した。2026-12-29 までに 12 本を merge し、残りは [#1365](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1365)（ドラフト）だけ。レビューで、レポートは残っているのに一覧だけが失われた状態を見逃すと分かり、失敗にするよう直した。[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365) は内容を縮めた（[[meeting-report-draft]] の「進行中」）。根拠と、AI どうしで割れた判断は [[issue-triage-2026-12-28]]
- **決まったこと（2026-12-01、nishio の判断）**
  - [#1226](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1226)（会議の分析の線引き）：既定の案で決定して close。会議に固有の見せ方は本体の外で試作する。運営者の意見（職員自身が使える形・発言の前後関係）は試作の側で扱う
  - v5.0.0：今は出さない。中身を綺麗にしてから書籍の発売に合わせる。「綺麗にする」の中身は未定
  - ブラウザ版の輪郭：本体の分割方式に揃える。初期表示で隠す [ブラウザ版 PR #14](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/14) は閉じ、本体 [#1271](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1271) の移植を [ブラウザ版 PR #17](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/17) にし、12-04 に merge（`7ee94fc2`）。残件が無くなったので [#1259](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1259) も 12-04 に close。[[scatter-cluster-contours-2026-11-25]]
  - Polis の参加者地図（[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)）：誰でも試せる 1 ファイル HTML を個人 repo に作り、12-05 に公開した（[試用ページ](https://nishio.github.io/broadlistening-visualizations/polis/)、UBI とシアトルの例つき、手元の CSV も読める）。参加者を選ぶと、地図上で近い 10 人との共通回答も出る。[[polis-participant-map-design-2026-11-25]]
  - [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) を見直し、ドラフトのままがよいと判断した（2026-12-24、AI の確認）。地図で近い人どうしに共通回答が無い組が多いのに、画面に共通回答数が出ない。少人数のグループでは、公開した票数から個人の投票が分かりうる。nishio の判断で、コメントの取り込みだけを先に [#1317](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1317) に分け、同日に merge した。`comments.csv` を編集せずに読み、除外済みと空欄の行を外す。賛成数・反対数は任意の属性になる。散布図・推移・グループ別の票数は [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) に残る。次に見ること：実際の AI でのレポート作成と、公開レポートでの票数の絞り込み（未確認）
  - [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（2026-12-25 に main 済み `0d2890a9`）に共通回答の表示と警告を足した。参加者を選ぶと、近い 10 人との共通回答の数と一致・逆・パスの内訳が出る。地図全体では、共通回答が 0 件の組・5 件未満の組の割合を出す（UBI で 23.5%・33.1%、シアトルで 41.8%・75.1%）。5 件は目安で、統計的な境界ではない。グループ別の票数は、nishio の判断で属性の候補から外した（同日）。グループ全員が同じ投票だと、人数の下限を設けても個人の投票が分かるため。グループは管理画面の散布図の色分けだけに使う。UBI の公開データ（70 件）で、管理画面から gemma-4-31B でレポートを作り、公開レポートを票数で絞り込むところまで通した（同日）。賛成 50 票以上の絞り込みはデータから数えた 28 件と一致し、参加者 ID・個別の投票・グループは送信内容にも公開用データにも無かった。商用 API と Docker 構成では未確認。スマホ幅ではフィルタの数値欄が狭く、2 桁以上が切れて見える（既存の画面の問題）。CodeRabbit の指摘 2 件（日付を変えた直後の古い割合、除外済みコメントにしか票がない CSV）を直し、nishio が merge した。次に見ること：商用 API と Docker 構成での確認、フィルタの数値欄を直すか
  - [#1337](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1337)（2026-12-26 に main 済み `07ddc335`）。公開レポートの属性フィルタで、数値の範囲を入れる欄がスマホ幅だとつぶれて「50」が「0」のように見えるのを直した。768px 未満でチェックボックスと入力欄を 2 段に分けた。768px 以上の並びは同じ。次は実機のスマホでの表示を確かめる（未確認）。
- **入力 CSV に同じ ID の行があると、回答が黙って消える不具合を直した（2026-12-27、merge 済み）**
  - 同じ `comment-id` の行が 2 つあると、前の行の回答が警告なしに分析から消えていた（[#1350](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1350)）。[#1351](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1351) で直した（main 済み `8681a9c2`）
  - nishio の指摘で、CLI は分析前にエラーで止め、管理画面は番号を自動で振り直して続ける形にした。`id` 列が回答者の番号なら、利用者が間違えていなくても重複するため
  - 次に見ること：管理画面のブラウザでの表示（未確認）
- **元コメントの本文を隠す設定を改名した（2026-12-27、merge 済み）**
  - `hidden_properties` を `hide_original_comments_where` に変えた（[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347)、main 済み `c6d0b659`）。隠れるのは元コメントの本文だけで、抽出された意見は残ることが名前で分かるようにした。旧名も使える。[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は閉じた
  - 隠す値を `true` と `1` の間で書き換えて再実行すると、「変更なし」と判定されて集計をやり直さず、隠すはずの本文が公開されたまま残ることがあった。同じ PR で直した
  - 次に見ること：PyPI の analysis-core に届けるには次の版が要る（出すかは未定）
- **広聴AIの活用事例を集めて公開した（2026-12-25、merge 済み）**
  - Slack 全期間と Web 検索から、公開資料で確かめられた 24 件を分野別にまとめた。wiki では公開済み。[[kouchou-ai-use-cases-2026-12-25]]
  - 公式サイトの活用事例ページを 4 件から 24 件に広げる [website PR #237](https://github.com/digitaldemocracy2030/website/pull/237) も merge した。候補者名・政党名の掲載と北見市の書き方は、西尾が確認した
  - いどばたの活用事例ページも、リンク切れと古くなった記述を直した（[website PR #238](https://github.com/digitaldemocracy2030/website/pull/238)、merge 済み）。website の [#208](https://github.com/digitaldemocracy2030/website/issues/208) と [#125](https://github.com/digitaldemocracy2030/website/issues/125) は閉じた
  - いどばたの活用事例は、チームみらいだけだったページを 8 件に増やした（[website PR #242](https://github.com/digitaldemocracy2030/website/pull/242)、merge 済み）。[#207](https://github.com/digitaldemocracy2030/website/issues/207) は閉じた
  - Slack の投稿から更新 PR を作る仕組み（[#216](https://github.com/digitaldemocracy2030/website/issues/216)）は作らず、必要なときに AI エージェントへ依頼する形にした
  - 次に見ること：群馬県太田市の「いどばたマニュフェスト」が、いどばたをもとにしたツールかの確認。確かめられれば足せる
- **公式サイトのいどばた・広聴AIのページの案内を直す（広聴AI側は 2026-12-25、いどばた側は 12-28 に merge 済み）**
  - [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239)：いどばたのページに目的別の行き先の表を載せる。いどばた v2.0.0 の公開（12-25）を待って記述を合わせ、idobata-bot の載せ方を kuboon さんに確かめてから、12-28 に merge した（[#236](https://github.com/digitaldemocracy2030/website/issues/236) も close）。文書への意見募集は idobata-bot を中心に案内し、いどばた政策は短い補足にとどめる。いどばた開発者 Wiki を参照し、意見を頼まれた人への案内と、idobata-bot を試すときの注意も足した
  - [website PR #240](https://github.com/digitaldemocracy2030/website/pull/240)：広聴AIのページから技術解説スライドへリンクする（merge 済み）
  - 次に見ること：「いどばた2027」の意見募集（12-31 まで）の結果と、idobata-bot・いどばた政策の書き方が食い違わないか。必要なら別の PR で直す
- **公式サイトの「プロジェクトの歴史」に更新の終了を明記する（2026-12-25、merge 済み）**
  - [website PR #241](https://github.com/digitaldemocracy2030/website/pull/241)：第50週（2026-04-15）で更新を終えたことと、その後の動きを見られる場所を書いた。「はじめての方へ」といどばたのページの「直近」という案内も直した（merge 済み）
  - 週次更新の Issue [#168](https://github.com/digitaldemocracy2030/website/issues/168)・[#170](https://github.com/digitaldemocracy2030/website/issues/170)・[#173](https://github.com/digitaldemocracy2030/website/issues/173) は、更新を終えたという理由を書いて閉じた。[#177](https://github.com/digitaldemocracy2030/website/issues/177) も PR #241 の merge で閉じた
  - 使わなくなった週次更新の workflow も削除した（[website PR #243](https://github.com/digitaldemocracy2030/website/pull/243)、merge 済み）
  - workflow が使っていた API キーは不要になったので、発行した大木さんに [website #170 のコメント](https://github.com/digitaldemocracy2030/website/issues/170#issuecomment-8064988262)で知らせた。失効と設定の削除は大木さんの判断に任せる
  - 次に見ること：大木さんの返信
- **公式サイトの open Issue を整理した（2026-12-25）**
  - 17 件を今のサイトと照らし、9 件を理由か回答を書いて閉じた（[#7](https://github.com/digitaldemocracy2030/website/issues/7)・[#19](https://github.com/digitaldemocracy2030/website/issues/19)・[#23](https://github.com/digitaldemocracy2030/website/issues/23)・[#31](https://github.com/digitaldemocracy2030/website/issues/31)・[#32](https://github.com/digitaldemocracy2030/website/issues/32)・[#123](https://github.com/digitaldemocracy2030/website/issues/123)・[#127](https://github.com/digitaldemocracy2030/website/issues/127)・[#147](https://github.com/digitaldemocracy2030/website/issues/147)・[#151](https://github.com/digitaldemocracy2030/website/issues/151)）。[#4](https://github.com/digitaldemocracy2030/website/issues/4) も、残っていた事例を足す [website PR #244](https://github.com/digitaldemocracy2030/website/pull/244) を merge して閉じた（広聴AIの事例は 25 件）
  - [#7](https://github.com/digitaldemocracy2030/website/issues/7) の元の目的「誰がやっているのかが分かるようにする」は、About を改善する案として [#245](https://github.com/digitaldemocracy2030/website/issues/245) に引き継いだ
  - 残るのは [#66](https://github.com/digitaldemocracy2030/website/issues/66)・[#100](https://github.com/digitaldemocracy2030/website/issues/100)・[#117](https://github.com/digitaldemocracy2030/website/issues/117)・[#199](https://github.com/digitaldemocracy2030/website/issues/199)・[#220](https://github.com/digitaldemocracy2030/website/issues/220)（[#236](https://github.com/digitaldemocracy2030/website/issues/236) は 12-28 に close）。優先度が高いのは [#117](https://github.com/digitaldemocracy2030/website/issues/117)：プライバシーポリシーと利用規約が今も「準備中です」のまま。アクセス解析（[#199](https://github.com/digitaldemocracy2030/website/issues/199)）を戻すにも先に要る
  - 次に見ること：[#117](https://github.com/digitaldemocracy2030/website/issues/117) の文面を誰がどう決めるか、[#245](https://github.com/digitaldemocracy2030/website/issues/245) の「運営メンバー」への連絡方法と名前の載せ方、[#220](https://github.com/digitaldemocracy2030/website/issues/220)（SECURITY.md）の PR を作るか
- **API・管理画面・公開ビューアのテストの穴を塞ぐ（2026-12-25、[#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326)・[#1327](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1327)・[#1328](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1328) を merge 済み）**
  - コードをわざと壊してテストが気づくかを見た。気づけた割合は API 51.5%、管理画面 39.9%、公開ビューア 43% 以上。テストを足して 73.9%・68.5%・59% 以上になる。
  - 途中で本体の不具合も見つかった。意見グループの編集で別のグループを上書きする、属性フィルターのチェックが 2 回に 1 回効かない、など。この 2 件を含む 4 件は直した（[#1329](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1329)〜[#1332](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1332)、merge 済み）。再利用でグループ数が黙って変わる件も [#1336](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1336) で直した（merge 済み）。残り 19 件（[#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335)）も直した（[#1338](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1338)・[#1339](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1339)・[#1340](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1340)・[#1341](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1341)・[#1342](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1342)、2026-12-26 に main 済み `aa609b9b`）。YouTube の取り込みに `ENABLE_YOUTUBE_INPUT_PLUGIN` の設定が要ることは、本体の GitHub Releases に作った次のリリース用の下書き（非公開、版は未定）に書いた。[[mutation-testing-api-admin-viewer-2026-12-25]]古いレポートを複製すると `hidden_properties` の設定が消える件も [#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343) で直した（2026-12-26 に main 済み `b17b1b13`）。残っていた bug の Issue は 2 件。[#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898)（aarch64 での実行時エラー）は Apple Silicon の Mac での確認待ちで、手順を Issue に書いた。[#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344)（CLI で `hidden_properties` を指定すると集計でエラーになる）は、「本文だけを隠す」設定と決め（nishio、[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180)）、[#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) で直した（merge 済み）。設定の名前も `hide_original_comments_where` に変え、旧名も使えるようにした（[#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347)、merge 済み）。削除済みの分類の設定 `extraction.categories` を指定した時も、LLM を呼ぶ前に止めるようにした（[#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346)、merge 済み）。
- **LLM 直接グルーピングと意見分類のテストの穴を塞ぐ（2026-12-25、[#1321](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1321) を merge 済み）**
  - コードをわざと 1,767 通りに壊し、テストが気づくかを見た。気づいた割合は 77.1% で、テストを足して 91.3% になった。本体の不具合は見つかっていない
  - 管理画面で指定したクラスタ数が無視されても気づけない、などの穴があった。
  - 前回の計測後に変わった `orchestration.py` と `hierarchical_aggregation.py` の 16 関数もかけ直し、塞ぐテストを [#1323](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1323) で入れた（2026-12-25 に merge 済み）。[[mutation-testing-llm-grouping-classification-2026-12-25]]
- **ブラウザ版の結果をサーバ版で読めることを CI で検査する（2026-12-24、[ブラウザ版 PR #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18)・[#19](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/19)、本体 [#1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318) を merge 済み）**
  - 「experimental 以外はサーバ版で読める」ことだけを両版の約束にする方針案（11-26、西尾）を、テストで守れる形にした。ブラウザ版だけが項目を足すと失敗する。
  - 実験の印の書き方も決め、ブラウザ版の README に載せた。項目を足すだけなら `experimental` の下、既存の項目の意味を変えるなら別の形式で包む。賛否スペクトラムの画面には「実験的」と表示した。本体の公開契約の docs にも同じ扱いを書いた。次は、tokoroten の意見を聞くこと。[[serverless-read-compatibility-contract-2026-11-26]] [[serverless-experimental-marker-proposal-2026-12-24]]
- **可視化まわりの docs の点検と、デザインで参加する入口（2026-12-24、[#1313](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1313)・[#1314](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1314) を merge 済み）**
  - 11-25 以降の可視化の変更に追いついていなかったガイド・ギャラリー・読み方を直し、CONTRIBUTING に「デザインで参加する」を足した。design の [#227](https://github.com/digitaldemocracy2030/kouchou-ai/issues/227)・[#266](https://github.com/digitaldemocracy2030/kouchou-ai/issues/266)・[#880](https://github.com/digitaldemocracy2030/kouchou-ai/issues/880) に、今の状態と残っている論点をコメントした
  - 点検中に見つけた不具合：可視化設定を初めて保存すると「詳細クラスタ」「リスト」「対立」が公開画面から消える（[#1312](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1312)）。表示の一覧を 1 か所にまとめる修正を [#1314](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1314) で入れた。実ブラウザでの通し操作は未確認。すでに保存済みのレポートは自動では直さない
  - 次に見ること：デモ環境の案内の仕方と、デザイン・リサーチでの AI 利用の決まりは未定
- **依存更新の PR をまとめて入れた（2026-12-24、merge 済み）**
  - [#1295](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1295)（Actions 11 件）・[#1306](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1306)（minor/patch 20 件）・[#1299](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1299)（motion 15）・[#1298](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1298)（jest 30）・[#1300](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1300)（archiver 8）。[#1311](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1311) は [#1306](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1306) に含まれるので閉じた
  - [#1300](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1300) は CI が緑でも型検査で落ちる状態だった。コードを直し、static-site-builder の型検査を PR の CI に足した
  - Dependabot が自動で上げられない間接依存の 2 件（semver・minimatch）は、手動の PR [#1315](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1315) で上げた
  - 次に見ること：実際のレポートを静的サイトとして書き出し、ZIP が開けるか
- **管理キーをサーバー側の `ADMIN_API_KEY` だけで読む（2026-12-24、[#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309) を merge 済み）**
  - [#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547) を nishio の「やって」で実装。安全対策ではなく、同じ値を 2 つの変数に入れる運用（渡し忘れで 500、[#1087](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1087)）と、キーがビルドに焼き込まれる問題の整理。ブラウザでキーを読んでいた 3 か所（進捗・モデル一覧・スプレッドシート取り込み）を Route Handler / Server Action 経由にした
  - 目印の値で本番ビルドして確かめた：ブラウザ用の JS にキーが入るファイルは main で 3、この PR で 0。jest 309 件と admin の e2e 23 件が通る。既存環境は設定変更なしで動く（旧名は移行期間の予備として読む）
  - CI は全部通り、CodeRabbit の指摘 3 件（ログでのキー値の伏せ、Windows のパス、検査の書き方）も直した。merge 前に、その間に main へ入った依存更新と合わせた状態で jest 313 件・admin の e2e 23 件・本番ビルドを確かめ直した。次に見ること：デモ環境で、モデル一覧・進捗表示・実際の Google スプレッドシートの取り込みが動くか（未確認）。旧名 `NEXT_PUBLIC_ADMIN_API_KEY` をなくす段階 3 は、v5.0 のマイルストーン M5 に Issue [#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310) として入れた（消す場所 28 ファイルのチェックリストつき）。[[admin-api-key-threat-model-2026-11-11]]
- **出典 URL の制限と、公開前の設定の確認（2026-12-24、[#1282](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1282)・[#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281) を merge 済み）**
  - [#1282](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1282)：公開 API と公開ビューアの散布図で、出典 URL を `http://`・`https://` で始まるものに限った。既存のレポートにも効く。`http(s)://` のない URL はリンクにならなくなる
  - [#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281)：Makefile から Azure に公開する時、管理キーなどが初期値か空、または Basic 認証が空なら、始める前に止まる。GitHub Actions のデプロイには影響しない
  - 未確認：[#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281) は docker を身代わりにしたテストだけで、実際の Azure では試していない
- **OpenAI の Flex が混んだ時に標準処理へ切り替わらないバグを直す（2026-12-21、main 済み：PR [#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307)、`617e4165`、nishio の admin merge）**
  - gpt-5.6-terra / luna は自動で Flex（安いが遅い処理区分）に送る。混雑時の 429 のコードは公式ガイドでは `flex_unavailable` だが、コードは `resource_unavailable` しか見ておらず、標準処理に切り替わらずに Flex のまま最長 900 秒待っていた。両方を受け付けるよう直した（テスト・docs も）
  - 費用の目安（[#912](https://github.com/digitaldemocracy2030/kouchou-ai/issues/912) の 49 行の記録から計算）：Luna は通常単価だと gpt-4o-mini の約 1.7 倍、Flex 単価（通常の半額）なら約 0.84 倍。実際に Flex で処理されたかと請求額は未照合で [#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)。Luna の精度（出力の質）は測っていない。[[gpt-5-6-luna-cost-and-flex-2026-12-21]]
  - 決まったこと（nishio、12-21）：公式ガイドは「混雑時も Flex で待って再試行、標準処理への切り替えは呼び出し元の承認を取る」と書くが、すぐ切り替える今の方針のままでよい。費用は通常単価で見積もるので、結果は「見積もりより安い」か「見積もりどおり」のどちらかになり、切り替えても見積もりを超えない。見積もりを超えうるのは Flex と別の所（埋め込みの費用、累積 272,000 token 超の長文料金）
  - 次：Flex 自体は縮小予定なので、終了日が出たら対象モデルの判定を見直す
- **パブコメの手続きと、広聴AIが手伝える範囲を調べた（2026-12-20、本体は変更なし）**
  - 自治体の公開資料 285 案件を数えると、条例で求められるパブコメは大半が 0 件（千葉県で 81%）。市町の結果公表 12 件の表は、考え方・対応区分・案の章立てに沿った並びが中心で、csv出力モードはそのどれも出せない。[[public-comment-process-and-kouchou-ai]] [[public-comment-results-sample-2026-12-20]]
  - 公表表の型を試作して 3 件で試すと、既定の抽出は質問を落とし、疑問を要望に書き換えた。抽出プロンプトにパブコメ用の指示を足すと直った。[[pubcom-table-trial-2026-12-20]]
  - 方向（nishio、Slack）：今の csv出力モードは出力形式の切り替えだけなので、ワンクリックで「意見・質問を処理する」用途のプロンプトと設定に切り替わるパブコメモードにする。新規レポートでは既定で ON なので、既定値か作成時の選び方を決める必要がある
  - 本体の Issue [#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) にした（2026-12-20）。次：既定値（新規レポートで ON）と名前を決める
- **レポートに「どの版で・いつ作ったか」を記録する（2026-12-19、main 済み：PR [#1291](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1291)、`24d1d61c`、nishio の merge）**
  - これまで、生成したバージョンは結果の JSON に入っていなかった。日時は `config` に実行状態（`start_time`、`status: "running"`、タイムゾーンなし）が混ざって残っているだけだった。Issue [#1290](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1290)
  - PR では、集約の段がトップレベルに `generator`（`name` / analysis-core の `version` / UTC の `generated_at`）を書き、公開用の `public_result.json` にも写す。テスト全体と CLI からの実行で確かめた。[[report-generator-provenance-2026-12-19]]
  - 次：本体のリリース番号と git commit は、Docker イメージに `.git` が無く取れないので範囲外にした（build arg で渡すなら別 Issue）。ビューアへの表示とブラウザ版での対応も別の判断
- **残りの PR 4 本を main に入れ、Dependabot の open alert を 0 件にした（2026-11-30、nishio の admin merge）**
  - main 済み（squash、最終 `9887b7b4`）：[#1274](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1274)（Next.js 16.4.6・image-size 2.0.3）、[#1273](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1273)（散布図で選んだグループの意見をリストで開く）、[#1272](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1272)（既存レポートからプロンプトを読み込む）、[#1266](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1266)（ポンチ絵）。[#1262](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1262)・[#1207](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1207)・[#1203](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1203) は close
  - 入れる前に、CI 全通過・CodeRabbit の指摘への対応済み・4 本の組み合わせで衝突なしを確かめた。merge 後の main も全チェック成功。Dependabot の 30 件は [#1274](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1274) で全部 fixed になった
  - 12-01：ドラフトだった [#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252)（狭い画面の散布図）もドラフトを外し、main を取り込んで CI 通過を確かめてから admin merge（`9dfdaec6`）。[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121) は close。CodeRabbit の「範囲外の変更」チェックは、main を取り込んだ commit のファイルを数えた誤検知（PR の差分は 6 ファイルだけ）
  - 次：[#1272](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1272) はプロンプトだけを読み込む。分析方法・モデル・クラスタ数も読み込むかは必要になったら別 PR。12-01 の時点で、本体の open PR はドラフトの [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（Polis）だけ。CLI での試用を先に行う判断（11-25）のまま保留で、[#1272](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1272) の merge により新規作成画面（`page.tsx`・`page.test.tsx`）で main と衝突するようになった（その後、12-25 に main 済み）
- **open PR 4 本を main に入れ、ワークショップ由来の Issue 2 件を PR にした（2026-11-27）**
  - 11-27 に main 済み（CodeRabbit の指摘は直してから、nishio の admin merge）：[#1271](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1271)（散布図で輪郭が重なる部分を分割）、[#1270](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1270)（意見を直接検索して所属グループを開く）、[#1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268)（PowerPoint 書き出し）、[#1267](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1267)（意見を対話的に切り直して共有）
  - その後 main 済み（順に 11-30・12-01・12-25）：[#1266](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1266)（ポンチ絵。題名に `config.question` を使うよう修正済み）、[#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252)（狭い画面の散布図）、[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（Polis）
  - 新しい PR：[#1272](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1272)（[#1203](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1203)：新規作成画面で既存レポートのプロンプトを読み込む。AI 設定も読み込むかは判断待ち）、[#1273](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1273)（[#1207](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1207)：散布図で選んだグループの意見をリストで開く）
  - 次：[#1207](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1207) で起票者が挙げた「区画（輪郭）のクリック」は未対応。点クリック経由で足りるかを 11-27 に Issue で確認中で、必要なら別 PR
- **溜まっていた本体 PR 12 本を main に入れた（2026-11-25、nishio の admin merge）**
  - [#1257](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1257)・[#1243](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1243)・[#1242](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1242)・[#1245](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1245)・[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254)・[#1258](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1258)・[#1250](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1250)・[#1253](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1253)・[#1256](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1256)・[#1255](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1255)・[#1244](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1244)。入れる前に 9 本を重ねた状態で analysis-core 1003 passed・viewer jest 353 件成功を確認。[#1256](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1256) は CodeRabbit の指摘（濃いグループ 0 件で灰色の凡例が消える）を直してから入れた
  - [#1255](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1255)（[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1254) の乱数シードと衝突）と [#1244](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1244)（E2E は [#1257](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1257) に合わせた）は main を取り込んで衝突を解き、CI 通過後に merge。org のブラウザ版 [PR #12](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/12)（再クラスタリングの共通テスト）も merge
  - [#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249)（対立軸ビュー）も main の表示選択（[#1250](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1250)）に合わせて取り込み、CI 通過後に main 済み `ba4a0ac8`（計 12 本）。見送り：[#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)（Polis）は参加者が散布図から消える問題が未修正、[#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252) は draft なので見送り
- **書籍を読んだ人の入口を docs に作った（2026-11-25、[PR #1265](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1265) は 11-25 に main 済み `d857fd53`、`/book` 公開済み）**
  - 書籍の本文には広聴AIのリポジトリ・docs・ブラウザ版へのリンクがなく、読者は Docker 前提の README に着く。docs に「書籍を読んだ方へ」（`/book`）を足し、README 冒頭にも 1 行足した。
  - ブラウザ版は「同じ機能や結果は保証しない別の実装だが、最初に試すにはおすすめ」と位置づけ（nishio 判断）。本流をどちらにするか（[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921)）には踏み込んでいない。
  - ブラウザ版側も、README の「使ってみる」・画面右上の GitHub・書き出した HTML のフッターを org 版に揃え、tokoroten さんの repo で作り始めた経緯を README に残した（[ブラウザ版 PR #15](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/15)、11-25 main 済み `24b84b70`）。
  - 次：書籍 Web 版から `https://digitaldemocracy2030.github.io/kouchou-ai/book` へのリンクを書籍サイト側に依頼する（人が行う）。Web 版は現在先行公開ドラフトで、各章はログインが必要。[[book-reader-entry-2026-11-25]]
- **公開レポートのモバイル E2E（2026-11-25、修正 PR #1257 は 11-25 に main 済み）**
  - 幅375pxの初期表示は階層リストで、最上位の「全体」は折りたたまれている。階層リストの表示と、展開後の第1階層のグループ名を確認するテストに修正した。[修正 PR #1257](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1257)
  - 同じ修正コミットを LLM 直接グルーピングの件数設定に取り込んだ。両 PR で E2E は87件成功・2件スキップ。[PR #1255](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1255) の CI は14チェック成功、失敗0件。
- **LLM 直接グルーピングの件数設定（2026-11-25、[PR #1255](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1255) は 11-25 に main 済み）**
  - Webの新規作成・再利用とCLIに件数指定と全件一括を追加。新規は200件・25件、件数未指定の旧Webレポートを再利用するときは80件を引き継ぐ。
  - 実LLM比較で200件は80件より明示されたテーマが1つ増え、総トークンが約5%増。全件で作った同じ分類枠で25件ずつ割り当てると、27/39件から29/39件になり、総トークンが44%増えた。[[llm-grouping-input-size-experiment-2026-11-25]]
  - CIはE2E以外が成功。E2Eの公開レポートのモバイル表示1件は変更前の本体mainでも再現した。11-25 に main へ merge。次は他のデータでも分類の傾向を比較する。
- **公開後に止める・直す・異議を受ける手順を docs に書いた（PR [#1234](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1234)、2026-11-24 に main 済み）**: Civic AI（6-Pack of Care、civic.ai）の 6 観点で docs を点検すると、遡れること・少数意見への注意は厚く、止め方・直し方・異議の受け方と、同じ内容の大量投稿への注意が無かった。信頼性と責任のページに 2 節を足し、README の「多数派攻撃への防御（予定）」を「検討中（[#345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/345)）」に。civic.ai 側に日本の事例を届けるのは docs が整ってから。[[civic-ai-6pack-docs-mapping-2026-11-24]]
- **意見分類のラベルを利用者が定義できるようにする（2026-11-24、PR [#1232](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1232)、11-24 に main 済み `a775d3d2`）**: [#1225](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1225)。研究会の [#1210](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1210)（課題と解決策）・[#1213](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1213)（安全上の指摘）向けに、`opinion_classification.labels` に利用者定義のラベル（`id`・`name`・`includes`・任意の `excludes`）を書けるようにした。通常の分析はそのまま、意見ごとの yes/no を属性フィルタで絞れる。誤りは実行前に止まり、定義はサマリーに残る。社内の gemma-4-31B で 3 ラベルが意図どおりに付くのを確認。[#1210](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1210)・[#1213](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1213) に設定例をコメントした。残っていたビューアでのラベル名の表示は [#1357](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1357)（2026-12-28 main 済み）で対応し、[#1225](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1225) は閉じた。詳細は [[municipal-workshop-issues-triage-2026-11-24]]
- **自治体の研究会で出た要望 14 件の振り分け（2026-11-24、PR [#1221](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1221)・[#1223](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1223)・[#1224](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1224) は 11-24 に main 済み、[#1222](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1222) も rebase 後に main 済み `3649fe41`。4 本とも main 入り）**: 大木さんが起こした [#1203](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1203)〜[#1216](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1216) を main と照らし合わせ、全件にコメントとラベルを付けた。閲覧画面の 4 件を PR に：リストの「すべて開く／すべて閉じる」（[#1221](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1221)）、テキスト検索中は一致した枝を開き一致した意見を先頭に（[#1222](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1222)）、件数を「意見 3件」と単位つきに（[#1223](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1223)）、散布図の「?」に見方（点＝意見 1 件・軸そのものに意味はない・輪郭の重なり）（[#1224](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1224)）。新しいデータに調整済みのプロンプトを当てる手段が無い（「再利用」は入力も引き継ぐ）、意見ごとのラベルを利用者が定義できない、の 2 つの穴が見つかった。11-24：利用者定義のラベルを [#1225](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1225)、会議の分析を本体でどこまで扱うかを [#1226](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1226)（既定の案と期限案 12-08）として Issue にした。次：[#1226](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1226) への反応、大木さんの返事（使った版・会議データのサンプル）。詳細は [[municipal-workshop-issues-triage-2026-11-24]]
  - 11-25、意見検索の残件を[本体PR #1270](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1270)（11-27 に main 済み）で対応。「エレベーター」で所属グループと該当意見を開く操作をPC・スマホ幅で確認した。次は初見の利用者が検索欄を見つけられるかを見る。
- **analysis-core の判定ロジックを Lean で検証（2026-11-24・検証一式は 11-25 に本体へ）**: 依存解決・再実行の判定・クラスタの木の組み立てを Lean に写して証明し、同じ乱数入力を本物の Python とモデルに流す差分テストでずれが無いことを確かめた。前提を書き出した時点で 3 件見つかった：(1) 意見分類・スタンス・新規性を無効に戻して再実行すると集計がスキップされ古い分類が残る（CLI のみ、Python でも再現）、(2) spec が依存順に並んでいるという前提を誰も検査していない、(3) `validate_dependencies` が存在しない依存で一覧を返さず例外を投げる。見つかったものをすべて直す PR を 4 本作った（[#1227](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1227)〜[#1230](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1230)、2026-11-24 に 4 本とも main に merge 済み。(1) 無効に戻したら集計を再実行、(2)(3) 依存の宣言の検査、llm_grouping の id `"0"` の拒否、入れ子でない階層クラスタで止める）。検証一式は本体に入れる PR [#1239](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1239)（2026-11-25 main 済み `8f6f7e58`、CI は `analysis-core-lean.yml`）。次：main で Lean の CI が回り続けるかを見る（[[lean-verification-trial-2026-11-24]]）
- **Lean 検証と次の候補（2026-11-25）**
  - 依存解決・再実行・クラスタの木の検証 [#1239](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1239) と、多対多出典の検証 [#1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) は本体 main に反映済み。[[lean-verification-trial-2026-11-24]]
  - 階層レポートの件数診断と Lean の証明は12月24日に公開検証ブランチ `codex/report-count-verification` に反映（未マージ）。合成入力の件数違いを検出し、共通データの77通りの絞り込みと Lean・Python の1,500例を確認した。次に判断するのは旧版データへの適用範囲。[[verification-opportunities-2026-11-25]]より [検証コミット](https://github.com/digitaldemocracy2030/kouchou-ai/commit/d30e7e0cdf6881e522711c328754e4650ca12cc3)
- **analysis-core のミューテーションテストを試行（2026-11-24・本体は変更なし）**: mutmut で `rate_limit` / `workflow` / `public_result` の 770 変異を試し、テストが気づいた割合は 76%。部品は試験済みでもつなぎ目が未検証という穴が 3 つ見つかった（429 の結果を同時実行数の制御へ渡す配線、SDK の再試行を止める HTTP クライアント、工程をまたぐトークン数の合計）。3 つを塞ぐテスト 4 本を PR [#1220](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1220) にした（2026-11-24 main に merge 済み `2a924af6`、生き残っていた変異 10 件がすべて落ちることを確認済み）。mutmut の既定設定ではこのテスト一式で 220 件が誤って timeout になり見かけ上 98% に膨らむので、forkserver 方式が必須。続けて対象を再実行の判定（`core/orchestration.py`）と集計（`steps/hierarchical_aggregation.py`）に広げた（2,832 変異、71.5%）。管理画面に直接響く穴が見つかった: ラベル編集後の再集約（`--only`）が失敗しうる、管理画面が作る config の検証、期限切れのロックが外れない。結果 JSON でも、全意見のクラスタ ID が `["0"]` だけになる、元コメントの後続が消えるといった穴がある。見つけた穴は、塞ぐテストを PR [#1233](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1233)（起動と再実行の判定）と [#1231](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1231)（結果 JSON とパブコメ CSV）にした（2026-11-24 どちらも main に merge 済み `0901091c`・`bf8ecbe5`）。Python API の旧経路（`PipelineOrchestrator.run()` と `run_step` / `termination`）は残さず削除する PR [#1240](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1240) にした（2026-11-25 main 済み `03d07295`）。次：公開 API を消したので、次の analysis-core のリリースで版を上げてリリースノートに書く（[[mutation-testing-trial-2026-11-24]]、[[mutation-testing-orchestration-aggregation-2026-11-24]]）
- **LLM 直接グルーピングの段が選んだモデルを使っていなかった → PR [#1219](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1219)（2026-11-20・main 済み `600479b7`）**: [#994](https://github.com/digitaldemocracy2030/kouchou-ai/issues/994)（指定カテゴリ分類）の実 LLM での確認で発見。spec の既定値の `gpt-4o-mini` が全体の `model` より先に入り、ローカル LLM・Gemini などでは失敗、OpenAI では黙って `gpt-4o-mini` で動いていた（管理画面の LLM 直接グルーピングも同じ経路）。修正後はサンプル 400 件が全件 1 カテゴリに入り、「その他」が 34%。11-20 に main に merge し、[#994](https://github.com/digitaldemocracy2030/kouchou-ai/issues/994) も close。次は管理画面から LLM 直接グルーピングを選んだ時に、選んだモデルで動くかを画面で確かめる（[[llm-grouping-supervised-classification]]）
- **会議の文字起こしを広聴AI で時系列に見る試作（2026-11-19・個人 repo で公開、本体は変更なし）**: [#1214](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1214)（議論の楽譜）を受け、PRANCE 国際シンポジウム（約 5 時間）の文字起こし 788 区間を本体の CLI＋社内 API の gemma-4-31B で分析（約 7 分、意見 939 件）。nishio の個人 repo で、話題の流れを 5 分・15 分で区切れるようにし、まとまりごとの段に発言の時刻を点で打つ「議論の楽譜」を新しく作った。セッションごとの話題の入れ替わり、戻ってきた論点 68、一度だけ出た論点 5 が見える。次：話者の区別、会議向けの抽出プロンプト、本体に入れるかの判断（nishio は現時点で実験的試みと位置づけ）。同日、発言どうしの「後の発言が前の発言を受けたか」（リンコグラフィー）も gemma-4-31B で判定し（898 本、受けた箇所を引用）、楽譜に線として重ねて公開した（[[meeting-transcript-score-prance-2026-11-19]]）
- **結果 JSON の層分離の第 1 段 → PR [#1179](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1179)（2026-11-03 main に merge、`79981407`）**: 長期戦略の柱 4 を v5.0 に前倒しする方針で着手（Issue [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178)）。集計が従来の結果と並べて、公開してよい項目だけをホワイトリストで写した `public_result.json` を書き、契約を `docs/development/public-result.md` に定めた。既存の挙動は変わらない。analysis-core 812 件・api 340 件のテストと docs の strict build が通過。CI 全件 green。CodeRabbit の指摘で、`hidden_properties` に指定した属性の値が `propertyMap` には残っている（除かれるのは元コメント本文だけ）という main の既存挙動が分かり、docs を実態に合わせた。nishio の判断で、公開用ファイルでは `hidden_properties` に指定した属性を属性表から列ごと外した。設定の意味（本文だけを隠すか、その値を持つコメント由来の意見ごと隠すか）は [#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) に切り出した。手順表示用のプロンプトと `source_code` は公開契約に含めてよいと nishio が判断し、そのまま merge（Issue [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178) は第 2・3 段のため open のまま）。その後、[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は「元コメントの本文だけを隠す」に決めて設定名も変え、2026-12-27 に閉じた。第 2 段（公開 API とビューアの読み替え）も main 済み（次の項目）
- **結果 JSON の層分離の第 2 段 → PR [#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)（2026-11-08 に main 済み）**: 公開 API `GET /reports/{slug}` が公開用の契約の形を返すようにした。正本の `hierarchical_result.json` から毎回作り、写しの `public_result.json` は読まない（当初は写しを更新日時で新旧判定して優先していたが、ファイル単位の復元で古い写しから隠すべき列が漏れうると CodeRabbit が 2 回指摘し、正本からだけ作る形にした。写しを直接配るのは第 3 段で、食い違いの検出とあわせて入れる）。これで公開ビューアと静的書き出しには、ホワイトリストの項目だけが渡る（再分析用の設定、実行状態、`hidden_properties` の中身と指定した属性の列は返らない）。ビューアの型も契約に合わせた（表示は不変）。api 577 件・viewer jest 318 件・docs strict build が通過。判断点：公開 API を外部ツールから直接読んで、消える項目を使っている利用者がいれば影響する。第 3 段（分割読み込み、静的 shell 書き出し側の変換）は 5.x。11-08 06:27 JST に nishio の承認で admin merge（squash、main `3d7a8f9a`）。merge 直前に mergeable・CI 全件 pass・未解決スレッドなしを確認。main で走った Server Tests・Ruff・Client Tests・client build は green（CodeQL は直後の [#1189](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1189) の push に場所を譲って cancelled、[#1189](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1189) 側の CodeQL は green）。次：第 3 段は 5.x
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
- **スプリント第 1 群 → PR 4 本（2026-10-29 作成・4 本とも main 済み）**: 棚卸しの第 1 群 5 件に着手。課金と 429 の docs（[#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292)→[#1161](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1161)、新ページ「APIの課金と429エラー」をセットアップガイド・README・CLI ガイド・FAQ からリンク）、散布図の上でスクロールしても拡縮しない（[#493](https://github.com/digitaldemocracy2030/kouchou-ai/issues/493)→[#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162)、デザイン承認済み仕様どおり白いオーバーレイと 600ms 自動解除）、接続チェックでプロバイダのエラー詳細を表示（[#1130](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1130)→[#1163](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1163)、`unknown_error` の時だけ応答本文の code / message を伏せ字つきで）、作成前確認に API 利用料の目安（[#79](https://github.com/digitaldemocracy2030/kouchou-ai/issues/79)→[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164)、円の帯＋内訳、単価不明は 0 円にしない）。[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128) は [#1154](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1154) で対応済みのため着手せず。[#1163](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1163) と [#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164) は同じコンポーネントを触るので後の方を rebase。11-02 時点で 4 本とも CI green・人間コメントなし。[#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162) は [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の merge で public-viewer の翻訳ファイル 1 本が衝突し rebase 待ちだった。次：[#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162) の操作感をデモ環境で確認、[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164) の係数を実レポートで較正（[[sprint-group1-prs-2026-10-29]]、[[open-pr-status-2026-11-02]]）。[#1161](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1161)・[#1163](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1163)・[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164) は 11-07、[#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162) は 11-11 に merge
- **散布図ラベルの薄表示 a/b（決着・merge 済み）**: [#1023](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1023) は [#1024](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1024)（薄くする）を 2026-10-26 に merge して close
- **指定カテゴリ分類（[#176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/176) 方向性 2）**: CLI は [#1016](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1016) まで main 反映。[#994](https://github.com/digitaldemocracy2030/kouchou-ai/issues/994) は実 LLM での確認を終えて 11-20 に close。WebUI 統合は [#997](https://github.com/digitaldemocracy2030/kouchou-ai/issues/997) で追跡（元の [#679](https://github.com/digitaldemocracy2030/kouchou-ai/issues/679) は 11-02 の棚卸しで close（completed）。close コメントで「CLI / analysis-core に入った、WebUI の残件は [#997](https://github.com/digitaldemocracy2030/kouchou-ai/issues/997)」と案内）
- **Claude provider 接続実験（2026-10-17・branch のみ）**: in-pipeline `provider="anthropic"` とオーケストレータ形式の 2 案を実装（[[claude-provider-experiment-output-2026-10-17]]）。次＝ローカル embedding model の選択可能化と、embedding を 1 因子だけ変えた clean experiment
- **Dependabot（2026-10-29）**: high 3 件（`follow-redirects`・`zod`、どちらも devDependency の道具経由）を root の `pnpm.overrides` と lockfile だけで塞いだ（[#1153](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1153)・merge 済み）。zod は 3 系に修正版がなく、`@chakra-ui/cli` の最新版も zod 3 依存のため override で 4 系に上げ、typegen の出力が変わらないこと・`snippet`/`blocks` も動くことを確認。merge 直後に新しい alert が 2 件出た。medium 1 件（`qs`、static-site-builder の express 経由）は [#1157](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1157) で塞いだ（merge 済み）。low 1 件（jest 経由）は修正版がまだない。upstream 修正待ちは [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) で追跡
- **PyPI の analysis-core 0.3.0 を公開（2026-10-29）**: [#1168](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1168) を確かめる途中で、PyPI の 0.2.0 を今 lock なしで新しく入れると polars 2（2026-10-06 公開）に解決され、集計の `read_csv` の引数が無くなっていて毎回失敗することが分かった。httpx の宣言（[#1168](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1168)）と合わせて [#1171](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1171) で直し、[#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の新機能も入るので nishio の判断で 0.3.0 とした（[#1172](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1172)、タグ `analysis-core-v0.3.0`）。公開後、lock なし（openai 3.41・polars 2.1）で入れて動くことを確認。Web 版の Docker イメージは api の lock で固定されていて影響なし。次：lock なしで入れてテストする CI の job を足すか
- **構造化出力の検証で弾かれた応答のトークン数（2026-10-29・merge 済み）**: OpenAI・Azure の parse がスキーマ違反を `ValidationError` で弾いた回のトークン数が 0 になっていた件（[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128)）を [#1154](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1154) で修正。抽出とラベリングの送り直しで、弾かれた回と、諦めた回答の分も集計に入る（後者は CodeRabbit の指摘）。本物の SDK に HTTP 応答を返すテストで確認。[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128) は「関連して残っている点」が未着手のまま、11-02 の棚卸しで close（completed）した（[[stale-issue-disposition-2026-11-02]]）。2026-11-07 追記: 残っていた 2 点のうち、JSON の形で返る拒否が形式不正として送り直される件は 11-03 に Issue [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) として切り出された。finish_reason を専用の例外にする件は [#1141](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1141)・[#1150](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1150) で大部分が済んでいると [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) の本文にある（[[sprint-group1-prs-2026-10-29]]）
- **wiki 保守（2026-10-21）**: living ページ（concepts / entities / gotchas / open-decisions / index など）の古い・誤った記述 約 70 件を main と GitHub に照合して訂正。#NNN 一括リンク化で壊れたリンク（入れ子・広聴AI 以外の番号への誤リンク）を修復し、スクリプトを冪等にしてテストを追加。公開境界と編集メモの残りを除去
- **wiki 保守（2026-10-18）**: concept ページの事実の古さ（static-site-builder の技術スタック、パイプラインのステップ列、CI 構成など）を main と照合して訂正。公開境界違反（未修正 alert のパッケージ名）を除去
- **[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) 元コメントの表示 → PR [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155)（2026-10-29・merge 済み）**: 10/28 の shingo-ohki の再要望を受け、公開可否を「作成者が作成時に明示 ON」で扱う第一段階を実装（config `enable_original_comments`、既定 OFF）。ON のレポートだけ散布図ホバーと階層リストに元コメント本文が出る。per-comment の再頒布可否フラグは別段階（[[issue-56-original-comments-opt-in-2026-10-29]]）。データ構造の設計変更（同一意見の束ね・多対多・serverless との契約統一・`comment_id` の型揃え）は nishio 判断で [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) に切り出し済み。CodeRabbit の指摘 2 件（再利用画面で flag が落ちる・ホバー文の二重エスケープ）を直してから 10/29 に nishio が squash merge。[#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) は 11-02 の棚卸しで close（completed）。close コメントで残件（多対多、per-comment の再頒布可否フラグ）を [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) に案内した
- **レビュー後の方向づけ 1〜3 → PR 3 本（2026-10-29 作成・3 本とも 2026-11-07 に main 済み）**: 考察 [[post-review-product-direction-2026-10-28]] の順序 1〜3 を Issue 化して同日に実装（[[post-review-direction-issues-2026-10-29]]）。(1) 賛否スコア・新規性スコアを意見ごとの属性にする CLI 任意ステップ（[#1158](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1158)→[#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165)、既定無効、ビューア変更なしで属性フィルタの数値範囲に出る。実データ 997 件で新規性を smoke 済み、賛否の実 LLM 品質は未確認。10/29 に main へ rebase し CodeQL 指摘の NaN 判定を `math.isnan` に修正、CI green。その直後に CodeRabbit が Minor 5 件を付け、11-02 時点では未対応だった。軽いのは docs の項目説明の誤りと、入力検証で落ちたとき古い出力ファイルが残る件 2 つ。重いのは、ステップを無効化して再実行すると集計が再実行されず古い score 属性が残る件と、入力属性 `attribute_stance_score` が生成 score で上書きされる件で、後者は設計判断が要る）、(2) 階層リストを「全部読む」詳細モードとして位置づけ、切替ボタンに目的のツールチップ、最下層に出典リンク（[#1159](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1159)→[#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166)、既定は散布図のまま。[#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の merge 後に main へ rebase 済み。階層リストでは元コメント本文と出典リンクの両方が出る。**2026-11-07 に nishio が admin squash merge（`7253efcc`）、[#1159](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1159) は自動 close**。予定の順序より先に [#1165](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1165) を飛ばして入れたが、触るファイルは重ならない）、(3) 同梱テスト用レポートの 5 view を並べた docs「ビューの選び方ギャラリー」（[#1160](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1160)→[#1167](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1167)、属性つきの例は (1) の merge 後）。副産物: analysis-core を lock なしで入れると `import httpx` で落ちる（[#1168](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1168)、PR [#1171](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1171) で main 入り）。[#60](https://github.com/digitaldemocracy2030/kouchou-ai/issues/60)（最下層を濃いクラスタに絞る）は 11-25 に close。11-07 時点の (1)：軽い 3 件（docs の項目説明、入力検証で落ちたとき古い出力が残る 2 件）は 11-07 に直してレビュースレッドを解決済み（`9c8f0da9`、CI green）。設計判断の要る 2 件（無効化後の再集計、入力の同名属性の上書き）は Issue [#1186](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1186) に切り出し、11-25 に close した
- **情報鮮度**: 議事録 txt は先頭見出し 2026-07-27（2026-11-02 再取得、10-18 取得分と同一）。Slack mirror は 2026-11-02 05:35 UTC 同期まで。11-07 の照合では GitHub の live state（PR・Issue・CI・Dependabot）だけを見直し、議事録と Slack は読み直していない（slack-logs の mirror 自体は 11-07 05:37 UTC まで同期されている）
- **tokoroten の賛否分離 2 手法の紹介ページ → PR [#1174](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1174)（2026-10-29 作成・11-11 に main 済み）**: 10-29 の nishio 判断「本体に取り込まず docs で成熟していない関連研究として紹介、入れるとしても CLI から」を受け、`docs/development/related-research.md` を追加（[#1173](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1173)）。センチメント次元の付与・DivCon・farbrain を「所在 / 状態 / 担当 / 最終確認日」つきで載せ、所在 URL は同日に到達確認。11-02 時点で CI green・指摘なし。11-11：nishio の方針で「成熟していない」をやめ、「まだ本体に取り込まれていない周辺の研究・実験」として紹介し直した。本体を変えずに `public_result.json` や CLI 出力で試すことを歓迎する節と、nishio の可視化カタログのエントリ（項目ごとに要る入力つき）を追加し、11-11 に main 入り（nishio 指示の admin merge）。次：tokoroten さんに説明の確認
- **DivCon を個人 repo のカタログで試した（2026-11-08、本体には入れていない）**: nishio の指示で、[[tokoroten]] の DivCon を広聴AI の上位クラスタに当てた対立軸ビューを nishio/broadlistening-visualizations に追加（[デモ](https://nishio.github.io/broadlistening-visualizations/divcon/)）。チームみらいのデータの賛否が割れそうな 4 まとまり・2,167 件で軸 12 本、組織内の LLM で約 20 分。移民は両側が並び、家族は反対側の少数意見が埋もれずに見える一方、「〜が不足している」型の入力では立場が読めない意見が多い。次：軸の定義を `public_result.json` に置くキーを足すかの判断（[[team-mirai-2025-open-dataset]]）、[#1174](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1174) からのリンク
- **センチメント次元の付与も個人 repo のカタログで試した（2026-11-08、本体には入れていない）**: 賛否スライダー（[デモ](https://nishio.github.io/broadlistening-visualizations/slider/)）。賛否スコアは本体の `opinion_stance` と同じプロンプトで付け、重みのスライダーで同じ話題の賛成と反対が離れていく。エネルギー・移民は重み 1〜1.5 で反対が 1 つの島にまとまる。逆に賛否を無視しても元の配置とほぼ同じ分かれ方で、元の広聴AI の配置はすでに賛否をほぼ拾っていない（埋め込み自体には賛否が入っている）。次：何への賛否かを `public_result.json` に置くキーを足すかの判断
  - 2 つを作ってみた AI の見立て：対立軸ビューは意見を読む道具になる（少数側が埋もれない）が採点の誤りと費用が課題。賛否スライダーは分かれる理由が足した 1 次元そのもので、新しく見えるものは少ない（元の散布図を賛否で塗り分ければ同じ情報が見える）。むしろ「散布図は話題の地図で賛否は描いていない」ことが分かったのが収穫。詳細は [[team-mirai-2025-open-dataset]]
  - 対立軸ビューを誰が使うかのユーザストーリー案を [[divcon-view-user-stories]] に。最初に詰める候補は政策を書き直す人かパブコメの回答者で、共通して足りないのは「関係なし」の扱い・全件の数が合う集計・採点を人が直す手段
- **散布図が描いていない軸の可視化を個人 repo で 5 つ作り、4 つを公開した（2026-11-11、本体には入れていない）**: nishio の「新しい可視化の方法を考えて」に、AI がチームみらいのデータの集計で下見して案を出し、「all go」で 5 つとも作った。公開したのは、話題の流れ（いつ何が届いたか）・要約から落ちた声（似た意見がほとんど無い声）・一緒に言われた話題（同じ投稿で一緒に書かれた話題を散布図の上で線で結ぶ）・自分の声を探す（参加者向け）の 4 つ（[カタログ](https://nishio.github.io/broadlistening-visualizations/)）。どれも LLM 不要で、本体の契約を変えずに `public_result.json` だけで描ける。merge された提案は、既定の表示が読み違えを招くので公開しなかった（nishio の判断）。話題の流れの 5 月と 6 月以降の差には、1 段目の抽出で本文が入っていたかの違いが混ざる。属性の型と役割を宣言する場所（`attribute_meta` の案）は公開契約に提案しない。nishio「色々実験するたびに本体に色々修正しないといけないのでは切り分けた意味がないのでは？」（[[open-decisions]] の A13）。詳細は [[new-visualization-axes-2026-11-11]]
- **[#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471) ローカル LLM の品質をチームみらいのデータで比べた（2026-11-10、品質側の実験）**: 組織内の OpenAI 互換 API の gemma-4-31B・Qwen3.8-27B に当時の抽出・ラベルのプロンプトをそのまま当て、公開データの gpt-4o-mini の出力と出どころを伏せて比べた（判定役は Claude）。抽出は gemma 16 勝 6 敗、Qwen 14 勝 13 敗（Qwen は「不十分」を「〜すべき」に強める癖が 12 件）。ラベルは両モデルとも gpt-4o-mini より具体的と判定されたが、判定役の 2 回の一致は 67%。30B 級なら品質は既定のクラウドに劣らない。同日に 8B 級と中くらいの大きさ（ELYZA-JP-8B、gemma-4-E4B・12B・26B-A4B）を足すと、どれも gpt-4o-mini に大きく劣りはせず、普通の PC で動く gemma-4-E4B のラベルの勝ち点が最も高かった（0.67）。ELYZA は 200 件中 2 件でプロンプトの例文をそのまま返し、26B-A4B は長く強い表札で負け越した。大きさの順位は 40 クラスタでは付かない。ただしここまでの抽出は、gpt-4o が整えた短い 1 文からの二度目の抽出だった（nishio 指摘）。元の PR からの抽出でも比べたが、gpt-4o が見た当時の PR データでは本文の 77% が空で、ローカル側だけに本文入りの長い入力を渡していたので、その勝敗は撤回した。公開データの課題の多くが PR 本文を見ずに作られていたことになるので、本文の抜けた入力での比較はしない。長い入力では、ELYZA-JP-8B が 66 件中 9 件でプロンプトの入出力例（「高齢者の孤立」）を写した。本文が入っていた 1,105 件で同じ入力で比べ直すと、gemma-4-31B が当時の gpt-4o に 143 勝 18 敗（判定役は Claude、人の確認は未）。公開データ側は、全 PR の本文を GitHub から戻して 31B で課題を抽出し直しており、本文と「本文入りの入力だったか」の印を足して Hugging Face を更新した（[[team-mirai-2025-open-dataset]]）。同じ条件の 60 件で小さいモデルを測ると、gpt-4o に対する勝ち点は 31B 0.76、12B 0.72、E4B 0.68、E2B 0.54、ELYZA-JP-8B 0.26（入出力例の写し 5 件）で、区間の下限が 0.5 を超えたのは E4B まで。26B-A4B はメモリ不足で未計測。判定材料・判定結果・スクリプトは Hugging Face に載せ、公開データだけから判定に渡した組と勝ち点が再現できることを確かめた（31B の 12 組を送り直し後の出力で判定し直して 141 勝 19 敗から訂正）。モデルを選ぶ人向けのページ「ローカルLLMのモデル選び（品質の測定結果）」を本体の docs に追加する PR [#1192](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1192) を出した（11-11 に main 済み。E4B を第一候補、ELYZA-JP-8B は非推奨。`--profile ollama` の既定が ELYZA なのをどうするかは残る）。結果を [#471 にコメント](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471#issuecomment-6784851206)した。既定モデルを gemma4:e4b にし、`LOCAL_LLM_REASONING_EFFORT` で思考を止められるようにする PR [#1193](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1193) も出した（11-11 に main 済み。llama.cpp では実測、Ollama では未確認）。他の環境での確認は Issue にして頼む形にした：Ollama での動作は [#1194](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1194)、x86・GPU なしの PC でレポート全体の時間とメモリは [#1195](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1195)。測定スクリプトを本体の `experiments/local_llm_bench/` に入れる PR [#1198](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1198)（11-11 に main 済み。CLI で段ごとの時間が 0 と記録される不具合の修正を含む）と、NPU を切り出した Issue [#1196](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1196) を出した。[#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471) の close には、[#1195](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1195) の結果からの推奨スペックの文書が残る。11-11：落ちていた CI を直した。[#1198](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1198) は docs に複製する README を `docs.yml` の監視パスに足し忘れ、[#1193](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1193) は `.env.example` に足した `LOCAL_LLM_REASONING_EFFORT` を setup スクリプトが書かず env 検査で落ちていた（空なら送らない任意設定なので検査の任意キーに追加）。どちらも CI green。同日、[#1192](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1192)・[#1193](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1193)・[#1198](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1198) を nishio の指示で main に入れた（[#1192](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1192) は [#1193](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1193) と README が衝突したので、既定モデルが gemma4:e4b になったことを反映して解消）。merge と行き違いになった [#1198](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1198) の CodeRabbit の指摘 2 件（`--n` が 0 以下を拒む、同じ件数を 2 回測ったときに前の出力を使い回さない）は、[#1200](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1200) で直した（11-14 に main 入り。同時に始めた計測どうしで名前が重なる指摘も直した）。11-14：katsushi2441 が [#1194](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1194)・[#1195](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1195) を 11-11 に検証済み（4 コア・GPU なしで 100 件約 38 分・400 件約 104 分、思考を止めないと待ち時間切れで作れない）。これを推奨スペックの文書にして PR [#1202](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1202)（`Closes #471`、11-24 に main 済み）。GPU の無い PC では compose の GPU 予約で起動しないので `compose.cpu.yaml` も足した。katsushi2441 の貢献は v5.0 の credits の [#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) に追記。11-24：[#1202](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1202) を nishio が merge（`c56eddcf`）し、[#471](https://github.com/digitaldemocracy2030/kouchou-ai/issues/471) が閉じた。検証依頼の [#1194](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1194)・[#1195](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1195) も同日、katsushi2441 へのお礼と結果の反映先をコメントして閉じた。次：GPU の無い PC で `compose.cpu.yaml` を重ねた起動の確認詳細は [[team-mirai-local-llm-quality-2026-11-10]]
- **旧形式のレポートの表示エラーを直した（2026-12-04、main 済み）**：`comment_num` が無い旧形式のレポートで、公開ビューアの画面全体が「API接続エラー」になっていた（[#1275](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1275)・[#1276](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1276)）。[#1277](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1277) で表示できるようにし、[#1279](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1279) で描画のエラーと接続のエラーを見分けるようにした。ブラウザ版に旧形式を読み込める経路があるかは未確認。[[pstack-trial-2026-12-03]]
- **依存関係のアラートと CI の対応（2026-11-07〜12-04、main 済み）**：Playwright の更新 [#1185](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1185) で main の CI の失敗を直した（代案の [#1184](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1184) は close）。アラートは [#1188](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1188)・[#1189](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1189)・[#1278](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1278)・[#1280](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1280) で塞いだ。間接的な依存は Dependabot が自動で上げられないので、手動の PR で上げる。[[security-maintenance]]
- **管理画面の API キーの扱いを決めた（2026-12-28）**：[#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197) は「Web の管理画面はサーバー経由の形を保ち、Windows 版は別の配布物として考える」で閉じた。[#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547) は 12-24、[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) は 12-29 に閉じた。[[admin-api-key-threat-model-2026-11-11]]
- **動いていない Issue の自動レビューを廃止し、散布図の平面の使い回しは CLI 専用に決めた（2026-12-28）**：[#464](https://github.com/digitaldemocracy2030/kouchou-ai/issues/464) は [#1353](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1353) で削除して閉じた。[#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) は管理画面には作らないことにして閉じた。[[issue-triage-2026-12-28]]
- **更新の止まった Issue を整理した（2026-11-02〜11-20、完了）**：古い順に見直して 30 件を閉じ、担当者の返事を待った分も 11-20 までに片付けた。棚卸しの決まり（Cold List）は [#1177](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1177) で `PROJECTS.md` に入った。[[stale-issue-disposition-2026-11-02]]
- **レポートの一覧と進捗を読む REST API・MCP（[#1253](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1253)）と、CLI で自由記述を分析する Skill（[#1251](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1251)）を足した（2026-11-25、main 済み）**：どちらも架空のデータで動作を確かめた。次は、運用時の調査に情報が足りるかを見る。[[server-admin-api-and-mcp-2026-11-25]] [[user-workflow-skills-proposal]]

## 相談の候補から外したもの

提案のうち、その後実装したもの。

- **公開サンプルで論点から原文をたどる検証（2026-11-25）**。公開ブラウザ版で抽出意見は読めたが原文を開けず、同じサンプルを本体で開くとスマホ幅でも公開時に原文を読めた。
  ブラウザ版の [PR #16](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/16) をマージし、公開サンプルの検索結果から原文を開けることをスマホ幅とデスクトップ幅で確認した。[[public-report-source-navigation-2026-11-25]]
- **サーバ版の管理 API と MCP（2026-11-25、設計案）**。既存 FastAPI の一覧・進捗を外部連携向けに整え、参照権限で「失敗した分析と止まった工程」を調べる。MCP では同じ操作を会話から使う。次は運用担当者に、障害確認と定期レポート作成のどちらが先に必要かを確かめる。[[server-admin-api-and-mcp-2026-11-25]]
- **広聴AIを使う人向けのSkill（2026-11-25、提案）**。自由記述CSVの準備から分析、元の意見をたどれる結果の報告までをCLIで試す案をまとめた。所見の作り方はサーバ版の既存レポートにも使える。次は短い依頼文で、事前検証から根拠の照合まで通るかを試す。[[user-workflow-skills-proposal]]

## 日ごとの記録

下書きに書き足してきた記録。「進行中」「未 merge」は、その日の時点の状態である。

- 2026-12-29: 本体と公式サイトの PR・Issue の状態を反映し、決着した論点を議題候補から報告の側へ移した。下の 11-24〜11-28 の項目で「進行中」「未 merge」「承認待ち」と書いた本体の PR は、その後 main 済み（輪郭を隠す案の [#1260](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1260) だけは採らずに close）。ブラウザ版の PR #2・#11・#12 も merge 済みで、#14 は close

- **11月28日の開発状況**。11-27 に4本（意見検索 #1270、輪郭の分割 #1271、PowerPoint #1268、切り直しと共有 #1267）が main 済み。残る5本は競合なし・承認待ち。研究会の運営者がワークショップ由来の Issue に回答し、#1203・#1207 は今の PR の形で足りる見込み。
  Dependabot の open alert が30件に増えていて、対応 Issue・PR はまだ無い。[[current-status-2026-11-28]]

- **11月26日の開発状況**。本体は前日に19本をマージ。残る8本はすべて承認待ちで、研究会からの意見検索（#1270）など4本は競合なし。輪郭の2案（#1260・#1271）はブラウザ版 #14 と併せて既定表示を判断する。
  ブラウザ版では初回ガイドと検索結果からの原文表示が入った。v5に向けて公開JSON仕様の告知と貢献者一覧が残る。[[current-status-2026-11-26]]

- **本体の散布図で輪郭を調整（2026-11-25、進行中 PR [#1271](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1271)、`codex/scatter-hull-clipping-prototype`）**。「全体」「詳細クラスタ」で、凸包の重なりに片側の切り抜き・直線分割・局所ボロノイを適用する。通常レポートで表示と切り替えを確認した。
  公開ビューアのビルド、Jest、E2E が通過。次は本体 PR のメンテナー承認と本人による CLA 同意、独立したブラウザ版の対応。[[scatter-cluster-contours-2026-11-25]]。[Issue #1259](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1259)

- **輪郭の残存部をボロノイで分ける試作（2026-11-25、ローカル `codex/scatter-hull-clipping-prototype` / `668d5fb0`）**。9,568 点の 2 例で直線分割後の 6 組・4 組がすべて解消。1 組で分割に使った点は最大 223 点。
  追加の輪郭計算はデスクトップで約 78〜101 ms、幅 390px・CPU 4 倍スロットリングで約 311〜424 ms。次はモバイル実機での負荷と輪郭の事前計算・再利用を確認する。[[scatter-cluster-contours-2026-11-25]]

- **凸包の解消箇所と残存箇所の拡大比較（2026-11-25、ローカル試作 `6c7039f3`）**。元の重なりを点線、試作で残った範囲を灰色で示し、同じ範囲と倍率で左右比較できる。
  9,568 点の 2 例で全 19 組を Chromium 確認。同梱例で残った 6 組はすべて、処理後も重なった部分の点を一本の直線で分けられなかった。[[scatter-cluster-contours-2026-11-25]]

- **凸包の重なりを切る試作（2026-11-25、ローカル `codex/scatter-hull-clipping-prototype` / `7ef9f80a`）**。9,568 点の同じ座標に対する 2 例で、重なる組が 12→6 と 7→4。
  輪郭生成と初回描画の合計の中央値はデスクトップで +7〜21 ms、幅 390px・CPU 4 倍スロットリングで +33〜67 ms。次は実機での負荷と、分けられない重なりの扱い。[[scatter-cluster-contours-2026-11-25]]

- 2026-11-25。舞鶴市の公開レポートで、公共交通の16件から運賃と増便を求める抽出意見を1件までたどり、Wikiの入口に操作例を載せた。次は初見の読者が要約から個別意見へ自力で進めるかを確かめる。[[maizuru-report-walkthrough-2026-11-25]]

- **凸包が重なる部分だけを切る案（2026-11-25、設計と試算）**。同梱 3 例の最上位で重複する 24 組のうち、片側を削れるのは 3 組、両方に点があり重なりの中を直線で分けられるのは 11 組。
  次は複数の切り抜き後に残る重複、点の包含、ブラウザの負荷を確認する。[[scatter-cluster-contours-2026-11-25]]

- **散布図の輪郭と過去の試作（2026-11-25、採用判断は保留）**。2025 年に凹包・半径による輪郭の試作と、共有境界を作るボロノイ案が出ていた。
  大量点でのモバイル負荷が論点。次は過去の計測条件を確認し、必要なら現行の凸包と幾何計算・描画の負荷を比較する。[[scatter-cluster-contours-2026-11-25]]

- **散布図の輪郭の再検討（2026-11-25、設計案）**。輪郭の初期非表示案を取り下げ、点の周囲に範囲を限ったボロノイ領域をクラスタごとに結合する案を整理した。
  くびれ・飛び地・混在を合成データで比較。次は距離上限と輪郭の読みやすさを公開レポートで確認する。[[scatter-cluster-contours-2026-11-25]]

- **散布図の輪郭の重なり（2026-11-25、進行中 [本体 PR #1260](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1260)・[ブラウザ版 PR #14](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/14)、両方とも `codex/issue-1259-hide-scatter-outlines`）**。[#1259](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1259) で、本体とブラウザ版の通常レポートに残る初期表示を見直した。
  両 PR とも輪郭を初期表示で隠し、既存の表示設定でオンにできる。Chromium で検証済み。次は両 PR のレビューと反映確認。[[slack-municipal-workshop-issues-2026-11-18]]

- **再現済みの不具合2件を修正（2026-11-25 11:50 JST 確認）**。[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) は旧設定辞書向けの回帰テスト2件が通り、`main` の `14ff24ce` に反映済み。
  [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) は `codex/polis-import` の `8b346f07` で、履歴から1人分を除いても234人を表示できた。CI通過後にドラフトに戻し、CLIで先に使い勝手を見る。[[umap-seed-history]] [[polis-export-input-2026-11-25]]

- **広聴AIの3つの使い方を図解（2026-11-25、Wiki更新）**。CLI版とサーバー版は同じ分析コアを使い、ブラウザ完結版はブラウザ内で分析する構成を、設定方法・保存先・利用場面とあわせて [[usage-modes]] に掲載。
  初めて試す人、複数人のチーム、研究実験という3つの場面から案内できる。
  [本体 PR #1269](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1269) は2026-11-25にmainへマージ済み。[公式「始め方の選び方」](https://digitaldemocracy2030.github.io/kouchou-ai/user-guide/choosing-how-to-start.html)で図の位置と原寸表示をPC・スマホ幅で確認した。

- **ブラウザ版の3機能をサーバ版に追加（2026-11-25、進行中 [親 Issue #1261](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1261)）**。PowerPoint [PR #1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268) `codex/server-report-pptx`、ポンチ絵 [PR #1266](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1266) `codex/server-report-ponchie`、再クラスタリングと賛否の探索 [PR #1267](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1267) `codex/server-report-explore` を提出した。
  Chrome でスライドから論点を開く操作、ダミー画像の取得、共有リンクで探索設定を復元する操作を確認。次は PR の確認と、資料作成者による利用観察。[[serverless-implementation-2026-11-24]]

- **サーバ版の分析結果を会議資料にする導線（2026-11-25、提案）**。公開 JSON から編集可能な PowerPoint を作り、スライドの論点と件数をレポートで確かめられるようにする。ポンチ絵は確認して表紙に使う。
  次は既存の読み込みと書き出しで公開レポート 1 件を試し、資料作成者がどこを修正し、根拠まで戻れたかを見る。[[serverless-implementation-2026-11-24]]

- **サーバレス版独自の機能（2026-11-25、調査済み）**。両版の main を比較し、ポンチ絵生成・PowerPoint 書き出し・対話的な再クラスタリング・賛否スペクトラム・ブラウザ内モデルを確認した。
  ポンチ絵は通常レポートと賛否スペクトラムで作成でき、通常レポートのサンプルで生成済みの画像を見られる。[[serverless-implementation-2026-11-24]]

- **階層の末端で元コメントを開けるようにした（2026-11-25、通常 PR [#1258](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1258) は 11-25 に main 済み）**。[#250](https://github.com/digitaldemocracy2030/kouchou-ai/issues/250) の原文表示を、階層図の詳細欄と階層リストに追加した。
  同じ原文を折りたたみで1か所ずつ読めることと、非公開・本文欠落の案内を確認した。11-25 に main へ merge。[[issue-56-original-comments-opt-in-2026-10-29]]

- **乱数シード省略時の互換性を修正（2026-11-25、進行中 [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) / `codex/issue-513-clustering-seed`）**。Pythonから既存の設定辞書を直接渡し、シード未指定でも階層クラスタリングと LLM 直接グルーピングの両方でクラスタCSVが得られることを確認した。
  修正 `b5bfbfd2` をPRに反映。analysis-core は998件成功、1件スキップ。次は修正後コミットのレビューと必須承認の確認。[[umap-seed-history]]

- **本体のオープンPR確認（2026-11-25、進行中）**。通常PR12本とドラフト1本（[#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252)）。全件でCIの失敗・実行中はなく、承認待ち。
  次は [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) と [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) の再現済み不具合、[#1257](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1257) と既存PRのモバイルE2E修正の重複を確認する。[[open-pr-status-2026-11-25]]

- **乱数シード指定の独立レビュー（2026-11-25、進行中 [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) / `codex/issue-513-clustering-seed`）**。Pythonから辞書を直接渡す既存の呼び出しで、シード未指定のまま現行mainは成功し、PR版は設定エラーで停止した。
  次はシード省略時に従来通り実行できるようにし、直接呼び出す経路の回帰テストを追加する。[[umap-seed-history]]

- **濃い意見ビューに背景点を追加（2026-11-25、通常 PR [#1256](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1256) は 11-25 に main 済み）**。[#638](https://github.com/digitaldemocracy2030/kouchou-ai/issues/638) に対応し、濃いグループ外の点を薄い灰色にし、グループ名を図の下の凡例に表示した。
  Chromium で色付き3点・灰色9点と、凡例と描画が重ならないことを確認。次はレビュー。[[issue-backlog-audit-2026-10-28]]

- **ブラウザ版の初回ガイドと閲覧導線（2026-11-25、main 反映済みの [PR #13](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/13)）**。設定なしでサンプルを見る入口と自分のCSVを分析する入口を示し、結果ではタイトルと問いを先に置いた。
  初回設定には、手持ちのキーを使う場合、新しく用意する場合、キーなしで試す場合の選び方を表示した。Claude・OpenAI・Gemini NanoでCSV選択までの遷移を模擬応答で確認した。次は初見の利用者の操作を確認する。[[serverless-onboarding-2026-11-25]]
  次の初回導線の設計に使う判断は [[serverless-product-direction-2026-09-08]] に整理した。

- **CLIでクラスタリングの乱数シードを指定（2026-11-25、通常 PR [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) は 11-25 に main 済み）**。[#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513) を受け、保存済みの埋め込みから座標とクラスタを比較する際にシードを選べるようにした。
  同じ30件とシードで出力 CSV が一致し、設定が実行記録に残ることを確認。次は PR の確認。[[umap-seed-history]]

- **解析結果を既存サービスに埋め込むガイド（2026-11-25）**。公開用 JSON から静的ビューアを組み立て、iframe 内で階層リストとツリーマップを切り替えた。同じ JSON でカタログの階層リストも表示できた。
  図ごとの入力条件を記載。次は組み込み先でページ全体と個別の図のどちらが必要かを確認する。[[embedding-public-results]]

- **狭い画面での散布図を修正（2026-11-25、進行中のドラフト PR [#1252](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1252)）**。[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121) で提案されたラベルの初期非表示を幅600px以下に適用し、通常の散布図の高さを横幅に合わせた。
  幅390pxのChromiumで356×500pxから356×356pxになることと、ラベルの選択が全画面にも引き継がれることを確認。次は PR の確認。[[issue-backlog-audit-2026-10-28]]

- **可視化プラグインの契約（2026-11-25、[#1250](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1250)・[#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249) は 11-25 に main 済み）**。ID 衝突を拒否し、レポートが許可した利用可能なビューだけを選ぶ規則を Lean と TypeScript の 480 件で確認。基盤 CI が通過。ローカル統合枝で階層図・対立軸・任意ビューの共存と対立軸の修正を確認した。次は基盤を先に取り込み、個別 PR へ反映する。[[optional-visualization-plugins-2026-11-25]]
  [#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249) に採点内訳と選択維持の修正、[#1244](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1244) に表示レイアウトの調整を反映した。統合枝で6種類の切替、絞り込み0件、旧レポート・欠損データを Chrome で確認。[[optional-visualization-plugins-2026-11-25]]

- **マンダラートと付箋のWeb可視化（2026-11-25、ローカル試作 `codex/optional-report-views` / `47bb3ba2`）**。管理画面で有効にした表示を読者が選び、既存レポートの木や座標から意見を読む。PC幅・スマートフォン幅のChromeで切替を確認。次は実利用での読みやすさを確かめる。[[optional-visualization-plugins-2026-11-25]]
  12-24 に [試作ブランチ](https://github.com/digitaldemocracy2030/kouchou-ai/tree/codex/optional-report-views) を共有し、再現手順を確認できるようにした。次は本体の共通表示一覧に合わせて取り込むかを判断する。[[optional-visualization-plugins-2026-11-25]]

- **Polisの参加者散布図（2026-11-25、進行中 [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) / `codex/polis-import`）**。公式データ234人で日付変更と個人の軌跡を確認し、画面例を利用ガイドに追加してPRを出した。通常CSVのE2Eを修正し、`f51e51c8` のGitHub Actionsは全5件成功。次はレビューと大規模会話での動作確認。[[polis-export-input-2026-11-25]]

- **Polis散布図の参加者欠落（2026-11-25、ドラフト [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) / `codex/polis-import`、`8b346f07`）**。最新票が一致しない場合は参加者別CSVで散布図を表示し、日付と軌跡を表示するための案内を出す。
  Chromiumで合成データの2人と公式データ234人の日付変更・軌跡を確認。管理画面のテスト290件が通過。修正後のCIは成功。[[polis-export-input-2026-11-25]]

- **Polis散布図をCLIで先行試作（2026-11-25、ローカル `codex/polis-cli` / `52a8f95d`）**。サーバ版の [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) はドラフトに戻し、手元でCSVを試すために単体HTMLを生成する。
  公式データ234人の日付変更・軌跡と、欠落ケースの2人表示を確認した。次は複数の会話で使い、管理画面で必要な機能を決める。[[polis-export-input-2026-11-25]]

- **Polisの参加者地図（2026-11-25、CLI先行の探索、サーバ版 [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248) はドラフト）**。公開2会話の平均補完UMAPでは、図で近い10人との組の14%・20%に共通回答が1件もなかった。
  手元に全員の名簿と共通票の内訳を読める比較画面を用意した。次は近い2人の賛否を実際に読み、パスの扱いと位置を保留する条件を検討する。[[polis-participant-map-design-2026-11-25]]

- **Polisの参加者地図で論点別の賛否を表示（2026-11-25、ローカルの比較図）**。シアトルの165人を同じ位置に並べ、最低賃金をめぐる2件のコメントへの票を表示した。
  時給15ドルの経済効果に賛成した63人のうち、20ドル案へは賛成14人、反対22人。CLIで試す表示案として記録。[[polis-participant-map-design-2026-11-25]]

- **推論モデルによるボトムアップのグループ編成（2026-11-25、実装・実機確認済み、`codex/kj-bottom-up`）**。CLIで一次判定を軽く行い、一定の大きさに達した束だけを強い推論で読み直す。架空の3枚で一次判定3回、再検討1回を確認。次は公開題材で表札と束の質を比べる。[[kj-method-broadlistening-framing-2026-05-25]]

- **広聴AIへのKJ法の取り入れ方（2026-11-25、試作案）**。既定の命名にKJ法の指示があることを確認した。既存の分析結果から原文つきカードを組み替え、表札と次の聞き取りの問いを立てる別ツールを提案。次は同じ題材で既存レポートと読み比べる。[[kj-method-broadlistening-framing-2026-05-25]]

- **Polisエクスポートの取り込み（2026-11-25、調査済み）**。`comments.csv` は本体の管理画面・CLIとブラウザ版で既存のCSV入力を使える。同梱342件で入力を確認した。投票履歴や参加者グループの専用連携はない。[[polis-export-input-2026-11-25]]

- **DivCon の Web 可視化プラグイン（2026-11-25、PR 提出済み）**。[本体 PR #1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249) で、既存クラスタから事前計算した対立軸へ進む表示を提案した。通常のレポート API で確認した 4 クラスタ・12 軸と、データの添付手順を PR に記載。次は CI と採用判断。[[divcon-view-user-stories]]

- 2026-11-25（公開JSONの共通テスト、進行中）: Python本体の公開JSONをブラウザ版で再クラスタリングして書き出し、出典・入力件数・意見属性の保持を4ケースで検査する [ブラウザ版 #12](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/12) を作成した。
  現行mainと進行中の出典PR 2本を組み合わせた構成で追加ケースが通過し、#12 の共通契約CIとブラウザ版ビルドも通過した。[[component-boundary-retrospective-2026-11-25]]

- 2026-11-25（大リファクタリングの振り返り）: 抽出・埋め込みの再利用で分析手法を比較でき、公開JSONを Python とブラウザ版で扱えるようになった。
  次に明文化する候補は、実際に受け渡す結果の出典・件数・属性と、再利用する工程の再計算条件。[[component-boundary-retrospective-2026-11-25]]

- **DivCon の対立軸発見（2026-11-25、調査済み）**。話題ごとに最大 500 件を LLM に渡して候補軸を生成し、その後に全件を採点する。少数側がサンプルから落ちたときの軸の見落としが、検証する際の論点。[[divcon-view-user-stories]]

- **多対多出典の旧数値ID修正（2026-11-25、進行中）**。[本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) で整数表記と指数表記の違いをLean仕様に保持し、[org版 #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) で生JSONの共通差分検査を追加した。次は本体承認とマージ。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **多対多出典の再レビュー（2026-11-25、進行中）**。[本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) で、旧IDの `1e16` をLeanだけが受理する差を再現。整数リテラルは桁を保ち、小数・指数表記に安全整数の条件を適用するよう、Leanの入力と差分テストを見直す。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **多対多出典のv2と互換修正（2026-11-25、進行中）**。[本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) と [org版 #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) でv2出力・旧v1読込を実装し、`7.0` などをLean・Python・TS共通の差分テストで確認した。次は本体の承認と、本体→org版の順の反映。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **多対多の出典契約のマージ前確認（2026-11-25、進行中）**。本体 [#1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) はCI成功・承認待ち。旧v1の数値IDを文字列に変える際の版更新と、旧JSONの `7.0` をLeanだけが拒否する差を確認した。org版 [#11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) と合わせて互換テストを見直す。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **意見と元コメントの多対多契約（2026-11-25、進行中）**。本体 [#1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246)、org版 [#11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11)、ともに `codex/opinion-sources-contract`。代表IDと複数参照を公開JSONに保持し、同じLean仕様でPythonとTSを照合する。
  次は本体、org版の順にCI・レビューを確認。どの意見を束ねるか、複数出典の属性表示やクラスタ件数は [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) に残る。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **意見と元コメントの多対多契約（2026-11-25、設計案）**: [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) の出典の関係と束ね方を分け、件数・公開範囲・旧形式をLeanで先に定義し、PythonとTSをそれぞれ照合する案に整理した。[[issue-1156-opinion-comment-contract-2026-11-25]]

- **本体ドキュメントからorgのブラウザ版への案内（2026-11-25、PR作成済み）**: 利用者向け3ページと開発者向け1ページのリンクを更新し、共有するレポートの性質は両実装の共通テストで確かめると記載した。
  本体 [PR #1245](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1245) は未merge。リンク先と生成HTML、厳格ビルドを確認。[[serverless-integration-options-2026-11-24]]

- 2026-11-24（4件を並行対応、進行中）: SNS 抽出例 [#1241](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1241)、管理画面の Spreadsheet と AI 設定の E2E [#1242](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1242)、入力属性の上書き防止 [#1243](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1243)、階層図の密度フィルタ [#1244](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1244) を PR 化した。
  管理画面では新しい E2E で見つかった属性列ラベルの不具合も修正した。階層図は既定オフで、図と説明の件数の一致をブラウザで確認した。4本とも CI 通過済みで、必須レビュー待ち。[[issue-resolution-candidates-2026-11-24]]

- **serverlessの本文・属性・入力件数の修正（2026-11-24、merge済み）**: JSONパーサの本文改変 [#5](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/5)、公開JSON再分析の属性・件数喪失 [#6](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/6)、CSV原文・クラスタ数検証・Gemini実行表示・件数の区別 [#7〜#10](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pulls?q=is%3Apr+is%3Amerged) を修正し、6本ともCI通過後にmainへ反映した（`7a9c921`）。
  事前検証した統合版とmainの内容が一致。Vitest 275件・共通テスト・ビルドに加え、ChromeでCSV→公開JSON、公開JSON→再クラスタリング→公開JSONを確認済み。[[serverless-remaining-divergences-2026-11-24]]

- 2026-11-24（残りの Issue を調査）: [#1186](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1186) の再集計は解決済み。入力属性が生成スコア・利用者定義ラベルで上書きされる残件を合成データで再現した。[#1225](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1225) と共通の入力検証で進められる。
  次に着手できる候補は SNS の抽出プロンプト例、階層図の密度フィルタ、管理画面の Spreadsheet と AI 設定の E2E。[[issue-resolution-candidates-2026-11-24]]。

- 2026-11-24（既存 PR 7 本が main に反映）: Lean で見つけた不具合の修正 [#1227](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1227)〜[#1230](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1230)、テスト拡充 [#1231](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1231)・[#1233](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1233)、公開後の見直しを説明する docs [#1234](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1234) がマージ済み。
  古い集計履歴・CSV のグループ ID・テストファイルの競合を手当てし、更新後の CI を確認した。最終 `main` と同じコードで analysis-core 980 件成功、1 件スキップ。[[lean-verification-trial-2026-11-24]]、[[civic-ai-6pack-docs-mapping-2026-11-24]]。

- **serverlessの共通テストを変異で検証（2026-11-24）**: PythonとTSの各14変異中12件を共通テストが検出。上位クラスタの1群化は両側の単体テストで検出したが、公開属性表の参照切れはブラウザ版の全248単体テストを通過した。
  属性表が実在する意見を参照する検査をorg [PR #4](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/4) で追加し、CI通過後にmainへ反映（`870cb9c`）。通常テストは通り、同じ参照切れ変異は両方で失敗した。[[serverless-shared-contract-mutations-2026-11-24]]

- 2026-11-24（Issue 修正 4 件が main に反映）: CLI の HTML 出力設定、Copilot のガイド索引、管理画面の課金案内、閲覧画面・共有画像の階層別件数を CI 通過後にマージした。[#954](https://github.com/digitaldemocracy2030/kouchou-ai/issues/954)、[#445](https://github.com/digitaldemocracy2030/kouchou-ai/issues/445)、[#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292)、[#213](https://github.com/digitaldemocracy2030/kouchou-ai/issues/213) はすべて完了。
  公開 JSON の告知 [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178) は v5.0 の M5 で追跡中。[[issue-resolution-candidates-2026-11-24]]

- **serverlessの共通契約テスト（2026-11-24、merge済み）**: 期待値JSONと不一致テストを、同じ生成入力でPythonとTSの木・参照・件数・属性・公開設定を検査するテストに置換した。ローカル検証とPRのCIが通過し、org [PR #3](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/3) をmainへ反映（`d060677`）。
  公開JSON再分析における属性・件数の保持は別件。[[serverless-remaining-divergences-2026-11-24]]

- 2026-11-24（Issue 修正、PR 作成済み・レビュー待ち）: CLI の出典リンクと HTML タイトル [#1237](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1237)、Copilot のガイド索引 [#1235](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1235)、管理画面からの API 課金案内 [#1236](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1236)、閲覧画面・共有画像の階層別グループ数 [#1238](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1238) を実装・ローカル検証した。
  次は CI・レビュー。公開 JSON の告知は [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178) を M5 に紐づけ、Issue にリリースノート案を追記した。[[issue-resolution-candidates-2026-11-24]]

- 2026-11-24（serverlessの残る差10項目）: [[serverless-remaining-divergences-2026-11-24]]より、番号や寛容な応答受理は維持し、本文・属性を壊す問題を先に直す案に整理した。今回は調査のみ。
  正常JSONの本文中のthinkタグやバッククォートが消える例、JSON再分析で年代が消え、数値スコアが初出の文字列値に揃い、コメント数が5→0になる例を再現。前回の検証範囲外だった受け渡し後の経路。
  次はパーサの本文保持と、公開JSONの属性・件数・来歴の保持。原文保存・分母の表示・実行方法の表示・指定値の扱いはその後に整理する。

- 2026-11-24（未解決 Issue の調査）: 未解決 70 件と進行中 PR 7 本から候補を絞り、CLI の HTML 出力設定 [#954](https://github.com/digitaldemocracy2030/kouchou-ai/issues/954) の不具合を両分析モードで再現。課金案内 [#292](https://github.com/digitaldemocracy2030/kouchou-ai/issues/292) の残りは管理画面からのリンク 2 か所。
  次は [#954](https://github.com/digitaldemocracy2030/kouchou-ai/issues/954) の設定と HTML 出力をつなぐ修正か、小さい差分で進められる Copilot の索引 [#445](https://github.com/digitaldemocracy2030/kouchou-ai/issues/445)。詳細は [[issue-resolution-candidates-2026-11-24]]。

- 2026-11-24（serverless main反映）: org [PR #2](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/2) は、nishioの承認と最終CI全成功を確認してsquash merge済み（`2341235`）。回答対応・ward2・失敗復帰・元コメントの既定OFFと公開JSON/HTMLがmainに入った。
  main反映後のCIも成功。上のPR #2進行中・ward修正判断待ちは更新前の記録。残る差10項目と実LLM品質、本体docsの入口の扱いは別に見る（[[serverless-implementation-2026-11-24]]）。

- 2026-11-24 21:25: [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の項を照合し、fork の PR #1 merge・Pages 公開・PR #2（進行中）を反映

- 2026-11-24（serverless修正・進行中）: org [PR #2](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/2)（`codex/serverless-correctness-and-public-output`）で、回答単位の意見・属性保持、ward2、失敗からの復帰、元コメントの既定OFFと公開用JSON/HTMLを実装した。未merge。
  通常成功292件・既知不一致10件、lint・build・ブラウザ確認成功。旧前処理ファイルも元のベクトルを使って回答との対応を復元する。
  GitHub CIのlint・test・buildと本体からの期待値再生成も成功。次はPRの確認。クラスタ番号・空白処理等の差10項目と実LLM品質は別に残す。詳細は [[serverless-implementation-2026-11-24]]。

- 2026-11-24（serverless実装調査）: [[serverless-implementation-2026-11-24]]より、独立したTypeScript実装の通常分析・再クラスタリング・賛否スペクトラムを整理。今回は調査のみでコード変更なし。
  org PR #1はmain `d15fb57e`にmerge済み（上の未merge表記は当時の記録）。通常成功253件・既知不一致22件、lint・build成功。固定重心7ケースはward2で7件一致したが、分析全体の一致は未検証。
  次は元コメントの配布条件、同文の別回答の属性保持、失敗結果のキャッシュを揃える案。偽APIで通常版の失敗ラベルと賛否スペクトラムの失敗回答のキャッシュ残留も再現した。

- 2026-11-24: [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の項に、org への fork と適合性テスト（fork の PR #1）を追記

- 2026-11-24: [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の項に、ブラウザ版の取り込み方の検討（[[serverless-integration-options-2026-11-24]]）を追記

- 2026-11-11: 散布図が描いていない軸の可視化 5 つを個人 repo で作った項を「そのまま読む用」に追加

- 2026-11-11: 同じ項を、4 つの公開と nishio の判断（merge された提案は見送り、契約の提案はしない）に更新

- 2026-11-10: 対立軸ビューのユーザストーリー案へのリンクを追記

- 2026-11-08: 個人 repo の賛否スライダーの項に、2 つを作ってみた AI の見立てを追記

- 2026-11-08: センチメント次元の付与を個人 repo のカタログで試した項を「そのまま読む用」に追加

- 2026-11-08: DivCon を個人 repo のカタログで試した項を「そのまま読む用」に追加

- 2026-11-08: [#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の項に、方向性は nishio が了承済みで tokoroten のアクション待ちであることを追記

- 2026-11-08: [#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)（`3d7a8f9a`）と [#1189](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1189)（`ddd0bacd`）を nishio の承認で順に admin merge（squash）したことを、結果 JSON の層分離の項と Dependabot の項に追記

- 2026-11-08: [#1184](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1184)（ランナー固定の一時策）を nishio の判断で close したことを Playwright の項に追記

- 2026-11-07（照合）: GitHub の live state と照合し、[#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165) の「指摘 5 件が未対応」と open PR 8 本の項に 11-07 の状態（軽い 3 件は修正済み、重い 2 件は [#1186](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1186)、open PR 12 本）を書き足した。議題候補に、main の CI が 10-31 から Playwright の件で赤いこと（[#1184](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1184) / [#1185](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1185)）と、Dependabot の open alert が 2 件になったことを足した。「そのまま読む用」の最終更新日を 11-07 にし、情報鮮度に今回は議事録・Slack を読み直していないことを書いた

- 2026-11-07（査読を受けて訂正）: open PR の数え方を直した（11-02 の観測時点で 10 本、11-07 は 12 本）。[#1176](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1176) には CodeRabbit の未解決の Major 指摘が残っていて「反映済み」は [#1177](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1177) だけ。Playwright の件は main の取り込みと関係なく、[#1183](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1183) は初回から落ちていた。スプリント第 1 群の項に [#1162](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1162) / [#1164](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1164) の 11-07 の状態を、[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128) の項に [#1181](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1181) を、Dependabot の項に自動 PR が出せない（`security_update_not_possible`）ことを書き足した

- 2026-11-07: 議題候補の可視化の項に、個人 repo のカタログで試してから昇格を判断する方針を追記

- 2026-11-07: [#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166) の merge（`7253efcc`）を反映し、[#1167](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1167) の撮り直しと [#60](https://github.com/digitaldemocracy2030/kouchou-ai/issues/60) の着手可を「次」に

- 2026-11-07: 「analysis-core の次の版を PyPI に出すか」の前提にある「main の version 表記も 0.1.3 のまま」は古い。保存済み main は 2026-10-26 に 0.2.0、2026-10-29 に 0.3.0 へ版上げされ、`analysis-core-v0.3.0` タグも存在する。次の議題を決める際はこの版上げを踏まえる。PyPI の公開成功・現在の最新版は今回のローカル証跡だけでは確認していない（根拠: kouchou-ai commits `b180c145b`（[#1146](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1146)）/ `085366779`（[#1172](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1172)）、後者の `packages/analysis-core/pyproject.toml`:3）。

- 2026-11-07: 「第3弾レビューの続き」の43本が未 merge という記述は2026-10-23時点の観測。保存済み main 履歴では [#1062](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1062)〜[#1104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1104) の全43本が2026-10-24に反映済みであり、次回報告では完了分として扱う（根拠: kouchou-ai `upstream/main@085366779` の各PRのcommit、[#1062](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1062)=`9f30809b0`〜[#1104](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1104)=`a0e7f1621`；[[code-review-r3-continuation-2026-10-23]]:125 の2026-11-07 Updates）。

- 2026-11-03（2 周目）: 指定カテゴリ分類の項の「[#679](https://github.com/digitaldemocracy2030/kouchou-ai/issues/679) を統合候補」を 11-02 の close（completed、残件は [#997](https://github.com/digitaldemocracy2030/kouchou-ai/issues/997)）に直し、10-28 棚卸しの項に close 候補 4 件のその後（3 件 close、[#809](https://github.com/digitaldemocracy2030/kouchou-ai/issues/809) は assignee 確認中）を 1 行足した

- 2026-11-03: GitHub の live state と照合し、11-02 の棚卸しで close 済みの [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56)・[#1128](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1128)・[#507](https://github.com/digitaldemocracy2030/kouchou-ai/issues/507)・[#518](https://github.com/digitaldemocracy2030/kouchou-ai/issues/518)・[#323](https://github.com/digitaldemocracy2030/kouchou-ai/issues/323)・[#374](https://github.com/digitaldemocracy2030/kouchou-ai/issues/374) を「open のまま」「close するか」の記述と議題候補から外した。情報鮮度を 11-02 の議事録再取得・Slack 同期に合わせた

- 2026-11-02: open PR 8 本の live 状態（[[open-pr-status-2026-11-02]]）を反映。[#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165) の CodeRabbit 指摘 5 件が未対応な点と [#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162) の衝突を追記し、議題候補に merge と [#1165](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1165) の扱いを追加

- 2026-10-29: スプリント第 1 群の PR 4 本（[#1161](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1161)〜[#1164](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1164)）を「そのまま読む用」に追加

- 2026-10-29: [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) の PR [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) を「そのまま読む用」に追加し、議題候補の [#56](https://github.com/digitaldemocracy2030/kouchou-ai/issues/56) を merge / close 判断に書き換え

- 2026-10-29: [#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155) の merge を反映（「そのまま読む用」を merge 済みに、議題候補は close 判断と返信だけに、[#1166](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1166) の rebase 要を追記）

- 2026-10-28: open Issue 全件棚卸し（89 件）の結果とスプリント提案を追加。議題候補の「open Issue の整理提案」を 10-28 の判定に置き換え、散布図ラベル a/b は決着として更新

- 2026-10-28: 議題候補に 2026-10 の振り返りと残った 2 論点（可視化 2 つ、tokoroten の 2 手法）を追加

- 2026-10-21: 完了済みの PyPI 訂正（Issue [#979](https://github.com/digitaldemocracy2030/kouchou-ai/issues/979)）を議題候補から外し（記録は [[meeting-report-2026-10-18]] にある）、「そのまま読む用」の日付と注記を中身に合わせた

- 2026-10-18: 2026-10-12〜10-17 の堆積を [[meeting-report-2026-10-18]] へ退避し、進行中・判断待ちだけに整理
