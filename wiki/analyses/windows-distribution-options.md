---
title: "Windows向け配布形態の4段階整理"
name: windows-distribution-options
type: analysis
summary: "非専門家 Windows ユーザー向けの kouchou-ai 配布形態を、`setup_win.*` スクリプト / ランチャー exe / デスクトップアプリ / 完全単体 exe の 4 段階で整理。2026-06-01 定例では、短期は手元 Windows 起動より Azure 体験環境を優先しつつ、Windows standalone と local LLM route は探索を続ける位置づけになった"
sources:
  - windows-distribution-gpt-brainstorm-2026-05-22.md
  - meeting-minutes.md
  - source-code.md
  - github-dev-docs.md
  - windows-powershell-default-installation.md
  - windows-setup-encoding-decision.md
  - docker-engine-wsl2-alternative-2026-05-23.md
  - slack-windows-single-exe-2026-05-31.md
  - node-runtime-free-windows-exe-2026-05-31.md
  - github-pr-891-live-2026-06-30.md
  - pr-891-standalone-packaging-scope-2026-06-30.md
  - slack-municipal-pc-wsl2-2026-10-05.md
---

## 問い

[[kouchou-ai|広聴 AI]] を **Windows の非専門家にも届ける** ときに、どの粒度の「配布物」を正規入口にすべきか。`setup_win.bat` のような shell script レベルで止めるのか、独立した `kouchou-ai-launcher.exe` を作るのか、最終的に Docker 不要の単体 exe まで持っていくのか、という選択肢の差を整理する。

`usage-modes` の 2 軸（非専門家向け Web UI / 研究者・データサイエンティスト向け CLI）のうち、本 analysis は **非専門家向け Web UI モードの配布** に絞る。研究者向けは [[usage-modes]] が示すとおり `Mac/Linux + CLI`、Windows 研究者は `WSL2/Docker` 寄せで割り切れる。

2026-06-01 定例での補正として、非エンジニアの「組織内デモ役」に手元 Windows マシンで起動させる方向へ寄せすぎると複雑になるため、短期は Azure デモ環境で「見せる」導線を優先する方がよい、という判断が出た。一方で tokoroten からは Windows standalone を試す方向性も出ており、ローカルマシン + local LLM でデータを外に出さず分析できる将来価値は残る。したがって Windows 配布は **短期の普及導線ではなく、中長期の privacy / offline route** として見る方が現在地に近い。[[meeting-minutes]]より

## 4 段階の配布形態

[[windows-distribution-gpt-brainstorm-2026-05-22]] の GPT 整理に、kouchou-ai 側の現状作業を 1 段階追加して 4 段階に並べると次のようになる。

### 段階 1: `setup_win.*` スクリプト方式 (main に導入済み)

- `setup_win.bat` を ASCII だけの薄いランチャーにし、日本語の案内と入力ダイアログを `setup_win.ps1` 側へ移した（`.ps1` も日本語の文字列を `\u` エスケープで持つので ASCII のまま）。PR [#863](https://github.com/digitaldemocracy2030/kouchou-ai/issues/863) で 2026-06-01（UTC）に merge し、Issue [#731](https://github.com/digitaldemocracy2030/kouchou-ai/issues/731) を close した。[[github-dev-docs]]より [[source-code]]より
- この分離判断の理由は [[windows-setup-encoding-decision]] に整理した。要点は「文字化け」ではなく `cmd.exe` による日本語行のパース破綻を避けることにある
- この方針で依存する `powershell.exe` は、Microsoft Learn ベースでは Windows client 10 以降の既定インストール範囲に入る。したがって `Windows 10/11` 対象の配布導線としては比較的置きやすい前提である。一方で `pwsh` は標準前提にできない。[[windows-powershell-default-installation]]より
- 配布物は zip 展開で済む shell script。Docker Desktop と Git の前提は残る
- 過去の Windows 落とし穴（CRLF 改行・Docker Desktop の 4GB RAM デフォルト・Git 未導入）と直接対応する救済策。[[local-dev-setup]]より
- 利点: kouchou-ai 本体に対する変更が最小。実装・配布・保守コストが軽い
- 限界: ユーザーは依然として「.bat / .ps1 を二重クリックで実行」「Docker Desktop を別途インストール」「日本語コンソールエンコーディング」のような Windows 固有の地雷に触れる

### 段階 2: ランチャー exe (Docker Compose ラッパー)

- `kouchou-ai-launcher.exe` を起動 → Docker Desktop 起動確認 → `.env` 未生成なら API key 入力 → `docker compose up -d` 相当 → `localhost:4000` をブラウザで開く → 停止ボタンで `docker compose down`。[[windows-distribution-gpt-brainstorm-2026-05-22]]より
- 実装候補: Go / Tauri / Electron / .NET / Rust。Go か Tauri が候補に挙がっている
- 利点: Windows ユーザーはコマンドを 1 度も打たない。`.bat` / `.ps1` の文字化け・改行コード問題が消える
- 限界: 新たに言語スタック (Go / Rust / Node + Electron など) を kouchou-ai リポジトリに持ち込むことになる。配布バイナリの署名・更新も必要
- 現状: 着手なし。明示的な意思決定もまだない

### 段階 3: デスクトップアプリ化 (Tauri / Electron)

- 管理画面を WebView で包んで、見た目を「普通のデスクトップアプリ」にする
- 裏側ではなお FastAPI / `public-viewer` / Docker / `.env` / API key / 生成物保存先を管理する必要があるので、UX 改善はあるが配布難度は上がる
- 利点: 「ブラウザを使う」工程が消え、ユーザーから見るとアプリ起動 1 アクションで完結
- 限界: 段階 2 のすべてを抱えたまま、さらに UI 層が増える

### 段階 4: 完全な単体 exe (Docker 不要)

- Python API を PyInstaller / Nuitka で固め、Next.js を静的ビルドし、必要なランタイムを全部同梱
- kouchou-ai は分析系 Python 依存・ファイル入出力・長時間実行・場合により Ollama / GPU 利用も絡むので、署名・ウイルス対策誤検知・自動更新まで含めると保守コストが大きい。[[windows-distribution-gpt-brainstorm-2026-05-22]]より
- 利点: ユーザーは Docker Desktop すら不要
- 限界: kouchou-ai 本体を「ローカル単体実行しやすい構造」に再構築する必要があり、規模としては別プロジェクトになる
- 現状: 試作の PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) は 2026-10-13 に merge せず close。続きの検討は [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289)

### 段階 4a: Node runtime を消す前提 refactor

2026-05-31 に tokoroten / nishio の Slack 断片から、段階 4 を「Python と Node を両方同梱する」問題としてではなく、**Node を build-time に閉じ込め、frontend を SPA/static assets として Python/FastAPI から配信する**問題として再評価する案が出た。[[slack-windows-single-exe-2026-05-31]]より

2026-05-31 時点の main の確認では、`apps/admin` の Node runtime 責務は server-side fetch、server actions、route handlers、CSP headers に寄っており、多くは既存 FastAPI endpoint への薄い wrapper と読める。`apps/static-site-builder`（2026-12-29 に廃止）も Express で `pnpm run build:static` と zip を実行するだけなので、API そのものは Python に寄せられる。したがって、完全単体 exe の前提として **runtime Node なしで Web UI を動かす** issue `#885` を起票した。[[node-runtime-free-windows-exe-2026-05-31]]より

ただしこれは段階 4 の難しさを消すものではない。`apps/public-viewer` の revalidate / OGP / live viewer、on-demand static zip 出力、`analysis-core` の `torch` / `numba` / `scipy` / `umap-learn` などを含む Python packaging は残る。MVP も外部 API route だけでなく、軽量モデル同梱や Foundry Local のような native local AI runtime で **API 契約不要で local 完結**する offline route を比較すべき、という整理に更新した。[[node-runtime-free-windows-exe-2026-05-31]]より

PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) は、この段階 4a の探索を実コードで先取りした draft と読める。embeddable Python + FastAPI + static public-viewer/admin assets を bundle に入れ、`/viewer` / `/admin-ui` を FastAPI から配信するため、Node runtime を bundle runtime から外す方向に沿っている。一方で 2026-06-30 時点では draft / dirty / stale で、`report_launcher` の subprocess interpreter、admin static export の build-time source mutation、baked API keys、installer 未実装などが残るため、current supported path ではなく prototype lane として扱う。[[github-pr-891-live-2026-06-30]]より [[pr-891-standalone-packaging-scope-2026-06-30]]より その後 PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) は、2026-10-13 に作者が merge せずに close した（close 時のコメントは無い）。[[github-dev-docs]]より

## 正規入口を Docker Desktop に置く前提

段階 2-3 の路線は、いずれも **Docker Desktop (WSL2 backend) を正規入口にする** ことを暗黙の前提にしている。ここを変えると段階の意味付けも変わる。

- [[usage-modes]] と [[local-dev-setup]] の現状は Docker Compose 前提
- [[windows-distribution-gpt-brainstorm-2026-05-22]] も「Docker Desktop を入れる。内部では WSL2 を使う」というドキュメントの書き方を推奨している
- WSL2 を正規入口にするのは開発者向けに留め、非専門家には WSL2 という用語を主役化しない、というのが妥当
- Docker Desktop のライセンス（大企業 / 政府機関では有料サブスク）はドキュメントに残しておくべき注意点。自治体・行政展開時にここが障害になる可能性がある

## ランタイム基盤の選択軸: Docker Desktop / Docker Engine in WSL2

「段階 1〜4」とは別の軸として、**Docker 実行基盤として何を入れるか** という選択がある。これは 4 段階のどこにいても直交する軸であり、[[docker-engine-wsl2-alternative-2026-05-23]] で GPT が示した「Docker Desktop を使わない経路」を整理すると次のようになる。

### ルート A: Docker Desktop (WSL2 backend)

- `docs/self-hosting/windows-setup.md`（2026-10-13 に `docs/getting-started/` から改称）と段階 1 の `setup_win.*` 系が前提にしているルート
- 利点: GUI / daemon 起動 / port forwarding / メモリ管理 / WSL integration を Docker Desktop が肩代わりするので、非専門家でも比較的成功率が高い
- 限界: 大企業・政府機関・特定規模以上の組織では有料サブスクリプションが必要になる場合がある。Docker Desktop のインストール自体が組織端末管理ポリシーで弾かれることもある

### ルート B: WSL2 Ubuntu に Docker Engine + Compose plugin

- Docker Desktop を経由せず、WSL2 Ubuntu の中に `docker-ce` / `docker-ce-cli` / `containerd.io` / `docker-compose-plugin` を apt で直接入れて `docker compose up` する構成。[[docker-engine-wsl2-alternative-2026-05-23]]より
- 利点: Docker Desktop ライセンスの制約を避けられる。Docker Engine 側は OSS 配布条件のまま
- 限界: WSL2 / Ubuntu 導入、systemd 有効化、Docker daemon 起動、`docker` group 設定、Windows / WSL のパス混乱、port forwarding、メモリ診断、組織 PC の VPN / セキュリティソフト制限まで、利用者が自力で扱う必要が出る。「支払いは避けられるが、サポートコストは上がる」。[[docker-engine-wsl2-alternative-2026-05-23]]より
- 現状: kouchou-ai 側の正規 docs / setup script は未対応。`setup_win.bat` / `setup_win.ps1` でも対象外

GPT は「迷ったら Docker Desktop、組織 PC・行政・大企業・ライセンス確認が必要なら WSL2 + Docker Engine」という入口分岐を提案している。これは現状 main の docs 構成（Windows ネイティブ + Docker Desktop 一本）からは一歩踏み込む変更で、kouchou-ai 側の意思決定はまだない。

### 段階軸とランタイム軸の関係

段階 1〜4 とランタイム A / B は組み合わせ可能だが、現実的に意味のある組み合わせは限られる。

- 段階 1 (`setup_win.*`) × ルート A: main に導入済みの現在の本線
- 段階 1 × ルート B: 「WSL2 Ubuntu 上で `docker compose up` する手順」を docs として正規化する案。setup script というより docs / playbook で支援する形になる
- 段階 2 (ランチャー exe) 以降 × ルート A: GPT が推した「ランチャー exe で Docker Desktop を操作する」案
- 段階 2 以降 × ルート B: ランチャー exe が WSL2 内 Docker Engine を扱う案。Windows ネイティブ exe から WSL2 内のプロセスを起動する形になり、設計難度が一段上がる

kouchou-ai の主要利用者層（自治体・政党・運用担当者）の中で「Docker Desktop の制約に直撃する側」がどれだけ多いかで、ルート B を **補助ルート** に留めるか **主要ルート** へ昇格させるかが変わる。

## 現状の作業との対応関係

- main にあるのは **段階 1**（`setup_win.bat` / `setup_win.ps1`）まで
- 段階 2 のランチャー exe は GPT のブレスト以外に明示提案が見当たらない（[[meeting-minutes]] でも個別議論には到達していない）
- 段階 3-4 は現状の体制 / 工数では現実的でない

つまり「Windows ユーザー向け体験」をどこまでやるかは、コードレベルでは段階 1 まで導入済み、戦略レベルでは段階 2 以降は **未着手・未決の open question** として残っている。

## 判断材料

段階 2 以降に進むべきかは、次のような判断軸で考えると整理しやすい。

1. **対象ユーザーの広さ**: 「Windows でも CLI を打てる人」が大半なら段階 1 で十分。「ダブルクリックで動かしたい層」を取りに行くなら段階 2 が要る
2. **配布側コスト**: 段階 2 以降は新スタック導入・コード署名・ウイルス対策誤検知対応・自動更新が必要。OSS 体制のキャパシティに見合うか
3. **Docker Desktop 依存の許容度**: 行政・大企業展開を意識するなら、Docker Desktop ライセンスの説明が必要。段階 4 はその回避策にもなり得る
4. **既存路線との整合**: 現在の `Zip + setup_win.* + Web UI` の延長で困っているのか、別レーンとして exe を作るのか。[[usage-modes]] の「`Zip + setup.bat + browser open` をどこまで正式サポートするか」の Open Question と連動する

## Open Questions

- 非専門家向け Windows 体験のゴールを `setup_win.*` 系で打ち止めるか、段階 2 (ランチャー exe) へ進むかを正式に意思決定するタイミング
- 短期の「見せる」導線を Azure 体験環境へ寄せた時、Windows standalone はどの user story (privacy / API 契約不要 / local LLM / offline pilot) を成功条件にするか
- 段階 2 に進む場合の言語スタック (Go / Tauri / Electron / .NET) の選定。kouchou-ai 本体の保守者層と乖離しすぎないこと
- Docker Desktop ライセンス前提のままで自治体・行政展開を続けられる範囲。回避策が必要になる場面の見極め
- ルート B（WSL2 Ubuntu + Docker Engine）を「上級者向け補助ルート」に留めるか、主要利用者層のライセンス事情を踏まえて「主要ルート」へ昇格させるか
  - 2026-10-06 時点の推奨案: Docker Desktop を推奨から外すのではなく、`windows-setup.md` の冒頭で「個人・小規模団体 → ルート A / 自治体・大組織 → ルート B」と入口を分け、政府機関は有料であることを規約リンクつきで明記する。ルート B の手順は大木の実機手順をもとに書く。大木の反応待ち（下の Updates 参照）
- WSL 3.0 の WSL コンテナー（`wslc`）が compose に対応した時点で、Docker Engine すら入れない第 3 ルートになり得るか
- Mac の非専門家向け配布をどう扱うか。Windows と同等の `setup_mac.*` 整備、または別物として扱うか

## Updates

- 2026-12-29: 段階 4 の現状を「着手意図なし」から、試作 [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) の close と [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) での検討に改めた。`apps/static-site-builder` は PR [#1384](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1384) で廃止され、書き出しは API が行う。
- 2026-12-29: `#885` を閉じ、Windows 向けの配布の検討を [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) に戻した。Web の管理画面は Next.js のサーバー層を保ち（[#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197)）、Windows 版は別の配布物として考える。「`#885` を段階 4 の前提 refactor として進めるか」は、この形ではもう問わないので Open Questions から外した。レポートの画面は Python だけで組み立てられるようになったが、管理画面にあたる操作をどう用意するかは未決。[[static-export-without-node-build-2026-12-29]]
- 2026-10-21: GitHub と main を照合し、段階 1 を「main に導入済み」に訂正（PR [#863](https://github.com/digitaldemocracy2030/kouchou-ai/issues/863) が 2026-06-01 に merge、[#731](https://github.com/digitaldemocracy2030/kouchou-ai/issues/731) は close）。docs のパスを `docs/self-hosting/windows-setup.md` に更新し、PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) の close（2026-10-13）を追記
- 2026-10-06: [[slack-municipal-pc-wsl2-2026-10-05]] を反映。自治体内で流用可能な Windows 11 PC で、ルート B（WSL2 + `./start_linux.sh`、Docker Desktop なし）が動いたという大木の報告が出た。5 月時点では GPT のブレストしか根拠がなかったルート B に、初めて実機の成功例がついた。あわせて次を確認した
  - Docker Desktop の規約では、政府機関は組織規模に関係なく有料サブスクリプションが必須（無料は従業員 250 人未満かつ年間売上 1000 万ドル未満の組織などに限られる）。広聴AIの主要利用者である自治体は、そのまま有料の条件に当たる。「大企業 / 政府機関では有料になる場合がある」という上の書き方より強い
  - current main（`a12d68e`）の `docs/getting-started/windows-setup.md` は「組織利用の場合は管理者へ確認」とだけ書き、WSL 内の手動構築は扱わない。自治体の利用者には、有料のルート A か IT 管理者へ回すかの二択しか示していない
  - [#877](https://github.com/digitaldemocracy2030/kouchou-ai/issues/877)（2026-09-08 CLOSED）の「Docker Desktop / WSL2 が塞がれた組織 PC は初心者向けガイドの対象外」という判断は、技術的に塞がれている前提だった。実際の障害はライセンス費用で、ルート B という回避経路もあるので、前提の見直しが要る
  - ルート B でも `wsl --install` には Windows の管理者権限と仮想化の有効化が要る。これは Docker Desktop と同じなので、権限の問題までなくなるわけではない。手順化では、WSL 側の filesystem への clone（Windows 側に clone すると CRLF で `.sh` が壊れる）、systemd、`.wslconfig` のメモリ設定、庁内プロキシが詰まりどころになりそう
  - WSL 3.0（2026-09-29 発表）で WSL コンテナーが正式版になったが、`wslc compose` はこれから実装される段階。現行の `compose.yaml` 前提の構成はそのままでは乗らないので、当面は様子見
  - 2026-10-07 追記: 大木が手順書のたたき台（WSL2 + Docker Engine、`main` を clone）を Slack に共有した。たたき台にある「`cp .env.example .env` が必須」の原因を調べたところ、WSL2 とは関係なく、全セットアップスクリプトが作る `.env` に変数が足りないバグだった（[#956](https://github.com/digitaldemocracy2030/kouchou-ai/issues/956)、修正 PR [#957](https://github.com/digitaldemocracy2030/kouchou-ai/issues/957)、詳細は [[setup-script-env-drift-2026-10-07]]）。大木が見た症状がこれと同じかは未確認
  - 方針: nishio が大木に推奨案（入口を利用者の組織で分ける / 政府機関は有料と明記 / ルート B の手順を大木の実機手順から作る）を伝えた。issue 起票・docs PR は大木の反応を待ってから
- 2026-06-30: PR [#891](https://github.com/digitaldemocracy2030/kouchou-ai/issues/891) を [[github-pr-891-live-2026-06-30]] / [[pr-891-standalone-packaging-scope-2026-06-30]] として整理し、embeddable Python + static viewer/admin の prototype だが current supported path ではないと追記
- 2026-05-31: tokoroten / nishio の Slack 議論を受け、完全単体 exe の前提 refactor として Node runtime を build-time assets に閉じ込める route を追加。`#885` を起票し、詳細は [[node-runtime-free-windows-exe-2026-05-31]] に分離
- 2026-06-01: 定例議事録を反映し、非エンジニア橋渡し役の短期導線は Azure デモ環境を優先し、Windows standalone は中長期の privacy / offline / local LLM route として探索する位置づけへ補正
- 2026-05-31: `#885` の MVP を external API route / offline bundled-model route の 2 本比較に修正。単一バイナリの価値は Docker なしだけでなく API 契約不要にもある
- 2026-05-31: offline route に Chrome / Windows native local AI runtime の検討を追加。現時点では Chrome Prompt API は batch backend として弱く、Foundry Local が current `provider="local"` に接続しやすい候補
- 2026-05-22: 初回作成。`setup_win.*` 進行と GPT ブレストを突き合わせ、段階 1〜4 の整理と現状判断材料をまとめた
- 2026-05-23: ランタイム基盤の選択軸（Docker Desktop / Docker Engine in WSL2）を段階軸とは直交する第 2 軸として追記し、ルート B を主要ルートに昇格させるかを Open Question に追加
