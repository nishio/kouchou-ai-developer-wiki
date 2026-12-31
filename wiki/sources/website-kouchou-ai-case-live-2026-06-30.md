---
title: "DD2030 website の広聴AI活用事例ページ現状 2026-06-30"
type: source
summary: "DD2030 website の活用事例ページと、website 全体の Issue の状態。事例は `src/_data/kouchouCases.yml`・`idobataCases.yml` に日英で足す（2026-12-25 に刷新）。本文は 2026-06-30 時点で、その後は Updates にある"
last_checked: 2026-06-30
coverage: "2026-06-30 18:37 JST に digitaldemocracy2030/website の GitHub issue / PR と work/website/main@2d28aad を再確認。コード変更は行っていない"
sources:
  - https://github.com/digitaldemocracy2030/website
  - https://github.com/digitaldemocracy2030/website/issues/208
  - https://github.com/digitaldemocracy2030/website/issues/216
  - https://github.com/digitaldemocracy2030/website/issues/125
  - https://github.com/digitaldemocracy2030/website/issues/123
  - https://github.com/digitaldemocracy2030/website/issues/126
  - https://github.com/digitaldemocracy2030/website/issues/40
  - https://github.com/digitaldemocracy2030/website/issues/135
  - public-case-page-skeleton-2026-06-30.md
  - public-tool-catalog-draft-2026-06-30.md
  - github-issues-564-696-542-trust-layer-live-2026-06-30.md
---

## Freshness

2026-06-30 17:59 JST に `digitaldemocracy2030/website` を `work/website/` へ clone し、`main@2d28aad` を確認した。18:37 JST に re-pull しても `main@2d28aad` のままで、open PR は [#217](https://github.com/digitaldemocracy2030/website/pull/217) `Add English landing page` と [#211](https://github.com/digitaldemocracy2030/website/pull/211) `Week51 Summary Update` の 2 本、広聴AI case page そのものを触る open PR は見当たらなかった。GitHub への comment / assign / close は行っていない。

open issue では、[#208](https://github.com/digitaldemocracy2030/website/issues/208) `広聴AIの利用事例を更新する`、[#216](https://github.com/digitaldemocracy2030/website/issues/216) `Slackに投稿された事例をもとにウェブサイト更新PRを作成する`、[#125](https://github.com/digitaldemocracy2030/website/issues/125) `[活用事例]リンク追加/UI改善`、[#123](https://github.com/digitaldemocracy2030/website/issues/123) `プロダクト別の事例ページから、プロダクト横断のニュース一覧に変える` が [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の外部正本候補に直接関係する。

## Current Website Shape

website repo には、product 別の case page がある。

- `src/kouchou-ai/case.vto`
- `src/idobata/case.vto`
- `src/polimoney/case.vto`

`src/kouchou-ai/index.vto` は `活用事例を見る` ボタンで `./case` へ遷移する。したがって、現行 website の外部公開面では `dd2030.org/kouchou-ai/case` が広聴AI活用事例の自然な置き場である。[[public-case-page-skeleton-2026-06-30]]より

ただし、`src/kouchou-ai/case.vto` は structured data や Markdown list ではなく VTO への直書きで、2026-06-30 時点では次の 3 件だけが載っている。

| page item | current state | implication |
|---|---|---|
| 選挙報道 | 説明文のみ。リンクなし | TTTC / AI analysis / media case なのか、広聴AI confirmed case なのかが読者に分かりにくい |
| 東京都の長期戦略「2050東京戦略（案）」 | 説明文のみ。リンクなし | [#125](https://github.com/digitaldemocracy2030/website/issues/125) でも「広聴AIの活用事例ではないかも？」という分類不安が出ている |
| 宇多津町のブロードリスニング | official page へのリンクあり | 自治体公式 source strength が強い case として first slice 候補にしやすい |

## Related Website Issues

### [#208](https://github.com/digitaldemocracy2030/website/issues/208) 広聴AIの利用事例を更新する

[#208](https://github.com/digitaldemocracy2030/website/issues/208) は、ブロードリスニング本の公開事例一覧を website に掲載できるとよさそう、という issue。コメントでは、最終的には `src/kouchou-ai/case.vto` を更新することになるが、まずは Web 検索で見つかる広聴AI / ブロードリスニング事例を整理するだけでもよい、という進め方が示されている。

この issue は、[[broad-listening-book-public-case-appendix-2026-06-30]] と [[public-web-broadlistening-japan-use-cases-2026-06-30]] の成果を website に移す自然な受け口である。ただし、book appendix には広聴AI以外も含まれるため、精査が必要と明示されている。

### [#216](https://github.com/digitaldemocracy2030/website/issues/216) Slackに投稿された事例をもとにウェブサイト更新PRを作成する

[#216](https://github.com/digitaldemocracy2030/website/issues/216) は、Slack `#1_事例紹介_全体` などに流れる広聴AI・いどばた等の活用事例投稿をもとに、AI が website の適切な反映先を提案し、PR を作る workflow の issue。反映先候補として、広聴AI / いどばた / Polimoney / topics などを AI が提案し、人間が確認してから merge する想定である。

これは [[slack-case-introduction-channel-2026-03-04]] の `lead intake` 方針と一致する。Slack 投稿をそのまま public case list に入れるのではなく、candidate として拾い、公開可能 source、tool lineage、掲載先を人間が確認する workflow が必要である。

### [#125](https://github.com/digitaldemocracy2030/website/issues/125) 活用事例リンク追加 / UI改善

[#125](https://github.com/digitaldemocracy2030/website/issues/125) には、選挙報道や東京都 2050 戦略案が「広聴AIの活用事例ではないかも？」という注記つきで候補に挙がっている。これは、現行 `case.vto` へ候補を直接追加すると、広聴AI confirmed case、TTTC lineage、広義 broad listening、media / adjacent case が混ざりやすいことを示す。

[#125](https://github.com/digitaldemocracy2030/website/issues/125) のコメントにはチームみらい関連の hosted viewer URL も候補として出ているが、公開 wiki では実環境 URL を転記しない。website へ載せる場合も、その URL 自体ではなく、canonical な public artifact、発行主体、source strength、tool lineage を確認してから扱う必要がある。

このため、[[public-tool-catalog-draft-2026-06-30]] の `tool_lineage` 分類は、単なる内部整理ではなく website issue [#125](https://github.com/digitaldemocracy2030/website/issues/125) の分類不安に対する直接の guardrail になる。

### [#123](https://github.com/digitaldemocracy2030/website/issues/123) プロダクト別の事例ページから横断ニュース一覧へ

[#123](https://github.com/digitaldemocracy2030/website/issues/123) は、プロダクト別 case page だけでなく、事例、ニュース、リリース情報、ユーザーインタビューなどをタグ付けし、プロダクト別にも絞れる横断的な一覧へ変える案である。コメントでは CMS を入れて、非エンジニアや SNS 担当者が更新・管理できるとよい、という方向も出ている。

したがって、短期 first slice は `src/kouchou-ai/case.vto` 更新でよいが、長期 canonical は product-specific case page に固定されていない。[#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の正本を website に置く場合でも、将来は `case.vto` 直書きから tagged content / CMS / cross-product activity list へ移る可能性を残す。

### [#126](https://github.com/digitaldemocracy2030/website/issues/126) / [#40](https://github.com/digitaldemocracy2030/website/issues/40) / [#135](https://github.com/digitaldemocracy2030/website/issues/135)

[#126](https://github.com/digitaldemocracy2030/website/issues/126) は、各 product detail page から活用事例ページに飛べるようにする issue で、closed。現行 `src/kouchou-ai/index.vto` には case へのボタンがあるので、導線自体は存在する。

[#40](https://github.com/digitaldemocracy2030/website/issues/40) は、活用事例ページを Markdown 管理できるようにする案だったが closed。したがって 2026-06-30 時点で case page は Markdown 管理へ移っていない。

[#135](https://github.com/digitaldemocracy2030/website/issues/135) は、広聴AI技術解説への動線を website に貼りたい open issue。これは tool catalog / [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) case page と近いが、公開事例そのものではなく技術解説導線である。

## Implications

- DD2030 website は [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の外部正本として自然だが、現状は `case.vto` 直書きであり、事例 schema / source strength / tool lineage を持つ構造にはなっていない。
- [#208](https://github.com/digitaldemocracy2030/website/issues/208) と [#216](https://github.com/digitaldemocracy2030/website/issues/216) は、developer wiki で整理した public case candidates を website PR へ移す受け皿になる。
- [#125](https://github.com/digitaldemocracy2030/website/issues/125) の分類不安を踏まえると、website へ追加する前に `kouchou-ai confirmed`、`TTTC lineage`、`broad listening adjacent`、`idobata / dialogue`、`enterprise / VOC`、`candidate` を分ける必要がある。
- GitHub issue や Slack に貼られた hosted viewer URL は、そのまま website の公開実績リンクにしない。canonical public source と掲載許諾が確認できるまで candidate として扱う。
- [#123](https://github.com/digitaldemocracy2030/website/issues/123) が open のため、長期的な canonical は product-specific page ではなく、tagged / cross-product case-news list になる可能性がある。短期 PR と長期情報設計を混ぜない方がよい。

## Open Questions

- [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の first slice は website repo [#208](https://github.com/digitaldemocracy2030/website/issues/208) / [#216](https://github.com/digitaldemocracy2030/website/issues/216) / [#125](https://github.com/digitaldemocracy2030/website/issues/125) のどれに接続して進めるべきか。
- `tool_lineage` / `source_strength` は website の visible field にするか、PR 作成前の internal checklist に留めるか。
- [#123](https://github.com/digitaldemocracy2030/website/issues/123) の横断 news / case list を待つか、まず `src/kouchou-ai/case.vto` へ verified cases と reading guide を足すか。
- website に載せる reading guide / trust layer は、kouchou-ai docs / public-viewer の文言とどこを canonical にするか。

## Updates

- 2026-12-29: いどばたのページの案内 [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239) は、いどばた v2.0.0（2026-12-25）に合わせて直し、2026-12-28 に merge した。[#236](https://github.com/digitaldemocracy2030/website/issues/236) も同じ日に閉じた。残る確認は、「いどばた2027」の意見募集（2026-12-31 まで）の結果と書き方が食い違わないかで、必要なら別の PR で直す。
- 2026-12-25: 残した open Issue の見立て。
  - [#117](https://github.com/digitaldemocracy2030/website/issues/117)（プライバシーポリシーと利用規約）: 優先度が最も高い。ページは「準備中です」のまま。担当者は付いている。文面は人が決める。
  - [#199](https://github.com/digitaldemocracy2030/website/issues/199)（Google Analytics）: プライバシーポリシーが先に要るので、[#117](https://github.com/digitaldemocracy2030/website/issues/117) を待つ。
  - [#220](https://github.com/digitaldemocracy2030/website/issues/220)（SECURITY.md）: 文書は AI でも書けるが、website では GitHub の非公開の脆弱性報告が無効なので、受け口の設定も要る。
  - [#66](https://github.com/digitaldemocracy2030/website/issues/66)（デモへのリンク）: 広聴AIは、[ブラウザ版](https://digitaldemocracy2030.github.io/kouchou-ai-serverless/)を案内する手がある。
  - [#100](https://github.com/digitaldemocracy2030/website/issues/100)（アクセシビリティ）: 範囲が広いので、先に点検して、見つかった問題ごとに分けるのがよい。
  - [#245](https://github.com/digitaldemocracy2030/website/issues/245)（About の改善）: 今ある公開情報だけで書けること（冒頭の答え、立ち上げの経緯の置き場所、各 repo の Contributors へのリンク、英語版）と、人が決めてから書くこと（運営メンバーの窓口、本人の同意を得た名前、運営資金の状況）に分けた。貢献者の一覧や順位の自動生成はしない。
- 2026-12-27: 「プロジェクトの歴史」の刷新の続き。[website PR #248](https://github.com/digitaldemocracy2030/website/pull/248)（フッターから終わったサミットを外す）は merge 済み。年表と月ごとの一行要約の [website PR #247](https://github.com/digitaldemocracy2030/website/pull/247) と、週次レポートに見出しを付けてサイト内検索から外す [website PR #249](https://github.com/digitaldemocracy2030/website/pull/249) は未 merge。
  - **年表の持ち方**: 節目は `src/_data/history.yml` に 1 件ずつ日英で足す。月ごとの一行要約は `src/history/_data.ts` にある。根拠は [[dd2030-monthly-activity-2025-03-2026-04]]。
  - **年表に載せる版**: いどばたは v1.0.0 ではなく v2.0.0（2026-12-25）を載せた。v2.0.0 がすでに出ていて、広聴AIも v2.0 から載せているため。
  - **サイト内検索から外す方法**: `data-pagefind-ignore="all"` は本文でなく `body` に付ける。本文だけだと、メニューやフッターの語で検索に出る。
- 2026-12-25: 「プロジェクトの歴史」の刷新計画を [website #246](https://github.com/digitaldemocracy2030/website/issues/246) に書いた。節目の年表を主役にし、週次レポート 218 ページは URL を変えずに記録として残す。218 ページすべてに `title` がなく、サイト内検索の対象（日本語 249 ページ）の大半を占めていることも分かった。
- 2026-12-25: open Issue 17 件を整理した。このページで横断一覧の候補にしていた [#123](https://github.com/digitaldemocracy2030/website/issues/123) は、「お知らせ」と分野別の事例ページができたので閉じた（製品やタグでの絞り込みは未実装）。[#4](https://github.com/digitaldemocracy2030/website/issues/4) は [website PR #244](https://github.com/digitaldemocracy2030/website/pull/244) の merge で閉じた。[#7](https://github.com/digitaldemocracy2030/website/issues/7) の元の目的（誰がやっているのかが分かるようにする）は、About の改善案 [#245](https://github.com/digitaldemocracy2030/website/issues/245) に引き継いだ。残りは [#66](https://github.com/digitaldemocracy2030/website/issues/66)・[#100](https://github.com/digitaldemocracy2030/website/issues/100)・[#117](https://github.com/digitaldemocracy2030/website/issues/117)・[#199](https://github.com/digitaldemocracy2030/website/issues/199)・[#220](https://github.com/digitaldemocracy2030/website/issues/220)・[#236](https://github.com/digitaldemocracy2030/website/issues/236)（2026-12-28 に close）。
- 2026-12-25: 活用事例以外の website の状態。上の本文で open としていた [#135](https://github.com/digitaldemocracy2030/website/issues/135) は閉じた。
  - **技術解説への動線**: [website PR #240](https://github.com/digitaldemocracy2030/website/pull/240) で、広聴AIのページ（日英）に技術解説スライドへのボタンを足した。
  - **「プロジェクトの歴史」**: 第50週（2026-04-15）で更新を終えたことを [website PR #241](https://github.com/digitaldemocracy2030/website/pull/241) でページに明記し、更新用の workflow を [website PR #243](https://github.com/digitaldemocracy2030/website/pull/243) で削除した。要約の元だった `oss_weekly_reporter` が 2026-10-22 に止まったため。自動化の要望 [#177](https://github.com/digitaldemocracy2030/website/issues/177) と、改修の [#168](https://github.com/digitaldemocracy2030/website/issues/168)・[#170](https://github.com/digitaldemocracy2030/website/issues/170)・[#173](https://github.com/digitaldemocracy2030/website/issues/173) も閉じた。過去の記録は公開したまま残している。
  - **分かったこと**: 定期更新をやめる時は、そのページだけでなく、「直近の活動」「最新週を読む」のように案内しているほかのページも直す。今回は「はじめての方へ」といどばたのページ（日英）に残っていた。
  - **自動処理をやめる時の後片付け**: workflow を消しても、それが使っていた API キーは残る。ほかの用途で使っているかは発行した人にしか分からないので、こちらでは消さず、使わなくなったことを発行者に知らせた（[website #170 のコメント](https://github.com/digitaldemocracy2030/website/issues/170#issuecomment-8064988262)）。2026-12-30 に、発行者がキーの失効と設定の削除を済ませた（同じ Issue の返信。2026-12-31 に確認）。
  - **いどばたのページの案内**: [website PR #239](https://github.com/digitaldemocracy2030/website/pull/239) は、この時点ではドラフトで、いどばた v2.0 を待っていた（2026-12-28 に merge 済み）。
- 2026-12-25: このページで受け皿の候補にしていた [#208](https://github.com/digitaldemocracy2030/website/issues/208) と [#125](https://github.com/digitaldemocracy2030/website/issues/125) を閉じた。最初の一歩は、横断一覧（[#123](https://github.com/digitaldemocracy2030/website/issues/123)）を待たずに今の活用事例ページを広げる形にした。
  - **データの持ち方**: 直書きをやめ、`src/_data/kouchouCases.yml` に 1 件ずつ日英で書くと両方のページに載る。使ったツールの違いは項目にはせず、見出し（広聴AIの事例／広聴AIをもとにしたツール／広聴AIが生まれる前）で分けた。
  - **いどばたの活用事例ページ**: [website PR #238](https://github.com/digitaldemocracy2030/website/pull/238) で、文中リンクをボタンに揃え、404 になっていたリンク 2 件を直した。運用に至らなかった事例は外し、終わった運用は過去形にした。
  - **分かったこと**: 事例ページのリンクと「運用開始予定」のような書き方は、放っておくと古くなる。事例を足す時に、既存のリンクと時制も確かめる。
  - **いどばたの利用事例**: [website PR #242](https://github.com/digitaldemocracy2030/website/pull/242) で 8 件に増やし、[#207](https://github.com/digitaldemocracy2030/website/issues/207) を閉じた。広聴AIと共通の `cases.vto` で表示し、事例は `src/_data/idobataCases.yml` に足す。
  - **更新のしかた**: Slack の投稿から更新 PR を作る [#216](https://github.com/digitaldemocracy2030/website/issues/216) は、対応しないとして閉じた。必要なときに AI エージェントへ依頼すれば足り、公開ページでの確認は自動化しても残るため。依頼文と注意は [#216](https://github.com/digitaldemocracy2030/website/issues/216) のコメントにある。
- 2026-12-25: 活用事例ページを 24 件に広げる [website PR #237](https://github.com/digitaldemocracy2030/website/pull/237) を merge した。「選挙報道」と「2050東京戦略（案）」は広聴AIの公開前の事例として分けた。一覧は [[kouchou-ai-use-cases-2026-12-25]]。
- 2026-06-30: 18:37 JST に website repo / issue / PR を再確認し、`work/website/main@2d28aad` から変化なし、case page 直接更新 PR なしと補正。[#125](https://github.com/digitaldemocracy2030/website/issues/125) の hosted viewer 候補は公開 wiki に URL 転記せず、canonical public artifact 確認待ちの candidate として扱う方針を追記。
- 2026-06-30: 初回作成。website repo の case page 構造、関連 issue ([#208](https://github.com/digitaldemocracy2030/website/issues/208)/[#216](https://github.com/digitaldemocracy2030/website/issues/216)/[#125](https://github.com/digitaldemocracy2030/website/issues/125)/[#123](https://github.com/digitaldemocracy2030/website/issues/123)/[#126](https://github.com/digitaldemocracy2030/website/issues/126)/[#40](https://github.com/digitaldemocracy2030/website/issues/40)/[#135](https://github.com/digitaldemocracy2030/website/issues/135))、open PR を確認し、[#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の外部正本候補としての DD2030 website の現在地を固定した。
