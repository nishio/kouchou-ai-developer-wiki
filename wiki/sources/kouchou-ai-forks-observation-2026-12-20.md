---
title: "広聴AIの公開 fork の観測 2026-12-20"
type: source
summary: "広聴AI本体の fork 64 件（と fork の fork 2 件）の全ブランチを手元に取り込み、本体の main・ブランチ・PR のどこにも無いコミットを数えた記録。独自のコミットがあるのは 25 件。本体に PR を出さずに大きく枝分かれしたのは、101ta28（Supabase で複数ユーザー化、分析の監査記録と第三者向けの検証ツール）、KKA-KBS（AWS でのマルチテナント化、S3・Bedrock・LiteLLM、外部の案件管理からの受け渡し）、codeforjapan/BirdXplorer（X のコミュニティノートの月次レポートに組み込み、週ごとの比較）の 3 件。名前を変えて運用する fork が 2 件（聴くAI・BroadLens）ある"
last_checked: 2026-12-20
coverage: "GitHub API で digitaldemocracy2030/kouchou-ai の直接の fork 64 件（API の forks_count は 65）と、fork の fork 2 件を列挙し、全ブランチ（703 本）を bare clone に fetch した（cream63hoc/kouchou-ai は取得できず）。本体の全ブランチと全 PR の head（824 本）から届かないコミットを「独自のコミット」として数えた。101ta28・KKA-KBS・codeforjapan/BirdXplorer_kouchou-ai・Mani-ken/kiku-ai・Coding-keitaro/kouchou-ai・plural-reality はコードと docs の差分を読み、BirdXplorer の Issue 8 を読んだ。他はコミットの一覧と本文だけを見た。どの fork のコードも実行していない。本体の比較対象は main 4d7ec1f5（2026-12-20）"
sources:
  - idobata-forks-observation-2026-12-20.md
  - other-contributors.md
---

## Freshness

2026-12-20 に GitHub の状態を読んだ。本体の main は `4d7ec1f5`（2026-12-20）。

- 直接の fork は API の一覧で 64 件（`forks_count` は 65。1 件は一覧に出ない）。fork の fork は team-mirai/kouchou-ai から 2 件（ikedachin・kumamonZara）
- 全ブランチ 703 本を手元の bare clone（`work/kouchou-ai-forks.git`、gitignored）に fetch した。cream63hoc/kouchou-ai は repository not found で取れなかった
- 「独自のコミット」は、本体の全ブランチと全 PR の head（`refs/pull/*/head`、824 本）のどこからも届かない、merge でないコミット。本体に PR を出したことのあるブランチは、squash merge されていても数えない。逆に、同じ内容を別のブランチから PR し直したものは独自に数えられる（nishio の `ai/*` ブランチなど）
- 取得できた 65 件（fork の fork を含む）のうち、独自のコミットがあるのは 25 件。残りの 40 件は fork を作っただけなので扱わない

## Observations

### 1. 全体像

| 区分 | 件数 | 例 |
|---|---|---|
| fork を作っただけ（独自のコミット 0） | 40 | fork の fork 2 件を含む。2026-10 以降に作られた 6 件のうち 4 件もここ |
| 本体に PR を出す人の作業場 | 8 | nishio、shingo-ohki、tokoroten、yasumorishima、AkioPonkotu、nasuka、ei-blue、masatosasano2。独自のコミットは PR にしなかった試行や、別ブランチから出し直したもの |
| 本体に PR を出さずに大きく枝分かれした | 4 | 101ta28、KKA-KBS、codeforjapan/BirdXplorer_kouchou-ai、take365（2025-06 で停止） |
| 名前を変えて運用している | 2 | Mani-ken/kiku-ai（聴くAI）、Coding-keitaro/kouchou-ai（BroadLens） |
| 小さな変更・自分用の公開 | 11 | §6 |

fork の main は、ほとんどが本体から数百コミット遅れている。本体を追いかけているのは 101ta28（作業ブランチの分岐が 2026-11-14）と KKA-KBS（2026-10-21 から分岐し、`feature/upstream-sync-2026-12` で追従中）くらい。

### 2. 本格的に枝分かれした fork

| fork | 独自 | 期間 | 方向性 |
|---|---|---|---|
| **101ta28/kouchou-ai** | 50 | 2026-06〜11-18 | 「Kouchou AI Online」として、複数の組織・利用者で 1 つの広聴AIを共有する。Supabase Auth でのログインと利用者の発行、分析の監査記録と、第三者が手元で確かめる検証ツール（§3） |
| **KKA-KBS/kouchou-ai** | 8 | 2026-11-13〜12-17 | AWS で動かし、別の案件管理プラットフォーム（画面上の名前は「みんなの声」）に組み込む。マルチテナント、S3、Bedrock / LiteLLM、API キーをブラウザに出さない（§4）。同じ組織がいどばたにも同じ方向の fork を持つ（[[idobata-forks-observation-2026-12-20]]） |
| **codeforjapan/BirdXplorer_kouchou-ai** | 22 | 2025-11〜2026-08-23 | X のコミュニティノートの月次レポートの部品として AWS の ECS で動かす。暗いテーマの閲覧画面、週ごとの意見グループの件数（§5） |
| take365/kouchou-ai | 50 | 2025-05〜06-18 | 「非公式派生版」と README に書いた試作群。さくらのクラウドの AppRun 向け調整、ユーザーが一時的に API キーを入れて使う instant mode、1 枚で完結する HTML レポート、1,000 件超の入力で警告してサンプリングする選択肢、ローカルの埋め込みモデル。本体への PR は 2025-05 までに 15 件（merge 5） |

どの fork も、本体に Issue や PR をほぼ出していない。101ta28 は本体に 8 件の PR を merge しているが（[[non-nishio-human-pr-status]]）、最後は 2026-06-05 で、§3 の機能は出していない。KKA-KBS と codeforjapan は本体への PR が 0 件。

### 3. 101ta28 — 複数ユーザー化と、分析の監査記録

ブランチは 3 本で、どれも main には入れていない。

**`auth-multi-user`（2026-06-01、31 コミット）**: 設計書 `docs/development/auth-multi-user-design.md` がある。本体の Basic 認証と API キーは「単一運用者が閉じた環境で使う」前提で、利用者ごとのセッション、作成者・閲覧者の区別、組織単位の認可が無い、という整理から始まる。

- Supabase Auth（メールとパスワード）。admin・public-viewer の両方をログイン必須にでき、API は `Authorization: Bearer` の JWT を検証する
- 運用者が利用者と初期パスワードを発行する。組織ごとに発行を絞り、プラットフォームの所有者という役割がある
- 入力データと成果物は 1 か月だけ保持する設計。Railway に置く前提で、デプロイ手順も docs にある
- 管理キーはサーバー側で付ける（`apps/admin/app/utils/admin-api-key.ts`）

**`feature/audit-records`（2026-11-17〜18、13 コミット）**: 設計は `docs/development/audit-records.md` と `independent-audit.md`。

- 分析と管理画面での編集（タイトル、ラベル、表示設定、公開範囲）と翻訳 CLI の実行のたびに、実行 ID・入力 CSV のコピー・設定とプロンプト本文・実行環境（analysis-core の版、パッケージ、Git の commit）・モデルの応答のメタ情報・各段階の成果物を、`outputs/` の外の非公開の領域に残す。完了した記録は書き換えず、再実行は前の実行 ID にリンクする。失敗した実行も残す
- 公開用の資料は、内部の記録から項目を絞って作り、管理者がプレビューで確かめて公開したものだけを配る。分析やレポートの公開で自動的には公開されない
- 第三者向けの検証ツール: 外部と通信しない 1 枚の HTML のビューア（`apps/audit-viewer`）と、analysis-core から独立した検証コード（`packages/audit-verifier`）。形式・ファイルの集合・ハッシュを検査し、JWS（ES256）の署名を、別の経路で受け取った公開鍵で確かめる。「原文の正しさや公平性、記録されなかった実行が無いことは証明しない」と範囲を書いている

**`sample-report-viewer`（2026-06-07〜08、6 コミット）**: 読むだけのサンプルレポートのサイト（Vercel）と、子育て支援・地域交通・パブコメの用途別の説明とサンプル CSV、壊れた CSV を含む試験用データ。

### 4. KKA-KBS — AWS でのマルチテナント化と、外部の案件管理との受け渡し

8 コミット、96 ファイル。コミットの多くは Claude で書かれている。

- **マルチテナント**: API はリクエストのテナントでレポートを絞り込み、別のテナントのレポートへの操作を拒否する。テナントは、ロードバランサーの OIDC 認証が付けるヘッダーの利用者 ID から、DynamoDB の所属表を引いて決める（`apps/api/src/tenant.py`）。テナントが空だと全テナントの記録が見える、とコメントに書いて閉じる側に倒している
- **S3**: `STORAGE_TYPE=s3` を足した。状態ファイルを失ったら S3 上のレポートから作り直し、分析の失敗ログも S3 に置く
- **LLM**: Bedrock と LiteLLM を足し、モデルの選択を整理した（`apps/api/src/services/model_catalog.py`）。本体では Bedrock は Issue [#1169](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1169)・[#1170](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1170)・[#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190) が open のまま
- **API キーをブラウザに出さない**: `NEXT_PUBLIC_*_API_KEY` をやめ、admin の API 呼び出しはサーバー側でヘッダーを付ける。本体では Issue [#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547) が同じ問題を挙げていた（2026-12-24 に close。[[admin-api-key-threat-model-2026-11-11]]）。101ta28 も同じ方向の変更をしている
- **外部の案件管理からの受け渡し**: 案件管理が admin の新規作成画面を新しいタブで開き、`postMessage` で CSV・タイトル・説明・列の対応を渡す。admin は送り元を `platform.` のサブドメインに限り、CSV を選んだのと同じ状態にするだけで、作成は管理者が押す（`apps/admin/app/create/hooks/usePlatformHandoff.ts`）。閲覧画面には「みんなの声に戻る」リンクを付け、テナントとログアウトの表示は管理者にだけ出す
- 使っていない pytorch をイメージから外した（本体は analysis-core の依存に `torch` を持ち、Dockerfile で CPU 版を入れている）

### 5. codeforjapan/BirdXplorer_kouchou-ai — X のコミュニティノートの月次レポート

repo の説明は「広聴AIをBirdXplorerにインテグレーション」。main は本体の 2026-03-09 の commit から分岐した。

- **閲覧画面**: 暗いテーマ、カード型の部品、図の切り替えボタン。docker compose に開発用の `dev` profile（ホットリロード）を足した
- **ECS での静的出力**: 分析が終わると API が止まるので、静的出力の時に slug を API から取れない。`BUILD_SLUGS` があれば API を呼ばずに slug を返すようにした。ECR へのイメージの build workflow もある。月次の実行は別の repo（`codeforjapan/BirdXplorer-cdk`）が ECR の `latest` を使う、とコミットの本文にある
- **週ごとの比較**（Issue [8](https://github.com/codeforjapan/BirdXplorer_kouchou-ai/issues/8)、2026-07-13、open）: 「分析は常に 1 回分のスナップショットで、時間の変化を追えない」という問題を、UMAP の空間と意見グループの ID が実行ごとに別物になる、ラベルの表記が揺れる、時間軸が無い、の 4 つに分けて、案 A（全期間を 1 回で分析し、週を属性にして件数を数える）、案 B（基準の空間を固定して後の週を射影する）、案 C（週ごとに分析して後で対応を取る）を比べている。fork のブランチ `feature/issue-8-weekly-comparison` は案 A の下地で、`hierarchical_aggregation` に `period_attribute` を足し、意見グループごとに週ごとの件数を出す（既定では何も変わらない）。数え方は、重複を除いた意見が複数のコメントに対応する場合に週を落とさないよう、`relations.csv` を通している
- 本体は 2026-10-12 に、別のレポートの UMAP の平面を CLI で使い回せるようにした（[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515)、[#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988)）。案 B の一部に当たるが、fork はこれより前に分岐していて、Issue 8 にもこの機能への言及は無い
- Issue 8 の作者 yu23ki14 は、§6 の everyonemayor/kouchou-ai でレポートを GitHub Pages に出していた人でもある

### 6. 名前を変えて運用する fork と、小さな変更

**名前を変えて運用する**

- **Mani-ken/kiku-ai**（2026-07-21、1 コミット）: 「聴くAI（kikuAI）」。README に「広聴AIをもとに一般社団法人Manikenが改変・運用」「AGPL-3.0 のため改変コードを公開する。WordPress 本体・プラグイン・運用データ・秘密情報は含まない」と書き、フッターに「デジタル民主主義2030『広聴AI』をもとに構築」と残す。トップページ・フッター・レポーター紹介を大きく削った
- **Coding-keitaro/kouchou-ai**（2026-03-15、1 コミット）: 「BroadLens」。製品名とロゴだけを置き換え、フッターは「広聴AIをベースに構築」と書き換えた
- どちらも、製品名を変えるためにコードを直接書き換えている。本体は利用者の名前やロゴを `apps/api/public/meta/custom/` で差し替えられるが、製品名「広聴AI」はフッター・FAQ・トップ・admin のヘッダーに直接書かれている（main で 4 ファイル、13 箇所）

**小さな変更**

- plural-reality（2026-02-11）: Apple Silicon の Docker で UMAP が SIGILL で落ちる件への `NUMBA_CPU_*`、パイプラインがシグナルで死んだ時のシグナル名のログ、静的出力でディレクトリを移す時の EXDEV。本体は `NUMBA_CPU_NAME=generic` を既定にし、OOM（SIGKILL）を説明するメッセージを持ち、静的出力はディレクトリでなくファイルだけを退避する形で直した（[#1182](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1182)）。BirdXplorer もディレクトリの EXDEV を別に直している
- t2k2pp/kouchou-ai-custom（2025-10-29、Claude が書いた 1 ブランチ）: 処理の段階ごとに別のプロバイダ・モデルを選べる設定、LLM の応答が空や途中で切れた時の再試行、段階単位の再試行、レポートの順番待ちの仕組み
- shirai3des（2025-08）・ymkge・AkioPonkotu（2025-09）: Gemini の対応と料金表。本体はその後 Gemini に対応した
- team-mirai/kouchou-ai（2025-07-08）: Devin による、API でレポートを順に作る自動化スクリプトと 500 エラーの調査。fork の main は 2025-07 のままで、Dependabot の更新ブランチだけが 2026-12 まで作られ続けている
- everyonemayor（2025-07）: 静的出力したレポートを GitHub Pages で公開（[[public-broadlistening-artifacts-2026-06-30]]）
- yukihoz（2025-04）: Render へのデプロイ設定。ei-blue（2025-03）・masatosasano2（2025-05）: 環境変数と Windows 向けの起動の試行
- shingo-ohki の `feature/azure-cicd-test*`（2025-07〜08）: 本体の Azure への deploy workflow（2025-07-09 に main へ）の前の試行
- yasumorishima: fork から CodeQL と CodeRabbit の設定ファイルを消すコミット（「upstream を汚さないため」）と、admin の静的出力の試作（本体 Issue [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) 向け）
- ramitha1111（2026-11-27）: 「CloudTune eval」と題した自動コミットで、workflow を消している。広聴AIの機能とは関係が無い

### 7. fork どうし・本体と別々に解いている問題

- **複数の利用者・組織で 1 つの広聴AIを共有する**: 101ta28 は Supabase で利用者と組織、KKA-KBS は OIDC と DynamoDB でテナント。どちらも、レポートを持ち主で絞り込み、他人のレポートの操作を拒否する同じ形に行き着いている。本体は 1 組織・1 管理者が前提のまま
- **管理キーをブラウザに渡さない**: 101ta28・KKA-KBS。本体は Issue [#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547)（2025-05 起票、2026-12-24 close）
- **AWS で動かす**: KKA-KBS（Bedrock・LiteLLM・S3）と BirdXplorer（ECS・ECR）。本体の Bedrock は Issue のまま
- **どの設定・プロンプト・モデルで分析したかを後から示す**: 101ta28 の監査記録。本体は生成バージョンと日時の記録を足したところ（[#1290](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1290)・[#1291](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1291)）。いどばたの kasseika も、使ったプロンプトとモデルを透明性ページで見せている（[[idobata-forks-observation-2026-12-20]]）
- **時間の変化を追う**: BirdXplorer の週ごとの比較。本体は UMAP の平面の使い回し（[#515](https://github.com/digitaldemocracy2030/kouchou-ai/issues/515)）と、議論を時系列で見たいという [#1214](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1214)
- **静的出力の失敗**: plural-reality と BirdXplorer がディレクトリの EXDEV を別々に直した。本体は別の形で直した
- **製品名の置き換え**: 聴くAI と BroadLens がコードを直接書き換えた

## Open Questions

- 101ta28 の監査記録と検証ツールは、本体の「生成バージョンの記録」より大きく先に進んでいる。本体に取り込むなら、どこまでを analysis-core に入れるか（記録を残す部分と、公開資料・署名・ビューアを分けられるか）を、作者と話す必要がある。作者に声をかけるかは人が決める
- 複数の利用者・組織での共有は、fork が 2 つ別々の基盤（Supabase / AWS）で作っている。本体が共通の口（レポートの持ち主の概念と、認可を差し込む場所）だけを用意すれば、どちらも本体を追いかけやすくなるのか。本体で検討した記録は見当たらない
- BirdXplorer の Issue 8 の案 B は、本体の UMAP の平面の使い回しで一部が既にできる。これを先方に知らせるかは人が決める
- 製品名をメタデータで差し替えられるようにするか。名前を変えて運用する fork が 2 件あり、どちらも本体に追従していない（2026-03・2026-06 で止まっている）

## Updates

- 2026-12-20: 初回作成
- 2026-12-20: §3 の監査記録を掘り下げ、本体が受け取れる部分と取り込みにくい部分を [[audit-records-lessons-from-101ta28-2026-12-20]] に分けた
- 2026-12-22: §7 の「管理キーをブラウザに渡さない」は、本体でも同じ方向で実装した。PR [#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309)（未 merge）で、キーをサーバー側の `ADMIN_API_KEY` だけで読む。旧名をなくす段階は v5.0 のマイルストーンに [#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310)。本体が進めた理由は fork と違い、安全ではなく運用の整理（[[admin-api-key-threat-model-2026-11-11]]）。fork のコードは取り込んでいない
- 2026-12-24: 上の PR [#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309) を merge し、Issue [#547](https://github.com/digitaldemocracy2030/kouchou-ai/issues/547) も close した。旧名をなくす作業は [#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310)（open）に残る
- 2026-12-29: 全 fork を取り直した。独自のコミットがある fork は 25 件のままで、KKA-KBS に本体へ追従するブランチが 1 本増えた。本体に取り入れるとよいものを [[fork-adoption-review-2026-12-29]] に選んだ
