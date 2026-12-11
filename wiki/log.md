# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-11 17:50] filing-back | idobata-bot から広聴AIが取り入れられること

- [[idobata-bot-lessons-for-kouchou-ai-2026-12-11]] を作成。remote MCP にするときに確かめる項目（署名・種類・宛先・scope、Web と同じ権限確認、鍵への束縛）と、LLM 対話の費用を抑える作り（固定 prefix のキャッシュ、迷ったら通す前段フィルタ、履歴をサーバーに置かない）
- 次に見るのは、広聴AIで remote MCP を進めるときに利用者を区別する IdP を何にするか

## [2026-12-11 16:53] ingest | いどばたの 2 つのモジュールと idobata-bot の repo を読む

- いどばた本体の README（main `390ea722`）から、ビジョン（テーマへの意見から論点を抽出）と政策（施策案への改善提案を GitHub の PR に）の 2 通りの使われかたを [[idobata]] に追記
- kuboon の [[idobata-bot]]（main `82a2dc2`）を新しい entity に。GitHub を使わず版と段落を自前で持ち、似た意見を投稿前に示す。文書オーナー向けの remote MCP を OAuth で出す。観測は [[idobata-and-idobata-bot-repos-2026-12-11]]
- remote MCP の認証の実装例として [[server-admin-api-and-mcp-2026-11-25]] の Updates に足した

## [2026-12-11 02:21] filing-back | lint で、答えの出た問いと `#1280` の merge の書き漏れに印

- 機械 lint は孤立 1（[[yandex-strike-jp-sns-bot-claim-verification-2026-10-13]]。広聴AI の開発とは別の話題で、どこからも引かれていない。置き場を移すかは人が決める）のほかは無検出。意味の点検は 12-04 03:06 の前回以降に変わった 8 頁に絞った
- [[security-maintenance]] の Open Questions の「範囲 override なら Dependabot が自力で上げられるか」に、12-04 の Updates で答えが出たことを足した。[[gotchas]] の完全固定 override の節の末尾は、この問いを未決として指したまま
- [[meeting-report-draft]] の「override の固定先から続けて出る」に、`#1280` が 12-04 に merge され 5 件とも fixed になったことを足した（項目は「未 merge」のままだった）

## [2026-12-05 12:43] filing-back | Polis の参加者地図の試用ページを公開

- 1 ファイル HTML を個人 repo から GitHub Pages で公開した。例のデータで開けるほか、手元の CSV も読める。[[polis-participant-map-design-2026-11-25]]・[[meeting-report-draft]]

## [2026-12-04 23:28] filing-back | `#1280` が main に入り、Dependabot が transitive 依存を上げられない原因が分かった

- 12-04 の 5 件は fixed（open 0 件）。Dependabot は版付きの `pnpm update <pkg>@<版>` を使い、pnpm は transitive 依存ではそれを無視するので、override の形を変えても自動の PR は出ない。[[security-maintenance]]

## [2026-12-04 23:16] filing-back | 輪郭の重なりの Issue（`#1259`）を close

- 本体・ブラウザ版とも分割方式が入り残件が無いので、nishio の指示で close。完了コメントに確かめた値と未確認事項（モバイル実機の計算時間）を残した。[[scatter-cluster-contours-2026-11-25]]・[[meeting-report-draft]]

## [2026-12-04 22:38] filing-back | 12-04 に出た Dependabot alert 5 件を PR `#1280` にした

- 完全固定の override を範囲 override に、範囲 override の固定先を修正版に上げ、override の外のものは lockfile の行だけ上げた（未 merge）。[[security-maintenance]]・[[meeting-report-draft]]
