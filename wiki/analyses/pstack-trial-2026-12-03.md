---
title: エージェント用ワークフロー集 pstack の試用 2026-12-03
type: analysis
summary: "コーディングエージェント用のワークフロー集 pstack を、起動時の自動ルーティングを切って一部のスキルだけ使う形で試した。実アプリを動かして確かめる検証スキルを本体向けに生成し、旧形式の出力ファイルを開くと公開ビューアのレポート画面全体が「API接続エラー」になる不具合を見つけた"
sources:
  - source-code.md
---

# エージェント用ワークフロー集 pstack の試用 2026-12-03

対象: kouchou-ai main `9dfdaec6`。本体のコードは変更していない。生成した検証スキルは実験ブランチ `experiment/pstack-verify-skill`（未 push）に置いた。[[source-code]]より

## pstack とは

Cursor の Lauren Tan さんが作った、コーディングエージェント用のワークフロー集（MIT ライセンス）。作業の種類ごとの手順（バグ修正・調査・機能追加など 22 種）、原則 24 本、個別のスキル約 44 本からなる。中心にあるのは「ビルドが通った」では足りず、実物で確かめるという考え方。Claude Code と Codex 向けには Michael Denyer さんによる非公式の移植版 `pstack-claude` がある（今回は 0.9.169）。

## 導入の判断

一式を常に有効にするのは見送り、一部のスキルを名前で呼ぶ時だけ使う形にした。

- 移植版は、セッションの開始・再開・compact のたびに「複数ファイルに触る作業なら `poteto-mode` を通せ」という指示を差し込む hook を持つ。この wiki の作業はページ・index・log の 3 ファイルに触るのが普通なので、ほぼ毎回重い手順に回される。環境変数 `PSTACK_SESSION_HOOK=off` で止め、止まることを確かめた
- `shipping`・`autopilot-full` などの手順は CI が不安定でも PR を land まで進める作りで、merge や人の手を使う操作は人が決めるというこの repo の運用と合わない。使わない
- 文章系のスキル（`unslop`・`technical-writing` など）は英語向けで、日本語をデフォルトにする方針と合わない
- 定期観測は既存の `catchup` スキル、設計方針は [[design-principles]] が担っている
- 導入はこの wiki の clone 内だけ（Claude Code の local scope）にした。それでもスキルの説明文だけで、セッションごとに約 5,700 トークンを常に使う

候補にしたのは `create-verification-skill`（下記）、`interrogate`（差分を複数の視点で崩しにかかるレビュー）、`why` / `architect`（設計の経緯の調査と、関数の境界をまたぐ変更の事前設計）。

## 試用: 実アプリを動かす検証スキルの生成

`create-verification-skill` は、対象 repo を調べて「アプリを起動し、利用者と同じ操作で機能を動かし、証拠を残す」ための repo 専用スキルを作る手順。本体向けに作り、手順どおり一度通しで実行してから渡した。

- 既存の Playwright E2E（`test/e2e/`）はダミーサーバーに向けて動く。生成したスキルは、本物の API がファイルから読んだレポートを、本物の公開ビューアで開く。間をモックしない。[[testing]] に記録した「mock のテストは緑なのに実 SDK の経路が壊れていた」という型を拾うための道具になる
- 構成は起動（`up.sh`）・健全性の確認（`doctor.sh`）・操作（`drive-viewer.mjs`）・片付け（`down.sh`）と、機能ごとの手順書（feature map）。Docker を使わず、API と Next.js を別ポートで直接起動する。この環境では 3000 番を別のアプリが使っていて、ディスクの残りも Docker イメージ 3 つを作るには心許なかった
- 通した操作は 4 本。レポート一覧から開いて散布図が描かれる・階層と一覧の表示に切り替える・意見を検索する、の 3 本が通った。検索は、画面に出た一致件数（「学習」で 2,318 件）を API が返すデータから別に数えた件数と照らした
- 起動と片付けのスクリプトは最初の版で 2 回間違えた。背景プロセスの記録を誤って `up.sh` が終わらなかったこと（片付けも別のプロセスを止めようとしていた）と、健全性確認が `pipefail` のせいで正常な状態を失敗と判定したこと。どちらも実行して初めて分かった。「生成したスキルは一度実行するまで下書き」という pstack の手順は、ここで効いた

## 見つかったこと

1. **旧形式の出力を開くとレポート画面全体が壊れる**。repo に同梱されている `example-hierarchical-polis` の出力には `comment_num`（コメント数）が無い。API はこの値を整数の時だけ公開用の結果に含め（`analysis_core/public_result.py`）、ビューアは値があるものとして `comment_num.toLocaleString()` を呼ぶ（`components/report/Analysis.tsx`、OGP 画像の `app/[slug]/_op-image.tsx` も同じ）。今のパイプラインの出力には必ずあるので、影響は同梱のサンプルと、かなり古いレポートに限られる
2. **描画のエラーが「API接続エラー」として出る**。上の例外はレポート画面のエラー境界に捕まり、画面全体が「API接続エラー」と、環境変数やネットワークを疑う助言に置き換わる。API は正常に応答しているので、読者や運営者を誤った方向へ案内する。1 より広く効く
3. **Next.js 16.4 の `next dev` が repo にファイルを書く**。起動するたびに `apps/public-viewer/AGENTS.md` と `apps/admin/AGENTS.md` を作り、`next-env.d.ts` を書き換える（`next.config` の `agentRules: false` で止まる、と Next.js 自身が表示する）。開発者が誤ってコミットしうる
4. E2E のフィクスチャの README は「意見 3 件」と書いているが、実際のファイルは 9,568 件ある
5. 本体の `.gitignore` は `.claude/` を丸ごと除外している。pstack が置き場所に決めている `.claude/skills/verify/` は、このままでは本体にコミットできない。本体はツールに依存しない `skills/` に手順を置く方針なので、取り込むなら置き場所を合わせる必要がある

## Open Questions

- 検証スキルを本体に入れるか。入れるなら置き場所（`skills/` か `.claude/skills/`）と、Docker を使う手順との関係を決める
- レポート作成（管理画面からパイプラインを回す流れ）はまだ操作していない。社内のローカル LLM を使えば通せる見込み
- pstack の残りの候補（`interrogate`・`why`・`architect`）は未試用。1〜2 週間使ってから、残すか外すかを決める

## Updates

- 2026-12-03: nishio の指示で、見つかったことの 1 を [#1275](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1275)、2 を [#1276](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1276) として本体の Issue にした（どちらも bug・Client）
- 2026-12-03: [#1275](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1275) を [#1277](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1277)（未 merge）で直した。生成した検証スキルをそのまま修正の確認に使い、旧形式のレポートを開く操作が失敗から成功に変わることを確かめた
- 2026-12-03: [#1276](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1276) を [#1279](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1279)（未 merge）で直した。検証スキルの環境を使い、描画エラーと API の取得失敗で Next.js が渡すエラーの違い（`digest` の有無）を開発モードと本番ビルドの両方で確かめてから実装した
- 2026-12-04（lint）: [#1277](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1277) は 12-04 に nishio が merge し（`7229e672`）、[#1275](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1275) は閉じた。上の「未 merge」はその前の記録。経緯は [[meeting-report-draft]]
- 2026-12-29: [#1279](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1279) も 2026-12-04 に merge され、[#1276](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1276) は閉じた
- 2026-12-31: [#1279](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1279) が `digest` の有無で見分ける理由と限界を足した（2026-12-03 の会話記録による）
  - 専用のエラークラスを投げて見分ける案は、本番では効かない。サーバーで投げた例外は中身が伏せられ、画面側には `digest` しか届かない
  - 公開ビューアの部品の描画の例外は、本番ビルドではブラウザで描き直した時の例外（`digest` なし）として届いた。サーバーだけで動く部品の例外は `digest` 付きで届くので、今も「API接続エラー」と表示される
- 2026-12-31: 試用の現状。12-17 頃に予定していた「残すか外すか」の判断はまだしていない。検証スキルは実験ブランチ `experiment/pstack-verify-skill` に commit 1 つで、この機械の中だけにあり（未 push）、main から 104 commit 遅れている。その後 main には、外部の AI だけを偽物にする通しの E2E が入った（[[testing]]）ので、取り込むかを決める時は役割の重なりも見る
