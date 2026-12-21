---
title: "いどばた本体の Dependabot alert をまとめて解消した記録 2026-12-20"
type: analysis
summary: "いどばた本体の Dependabot alert をまとめて解消した記録。2026-12-21 に idobata-developer-wiki へ移した。広聴AIの依存更新に当てはまる点だけをここに残す"
status: moved
moved_to: https://nishio.github.io/idobata-developer-wiki/analyses/idobata-dependabot-fix-2026-12-20
sources:
  - idobata.md
  - security-maintenance.md
---

このページは 2026-12-21 に [いどばた開発者Wiki](https://nishio.github.io/idobata-developer-wiki/) へ移した。本文は **[移転先](https://nishio.github.io/idobata-developer-wiki/analyses/idobata-dependabot-fix-2026-12-20)** にある（移す前の版はこの repo の git の履歴にある）。

## 広聴AI 本体への示唆

- 広聴AI は pnpm なので、npm 固有の挙動（override が lockfile の既存エントリを消さないと効かない、npm の版で lockfile の形が変わる、依存の配置が変わると Dockerfile が壊れる）はそのままは当てはまらない。pnpm の override の扱いは [[security-maintenance]] の Updates にある
- 当てはまるのは 2 つ。mongoose 9 の pre フックのように、DB・外部サービスに触れるテストが無い部分ほど、依存のメジャー更新は型定義と移行ガイドを読むこと。main と並べて実際に動かして比べること
- `work/` の clone では、親ディレクトリ（この wiki の root）の `node_modules` で依存の欠けが隠れる（[[gotchas]]）

## Updates

- 2026-12-21: idobata-developer-wiki へ移し、このページは行き先と広聴AIに関わる要点だけにした
