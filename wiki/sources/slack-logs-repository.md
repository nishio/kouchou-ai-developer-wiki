---
title: "slack-logs リポジトリ(Slack ログ一次置き場)"
type: source
summary: "digitaldemocracy2030/slack-logs — dd2030 Slack public channel log の新しい一次置き場。raw は月次 canonical（約 2 か月遅れ）、mirror は raw の最新月と重なる rolling snapshot（2026-10 時点で直近 75 日）"
url: https://github.com/digitaldemocracy2030/slack-logs
last_checked: 2026-12-25
coverage: "11月26日06:29 JST同期のmirror（8aa4b8e1）。11月19日以降の広聴AI開発・アルゴリズム開発チャンネルを11月26日に読解。11月27日16:53 JST同期のmirrorで、11月26日06:00 JST以降の全チャンネルを11月28日に読解。12月25日までの全期間のログは、事例チャンネルのリンクつき投稿と検索だけ（全文の読解ではない）。raw固定なし"
sources:
  - slack-logs README.md
  - slack-logs mirror/sync.json
  - nishio-source-freshness-criterion-2026-06-02.md
  - slack-prance-event-broadlistening-session-2026-06-30.md
---

## What it is

`digitaldemocracy2030/slack-logs` は、dd2030 Slack の public channel ログを GitHub に蓄積する新しい一次置き場。[[nishio-source-freshness-criterion-2026-06-02]] の「Slack をいつ時点まで読んだかを明示する」運用では、今後この repo をまず見る。

README 上の設計は二層：

- `raw/`: 月次 canonical。`raw/slack/<channel_id>/<YYYY-MM>.jsonl.gz` に public channel のメッセージと thread を保存する。保全用で、2026-06-30 確認時点では 2025-01〜2026-04、2026-10-21 確認時点では 2026-08 までが入っている。thread の後からの返信を取りこぼさないよう、毎月 1 日に実行月の 2 か月前の月を取得する（`slack-backup.yml` の既定）ので、最新月は常に約 2 か月遅れる。
- `mirror/`: rolling snapshot。`mirror/slack/<channel_id>.jsonl.gz` に直近の一定期間（window）を保存し、`mirror/sync.json` に最終同期時刻、window、channel 数、message 数が入る。6 時間ごとに同期する現状確認用で、履歴保全ではなく上書きされる。window は 2026-06-30 時点では 14 日だったが、raw の末尾との間に、どちらにも無い期間（盲点）ができていた。そこで slack-logs の [PR #6](https://github.com/digitaldemocracy2030/slack-logs/pull/6)（2026-08-21 merge）が、raw の最新月と常に重なるよう 75 日に広げた（月次の取得が毎回成功している前提。失敗すると slack-logs に Issue が自動で立つ）。実際の範囲は `mirror/sync.json` の `window_days` / `window_oldest` で確かめる。
- `state/` と `mirror/users.json`: Slack user id を表示名へ解決するための `users.list` snapshot。canonical を読む時は同月の `state/users-<YYYY-MM>.json`、mirror を読む時は `mirror/users.json` を使う。

`nishio/oss_weekly_reporter` は週次 AI report / GitHub report 生成の系統（2026-10-22 に更新停止。2026-10-21 週までの過去分のみ。Slack 本文は全期間 slack-logs の `raw/` に埋め戻し済み）。Slack raw の最新一次確認は `slack-logs` の `mirror/` と `raw/` を優先する。

## Freshness marker

次の値は 2026-06-30 の初回 marker（当時の mirror は 14 日窓）。その後の最新の marker は、冒頭の `last_checked`・`coverage` と `## Updates` にある。

この source の初回の鮮度基準は、**2026-06-30 19:04 JST に `work/slack-logs` を re-pull し、`main@7c17dd3` まで fast-forward した時点**。`mirror/sync.json` は `synced_at=2026-06-30T09:54:03.075042+00:00`、`window_days=14`、`window_oldest=2026-06-16T09:54:03.075042+00:00`、`window_latest=2026-06-30T09:54:03.075042+00:00`、`channel_count=58`、`message_count=541` だった。

2026-06-30 確認時点の広聴AI関連 channel は次の ID で引ける：

- `C08F7JZPD63`: `2_開発_広聴ai`
- `C08PX74S5T4`: `2_開発_広聴ai_アルゴリズム開発`
- `C08JQEUR79U`: `8_開発_広聴ai_github`
- `C08VDRM8012`: `8_開発_広聴ai_figma`
- `C08UYDUBMG8`: `7_広聴ai読書会`
- `C08K4CUB12T`: `2_広報_pr`
- `C08LJ9T5MLY`: `1_事例紹介_全体`
- `C0B4L1JB8RM`: `dd_prance_event2026`

## How to read

最新状態を確認する時は、まず local clone を更新する：

```bash
git clone https://github.com/digitaldemocracy2030/slack-logs.git work/slack-logs
cd work/slack-logs
git pull --ff-only
jq 'del(.channels)' mirror/sync.json
```

直近（2026-10 時点で 75 日。範囲は `mirror/sync.json` で確かめる）を見るなら `mirror/` を使う。例：

```bash
python3 - <<'PY'
import gzip, json, datetime
path = "mirror/slack/C08F7JZPD63.jsonl.gz"
with gzip.open(path, "rt", encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        if "ts" not in row:
            print(row)
            continue
        ts = datetime.datetime.fromtimestamp(float(row["ts"]), datetime.timezone.utc)
        print(ts.isoformat(), row.get("user"), row.get("text", "")[:200])
PY
```

古い月の stable な根拠は `raw/slack/<channel_id>/<YYYY-MM>.jsonl.gz` を読む。`mirror/` は上書きされるので、そこから得た観測を wiki に残す時は commit、`synced_at`、window、channel ID を併記する。

JSONL の 1 行目は channel metadata、2 行目以降が Slack API 由来の message / thread reply である。message の `user` は `U...` の user id なので、人名や handle が論点になる時は `mirror/users.json` または同月の `state/users-YYYY-MM.json` で解決する。ただし wiki に残す時は、発言者名そのものが判断に必要な場合だけ残し、通常は channel / 日付 / 論点の要約に落とす。

`raw/` は保全層だが 2 ヶ月遅延が前提で、直近 2 ヶ月は入らない。その期間は 75 日窓の `mirror/` が raw の最新月と重なって補うので、両方を見れば途切れない（mirror を直近 14 日分だけ読んで raw に移ると、その間の発言を「無い」と見落とす）。直近論点は `mirror/`、古い確定議論は `raw/`、GitHub activity と合わせた週次流れ（2026-10-21 週まで）は `oss_weekly_reporter` という三分法で読む。

## 2026-06-30 Observation

`mirror/` の直近14日では、広聴AI本体 channel は実装論点としては静かだった：

- `#2_開発_広聴ai`: 2026-06-26 に Hal Seki が「横浜型ブロードリスニング」/ Yokohama Hack! の募集を共有。市民意見の収集・分析・検討のうち「収集」手法の課題解決を目的にしたソリューション募集として読める。詳細は [[slack-yokohama-hack-2026-06-26]]。2026-06-30 には nishio が Codex `/goal` を広聴AIで試す案と、全力で走らせず状況把握と LLM Wiki / Doc 更新を中心にする運用案を共有。
- `#2_開発_広聴ai_アルゴリズム開発`: 2026-06-29 に tokoroten が embedding アルゴリズム見直しの文脈で、ベクトル検索 / embedding 最前線の資料、Spherical K-means、Faiss K-means に言及。
- `#8_開発_広聴ai_github`: 2026-06-27 に GitHub bot message が 1 件。PR [#903](https://github.com/digitaldemocracy2030/kouchou-ai/issues/903) の docs inventory と同時期。
- 全 channel keyword pass では、`#dd_prance_event2026` に 8/2 イベントの国会 / 地方自治 broad listening 実践セッション計画があり、奈良 / 舞鶴2040 を含む実践 lane の候補・注意点として読めた。詳細は [[slack-prance-event-broadlistening-session-2026-06-30]]。

つまり 2026-06-16〜06-30 の Slack では、広聴AI本体の新しい実装論点は大きく増えておらず、現在進行形の code 状態は GitHub open PR / issue と議事録で補う必要がある。一方で、AI エージェント運用は「先に状況把握と wiki / docs 更新」という速度制御の方針が Slack 上でも明示され、8/2 実践 lane は public case map の優先順位を調整する lead として追加で読める。

## Relationship to oss_weekly_reporter

`oss_weekly_reporter` は、週次 AI 要約と GitHub 活動まとめがあるため、流れを掴むにはまだ便利。ただし Slack raw の一次 source としては、今後 `digitaldemocracy2030/slack-logs` を優先する。

使い分け：

- 最新 Slack 発言: `slack-logs` の `mirror/`
- 2ヶ月以上前の Slack 発言: `slack-logs` の `raw/`
- 週次で GitHub / Slack をまとめて眺める: `oss_weekly_reporter` の `ai_reports/`
- 過去に wiki 化済みの週次 source: `weekly-log-*` ページを freshness marker として読む

置き換えは一括で行わない。既存 `weekly-log-*` source は、その週の AI 要約 / GitHub activity つき観測として残し、新しく Slack 発言そのものを確認する時だけ `slack-logs` の `raw/` / `mirror/` を一次参照にする。

## Open Questions

- `slack-logs` の `raw/` が 2026-05 以降を取り込んだ後、既存の `oss_weekly_reporter` 由来 weekly source とどのページで cross-reference するか。
- `mirror/` 由来の観測をどの粒度で source 化するか。上書きされるため、重要な観測は commit hash と一緒に wiki / raw snapshot 側へ固定する必要がある。

## Updates

- 2026-12-29: 本文を読んだ最新の範囲を更新した。2026-11-28 に、11月26日以降の全チャンネルを読んでいる（[[current-status-2026-11-28]]）。2026-12-25 には、活用事例を集めるため全期間のログから事例チャンネルの投稿と広聴AIの利用に触れた投稿を拾った（全文の読解ではない。[[kouchou-ai-use-cases-2026-12-25]]）。2026-10-23 の項の PR #10・#12 のリンク先を、slack-logs の PR に直した。
- 2026-11-26。11月19日以降の開発・アルゴリズム開発チャンネルを読解。ブラウザ版を初回用に案内する方向と、散布図の輪郭が重なる問題の検討を確認した。期間内の本文はコミットで参照できる。[[current-status-2026-11-26]]。[同期時点の記録](https://github.com/digitaldemocracy2030/slack-logs/blob/8aa4b8e1/mirror/sync.json)

- 2026-10-23: `nishio/oss_weekly_reporter` は 2026-10-22 に workflow を無効化した（Slack 本体は本 repo に移行済み、週次要約・GitHub スナップショットは今後使わないと nishio が判断）。その前に、reporter にしか無かった Slack 本文を本 repo の `raw/` へ全部埋め戻した（2025-04〜2026-02 は PR [#10](https://github.com/digitaldemocracy2030/slack-logs/pull/10)、2025-03・改名/アーカイブ/削除チャンネル・2026-03-01〜03-12 は PR [#12](https://github.com/digitaldemocracy2030/slack-logs/pull/12)。削除済みチャンネルは `raw/slack/deleted-<旧名>/`）。Open Questions の「GitHub weekly activity の source を継続するか」は継続しない側に決着した。
- 2026-10-21: GitHub 上の slack-logs（main `189782de`。mirror は `synced_at=2026-10-20T21:27:48Z` の 75 日窓、raw は 2026-08 まで）と README・workflow を読み取りで確認し、14 日窓のままだった summary・本文を訂正。75 日への変更は slack-logs の [PR #6](https://github.com/digitaldemocracy2030/slack-logs/pull/6)（2026-08-21）。2026-09-07 の時点で raw に 2026-08 があったのは 2026-08-20 の先行取得のためで、約 2 か月遅れは今も設計どおり。Updates の見出しを 1 つにまとめた
- 2026-10-05: repo `77439607`、同期は2026-10-05 06:10 JST、75日窓。開発・アルゴリズムchannelと関連channelの9月以後の論点を確認し、選んだchannelの本文を `raw/catchup-2026-10-05/` に固定した。
- 2026-10-05: 読解範囲・Flex切替・利用事例・戦略議論の観測は [[catchup-2026-10-05]]、現在地は [[current-status-2026-10-05]] を参照。全channel精読ではない。
- 2026-09-07: 最新mirrorは75日窓（6月24日〜9月7日）へ変わり、canonical rawは8月分まで存在する。上記の14日窓・2ヶ月遅延は過去観測として読む。今回の読解範囲・commit・固定snapshotは [[slack-issues-2026-09-07]] を参照。
- 2026-06-30 19:04 JST: `work/slack-logs` を `main@7c17dd3` へ fast-forward し、`synced_at=2026-06-30T09:54:03Z` / message_count 541 まで確認。全 channel keyword pass で `#dd_prance_event2026` の 8/2 実践 lane を [[slack-prance-event-broadlistening-session-2026-06-30]] に切り出した。
- 2026-06-30 18:29 JST: `work/slack-logs` を re-pull し、`main@341cf80` / `synced_at=2026-06-30T04:12:50Z` から変化がないことを再確認した。
- 2026-06-30: README / sync metadata / users snapshot を再確認し、user id 解決、広報・事例 channel ID、raw / mirror / oss_weekly_reporter の三分法を追記。
- 2026-06-30: 初回作成。`digitaldemocracy2030/slack-logs` を `work/slack-logs` に clone / pull し、README と `mirror/sync.json`、広聴AI関連 channel の mirror を確認した。
- 2026-06-30: 2026-06-26 の横浜型ブロードリスニング共有を [[slack-yokohama-hack-2026-06-26]] に切り出した。

- 2026-11-07: Open Questions から除去 — 「GitHub report は `slack-logs` には無いので、GitHub weekly activity の source は `oss_weekly_reporter` を継続するか、GitHub live state から都度生成するか。」。reporterの週次要約・GitHub snapshotを今後使わないという西尾判断で停止済み。（根拠: 0f2ebe6:wiki/sources/slack-logs-repository.md:110（既存 Updates））。
