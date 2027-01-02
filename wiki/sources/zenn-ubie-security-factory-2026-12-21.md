---
title: "Zenn: Ubie の Security Factory（脆弱性対応を自律的に回す仕組み）2026-12-21"
name: zenn-ubie-security-factory-2026-12-21
type: source
summary: "Ubie CTO による、脆弱性の検知から修正 PR・担当者の割り当てまでを複数の Slack bot で回す仕組みの紹介。司令塔は判断も修正もせず専門の bot に頼み、人は PR のレビューと判断に集中する。広聴AI に当てはまる点（待ちのフォローアップ、修正版の公開確認、公開直後の版を避ける設定）と、非公開 repo ができてから取り入れる点（脆弱性ごとの Issue）、真似しない点を整理"
url: https://zenn.dev/ubie_dev/articles/38c9bbda6bac75
sources:
  - https://zenn.dev/ubie_dev/articles/38c9bbda6bac75
---

## What it is

Ubie Tech Blog の記事「[脆弱性対応を自律的に行うSecurity Factoryを構築する](https://zenn.dev/ubie_dev/articles/38c9bbda6bac75)」。著者は Ubie CTO の Yuku Kotani。2026-12-21 公開、同日更新の版を 2026-12-30 に読んだ。以下、「広聴AI への示唆」より前の節はすべてこの記事による。

Ubie は、AI で侵入テストをするシステムと、見つかった脆弱性を修正するシステムの 2 つを運用している。記事が扱うのは後者である。件数、対応にかかった時間、誤検知の割合などの数値は載っていないので、効果の大きさはこの記事からは分からない。

## 仕組み

| 役割 | すること |
|---|---|
| コーディネーター（Grok Bot の上に作った Slack bot） | 定期的に動き、調査と修正をほかの bot に頼み、結果をまとめて次へ進める。自分では影響を断定せず、修正もしない |
| 調査の bot（セキュリティ、インフラ、利用中の SaaS の台帳） | 影響があるかを読み取り専用で調べて答える |
| 修正の bot（Uvin。社内の隔離環境で動く） | 修正の PR を作り、CI が通るまで直す |
| 人 | PR をレビューし、bot 同士で決められないことを判断する |

依存ライブラリの脆弱性は、次の順に進む。

1. 新しく公開された脆弱性情報から、自社に関係するものを絞り込む
2. 調査の bot に影響を確かめる
3. **修正版が実際に公開されているかを確かめる**。情報に「この版で直る」とあっても、まだ公開されていないことがある
4. 修正を頼む。PR はリポジトリごとに 1 つにまとめ、レビューの負担を減らす
5. `CODEOWNERS` と最近のレビュー履歴から担当者を決め、PR に割り当てる
6. 日次・週次のフォローアップで、返事待ち・CI 待ち・レビュー待ちの項目を次の段階へ進める

経緯は GitHub の Issue（問題の一覧、脆弱性ごと、月ごとの実行記録）に残し、Slack には要約、HTML レポートには詳細を置く。

## 記事が効いたと述べていること

- **調査を専門の bot に任せる**。1 つの bot に責務を集めると、失敗の原因を切り分けにくく、渡す権限も膨らむ
- **手順を小さなスキルに分け、1 つずつ試してから保存する**。長い指示をそのまま書くと挙動が安定しない
- **運用しながら直す**。bot が実行ごとに振り返り、人が直す
- **すでにある bot をつなぐ**。新しく作ったのは主につなぎ方で、調査の bot と修正の bot は以前からあった

公開直後の版に悪意あるコードが混ざる危険には、公開から一定の時間がたった版だけを使う設定（`minimum-release-age`）を原則にしている。急いで新しい版を当てる時は、隔離環境で検証し、人がレビューしてから取り込む。

## 広聴AI への示唆

ここからはこの wiki の考察である。本体の設定は main `6cc85b90`（2026-12-29）で確かめた。

### すでに同じ形になっているもの

- 修正版が未公開のものは、急いで塞がずに Issue で追う（[[security-maintenance]] の「対応の粒度と進め方」）
- 複数の alert を 1 本の PR にまとめる（例: [#1280](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1280)）
- Dependabot による定期の版の更新は、公開から 3 日たった版だけを対象にする（[#1292](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1292)）

### 足りないもの

- **待ちを進める定期の仕組みがない**。2026-11-17 以降に増えた alert は、11-28 の観測で 30 件になっていて、その時点で対応する Issue も PR もなかった（[[security-maintenance]] の Updates）。修正そのものは、着手すれば短期間で済んでいる。詰まるのは、気づくところと着手するところである
- **手作業やエージェントによる依存の更新には、公開から 3 日待つ設定が効かない**。Dependabot の `cooldown` は Dependabot の版の更新にだけ効き、脆弱性を直す更新には効かない。本体では Dependabot が間接的な依存の脆弱性を直す PR を出せず（[[security-maintenance]]）、人かエージェントが lockfile を更新している。pnpm の `minimumReleaseAge` は未設定で、使うには [pnpm 10.16](https://github.com/pnpm/pnpm/releases/tag/v10.16.0) 以上が要る（本体は 9.15.4）。`apps/api` の `requirements.lock` を作るコマンドにも、CI と docs 用の requirements には付いている `--exclude-newer` がない

### 非公開 repo ができてから取り入れるもの

- **脆弱性ごとに Issue を立てて証跡を残すこと**。本体のリポジトリは公開されているので、影響の調査結果を Issue に書くと、修正前の弱点を公開することになる。2027-01-01 以降の近いうちに非公開 repo を作る予定で（nishio、2026-12-30）、できたらそこで始める。それまでは今の公開境界のとおり、公開するのは対応の PR と優先度の判断までにする（[[security-maintenance]]）
- organization の中に作る非公開 repo は、すべての Owner から見える。置き場所と見せる相手の考え方は [[github-permission-narrowing-2026-12-29]]

### そのまま真似しないもの

- **担当者の自動割り当て**。Ubie は社員に割り当てるが、OSS では人に仕事を割り当てられない。担当が決まらなくても止まらない形が要る
- **多数の bot を組むこと**。Ubie は既存の bot をつないだ。広聴AI で手元にあるのは Dependabot、CI、`catchup` の手順、[[kami-of-kouchou-ai-charter-2026-12-20]] なので、つなぐならこれらが先になる

## Open Questions

- alert の件数の確認だけを、週 1 回の `catchup` から切り離して軽く自動で回すか。通知には件数だけを載せ、内容は書かない
- pnpm を 10.16 以上に上げて `minimumReleaseAge` を設定するか。急ぎの修正で待たずに入れる時の例外を、誰がどう決めるか
- `apps/api` の `requirements.lock` の作成にも `--exclude-newer` を付けるか

## Updates

- 2027-01-01: 非公開 repo ができた。脆弱性ごとの Issue は、これから始める。[[github-org-permission-cleanup-2027-01-01]]
- 2027-01-02: 脆弱性ごとの Issue に書く項目の案を [[security-maintenance]] に置いた。Open Questions の 3 つは、どれも未着手。本体の main `a0937078`（2027-01-01）でも pnpm は 9.15.4 のままで、`requirements.lock` を作るコマンドに `--exclude-newer` は付いていない。着手するなら `requirements.lock` からがよい（AI の案）。CI と docs 用の requirements ですでに使っている方法で、pnpm の版を上げるより変更が小さい
