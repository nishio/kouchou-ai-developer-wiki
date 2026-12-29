---
title: "Polis を手元で動かして連携を確かめる"
type: concept
summary: "広聴AI と Polis をつなぐ CSV や画面を、pol.is の本番に会話を作らずに確かめる手順。Polis の公開リポジトリを専用の名前とポートで起動し、取り込み・投票・書き出しを通す。取り込みに失敗しても成功と表示されるなど、つまずいた点つき"
sources:
  - source-code.md
  - github-dev-docs.md
---

広聴AI が書き出したファイルを Polis に入れる、または Polis の書き出しを広聴AI で読む機能を作る人向けの手順。pol.is に試しの会話を作らずに、登録から投票、書き出しまでを確かめられる。

2026-12-29 に、[Polis の公開リポジトリ](https://github.com/compdemocracy/polis)の commit `4867f57` で確かめた。Polis の更新で変わることがある。

## 先に知っておくこと

- **「Success!」は、取り込めたことを意味しない。** コメントの CSV を入れて全行が失敗しても、応答は 200 で、管理画面のボタンには「Success!」と出る。API の応答の `results` にある行ごとの `status` か、管理画面の承認済みコメントの件数で確かめる。
- **`original_id` は UUID だけ。** `c001` のような ID を書くと、その行は登録されない。列ごと省いてよい。
- **`original_id` は、投票後の `comments.csv` に出ない。** 投票の結果は `comment-body` の本文で突き合わせる。
- 見出しは `comment_text`、または `comment_text` と `original_id` だけ。ほかの列があると、ファイル全体が断られる。
- 同じ本文の 2 件目は登録されない（この項目と 1 つ上は、コードを読んだだけで試していない）。

ここに挙げた最初の 3 つは、広聴AI の試作で実際に踏んだ。書き出す側のテストは全部通っていたのに、Polis には 1 件も入らなかった。**相手に渡すファイルは、相手のプログラムに読ませて確かめる。** 詳細は [[common-ground-statement-design-2026-12-29]]。

## 起動する

Docker と Docker Compose を使う。イメージは合計で約 3 GB。8 コアの機械で、ビルドは全部で 10 分ほどだった。

1. Polis を `work/polis` に clone する（`--depth 1` でよい）。
2. ログイン用の証明書を作る。Polis のテスト構成は、ローカルの認証サーバーに `https://localhost:3000` でつなぐ。自己署名の CA を作り、`localhost.pem`、`localhost-key.pem`、`rootCA.pem` の 3 つを 1 つのフォルダに置く。証明書の名前には `localhost` と `oidc-simulator` を入れる。
3. 次の上書きファイルを作る。Polis のテスト構成は 80、3000、5432、8000 番などを使うので、ほかのサービスとぶつからないようにする。

```yaml
services:
  client-participation-alpha: {ports: !reset [], restart: "no"}
  server:
    ports: ["127.0.0.1:15000:5000"]
    restart: "no"
    environment:
      - DYNAMODB_ENDPOINT=http://dynamodb:8000
      - JWKS_URI=https://oidc-simulator:3000/.well-known/jwks.json
  ses-local: {ports: !reset []}
  oidc-simulator: {ports: !override ["127.0.0.1:13000:3000"]}
  postgres: {ports: !reset [], restart: "no"}
  nginx-proxy: {ports: !override ["127.0.0.1:18080:80"]}
  dynamodb: {ports: !reset []}
```

4. `work/polis` で、専用のプロジェクト名を付けて起動する。`AUTH_CERTS_PATH` は 2 のフォルダ。

```bash
export AUTH_CERTS_PATH=<証明書のフォルダ>
dc() { docker compose -p polis-seedcheck --env-file test.env \
  -f docker-compose.test.yml -f <上書きファイル> "$@"; }

dc build postgres server oidc-simulator nginx-proxy
dc build file-server
dc build client-participation-alpha
dc up -d postgres oidc-simulator dynamodb dynamodb-init
dc up -d --no-deps server file-server client-participation-alpha nginx-proxy
```

- ビルドは一度に全部始めない。8 コアの機械で同時に始めると、負荷が 30 を超えた。
- 取り込みと投票だけなら、集計（`math-python`、`delphi`）とメール（`ses-local`）は要らない。意見グループの表示は、集計を動かしていないので確かめていない。

## 確かめる

ブラウザからは `http://localhost` と `https://localhost:3000` に見える必要がある。Chromium なら、起動の引数で向き先を変えられる。

```text
--host-resolver-rules=MAP localhost:80 127.0.0.1:18080, MAP localhost:3000 127.0.0.1:13000
```

ログインには、Polis の `e2e/` と `server/__tests__/setup/` にあるテスト用のアカウントを使う。

1. 会話を作り、Configure の「Upload a CSV of seed comments」からファイルを入れる。
2. Moderate の承認済みコメントの件数が、ファイルの件数と同じか見る。
3. ログインしていない別のブラウザで会話を開き、文が崩れずに出て投票できるか見る。
4. レポートを作り、`/api/v3/reportExport/<report_id>/comments.csv` の本文と票数を照合する。

API を直接呼ぶ時は、認証サーバーへの要求に `Host: localhost:3000` を付ける。付けないとトークンの発行元が合わず、サーバーに「Invalid token format」で断られる。

終わったら `dc down -v` で、コンテナと試しのデータを消す。

## 関連

- [[polis-export-input-2026-11-25]]：Polis の書き出しを広聴AI で読む側
- [[common-ground-statement-design-2026-12-29]]：Polis に入れる文の候補を書き出す試作
- [[testing]]：広聴AI 本体のテスト
