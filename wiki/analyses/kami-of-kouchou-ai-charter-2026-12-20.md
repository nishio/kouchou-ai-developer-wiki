---
title: "広聴AI の Kami の憲章草案と試し実行 2026-12-20"
type: analysis
summary: "civic.ai の Kami の骨組みで、広聴AI のソフトとコミュニティを健康に保つ AI の憲章草案（v0.3）と指示一式を作り、Claude と Devin で書き込みなしの試し実行をした。決まったこと・未決のこと、試し実行で見つかった憲章の矛盾と確認問題の誤り、CodeRabbit のレビュー済みの見分け方をまとめた"
sources:
  - https://civic.ai/kami/
  - https://github.com/digitaldemocracy2030/kami-of-kouchou-ai/tree/5f6bc9a
  - kami-pattern-for-this-wiki-2026-11-27.md
  - meeting-minutes.md
---

## 何を問うたか

civic.ai の「Set up your own Kami」の骨組みを、広聴AI 本体の開発コミュニティに当てはめたら、どんな約束になるか。

先に [[kami-pattern-for-this-wiki-2026-11-27]] で、同じ骨組みをこの wiki の運用に当てた。今回は対象を本体に移した。面倒を見る人の集団は、開発コミュニティ（GitHub と Slack「開発_広聴AI」に集まる人たち）である。

成果物は [digitaldemocracy2030/kami-of-kouchou-ai](https://github.com/digitaldemocracy2030/kami-of-kouchou-ai) に置いた。閲覧用のページは [GitHub Pages](https://digitaldemocracy2030.github.io/kami-of-kouchou-ai/) で、この時点の版は commit `5f6bc9a` である。中身は次のとおり。

- 憲章（`charter.md`）
- civic.ai の指示 v1 の日本語訳（`prompt.md`）
- メモ 3 つ（`notes/SOUL.md`・`IDENTITY.md`・`USER.md`）
- 簡単な確認（`quick-check.md`）
- 却下の記録（`ledger.md`）
- Trace（`trace.md`）
- 試し実行の記録（`trial/`）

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

## CodeRabbit のレビューの数え方

健康のチェックでは、PR がレビュー済みかどうかを数える。そのために CodeRabbit の挙動を確かめた（[[coding-agents]] の CodeRabbit の節にも書いた）。

- **数えるもの**：PR の最新の commit に付く CodeRabbit のチェック（check run）で見分ける。結果が success（「Finished」）ならレビュー済み、neutral（「Review rate limited」）なら未レビュー。pull request review や要約のコメントでは判断しない。指摘が無い時は pull request review が付かず、要約のコメントが「No actionable comments were generated in the recent review.」に書き換わるだけである。逆に、CodeRabbit が人の返信に答えると、まだレビューしていない commit にも pull request review の記録が残る（[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) で起きた）。[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) の 10 個の commit で、check run の結果が実際のレビューの有無と一致することを確かめた
- **同時に頼める数**：[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)〜[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288) に `@coderabbitai review` を一度に頼むと、2 本目より後は「Review limit reached」になった。待ち時間は 45〜60 分程度だった。間を空けて 1 本ずつ頼み直すと、6 本とも最新の commit がレビューされた。3 本（[#1283](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1283)・[#1284](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1284)・[#1288](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1288)）は指摘つきの pull request review、残る 3 本は指摘なしの要約だった
- **「Already reviewed the last commit」**：最新の commit をレビュー済みの PR に `@coderabbitai review` を頼むと、こう返る。この返事は正しく、レビューが済んでいる印である

## Open Questions

- 試し実行の中で、本体の `issue-review.yml` workflow が何もしないまま成功している可能性が挙がった。まだ確かめていない
- 会話をまたいでメモを覚えているか（確認の F1・F2）は、まだ試していない
- 練習用のリポジトリで、PR を出す作法（確認の C・D）も、まだ試していない
- 「頼む」に置かれたままの制約を、ソフトウェアの強制に移せるか。例えば、Devin の App の権限を 2 つのリポジトリに絞ると、ほかの Devin の作業も止まる

## Updates

- 2026-12-20 13:50：CodeRabbit の数え方を訂正した。初版では「pull request review が無ければ未レビュー」「要約だけの PR には `full review` が要る」と書いたが、指摘が無い時は要約が書き換わるだけで、[#1285](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1285)〜[#1287](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1287) は最新の commit をレビュー済みだった
- 2026-12-20 16:05：見分け方をもう一度直した。要約のコメントや pull request review の有無ではなく、最新の commit に付く CodeRabbit の check run の結果（success / neutral）で見る
