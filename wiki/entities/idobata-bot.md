---
title: "idobata-bot(文書への意見募集。kuboon の PoC)"
name: idobata-bot
summary: "kuboon の個人 repo の意見募集サービス（PoC）。文書を読んだ AI と対話して意見を定型化し、似た意見は投稿前に示す。いどばた政策と違い GitHub を使わず版と段落を自前で持ち、文書オーナー向けの remote MCP を OAuth で出す"
type: entity
sources:
  - idobata-and-idobata-bot-repos-2026-12-11.md
---

## What

> いどばたの側から見た記述（試した結果を含む）は [いどばた開発者Wiki の idobata-bot](https://nishio.github.io/idobata-developer-wiki/entities/idobata-bot) にある。このページは広聴AIとの接点を中心に残す。

**idobata-bot** は [[kuboon]] の個人 repo [kuboon/idobata-bot](https://github.com/kuboon/idobata-bot) で作られている、文書への意見募集サービス。トップページで proof of concept と明示している。2026-10-28 に作られた。[[idobata-and-idobata-bot-repos-2026-12-11]]より

読者は、文書を読み込んだ AI と対話して意見を聞き出してもらい、対象の段落・立場・タイトル・本文の形にして投稿する。似た意見があれば AI が対話の中で示し、賛同や、その意見への応答として書くことを勧める。集めた後に AI でまとめることはしない（一部の意見が黙殺される懸念があるため）。

## いどばたとの関係

[[idobata]] の 2 つのモジュールのうち、**いどばた政策**（施策案への改善提案を GitHub の PR にする）と同じく「文書に意見を付ける」使われかたをする。違いは、GitHub を裏側に使わず、文書の版・段落・意見を自前の DB で持つこと。これで Markdown 以外の文書にも広げられるようにする。[[idobata-and-idobata-bot-repos-2026-12-11]]より

## 構成の要点

- Remix v3 + Deno、Cloudflare Workers・D1・Workers AI
- 認証は kuboon の IdP（id.kbn.one）。Web は DPoP、MCP は OAuth 2.1 の Bearer token
- 段落 ID を `<!-- #ID -->` の行としてオーナーの Markdown に見せ、版をまたいで意見を引き継ぐ
- 対話の履歴はブラウザだけに置き、サーバーは保存しない
- 文書オーナー向けの remote MCP（`/mcp`、ツール 11 個）。Web API と同じ関数とオーナー確認を使う

詳細は [[idobata-and-idobata-bot-repos-2026-12-11]]。

## kouchou-ai との接点

- 広聴AIの MCP の段階導入案 [[server-admin-api-and-mcp-2026-11-25]] で「remote にする段階で設計する」とした認証の、外部 IdP の OAuth による実装例
- 「投稿前に重複を防ぐ」設計は、広聴AIの「集めた後に地図にする」方式と相補的。組み合わせ方は未検討
- 広聴AIが取り入れられること（remote MCP の認証で確かめる項目、LLM 対話の費用の抑え方）は [[idobata-bot-lessons-for-kouchou-ai-2026-12-11]]

## 次の意見募集を、だれに、どの道具で（考えの途中、2027-01-02）

nishio は、広聴AI 2027 の次の募集を、メンテナではなく、もっと広い範囲の人に答えてもらうのがよさそうだと考えている。idobata-bot がよいのか、何を問うのかは、まだ言葉になっていない。メンテナ向けとユーザ向けを分ける線もある。**急がず、保留にしている。**

AI の整理（決まっていない）：

- メンテナには叩き台への反論を、ユーザには体験や困りごとを聞きたい。後者には叩き台がまだ無いので、idobata-bot より、いどばたビジョンか、直接話を聞く方が合いそう
- ユーザに先に聞き、出てきた困りごとから叩き台を作り、メンテナが議論する、という順番がありうる
- idobata-bot で広く募るなら、投稿にパスキーの登録が要ることと、意見がたまると会話が止まる不具合（[Issue 40](https://github.com/kuboon/idobata-bot/issues/40)）が壁になる

## Updates

- 2027-01-02: 「広聴AI2027」は意見 11 件で締め切った。意見を憲章の修正に反映した記録は [[kami-of-kouchou-ai-charter-2026-12-20]] の「集まった意見と、憲章の直し」
- 2026-12-25（lint）: 広聴AI の 2027 年の進め方についての意見募集に、実際に使っている（「広聴AI2027」、2026-12-23 に掲載、締め切りは 2027-01-01 0:00）。載せる時に分かった、意見を付ける単位の決まり方も [[kami-of-kouchou-ai-charter-2026-12-20]] にある
- 2026-12-21: いどばた開発者Wiki への行き先を足した
- 2026-12-11: 初回作成（main `82a2dc2` を読んだ）
- 2026-12-11: 広聴AIが取り入れられることを考察ページに分けた
