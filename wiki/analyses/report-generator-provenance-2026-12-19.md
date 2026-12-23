---
title: レポートに「どの版で・いつ作ったか」を記録する（2026-12-19）
type: analysis
summary: "広聴AIのレポートの結果 JSON に、生成したバージョンと日時が入っているかを main のコードで確かめた。入っていなかったので、集約の段が generator（analysis-core の版と UTC の生成時刻）を書くようにした（Issue #1290、PR #1291、2026-12-19 merge）。本体のリリース番号と git commit は未記録のまま"
sources:
  - source-code.md
---

# レポートに「どの版で・いつ作ったか」を記録する（2026-12-19）

広聴AIで作ったレポートについて、「いつ」「どのバージョンのシステムで」作ったかが分かるか、という問いへの答え。古いレポートの表示が壊れた時に後方互換をどう直すかを判断したり、レポートを再現できるかを確かめたりする時に、この情報が要る。

観測：2026-12-19 に本体 main `e48f1d59`（変更前）を読み、変更を入れた後は main `4d7ec1f5`（2026-12-20）で確かめた。[[source-code]]より

## 変更前に記録されていたもの

**日時**は、次の 2 か所にあるが、どちらもレポートの記録として意図したものではなかった。

- **管理画面のレポート一覧**（`report_status.json`）の `created_at`。タイムゾーン付きの UTC で、管理画面と公開ビューアの一覧に「作成日時」として表示される。ただし、サーバー側の一覧の情報なので、レポートの JSON をサーバーの外に持ち出すと失われる
- **結果の JSON**（`hierarchical_result.json`）の `config` の中の `start_time` と `completed_jobs`。実行中の状態を config に書き込み、その config を集約の段がそのまま書き出すので、混ざって残っている
  - 集約は最後の段ではない。そのため `status` は `"running"` のまま残り、`end_time` はなく、集約より後の段は `completed_jobs` に入らない
  - `start_time` は `datetime.now().isoformat()` で書いており、タイムゾーンがない。サーバーがどのタイムゾーンで動いていたかが分からないと、時刻は決まらない
  - 公開用の `public_result.json` では、これらを実行状態として除いている（[[embedding-public-results]] の公開契約）

**バージョン**は、どこにも書き出していなかった。

- analysis-core の `__version__` は、CLI の `--version` の表示にしか使っていなかった
- 本体の版番号は git のタグにしかない（`package.json` などは 0.1.0 のまま。[[versioning-strategy]]）
- 手がかりになるのは 3 つだけだった
  - 各段の `config.<step>.source_code`：`inspect.getsource` で段の関数のソースが丸ごと入っているので、リリースごとのソースと突き合わせれば版を絞れる
  - モデルとプロバイダー：`config` と `intro` に入っている
  - JSON の形の違い：キーの有無などから時期を推定する。古いレポートで表示が壊れた [#886](https://github.com/digitaldemocracy2030/kouchou-ai/issues/886) も、この推定に頼った（[[issue-887-scattergl-csp-regression-2026-06-01]]）

## 入れた変更

Issue [#1290](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1290) を立て、PR [#1291](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1291) で実装した。2026-12-19 に nishio が merge している（`24d1d61c`）。

集約の段（`hierarchical_aggregation`）が、結果の JSON のトップレベルに `generator` を書く。

```json
"generator": { "name": "kouchou-ai-analysis-core", "version": "0.3.0", "generated_at": "2026-12-19T05:19:24+00:00" }
```

- `version` は `analysis_core.__version__`。`pyproject.toml` の版と一致することは、既存のテスト `test_version.py` が確かめている
- `generated_at` は、集約が結果を書いた時刻。UTC でタイムゾーンを付け、秒まで書く。パイプラインの開始時刻ではない。管理画面でラベルを編集すると集約をやり直すので、その時点の値に更新される
- レイアウト生成の段と翻訳 CLI は、既存の結果に書き足すだけなので `generator` を変えない
- `public_result.json` には、3 つのキーのうち値が文字列のものだけを、省略可能なキーとして写す。省略可能なキーを足すのは互換な変更なので、`schema_version` は 2 のまま
- `generator` の項目は `config` の外に置いた。`config` は実行状態が混ざり、形も再分析の都合で変わる。外に置けば、ビューアや外部ツールが後方互換を判断する時に使える

確かめたこと：analysis-core のテスト全体（1009 件）が通ること。足したテストは、実装を外すと 5 件落ちること。CLI から集約の段を実際に動かし、結果の JSON と公開用の JSON の両方に同じ `generator` が入ること。Docker の Web UI 経由では確かめていないが、API は同じ analysis-core をサブプロセスで起動するので、通る処理は CLI と同じ。

## 残っていること

- **本体のリリース番号（v4.2.0 など）と git commit**：まだ記録していない。Docker イメージには `.git` が入らず（`.dockerignore`）、版番号はタグにしかないので、実行時には取れない。入れるなら、イメージを作る時に build arg で渡し、それを analysis-core に渡す仕組みが要る。analysis-core の版はリリースの間は動かないので、main の commit を区別したい時にはこれが要る
- **ビューアへの表示**：「analysis-core x.y.z で生成（日時）」のような表示を足すかは、まだ決めていない
- **ブラウザ版（kouchou-ai-serverless）**：同じキーに自分の名前（`name`）を入れるかは、ブラウザ版の側で判断する。共通契約テストはキーの集合を固定していないので、この変更で落ちることはない
- **この変更より前のレポート**：`generator` はない。日時は管理画面の `created_at`、または `config.start_time`（タイムゾーンなし）で見るしかない。版は上の手がかりで推定する

## Open Questions

- 本体のリリース番号と commit を build arg で渡すか。渡す場合、手元で `docker compose build` する人は値を渡さないので、値がない時に何を書くか（空にするか、キーを省くか）
- ビューアの後方互換の判断を、`generator.version` を見て分ける形にするか。今は JSON の形を見て分けている

## Updates

- 2026-12-19: 初版。質問への回答として main `e48f1d59` を読み、Issue [#1290](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1290) と PR [#1291](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1291) を作成した
- 2026-12-20: PR [#1291](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1291) が 2026-12-19 に merge されたこと（`24d1d61c`）を main `4d7ec1f5` で確かめて追記した
- 2026-12-24（lint）: 「残っていること」の main の commit の区別には、build arg を使わない別の案がある。analysis-core のソースの SHA-256（指紋）を `generator` に足す形で、commit そのものは分からないが、同じソースで作ったかどうかを区別できる。fork の 101ta28 が監査記録で使っている方法を参考にした案で、2026-12-20 に nishio の判断で保留（[[audit-records-lessons-from-101ta28-2026-12-20]]）
