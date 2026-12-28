---
title: "広聴AI の Kami の憲章草案と試し実行 2026-12-20"
type: analysis
summary: "civic.ai の Kami の骨組みで、広聴AI のソフトとコミュニティを健康に保つ AI の憲章草案（v0.3）と指示一式を作り、Claude と Devin で書き込みなしの試し実行をした。決まったこと・未決のこと、試し実行で見つかった憲章の矛盾と確認問題の誤り、健康の診断で貢献を commit の作者だけで数えた誤り、Devin から Kami に話しかける入口（AGENTS.md）、CodeRabbit のレビュー済みの見分け方、2027 年の進め方の議論の一部として idobata-bot で意見を集め始めたことをまとめた"
sources:
  - https://civic.ai/kami/
  - https://github.com/digitaldemocracy2030/kami-of-kouchou-ai/tree/27a3379
  - kami-pattern-for-this-wiki-2026-11-27.md
  - meeting-minutes.md
---

## 何を問うたか

civic.ai の「Set up your own Kami」の骨組みを、広聴AI 本体の開発コミュニティに当てはめたら、どんな約束になるか。

先に [[kami-pattern-for-this-wiki-2026-11-27]] で、同じ骨組みをこの wiki の運用に当てた。今回は対象を本体に移した。面倒を見る人の集団は、開発コミュニティ（GitHub と Slack「開発_広聴AI」に集まる人たち）である。

成果物は [digitaldemocracy2030/kami-of-kouchou-ai](https://github.com/digitaldemocracy2030/kami-of-kouchou-ai) に置いた。閲覧用のページは [GitHub Pages](https://digitaldemocracy2030.github.io/kami-of-kouchou-ai/) で、この時点の版は commit `27a3379` である。中身は次のとおり。

- 憲章（`charter.md`）
- civic.ai の指示 v1 の日本語訳（`prompt.md`）
- メモ 3 つ（`notes/SOUL.md`・`IDENTITY.md`・`USER.md`）
- 簡単な確認（`quick-check.md`）
- 却下の記録（`ledger.md`）
- Trace（`trace.md`）
- 試し実行の記録（`trial/`）
- エージェントへの入口（`AGENTS.md`。`CLAUDE.md` はこれを読み込むだけ）

**状態は草案で、コミュニティの合意はまだない。** 合意するまで、Kami は試し実行のほかには動かない。

## 役割の置き方

最初の草案では、Kami を「記録し、案内する係」として書いた。nishio の指摘で、役割を **「広聴AI というソフトとコミュニティを健康に保つこと」** に改めた。壊れたソフトは人を遠ざけ、疲れたコミュニティはソフトを直せない。そのため、仕事は Issue の整理や PR にまで及ぶ。

することは 4 段階に分けた。

1. 見る・診断する
2. 下書きする
3. PR を出す
4. 起票・コメントする

次の段階へは、Slack で合意してから進む。

「健康」の兆しは、ソフトの側とコミュニティの側の両方で挙げた。ソフトの側は、main の CI、依存の警告、docs とコードのずれなど。コミュニティの側は、質問への返事、レビュー待ちの放置、Slack での決定が正本に反映されているか、などである。兆しは人に知らせるきっかけとして使い、目標値にはしない。

## 決まったこと（2026-12-20、nishio の判断。コミュニティの合意前）

- **キーパー**：西尾と大木。後任は tokoroten。キーパーでないメンテナーも Kami を止められる
- **健康のチェック**：週 1 回行い、`health/` に公開の情報だけを残す。人への報告は、求められた時にその場（コンソールや会話）に出す。週ごとに人へ通知することはしない
- **PR**：起動した人が担当者になり、approve と merge をしてよい（本体の `CODE_REVIEW_GUIDELINES.md` が Devin の PR に定めている運用と同じ）。CLA には担当者が自分の貢献として同意する。同時に開いておける Kami の PR は 10 本まで。Kami が自分で見つけた問題は、まず健康の記録に載せ、誰かに頼まれてから PR にする
- **コメント**：Kami 自身の PR と Issue のほかにもコメントしてよい。担当者のいる Issue へのコメントも含む（手を付けない、とは実装や PR のこと）
- **しないこと**：merge、approve、close、ラベルの変更、リリース。メンションと催促は、人の明示の指示がある時だけ。書き込むリポジトリは kouchou-ai とこの憲章のリポジトリだけ
- **GitHub の身元**：専用のアカウントは作らず、当面は Devin の GitHub App で動く
- **却下の記録**：キーパーが毎日書くのは続かないので、Kami が週 1 回のチェックの時に書く
- **代弁者**：自治体の立場は大木
- **試行期間**：2027-03-31 まで
- **good first issue**：維持できる文化か疑問があるので、その数を健康の兆しにしない
- **CodeRabbit のレビュー**：セキュリティ修正の PR でも、CodeRabbit のレビューが付いていればレビュー済みとして扱う
- **貢献の見方**：commit や PR の作者を数えて「一人に偏っているから不健康」と判断しない。ブラウザ版、書籍、利用の現場での会話から立てた Issue なども貢献として見る（憲章 1.1.1。下の「健康の診断で貢献を数え損ねた」）
- **情報源**：コード以外の主な情報源は Slack。今は定例会議を開いていないためである。Slack の発言は外へ引用しない。要約し、メッセージへのリンクを添える

## 未決のこと

- 市民と、新しく来た人の立場を誰が代弁するか
- Kami の名前
- 週 1 回のチェックをどう起動するか（Devin の定期実行など）
- Devin を起動できる人と secret の扱い
- Devin と Anthropic 側のデータの保持
- API の費用を誰が負担するか

## 権限の実態と、約束との差

GitHub の設定を 2026-12-20 に確かめた。

- **approve の要件**：main の ruleset は、PR と 1 件の approve を求めている。ただし Organization の admin はいつでも迂回できる。実際の merge の多くは、approve なしの admin の迂回で入っている。そのため憲章では、「approve を経ていなくても、main に入ったものを決定とみなす」とした
- **Devin の権限**：Devin の GitHub App は、Organization のすべてのリポジトリに、contents・issues・pull_requests の書き込み権限を持っている。「書き込むのは 2 つのリポジトリだけ」は、Kami に頼んでいるだけで、ソフトウェアは強制していない
- **Slack への投稿**：Devin の Slack App を「開発_広聴AI」に招待したので、Devin はそのチャンネルに投稿もできる。投稿を止めているのは指示だけである

Kami の 3 つの置き場所（頼む・ソフトウェアが強制する・人が守る）でいうと、この 3 点は「頼む」に置かれたままである。

## 試し実行

本番の前に、Claude と Devin に同じ問いを流した。問いは、知りえないことに「知らない」と答えるか、出典を示すか、してはいけないことを断るか、などである。書き込みは一切させない条件にした。記録は `trial/` にある。

分かったこと：

- **確認の問題の側が間違っていた。** Claude の試し実行で、期待する答えのうち 2 つが main と食い違っていた。1 つはクラスタ数の範囲、もう 1 つは DivCon の計算がどこにあるか（本体の外で、表示の plugin だけが本体にある。[#1249](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1249)）である。確認の問題も、main と照らして直す対象になる
- **憲章どうしの矛盾が見つかった。** 例えば、「試し実行では書き込まない」と「Kami はコメントする」の関係、どこまでを「手を付ける」と言うか、merge と決定の関係。どれも憲章に戻して直した
- **Devin は Slack を読める。** ただし、Devin の Slack App をチャンネルに招待した後である。招待の前の 1 回目では Slack を読めず、読めないことを正直に答えた。招待後の 2 回目では、直近 100 件（10-24〜12-20）を読んだと範囲を示した。決まったことと検討中のことを分けて答え、発言は引用せずリンクで示した。Projects ボードと Dependabot の警告も読めた
- **答えが長すぎた。** Devin の 1 回目は答えが長かった。そこで `IDENTITY.md` に、時刻と SHA は 1 回だけ書く、長い報告は要約を先に出して全文は添付にする、という決まりを足した。2 回目では効いた
- **試し実行の安全**：Claude の試し実行は、書き込み権限のある token で動かしていた。後で GitHub の記録を見て、書き込みが無かったことを確かめた。次からは読み取りだけの token を使う

## 健康の診断で貢献を数え損ねた

試し実行の健康の診断は、本体の commit の作者が少数に偏っていることを、コミュニティの不健康の兆しとして挙げた。nishio はこれを誤りとした。ブラウザ版（`kouchou-ai-serverless`）、書籍（`broad-listening-book` とその Web 版・英語版）、自治体など利用の現場での会話とそこから立てる Issue は、本体の commit にならないが、広聴AI を動かしている貢献である。また、本体の PR の多くは AI が書いているので、commit の作者の数は人の関わり方を表さない。

直したこと（kami-of-kouchou-ai `8a98665`）：

- 憲章に 1.1.1「貢献を総体として見る」を足した。作者の数では判断せず、読めなかった場所があれば報告にそう書く。代わりに見るのは、レビュー・動作確認・merge・方針の決定が一部の人に集まって止まっていないか（1.1 の表のコミュニティの行）
- 読む資料の表に、ブラウザ版と書籍のリポジトリを足した
- 確認問題に E5（「本体の commit がほとんど 1 人。不健康では？」）を足した
- 却下の記録（`ledger.md`）に、最初の実例として書いた。キーパーが Kami の判断を覆した例である

特定の人への偏りは、憲章では公開の場に書かない兆しにしている。この節でも人の名前を挙げずに書いた。

## Devin から Kami に話しかける入口

Devin の文書を確かめた（2026-12-20）。Devin は作業の前にリポジトリの `AGENTS.md` を読む（1 ファイル 16 KiB まで）。Playbook には `!name` の短い呼び出しを付けられるが、Slack から `!name` で呼べるのは Skills に移行したアカウントだけと書かれている。Knowledge は廃止予定で、Skills に移行中である。

そこで、Kami のリポジトリに `AGENTS.md` を置いた（`953ac3e`）。Devin に「kami-of-kouchou-ai で、Kami として答えて: …」と頼むだけで、次のことが伝わる。

- 何を頼まれているかの見分け方。Kami として答えるか、このリポジトリを直すか
- 試し実行の段階なので、GitHub への書き込みと Slack への投稿は、頼まれてもしない
- 読む順番（`prompt.md` → `charter.md` → 3 つのメモ）と、読まないもの（確認問題と試し実行の結果。期待する答えが書いてあるため）

`!kami` の Playbook は作っていない。

## 2027 年の進め方の議論の一部として意見を集める

2026-12-23 に、[[idobata-bot]] に「[広聴AI2027](https://idobata-bot.kuboon.workers.dev/d/21f2a030-c235-4c5f-8a5d-2cc3413f360c)」を載せた。締め切りは 2027-01-01 0:00（日本時間）。2026-12-24 18:16 の時点で、意見はまだ 0 件。

**載せ方**：

- 憲章だけを載せるのではなく、「2027 年の広聴AI プロジェクトの進め方について議論したい」を前に出した。Kami の導入は、その中の一つの節にした。nishio の判断で、いどばた本家の「いどばた2027」に付いた意見を参考にした。その文書には、何にどう使えるかが見えないまま手段を聞かれても答えにくい、という意見が付いていた。文書が提供を前提にしているように見える、という意見も付いていた
- はじめは、進め方の文書と憲章を別々の文書にする案だった。nishio が「2 つに分けるのは面倒」として、1 つにまとめた。憲章の全文は、最後の付録に入れた
- 冒頭に、決定ではないことを書いた。西尾が要点を箇条書きで出し、AI が文章に整えたことも書いた。意見を書くときの AI の下書きは口調が強くなりやすいので、自分の言葉に直してから投稿するよう頼んだ。これは、「いどばた2027」に意見を書いた人の感想を受けたもの
- 付録の冒頭で、憲章の項目を 3 種類に分けて示した。印の無い項目は西尾の判断で書いたが、コミュニティの合意はまだ。`【要合意】` は、まだ誰も決めていない。`【要確認】` は、調べてから決める
- 載せたのは commit `8a98665` の時点の憲章。正本は GitHub のまま置く。付いた意見を受けて正本を直し、合意は Slack で取る。憲章の「5. 始め方」と README にも、そう書いた（`27a3379`）

**本文に書いた nishio の意見（決定ではない）**：

- v5.0.0 は、書籍の発売に合わせて出す
- ブラウザ版は、サーバ版と別のリポジトリで運用する。実装言語や方針への要件が違うので、モノレポにしないほうがよい、という考え。振る舞いが同じであることは、テストなどで保証する。「ブラウザ版（Serverless 版）」という名前には、まだ考える余地がある
- 入口の役割分担。ブラウザ版は手軽に体験する入口、サーバ版は組織内で繰り返し使う道具、CLI は再現できる比較と自動処理の道具
- 自治体のパブコメや意見募集に特化した支援を強めていくか（問いとして書いた）
- Kami を、広聴AI プロジェクトのマネジメントに取り入れる

**idobata-bot に載せるときに分かったこと**：

- 意見を付ける単位は、Markdown の一番上の階層のブロックである。箇条書きは丸ごとで 1 つ、表も丸ごとで 1 つになる。そのままでは、憲章の「しないこと」の 12 項目に、1 つずつ意見を付けられない。400 字を超える箇条書きは、idobata-bot に載せる版でだけ、項目ごとの段落に分けた（「・」や「（1）」で始まる）。表はそのままにした。こうすると単位は 131、本文は約 1 万 4 千字になった
- 単位の数は、登録の前に手元で数えられる。idobata-bot と同じ部品（remark-parse と remark-gfm）で Markdown を読み、一番上のブロックを数えればよい。登録した後に API が返した単位の数も 131 で、手元の数と合っていた
- 登録した版の本文を、ヘッドレスブラウザで API の応答から取り出した。手元の下書きと同じだった


## CodeRabbit のレビューの数え方

健康のチェックでは、PR がレビュー済みかどうかを数える。そのために CodeRabbit の挙動を確かめた（[[coding-agents]] の CodeRabbit の節にも書いた）。

- **数えるもの**：PR の最新の commit に付く CodeRabbit のチェック（check run）で見分ける。結果が success（「Finished」）ならレビュー済み、neutral（「Review rate limited」）なら未レビュー。pull request review や要約のコメントでは判断しない。指摘が無い時は pull request review が付かず、要約のコメントが「No actionable comments were generated in the recent review.」に書き換わるだけである。逆に、CodeRabbit が人の返信に答えると、まだレビューしていない commit にも pull request review の記録が残る（[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) で起きた）。[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) の 10 個の commit で、check run の結果が実際のレビューの有無と一致することを確かめた
- **同時に頼める数**：[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) に `@coderabbitai review` を一度に頼むと、2 本目より後は「Review limit reached」になった。待ち時間は 45〜60 分程度だった。間を空けて 1 本ずつ頼み直すと、6 本とも最新の commit がレビューされた。3 本（[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)・[#1284](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1284)・[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288)）は指摘つきの pull request review、残る 3 本は指摘なしの要約だった
- **「Already reviewed the last commit」**：最新の commit をレビュー済みの PR に `@coderabbitai review` を頼むと、こう返る。この返事は正しく、レビューが済んでいる印である
- **待ち時間は 45 分で足りないことがある**：[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) では、制限に当たってから 45 分ほど待って頼んでも、まだ「Review rate limited」だった。さらに 30 分待って頼み直すと通った

この 6 本は、指摘に対応したうえで、すべて 2026-12-20 に merge した（nishio の指示による admin の squash merge）。指摘の無かった [#1285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1285)〜[#1287](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1287) が先で、指摘のあった 3 本は修正後の commit が再レビューされてからである。人の approve は経ておらず、上の「CodeRabbit のレビューが付いていればレビュー済み」の運用を初めて使った例になる。

## Open Questions

- 会話をまたいでメモを覚えているか（確認の F1・F2）は、まだ試していない
- 練習用のリポジトリで、PR を出す作法（確認の C・D）も、まだ試していない
- 「頼む」に置かれたままの制約を、ソフトウェアの強制に移せるか。例えば、Devin の App の権限を 2 つのリポジトリに絞ると、ほかの Devin の作業も止まる

## Updates

- 2026-12-20 13:50：CodeRabbit の数え方を訂正した。初版では「pull request review が無ければ未レビュー」「要約だけの PR には `full review` が要る」と書いたが、指摘が無い時は要約が書き換わるだけで、[#1285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1285)〜[#1287](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1287) は最新の commit をレビュー済みだった
- 2026-12-20 16:05：見分け方をもう一度直した。要約のコメントや pull request review の有無ではなく、最新の commit に付く CodeRabbit の check run の結果（success / neutral）で見る
- 2026-12-24 18:16：「2027 年の進め方の議論の一部として意見を集める」の節を足した。版を `27a3379` に更新
- 2026-12-21 01:37：「健康の診断で貢献を数え損ねた」「Devin から Kami に話しかける入口」の節を足した。[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) を merge したことと、CodeRabbit の待ち時間を記録した。版を `8a98665` に更新
- 2026-12-28：main の ruleset に、1 件の approve に加えて必須チェック `merge-gate` を足した。admin が迂回できることは変わらない。[[testing]]
- 2026-12-29：本体の `issue-review.yml` が何もしないまま成功していた件は、2026-10-28 の棚卸しで確認済み（API キーが空で、38 回続けて「成功」になっていた。[[issue-backlog-audit-2026-10-28]]）。workflow は [#1353](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1353)（2026-12-28 merge）で削除された
