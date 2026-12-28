---
title: HTML 書き出しを「毎回ビルド」から「組み立て」に変えた（static-site-builder の廃止、2026-12-29）
type: analysis
summary: "管理画面の HTML 書き出しが、レポートを書き出すたびに画面をビルドする方式から、事前にビルドした画面とレポートのデータを API が組み立てる方式に変わった。理由・仕組み・段階の踏み方・利用者への影響・残件をまとめた解説"
sources:
  - source-code.md
  - github-issue-885-pr-903-live-2026-06-30.md
---

## 何が変わったか

広聴AI の管理画面には、分析レポートを HTML ファイル一式（ZIP）として書き出す機能がある。ZIP の中身を Web サーバーに置けば、広聴AI を動かし続けなくてもレポートを公開できる。

この機能の**作り方**が変わった。ボタンの場所や操作は同じ。

- **以前**: 書き出すたびに、`static-site-builder` という専用のサーバーが画面のプログラムをビルドし、レポートの内容を HTML に埋め込んでいた
- **今**: 画面は API のイメージを作る時に 1 回だけビルドしておく。書き出す時は、API がその画面にレポートのデータを添えて ZIP にする

`static-site-builder` は役目を終えたので廃止した。2026-12-29 に main に入っている（[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384)、`2b4caf67`）。

```mermaid
flowchart TB
  subgraph old["以前: 書き出すたびにビルド"]
    A1[管理画面] --> B1[static-site-builder]
    B1 -->|画面をビルドし、レポートを埋め込む| Z1[ZIP]
  end
  subgraph new["今: 書き出す時は組み立てるだけ"]
    I[API のイメージを作る時に 1 回ビルド] --> S[レポートの入っていない画面]
    A2[管理画面] --> B2[API]
    S --> B2
    D[レポートの JSON] --> B2
    B2 --> Z2[ZIP]
  end
```

## なぜ変えたか

きっかけは、Windows で実行ファイル 1 つで動く広聴AI を作れないか、という 2026-05 の検討だった（[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)）。調べると、書き出しのたびに Node.js のビルドを動かしていることが大きな障害だと分かった。Node.js とビルド環境一式を、利用者の手元に持ち込むことになるからである。

その後、Windows 版は Web 版とは別の配布物として考えることになった（[#1197](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1197)、[[design-principles]]）。それでも、毎回ビルドする方式は Web 版にとっても負担だったので、この部分は続けた。

- **時間**: 書き出しがビルドの時間に左右される。5 分を超えるとビルドが成功しても ZIP を受け取れない不具合もあった（[#1125](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1125) で修正）
- **常駐するサーバー**: たまにしか使わない機能のために、コンテナを 1 つ動かし続けていた
- **保守**: このサーバーだけが使う依存パッケージの更新が要る。PR の CI で型検査されない時期があり、壊れても気づけなかった（[[testing]]）

## どういう仕組みか

要は、**画面とデータを分けた**ことにある。

1. **レポートの入っていない画面を作る**（`build:shell`）。どのレポートにも使える HTML を 1 枚だけ出力する。この「中身のない殻」を shell と呼んでいる
2. **レポートごとに複製する**。API が、その HTML を各レポートのフォルダにコピーし、タイトルと検索エンジン向けの指定（robots）を差し込む
3. **データを添える**。レポートの本文は `data/` に JSON で置く
4. **ブラウザが組み合わせる**。開かれたページは、URL からどのレポートかを判断し、JSON を読み込んで表示する

2 と 3 はファイルのコピーと文字の差し込みだけなので、Python だけでできる。画面の部品は通常の公開ビューアと共有しているので、見た目が別々に変わっていくことも防げる。

| 役割 | 場所（kouchou-ai 本体） |
|---|---|
| 画面の表示（JSON を読む側） | `apps/public-viewer/components/report/ReportShell.tsx` |
| 組み立て | `apps/api/src/services/shell_export.py` の `package_shell` |
| 書き出しの API | `apps/api/src/routers/static_export.py`（`POST /admin/reports/static-export`） |
| 管理画面からの中継 | `apps/admin/app/api/download/route.ts` |
| 画面のビルドとイメージへの同梱 | `apps/api/Dockerfile` の `shell-assets` ステージ |
| 開発者向けの手順 | `docs/development/static-shell-export.md` |

## どう進めたか

動いている機能を一度に置き換えず、**新しい道を作る → 選べるようにする → 古い道をなくす**の順に進めた。実装の中心は yasumorishima。日付は日本時間。

| 時期 | 段階 | PR |
|---|---|---|
| 2026-09-08 | Node.js に依存している箇所を洗い出す | [#903](https://github.com/digitaldemocracy2030/kouchou-ai/pull/903) |
| 2026-09-09 | レポートの入っていない画面を作れるようにする。初回表示のエラーを直し、タイトルと限定公開の noindex を入れる | [#935](https://github.com/digitaldemocracy2030/kouchou-ai/pull/935)、[#938](https://github.com/digitaldemocracy2030/kouchou-ai/pull/938)、[#940](https://github.com/digitaldemocracy2030/kouchou-ai/pull/940) |
| 2026-10-23 | API につなぐ計画を提案し、2 点を確認 | [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) のコメント |
| 2026-12-28 | 計画 1: 書き出しの API を足す。ID の衝突と、書き出せなかったレポートの通知を直す | [#1368](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1368)、[#1373](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1373) |
| 2026-12-28 | 計画 2: 設定で新しい方式を選べるようにする（既定は以前のまま） | [#1377](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1377) |
| 2026-12-29 | 計画 3: 新しい方式だけにし、`static-site-builder` を廃止する | [#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384) |

計画 2 で両方を選べる状態にし、管理画面から書き出して表示するまでを自動テストで通してから、計画 3 に進んでいる。メモリの少ない PC でビルドできるかも、廃止の前に測った。

### 途中で決めたこと

- **管理画面は API を直接呼ばず、管理画面のサーバーが中継する**。管理キーをブラウザに渡さずに済む
- **画面は API のイメージの中でビルドする**。画面と API の版が必ずそろう。別々に配る必要が出たら、`STATIC_SHELL_ASSETS_DIR` で場所を差し替えられる

計画の提案から返答までの約 2 か月で、1 点目の前提が変わっていた。提案の時点ではブラウザから直接呼ぶ案が有力だったが、管理キーをサーバー側だけで扱う変更（[#1309](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1309)）が入り、中継する案が自然になった。

## 利用者への影響

| 使い方 | 影響 |
|---|---|
| 管理画面・公開ビューアを普通に使う | なし |
| 書き出した ZIP を HTTP サーバー経由で見る | 開いた直後に読み込み表示が出る |
| 管理画面から書き出した ZIP を Web に公開する | 下の「減ったもの」 |
| `make client-build-static` で書き出す（GitHub Pages の手順） | なし。以前と同じ形式で出力される |
| 自分のサーバーを以前の版から更新する | 使わなくなったコンテナが残る |

公開済みのサイトは変わらない。違いが出るのは、新しく書き出して差し替えた時である。

### 減ったもの

- **最初の HTML に入っていたレポートの本文**: 本文はブラウザが JavaScript で読み込む。JavaScript を実行しない検索エンジンや AI のクローラーが読めるのは、タイトルと説明文までになる。本文も必要な場合は、`make client-build-static` を使う

説明文（description）と OGP 画像の指定も [#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384) の時点では無くなったが、同じ日に [#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390) で戻した。

- 説明文は設定なしで付く。レポートのページはレポートの概要、一覧は `metadata.json` の `message` を使う
- OGP 画像（SNS などで共有した時の画像。全ページ共通）は、公開先の URL を `NEXT_PUBLIC_SITE_URL` に設定した時だけ付く。書き出す時に読むので、イメージの作り直しは要らない。未設定や `localhost` のままなら、画像の指定だけを省いて書き出す

### 更新する時

- 手元やサーバーの Docker では、`docker compose up -d --build --remove-orphans` で古いコンテナを消せる
- Azure に置いている場合は、更新後に書き出しを確かめてから、本体の `docs/deployment/azure.md` の手順で削除する。残すと費用がかかり続けることがある
- API のイメージを作る時に画面のビルドが加わり、必要なメモリが増えた。2 コアの環境で 1 回ずつ測った結果では、最大が約 1.7GB から約 2.4GB になった。手順書の推奨値である 4GB では完走した。足りない場合は、イメージを 1 つずつビルドする（Windows と Mac の手順書にある）
- 公開先のサブパス（`NEXT_PUBLIC_STATIC_EXPORT_BASE_PATH`）を変えたら、API のイメージを作り直す。書き出し直すだけでは変わらない
- Azure では、サブパスと Google Analytics の測定 ID の設定場所がデプロイの方法で違う。`make` なら `.env`、GitHub Actions なら Variables に書く。本体の `docs/deployment/azure.md` に説明を足した（[#1389](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1389)、2026-12-29 merge 済み）

## 確かめたこと・まだのこと

- **確かめた**: 管理画面から書き出し、ZIP を展開して配信し、一覧・詳細・「よくあるご質問」が表示されるまでを自動テストが通している。Azure のデモ環境でも、廃止後の版の管理画面から書き出しが完了した（2026-12-29、nishio が操作。書き出した ZIP の表示までは見ていない）。古いコンテナを止めた状態でも書き出せることを見てから、コンテナを削除した。途中で書き出しが 1 回失敗したが、別のデプロイで管理画面と API が入れ替わる時間と重なっていて、デプロイの後にやり直すと成功した（重なりが原因というのは推定で、ログでは確かめていない）
- **まだ**: 以前の方式と新しい方式の ZIP を並べた比較。SNS で共有した時の実際の表示。Azure のデモ環境で書き出した HTML に説明文が入ること（説明文を戻した版のデプロイは 2026-12-29 に成功。同じ動きは自動テストで確かめている）

## Updates

- 2026-12-29：説明文と OGP 画像の指定を戻した（[#1390](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1390)、main `c6c0f571`、[#1385](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1385) は close）。「減ったもの」を書き換えた
- 2026-12-29：[#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) を閉じた。見直した完了条件（書き出しのたびに Node.js のビルドを動かさない）を満たしたため。元の目的だった Windows 向けの配布は実現していないので、未決の点（配布の形、外部の API を使う版と API 契約なしの版の比較、モデルの配り方、機材を 1 台置く案）を [#289](https://github.com/digitaldemocracy2030/kouchou-ai/issues/289) に引き継いだ
- 2026-12-29：[#1384](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1384) は、Makefile の不具合も一緒に直していた。以前の `make azure-build` は、イメージのビルドに失敗しても成功として終わり、続く手順で古いイメージを送るおそれがあった。`make build` も、`.env` を変えた直後のビルドでは同じだった。今はどちらも失敗で止まる。確かめ方は [[testing]]

## Open Questions

- 本文を最初の HTML に入れる必要はあるか。概要やクラスタの説明だけを差し込む形なら、今の仕組みに足せそうだが、必要とする人がどれだけいるかは分かっていない
- `make client-build-static`（以前と同じ形式）をいつまで残すか。本文を HTML に含む書き出しはこちらにしかない

## 関連ページ

- [[deployment]] — 書き出した HTML をどこに置くか
- [[architecture-overview]] — いまのサービス構成
- [[public-viewer-build-behavior]] — 公開ビューアの 3 種類のビルド
