---
title: merge 済みの PR 56 本をまとめて見直した結果と、いつやるべきか（2026-12-28）
type: analysis
summary: "2026-12-19〜12-27 の merge 済み PR 56 本を AI がまとめて監査し、不具合 2 件を見つけて直した記録。merge のたびの監査は見合わず、リリース前に 1 回まとめて行うほうが合うという見立てと、その根拠・未確認の範囲"
sources:
  - source-code.md
---

## 結論

- 2026-12-19〜12-27 に本体の main へ入った PR 56 本を、merge の後にまとめて読み直した。不具合は 2 件で、どちらも同日に直して merge した
- この期間の変更で新しく生じたのは 1 件で、影響は狭い。もう 1 件は 1 月から壊れていたもので、こちらのほうが重い
- **merge のたびに監査するのは見合わない。リリースの前に、まとめて 1 回行うほうが合う**（AI の見立て。2026-12-29 に、v5.0 の確認項目に入れると決まった）

## きっかけ

Starley の開発記事「[repair after merge](https://blog.starley.co.jp/repair-after-merge)」は、レビューで止めて品質を守る代わりに、merge した後に AI が監査し、直して守る方法を紹介している。広聴AI でも役に立つかを、まず一度だけ試した。

そのまま真似るのは合わない。

- 広聴AI は、各自が自分の環境に入れて使う。main を後から直しても、更新していない利用者には届かない
- API キーの漏洩のように、後から直しても取り消せない不具合がある

「main は後から直せるが、リリースは直せない」と分けて考えると、使える部分が残る。

## 見つけた 2 件

| | Azure の手順が途中で止まる | 分類つきの古いレポートを複製できない |
|---|---|---|
| Issue / PR | [#1369](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1369) / [#1371](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1371) | [#1370](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1370) / [#1372](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1372) |
| いつから | 2026-01-19 のフォルダ構成の変更 | この期間（[#1343](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1343) と [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1346) の組み合わせ） |
| 何が起きるか | `make azure-fix-admin` が必ずビルドで失敗し、これを呼ぶ `azure-setup-all` と `azure-update-deployment` も止まる。GitHub Actions でのデプロイは別の経路なので影響しない | 抽出からやり直す複製が、開始前に必ず止まる。エラーは「設定から取り除いて」と案内するが、管理画面にその手段が無い |
| 影響する人 | Makefile で Azure に置いている人 | 設定ファイルに `extraction.categories` を手で書いて作ったレポートだけ。管理画面から作ったレポートには、どの版でもこの設定が入らない |

## 1 本ずつのレビューで見つからなかった理由

- **PR どうしの組み合わせで起きた**。[#1343](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1343) は古い設定を複製先に引き継ぎ、[#1346](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1346) はその設定を開始前に拒否する。それぞれの差分だけを見ると正しい
- **差分の外にあった**。`azure-fix-admin` は、同じ箇所を直した PR（[#1281](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1281)・[#1324](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1324)）があったのに気づかれなかった。CI もこの手順を実行しない

どちらも、まとめて読み、周りの手順まで追って分かった。1 本ごとに監査しても見つけにくい種類なので、merge のたびより、リリース前にまとめて行うほうが合うと考えた。56 本で新しい不具合が狭い 1 件なら、毎回の費用にも見合わない。

## 確かめたこと

- **複製**：v2.1.0 の分析処理で分類つきのレポート（意見 20 件）を作り、main の API から複製した。LLM はローカルの gemma-4-31B。抽出からやり直す複製は、修正前は止まり、修正後は最後まで通った。抽出を再利用する複製は、分類の結果を引き継いで通った。手順は [[testing]] にある
- **Azure の手順**：ビルドだけを本物の Docker に通し、ほかを身代わりにして最後まで進むことを見た

## 確かめていないこと

- Azure 上での `make azure-fix-admin` の実行と、linux/amd64 向けのビルド。[#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383) で検証をお願いしている（2026-12-29 の時点で報告なし）
- 商用の API と、管理画面の操作からの複製
- 監査では、本番のコードの差分は全部読んだが、テストコードと lockfile の中身は精査していない。見落としがあっても、この結果からは分からない

## Updates

- 2026-12-29: nishio が次の 2 つを決めた
  - リリース前の監査を v5.0 の確認項目に入れる。項目は [[v5-stable-release-readiness-2026-12-25]] の Updates にある
  - Makefile の Azure の手順は、ビルドの部分を CI で確かめる。PR [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)（未 merge）。Azure への push とデプロイは CI では見ない
- 2026-12-29: 「確かめていないこと」のうち、**linux/amd64 向けのビルドは通ることを確かめた**。[#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395)（未 merge）の CI で、`make azure-build` の 3 つのイメージ（4 分 40 秒）と `make azure-fix-admin`（43 秒）を本物の Docker でビルドした。[#1369](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1369) の壊れ方に戻すと、同じエラーで落ちることも手元で見た。Azure への push とデプロイは、引き続き [#1383](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1383) の報告待ち
- 2026-12-29: summary の対象期間を、本文と同じ 12-19〜12-27 に直した
- 2026-12-29: [#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395) が main に入った。上の「未 merge」は当時の記録
