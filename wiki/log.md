# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-12 01:02] filing-back | 書籍の 2026 年（Web ブックの先行公開と出版準備）を振り返りに足した

- [[kouchou-ai-2026-year-in-review]] の 2 節に書籍の項を足した。原稿 repo は 2026 年に約 500 commit・10 人超で、6 月に各章へ AI レビューの校正、10 月に文章ルールと機械検査、11 月に「です・ます」統一と PDF・表紙の準備
- Web ブックは 12-12 時点でも先行公開ドラフト（目次は公開、各章は共有パスワード）。[[broad-listening-book]] に記録。発売日は未確認

## [2026-12-12 00:49] filing-back | 2026 年の振り返りに PR の外の動きを足した

- [[kouchou-ai-2026-year-in-review]] に 2 節を足した。大木さんの Issue 28 件（研究会の 14 件を含む）が現場の観測を運び、tokoroten さんは本体の外でブラウザ版・賛否スペクトラム・書籍・voice-policy-gap を AI とともに作っていた
- voice-policy-gap（12-05 公開、制度と声のズレを見つける手順書と道具）を [[tokoroten]] に記録。次に見るのは、本体の外で作られたものと本体をどうつなぐか

## [2026-12-11 23:59] filing-back | 2026 年の広聴AI を振り返るページを作った

- [[kouchou-ai-2026-year-in-review]] を作成。PR の 9 割を AI が書いた 1 年として、足りなくなったもの（人の注意・判断・確かめ方）と引いた線（人の時間を使う操作は AI の裁量外、訂正は仕組みに置く、例は仕様と同じ重さで点検する）をまとめた
- 残る問いは、nishio 以外の人がこの進め方で参加できるか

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
