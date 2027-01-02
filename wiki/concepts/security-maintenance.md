---
title: "セキュリティ保守（CodeQL / Dependabot）"
type: concept
summary: "CodeQL（コードの静的解析）と Dependabot（依存の既知脆弱性 alert）の役割・確認導線・対応の粒度と、脆弱性の具体詳細を公開 wiki に書かない公開境界ポリシーをまとめた durable hub。"
sources:
  - codeql-docs.md
  - codeql-introduction-context.md
  - dependabot-alerts-2026-10-14.md
  - pr-813-817-codeql-coderabbit-observation-2026-05-18.md
  - zenn-ubie-security-factory-2026-12-21.md
---

# セキュリティ保守（CodeQL / Dependabot）

kouchou-ai の security / dependency 保守の正本 hub。CodeQL と Dependabot の役割・確認導線・対応の粒度・公開境界ポリシーを durable にまとめる。日付つきの実測詳細（具体的な alert の内容や件数）は各 analysis に送る。

## 2 つの観測面

CodeQL と Dependabot は補完関係にある。CodeQL は **自分たちのコード** を静的解析して脆弱性候補を出し、Dependabot は **依存パッケージ** の既知 advisory を alert 化する。どちらも GitHub Security 側の仕組みで、main / open PR / issue の観測だけでは取りこぼすため、独立した保守対象として扱う。

### CodeQL — コードの静的解析

- CodeQL は GitHub の静的解析エンジン。コードを database 化して query で脆弱性 / security quality 上の問題を検出する code scanning で、push / pull request / scheduled run / manual run の GitHub Actions trigger に載せられる。[[codeql-docs]]より
- kouchou-ai では正式企画として導入されたのではなく、[#813](https://github.com/digitaldemocracy2030/kouchou-ai/pull/813) で accidental に混入した設定を [#817](https://github.com/digitaldemocracy2030/kouchou-ai/pull/817) で整理し、main push / main 向け PR / weekly schedule / 手動実行に、concurrency と docs-only skip を足した **最小限の常設 scan** として残した経緯がある。詳細は [[codeql-introduction-context]]。
- 「一度入れて終わり」ではなく、action runtime（node バージョン等）の deprecation 警告も継続保守の対象になる。

### Dependabot — 依存の既知脆弱性 alert

- Dependabot は依存パッケージの既知 advisory を alert 化し、場合により自動更新 PR を出す GitHub の機能。
- alert は **GitHub Security タブの live state** であり、main / open PR / issue の観測だけでは拾えない。security / dependency 保守では独立に定期確認する。
- 直近の live state 観測は [[dependabot-alerts-2026-10-14]]（観測時点の件数・優先度判断はそちらに集約し、この hub には転記しない）。2026-11-07 追記: それより後の観測は、11-02 が [[long-term-strategy-2026-11-02]] の観測表、11-07 が [[meeting-report-draft]] の議題候補にある。

## 確認導線（どこを見るか）

- **CodeQL**: Actions の CodeQL workflow 実行結果と、Security > Code scanning の alert。
- **Dependabot**: Security > Dependabot alerts（CLI 併用も可）。open PR / issue に現れない live state なので、main の観測とは別に定期的に見る。
- **非公開報告**: リポジトリには脆弱性の非公開報告導線（`SECURITY.md` / private vulnerability reporting）が整備されている（[#947](https://github.com/digitaldemocracy2030/kouchou-ai/issues/947)）。外部からの報告はこの経路に集約する。

## 対応の粒度と進め方

- **依存保守の home issue を 1 本持つ**。新規 advisory は原則そこで扱い、issue 乱立を避ける。2026-12-28 までの home は [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)。open の alert が 0 件になったので閉じた。次に追跡が要る alert が出たら、開き直すか新しく 1 本立てる。
- 上流に patched 版がある alert は lockfile 更新 / override で塞ぐ。transitive 依存を巻き込まずに塞ぐ実務（Dependabot の vulnerable range に合わせた範囲 override）は [[gotchas]] の該当 recipe を参照。確立した PR は [#1013](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1013)、同形式の前例は [#950](https://github.com/digitaldemocracy2030/kouchou-ai/pull/950)。
- **上流修正版が未公開の alert は dismiss / override で隠さない**。upstream の公開待ちとして home issue で追跡し、消去で見かけ上 0 件にしない。
- lockfile / override の PR は admin / public-viewer の単体テストと build で回帰確認してから出す。
- reviewer request・approval 催促・admin merge のような人間 attention を使う操作は AI が独断で行わず、明示指示がある時のみ進める。merge 手順の詳細は [[contributing]]。

### 脆弱性ごとの Issue に書く項目（AI の案、2027-01-02。未採用）

脆弱性ごとの Issue は、非公開 repo で始めることになっている。書く項目の案は次の 4 つ。

- **影響の有無**：広聴AI の使い方で実際に影響を受けるか。そう判断した根拠
- **修正版の公開状況**：修正版が registry に実際に出ているか。確かめた日も書く
- **対応 PR**：公開 repo の PR へのリンク。PR の側からは非公開の Issue の中身に触れない
- **次に確かめる日**：返事待ち・CI 待ち・上流待ちのまま止まるのを防ぐ。Ubie の仕組みで効いていたフォローアップを、日付 1 つで代える（[[zenn-ubie-security-factory-2026-12-21]]）

## 公開境界ポリシー（明文化）

**脆弱性の具体詳細は公開 wiki に書かない。** 具体的には、CVE / GHSA ID、CVSS、影響を受ける package 名と version range、再現手順を転記しない。公開 wiki に残すのは次の粒度まで。

- 対応する **issue / PR**
- **優先度判断**（なぜ急ぐ / 待つか、build-time 依存か runtime の公開露出かといった、具体値を伴わない判断）
- **担当**（home issue の assignee）

具体値を含む一次証跡は gitignored な `raw/` や権限管理された保存先に固定し、公開 wiki には pointer だけを残す。根拠は、この wiki repo の `AGENTS.md` の「公開境界」と、[[wiki-driven-workflow]] の「公開 wiki に書かない情報」。

## 関連ページ

- [[github-permission-narrowing-2026-12-29]] — GitHub の権限を絞る時の考え方（Owner と非公開 repo、workflow の権限の書き方）
- [[codeql-introduction-context]] — CodeQL 導入の経緯（accidental 混入 → 常設化）
- [[codeql-docs]] — CodeQL 一般の役割（公式ドキュメント要約）
- [[dependabot-alerts-2026-10-14]] — 直近の Dependabot live state 観測（dated）
- [[gotchas]] — transitive 脆弱性を範囲 override で塞ぐ実務 recipe
- [[wiki-driven-workflow]] — 公開境界（公開 wiki に書かない情報）
- [[contributing]] — PR / merge 手順
- [[zenn-ubie-security-factory-2026-12-21]] — 検知から修正 PR までを複数の bot で回す他社の例と、広聴AI との差
- [[user-api-key-leak-2026-10]] — ユーザー API キーが公開レポート JSON に含まれていた問題（2026-10、先行連絡と猶予の後に公開）

## Open Questions

- Dependabot alerts の確認頻度と担当を、週次の定期確認として固定するか
- 手作業やエージェントによる lockfile の更新でも、公開直後の版を避ける設定を入れるか。Dependabot の `cooldown` はここには効かない。[[zenn-ubie-security-factory-2026-12-21]]
  - 設定はまだ無い。2027-01-02 の時点では、手で確かめる手順を [[gotchas]] に置いている
- CodeQL action runtime（node バージョン等）の deprecation 保守を、誰がいつ見るかの運用化
- `pnpm.overrides` の完全固定（例 `"follow-redirects": "1.16.1"`）は、次の修正版が出るたびに Dependabot の security update が `security_update_not_possible` で失敗し、人間が手で上げるまで main の Actions に赤が残る（2026-10-23〜11-07 に実際に起きた）。vulnerable range に合わせた範囲 override（[[gotchas]] の定石）に揃えれば Dependabot が自力で lockfile を上げられるのか、を問いにしていた（PR [#1188](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1188)）
  - 決着（2026-12-04）: 範囲 override に揃えても、Dependabot は transitive 依存の security update を出せない（override の形では解決しない）。根拠は下の Updates の 12-04 の 2 つ目

## Updates

- 2026-10-21: 公開境界の根拠の参照先を [[contributing]] から、この wiki repo の `CLAUDE.md` と [[wiki-driven-workflow]] に訂正（contributing には公開境界の節が無い）
- 2026-10-26: 自分たちで見つけた脆弱性を、先行連絡と猶予を置いてから公開した初めての例として [[user-api-key-leak-2026-10]] を追加。同じ猶予期間に保留していた公開範囲・インフラなどの修正も同日に PR にした
- 2026-10-29: Dependabot の high 3 件と medium 1 件を override で塞いだ（PR [#1153](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1153)・[#1157](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1157)）。メジャー版をまたぐ override の確かめ方は [[gotchas]] に追記。残る low 1 件は修正版が未公開なので、方針どおり dismiss せず [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) で追う
- 2026-11-07: 「直近の live state 観測」の参照先が 10-14 のままだったので、11-02 と 11-07 の観測の置き場を書き足した
- 2026-11-07: main の「Dependabot Updates」workflow が 10-23 から `security_update_not_possible` で失敗し続けていた原因は、[#1153](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1153) の override が follow-redirects を 1.16.1 に完全固定していて、10-25 公開の 1.16.2 を Dependabot が解決できなかったこと。Dependabot は override を書き換えられないので自動 PR は出ない。override を 1.16.2 に上げる PR [#1188](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1188) を出した（未 merge）。完全固定の override の扱いは Open Questions に追加、手順は [[gotchas]]
- 2026-11-07: PR [#1188](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1188) を merge（CI green 後に nishio が admin merge）。follow-redirects の alert は fixed。同日に medium 2 件（`minimatch`・`glob`）が新規に出た。`minimatch` は root の override が 10.2.5 に完全固定で修正版 11.0.1 が範囲外なので、Open Questions の「完全固定 override は Dependabot の security update を壊す」がそのまま再現する見込み。`glob` は 10.5.0 → 14.0.2 のメジャー跨ぎで、[[gotchas]] の「メジャー版をまたぐときは道具の出力を比べる」が要る。対応 PR は未着手
- 2026-11-07: 新規の medium 2 件（`minimatch`・`glob`）に PR [#1189](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1189) を出した（未 merge）。完全固定の版を上げるだけでは強制先の古い依存元（jest の glob 7、minimatch 3 / 5）が壊れたので、minimatch・brace-expansion・glob の override を alert の範囲に合わせた範囲形式に変え、依存元ごとに宣言どおりの版が入るようにした。壊れ方と確かめ方は [[gotchas]]。範囲形式に揃えたことで、次回の Dependabot Updates が自力で通るかどうかを Open Questions の検証点として見る
- 2026-11-08: PR [#1189](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1189) を merge（nishio の承認で admin merge、squash、main `ddd0bacd`）。minimatch・glob の alert は fixed になり、open alert は修正版の無い low 1 件（[#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949)）だけ。main で走ったテスト・ビルド・CodeQL は green。root の minimatch・brace-expansion・glob の override は範囲形式になったので、Open Questions の「範囲 override なら Dependabot が自力で lockfile を上げられるか」は次の Dependabot Updates の実行で確かめられる（11-08 時点で merge 後の実行はまだ無い）
- 2026-11-27: 脆弱性の告知（Security Advisory・リリースノート・docs）の書き方を追記。本文の前に、(1) 対象を利用者が画面で目にする言葉で特定する（欄の名前・どこを開くと出るか。表記はコードで確かめる）、(2) 「当てはまらないなら影響なし」を明示する、の 2 点を置く。[[user-api-key-leak-2026-10]] の Advisory 下書きでは内部用語の「ユーザー API キー」のままだったため、サーバーの環境変数にキーを置いている大多数の運用者まで「自分のキーも漏れた」と受け取る書き方になっていた。冒頭に「まず確認してください」の節を置き、Advisory・リリースノート・docs・wiki の 4 か所を同じ書き方に揃えた
- 2026-11-28: Dependabot の open alert が 30 件になっていた（11-08 時点は修正版の無い 1 件だけ。11-17〜11-20 に 28 件、11-27 に 2 件が新規、すべて npm）。対応する Issue・PR はまだ無い。main の「Dependabot Updates」は 11-08 以降で唯一の実行（11-27）も失敗していて、範囲形式の override に揃えた後も自動の更新 PR は出ていない（失敗の理由は未確認）。Open Questions の「範囲 override なら Dependabot が自力で lockfile を上げられるか」は、少なくとも今回は通らなかった。[[current-status-2026-11-28]]
- 2026-11-30: 30 件は `next`（admin・public-viewer・dummy-server と lockfile に重複して計上）と、[#1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268) で入った `pptxgenjs` 経由の `image-size` の 2 パッケージ分だった。`next` を 16.4.6 に上げ、`image-size` は root の `pnpm.overrides` に範囲形式（`image-size@<2.0.3`）で 2.0.3 を足す PR [#1274](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1274) を、nishio の指示で admin merge した（squash、main `172ca5f5`）。merge 後の open alert は 0 件、main のテスト・ビルド・CodeQL は green。11-27 の「Dependabot Updates」の失敗は、`image-size` の修正版が 2 系にしか無く、`pptxgenjs` の宣言（`^1.2.1`）の範囲外だったため。範囲 override の書き方自体の問題ではなかった（Open Questions の検証点は、次に Dependabot が自力で上げられる alert が出た時にあらためて見る）
- 2026-12-03: 12-01 に open alert が 2 件出た（`minimatch`・`glob`、どちらも `static-site-builder` の `archiver` 経由の transitive）。原因は以前の対策で root の `pnpm.overrides` に入れた範囲 override で、固定先の版にあとから alert が出たため、override が修正版への更新を止めていた。上限と固定先を修正版に上げる [#1278](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1278)（未 merge、CI 成功）を出した。範囲 override は「その時点の修正版」に固定するので、固定先に新しい alert が出たら override 自体を上げ直す必要がある
- 2026-12-04: [#1278](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1278) を nishio が merge し、12-01 の 2 件は fixed になった。同じ日に open alert が新しく 5 件出た（すべて npm の transitive。詳細は公開境界により書かない）。うち 3 件は root の `pnpm.overrides` の固定先（完全固定 1 つと範囲 override 1 つ）が修正版への更新を止めている形で、12-03 と同じ型。どう塞ぐかは判断待ち
  - 同日、nishio の指示で 5 件をまとめて塞ぐ [#1280](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1280)（未 merge）を出した。完全固定の override は範囲 override に置き換え、範囲 override は固定先を修正版に上げ、override の外のものは lockfile のその行だけを上げた。`pnpm update <pkg>` は無関係な依存も巻き込んで上げるので使わない
- 2026-12-04: [#1280](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1280) を nishio が merge し、5 件とも fixed（open 0 件）。続けて「Dependabot が自分で上げられる形」を調べ、Open Questions の「範囲 override なら Dependabot が自力で上げられるか」に答えが出た：**override の形では解決しない**
  - Dependabot の実行ログでは、security update のたびに `pnpm update <pkg>@<最新版> --lockfile-only --no-save -r` を走らせ、その後の lockfile の版を「上げられる最新」と見ている。最新版が親の宣言範囲の外だと（例：親が `^7` で最新が 8）、override が無いパッケージでも `security_update_not_possible` になる
  - 手元で再現すると、pnpm 9 と 10 では、transitive 依存に `pnpm update <pkg>@<版>` と版を付けると、override を外しても `^` にしても何も変わらない。pnpm 12 は「版を外して `pnpm update <pkg>` にせよ」とエラーで止まる。版を付けない `pnpm update <pkg>` なら、override が無いか `^` の形の時は上がり、完全固定の時だけ上がらない
  - 記録が残る 2026-02-21 以降の「Dependabot Updates」は 115 回中 109 回が失敗で、成功は直接依存（`next` など）だけ。この repo では、Dependabot は transitive 依存の security update を出せていない
- 2026-12-20: 同じ団体のいどばた本体（npm workspaces）の alert をまとめて解消した記録を [[idobata-dependabot-fix-2026-12-20]] に置いた。npm では override を足しても lockfile の既存の版が残り、エントリを消して入れ直すと子の依存が lockfile から黙って欠けることがある。依存のメジャー更新は、main と並べて同じ確認を流して比べた
- 2026-12-28: open の alert が 0 件になり、home issue の [#949](https://github.com/digitaldemocracy2030/kouchou-ai/issues/949) を閉じた。[[issue-triage-2026-12-28]]
- 2026-12-29: workflow の権限を明記した [#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382) と、非公開 repo が Owner から隠せないことを [[github-permission-narrowing-2026-12-29]] にまとめた。workflow を足す時は、書き込みが要るジョブに権限を明記する
- 2026-12-29: 公開境界の根拠の参照先を `AGENTS.md` に直した（運用ルールの正本は 2026-11-27 に `CLAUDE.md` から移った）。`pnpm.overrides` の Open Question を決着とした
- 2026-12-30: Ubie が脆弱性対応を自律的に回している例（[[zenn-ubie-security-factory-2026-12-21]]）と、この repo の運用を見比べた。足りないのは、待ちの項目を進める定期の仕組みと、手作業の lockfile 更新で公開直後の版を避ける設定の 2 つ。後者を Open Questions に足した
- 2026-12-30: 脆弱性ごとの Issue で対応の経緯を残すやり方は、非公開 repo を作ってから始める（nishio。作るのは 2027-01-01 以降の近いうち）。公開 wiki と公開 repo に書く範囲は変わらない。[[zenn-ubie-security-factory-2026-12-21]]
- 2027-01-01: 二要素認証を必須にし、organization の基本権限と Owner を絞ったうえで、非公開 repo を作った。脆弱性ごとの Issue は、これからここで始める。[[github-org-permission-cleanup-2027-01-01]]
- 2026-12-31（2026-10 の作業から補足）: **alert を見張るだけでは、公開直後の勧告を拾えない**。2026-10-22 に公開された、公開ビューアの直接依存の勧告は、10-24 の時点で Dependabot の alert にも自動 PR にも出ていなかった。GitHub Advisory Database と npm の版を直接照らして気づき、[#1127](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1127) で上げた。外に公開しているアプリの直接依存は、alert が 0 件でも Advisory Database を見る。「上流の修正待ち」と書く前に、修正版が出ていないかも確かめる（この時は、修正版があるのに上流待ちに分類されていた）
- 2027-01-02: 脆弱性ごとの Issue に書く項目の案（AI の案、未採用）を「対応の粒度と進め方」に足した
- 2027-01-02: 2026-12-30 以降に出た npm の alert 11 件を、[#1425](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1425) と [#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426) で塞いだ（2027-01-01 に open 0 件を確認）。[#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426) で上げた 3 つは jest 経由でだけ使われ、本番用の依存には出てこなかった。home issue は立てずに済ませた
  - **1 本目の merge の直後に、別の 7 件が開いた。** 1 本目が原因ではなく、公開済みの勧告が、lockfile の読み直しの時に alert になったもの。「塞いだ」と言う前に、merge 後の open の件数をもう一度見る。main の「Dependabot Updates」の失敗も、この新しい alert への自動更新が通らなかったもので、デプロイやテストの失敗とは別だった
  - **訂正：[#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426) の「範囲の指定に変えたので、次から Dependabot が自分で上げられる」という説明は誤り。** 上の 12-04 の結論のとおり、override の形を変えても、Dependabot は transitive 依存を上げられない。今回の失敗の実行ログでも、版を付けた `pnpm update <pkg>@<版>` を走らせて、版が変わらずに終わっていた。[#1426](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1426) の override は `^` の形で残っているが、害は無く、修正版が出たら人（かエージェント）が上げる点はこれまでと同じ
  - 誤った理由：作業したエージェントが、このページと [[gotchas]] を読まずに、失敗のログの「上げられる最新の版」だけから原因を推測した。依存の alert を触る前に、この 2 ページを読む
