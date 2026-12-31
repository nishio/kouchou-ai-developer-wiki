---
title: v5.0 を長期の安定版にする前にやることと、実験的扱いにするもの 2026-12-25
type: analysis
summary: "v5.0 を長期の安定版として出す想定での洗い出し（AI の案。決定したものは Updates に書く）。GPT-4 系の提供終了（2027-01-14）への対応は、2026-12-25 に公開した v4.2.1 と analysis-core 0.4.0 で済んだ。v5.0 までにやることを、約束の範囲・後から変えにくい仕様・実機確認・保守の決まりに分けた。実験的扱いの候補は、意見の切り直し、ポンチ絵、対立軸ビュー、LLM 直接グルーピング、賛否・新規性スコア、読み取り API と MCP、外部の分析プラグインなど"
sources:
  - source-code.md
  - github-dev-docs.md
  - versioning-strategy.md
  - long-term-strategy-2026-11-02.md
  - design-principles.md
  - serverless-experimental-marker-proposal-2026-12-24.md
---

v5.0 を「長く使える安定版」として出すと想定し、それまでにやることと、安定の約束から外すものを洗い出した。**AI（Claude Code）の案で、決定ではない。** 本体 main `5fac5c58` のコード・docs と、2026-12-25 の GitHub の Issue・PR・CI を見た。機能を動かし直してはいない。「未確認」は、PR や Issue に確認の記録が見つからなかったという意味。

v5.0 の時期は書籍の発売に合わせる。発売日は未定で、マイルストーン M5 の期限は仮に 2027-03-31 とする（nishio、2026-12-29）。発売日が決まったら見直す期限で、リリース日の約束ではない。

## 結論

1. **GPT-4 系の提供終了（2027-01-14）は v5.0 を待てない。** 先に v4.2.1 を出す
2. **足りないのは機能より「何を約束するか」の線引き。** 今の本体には、画面にも docs にも「実験的」の区別がほとんど無い
3. **線引きは v5.0 の前が安い。** v4.2.0 の後に入った機能はまだどの版にも入っておらず、今なら既定値も形も断りなく変えられる

## v5.0 より先：GPT-4 系の終了への対応

既定のモデルは今も `gpt-4o-mini`（管理画面、CLI、接続確認）。Windows・Mac・Linux のセットアップガイドは最新リリースのダウンロードを案内しているので、main だけ直しても、新しく始める人は、終了後に動かなくなる既定値の v4.2.0 を受け取る。[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303) は担当も PR も無く、M5 にも入っていない。

**おすすめは、v4.2.0 から枝を切った v4.2.1。** 入れるのは次の 2 つ。

- 既定モデルの変更（[#1303](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303)）
- Flex が混んだ時に標準処理へ切り替わらない不具合の修正（[#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307)）。移行先の `gpt-5.6-luna` は Flex で送られるので、これが無いと混雑時に長く待つ。v4.2.0 に重ねてみると、衝突するのはテスト 1 ファイルだけだった

main から v4.3.0 を出すと、下の実験的な機能も一緒に世に出て、線引きの前に利用者が付く。CLI 向けに PyPI の analysis-core も出し直す。Luna は 49 行の入力で完走を確認済みだが、出力の質は測っていない（[[gpt-5-6-luna-cost-and-flex-2026-12-21]]）。以前「v4.2.1 は出さない」と決めた時（2026-10-28）には、この期限は考慮されていない。

## v5.0 までにやること

### A. 必須：約束の範囲を書く

- [ ] 「標準／実験的／本体の外」の 3 段の定義と一覧を docs に 1 ページ作り、画面の実験的な機能には「実験的」と表示する
- [ ] 安定を約束するものを列挙する。案：`public_result.json`、CLI の主な設定とコマンド、管理画面の基本の流れ（CSV → 階層クラスタリング → 公開・書き出し）、v4 で作ったレポートが開けること
- [ ] 安定版と矛盾する記述を直す。README は「開発の初期段階で、互換性のない変更がありうる」、PyPI の分類は `3 - Alpha`、連絡先は仮の `info@example.com`
- [ ] 支える期間、直す範囲（セキュリティ・モデルの終了・重大な不具合）、枝の運用を決める。`SECURITY.md` に対象の版の記載が無い。案：`release/5.x` を切り、次のメジャーが出てから 6 か月まで
- [ ] v4 からの更新手順と変更点を書く。今は README の「バックアップを推奨」だけ

### B. 必須：後から変えると互換性を壊すものを先に決める

| 項目 | 今の状態 | 案 |
|---|---|---|
| 旧名の管理キー [#1310](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1310) | v5.0 で削除と決定済み | 予定どおり消す |
| `hidden_properties` [#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) | 名前に反して、該当コメントから抽出した意見は公開される | 「本文だけを隠す」に合わせて改名する。丸ごと外したい時は入力 CSV から除く、と書く |
| csv出力モード [#1302](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1302) | 新規レポートで既定オン。パブコメ用プロンプトへの切り替えにする構想がある | 今の設定は「CSV を出す」の意味に固定し、パブコメモードは別の設定として後で足す。こうすれば v5.0 を待たせない（2026-12-28 に [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1381) で、別の設定 `purpose` として実験的に入った） |
| 公開 JSON の `opposition_axes` | 対立軸ビュー専用なのに、安定を約束する項目と並んでいる | 契約の表で「実験的、変わりうる」と明記する |
| 可視化の既定値 | 4 か所にあり、値が違う | 1 か所にまとめる |
| 結果に残る版番号 | main は 0.3.0 のままだが、PyPI の 0.3.0 の後に analysis-core へ 21 コミット入っている | リリース時に必ず上げる。同じ番号で中身の違う結果を作らない |

### C. 必須：実物で確かめる

自動テストは揃っていて、毎日の E2E も直近 5 回は成功している。足りないのは実機と実 AI の確認。

- [ ] **Apple Silicon の Mac** でレポートを最後まで作る。落ちる不具合 [#898](https://github.com/digitaldemocracy2030/kouchou-ai/issues/898) の対策は 6 月に入ったが、直ったかは未確認
- [ ] **Windows 実機** のセットアップ。実機用 workflow の最後の成功は 2026-05-22 で、その後 Node 26 への更新などがあった
- [ ] 新しい既定モデルで、数百件のレポートを作って中身を読む
- [ ] v3・v4 の時に作ったレポートを、更新後の環境で開く・再利用する・書き出す
- [ ] 静的書き出しの ZIP、実際の Google スプレッドシートの取り込み（どちらも依存や管理キーの変更後は未確認）
- [ ] Gemini と OpenRouter。モデル一覧ではチャットモデルが全て「動作未検証」。確かめられなければ、v5.0 で対応を約束する相手から外す（[#913](https://github.com/digitaldemocracy2030/kouchou-ai/issues/913)、[#991](https://github.com/digitaldemocracy2030/kouchou-ai/issues/991)）

### D. できれば

- モデルの終了に気づく仕組み [#1304](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1304)。**長期の安定版を最初に壊すのは、自分たちのコードより外部のモデルの終了**なので、D の中では最優先
- リリース候補版（RC）を出し、書籍の読者に近い人に試してもらう
- 貢献者の一覧 [#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199)、公開 JSON の告知 [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178)（どちらも M5 に登録済み）

### v5.0 を待たせなくてよいもの

結果 JSON の分割読み込み、Bedrock・Anthropic への対応、指定カテゴリ分類の画面 [#997](https://github.com/digitaldemocracy2030/kouchou-ai/issues/997)、音声入力、マンダラート、Polis の参加者の散布図 [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1248)、Node をなくす [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885)。どれも後から互換を保って足せる。

## 実験的扱いにするもの

判断の基準は 3 つ。(1) 実データ・実 AI で確かめた記録があるか、(2) 普通の利用者が画面だけで使い切れるか、(3) 今の形を何年も保つ気があるか。

### 画面に出ているもの（優先）

| 機能 | 理由 | 扱いの案 |
|---|---|---|
| **意見のグループを切り直す** [#1267](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1267) | 散布図のある公開レポート全部に出て、これだけを消す設定が無い。閲覧者が作った別のグループ分けを、発行者のレポートの URL で共有できる。2 次元に縮めた座標を元に分けるので、本来の分析とは別物 | **既定でオフ**、レポートごとにオン。共有先に「閲覧者が切り直した表示」と出す |
| **ポンチ絵** [#1266](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1266) | PR では模擬応答だけで、実際の画像生成は未確認。モデルが未設定でもメニューに出て、押すとエラーになる | 未設定なら**メニューに出さない**。実験的と表示 |
| **対立軸ビュー** [#1249](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1249) | データを作る部分が本体の外（個人 repo）にあり、結果ファイルを手で差し替える必要がある | データがある時だけ出る今の形のまま、実験的と表示 |
| **LLM 直接グルーピング** | v4.2.0 で公開済みで、需要もある。ただし件数設定の根拠は 1 データ・1 モデル・各 1 回の比較で、「全件を一度に読む」はモデルの上限に左右される。カテゴリの指定は CLI だけ | 選択肢は残し、実験的と表示。**標準への昇格候補の筆頭** |

### CLI・開発者向け

| 機能 | 理由 | 扱いの案 |
|---|---|---|
| 賛否スコア・新規性スコア・意見分類 | 既定は無効。賛否は、何への賛否かが公開 JSON に残らない | docs に実験的と書く |
| 読み取り API と MCP [#1253](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1253) | 確認は架空のレポートでのみ。鍵を設定しなければ無効 | 実験的。URL に `v1` とあるが、形の約束はまだしない |
| **外部の分析プラグイン** | CLI も管理画面も読み込まず、Python から直接使う時だけ動く | **安定を約束しない**。「v5 の中核は 3 種のプラグイン」という当初の説明も改める |
| 可視化・入力プラグインの作り方 | 本体のソースに足す形で、外から差し込めない | 同梱のものは標準、作り方の契約は「マイナー版で変わりうる」 |
| UMAP 平面の使い回し、レイアウト生成、ワークフローの自作 | 使う人が限られる。条件式の評価は未完成で、解釈できない条件は「実行する」になる | docs に実験的と書く |

### 確かめれば標準にできるもの

- **PowerPoint 書き出し** [#1268](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1268)：ファイルの中身は確認済み。PowerPoint 本体で開いて崩れないかを見る
- **Polis のコメント取り込み** [#1317](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1317)：実 AI でのレポート作成と、票数の絞り込みを見る
- **YouTube 取り込み**：依存を作り直した後、実際の API で 1 回通す

### 標準のままでよいもの

階層クラスタリング、散布図・階層図・階層リスト、検索と絞り込み、元コメントの表示（レポートごとに許可）、静的書き出し、CSV とスプレッドシートの入力、OpenAI。ローカル LLM は「接続は標準、質はモデル次第」と分けて書く。

## 実験的の意味（案）

- マイナー版で、形が変わったり無くなったりする。ただし、他の標準機能やレポートの閲覧は壊さない
- 画面では「実験的」と表示し、**公開レポートの閲覧者に見えるものは既定でオフ**にする
- 標準に上げる条件：実データ 3 種以上と実 AI での確認、利用ガイド、形を保つと決めること
- 2 つのマイナー版の間、使われた形跡も手入れも無ければ、外すかを検討する

公開 JSON での書き方は [[serverless-experimental-marker-proposal-2026-12-24]] で決めた規則に合わせる。

## 進める順番

v4.2.1 は公開済み。2026-12-29 の方針変更に合わせて直した（変更前の順番は Updates）。

1. **今：Issue にあるものを、実験的に実装する。** 新機能もアイデアだけの Issue も歓迎する。この段階では、安定版に入れるかを決めない。main では新機能を全部表示してよい
2. v5.0 の時期の目処が立ったら、その時にできているものを見て、安定版に入れるものと実験的扱いにするものを決め、表示と既定値を直す
3. B の仕様を決めて直す
4. リリース前の監査をしてから RC を出し、C の実物確認をする
5. 書籍の発売に合わせて v5.0.0 を出す

## Open Questions

- 「意見の切り直し」を既定でオフにしてよいか
- LLM 直接グルーピングを、実験的のまま v5.0 に出すか、確認を足して標準にするか
- 安定版を支える期間。長く約束するほど、モデルの終了のたびに修正版を出す負担が増える
- PyPI の analysis-core を同時に 1.0 にするか、0.x のままにするか

## Updates

### 2026-12-25：v4.2.1 を先に出すことに決めた

- nishio が v4.2.1 を先に出す方向に決めた。main 向けの [#1319](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1319) と、v4.2.0 から切った `release/4.2` 向けの [#1320](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1320) を作り、同じ日に両方を merge した。v4.2.1 のタグと Release はまだ出していない。
- v4.2.1 に入れるものは 2 つでなく 3 つ。v4.2.0 の LLM 直接グルーピングは `gpt-4o-mini` に固定されていて、画面で別のモデルを選んでも変わらないので、[#1219](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1219) も要る。
- 作業中に分かったこと：
  - 管理画面の初期値は「モデル一覧の先頭の選択可能なモデル」。GPT-4o 系を選べなくするだけでは、単価が 10 倍の Terra が初期値になる。Luna を先頭に移し、テストで固定した。
  - GPT-5.6 系は Flex（最長 900 秒待つ）で送られるので、30 秒で終わるはずの API 接続確認が長く待つ。接続確認だけ標準の処理にした。
  - Issue の自動ラベル付けは、すでに提供が終わった `gpt-4.1-nano` を使っていた。エラーを握りつぶすので、workflow は成功と表示され続ける。
- 残り：利用アカウントと費用上限を決めて、既定の設定で実 API の小さなレポートを作る。その後にタグと Release。

### 2026-12-25：v4.2.1 候補を実 API で確認した

- `release/4.2` のコードで、モデルを指定せずに 30 件を分析し、`gpt-5.6-luna` で通常の分析と LLM 直接グルーピングが完走した。接続確認は 2.3 秒。推定費用は合計 0.02 ドル弱（[#1303 の記録](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303#issuecomment-8062514739)）。
- 管理画面の操作から始めるレポート作成と、Docker での実行は確かめていない。
- 残高不足の時、待っても直らないのに 9 回送り直し、判定まで約 19 秒かかる。v4.2.1 には入れず、後の改善候補とする。

### 2026-12-25：v4.2.1 を公開した

- nishio がレポート 2 件を見て問題ないことを確認し、[v4.2.1](https://github.com/digitaldemocracy2030/kouchou-ai/releases/tag/v4.2.1) を最新版として公開した。
- PyPI の analysis-core は別に公開が要る。最新の 0.3.0 は既定が `gpt-4o-mini` のままなので、モデルを省略した CLI の実行は 2027-01-14 以降に失敗する。

### 2026-12-25：CLI は main から analysis-core 0.4.0 を出すことに決めた

- 0.3.0 に修正だけを足す 0.3.1 ではなく、main をそのまま 0.4.0 として出す。新機能は CLI で試せるべき、という nishio の判断。本体（v4.2.1）は修正だけ、CLI は新機能も先に届ける、という分け方になる。
- 版上げの PR は [#1325](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1325)（未 merge）。lock なしの新しい環境でもテストが通った。残りは実 API の確認とタグの push。

### 2026-12-25：analysis-core 0.4.0 を PyPI に公開した

- [#1325](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1325) を merge し（`90a320e7`）、[analysis-core 0.4.0](https://pypi.org/project/kouchou-ai-analysis-core/0.4.0/) を公開した。モデルを省略した CLI の実行も `gpt-5.6-luna` を使うので、0.4.0 に上げれば GPT-4o 系の終了の影響を受けない。0.3.0 以前のままの人は、版を上げるかモデルを指定する必要がある。
- 公開前に、通常の分析（独自ラベル・賛否・新規性つき）、LLM 直接グルーピング、指定カテゴリへの分類が実 API で完走した。推定費用は合計 0.033 ドル（[記録](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1303#issuecomment-8068995330)）。PyPI の wheel は、確認に使ったファイルと同じもの。
- Linux（aarch64）以外では確かめていない。

## Updates

- 2026-12-26: `hidden_properties` は「本文だけを隠す」に決まった（[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180)）。残りは改名するかどうか。実装は [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)（未 merge）
- 2026-12-27: [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) を merge した
- 2026-12-27: `hidden_properties` を `hide_original_comments_where` に改名する PR [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347) を出した（未 merge）。旧名も使えるので、既存の設定ファイルと記録はそのまま動く。旧名をなくす予定は決めていない
- 2026-12-27: [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1347) を merge した（`c6d0b659`）。[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は閉じた
- 2026-12-29: **リリース前の監査を、確認項目に入れた**（nishio の決定。上の「進める順番」の 4 で、RC を出す前に行う）。前のリリースから main に入った PR をまとめて 1 回見直す。理由は [[merged-pr-audit-2026-12-28]]
  - [ ] 本番のコードの差分を、PR ごとでなく全体として読む。PR どうしの組み合わせと、差分の外にある周りの手順（Makefile・Docker・セットアップ）を重点に見る
  - [ ] 認証・秘密情報・公開範囲・データ形式・依存関係の変更は、別に取り出して見る
  - [ ] 見つけた不具合は、再現させてから Issue にする。v5.0 までに直すか、既知の問題として書くかを 1 件ずつ決める
  - [ ] 監査した commit を記録し、その後に入った変更だけを RC の前にもう一度見る
- 2026-12-29: v4.2.1 と analysis-core 0.4.0 が公開済みであることを summary に反映し、決着した問いを外した。パブコメ用の切り替えは [#1381](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1381)（2026-12-28 merge、実験的）で、csv 出力モードとは別の設定 `purpose` になった
- 2026-12-29: open だった 5 本の PR が main に入った（`a315e0ae`）。v5.0 のリリースノートと監査で扱うこと（AI がまとめた候補）
  - **リリースノートに書く：一覧を読めない環境では 503 になる（[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)）**。レポート一覧が壊れているか失われている環境では、これまで 0 件に見えていた画面が 503 の説明に変わり、直すまでレポートを作れない。保存先の設定が足りない時も、起動に失敗せず、起動して 503 を返す。対処は本体の `docs/deployment/storage-snapshot-operations.md`
  - **リリースノートに書く：一部だけを分析したレポートの調査概要が 1 文増える（[#1394](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1394)）**。`sample_seed` を使っていなくても、`limit` で切り詰めたレポートの集計をやり直すと増える。翻訳つきなら、調査概要の訳のやり直しが要る。`report.html` を作り直すと、調査概要の段落も増える
  - **監査で重点的に見る**：[#1365](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1365)・[#1391](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1391)・[#1395](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1395) は、CodeRabbit が利用上限で未レビューのまま入った。AI（Claude Code）が merge 前に読んだのは実装の差分だけで、テストコードは通読していない。実際の Azure での確認は [#1398](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1398)
- 2026-12-29: **収束フェーズをいったんやめ、実験的に実装するフェーズにした**（nishio の決定、Slack で告知）。v5.0 がいつになるか分からないため。「進める順番」を直した
  - 変更前は、v4.2.1 → 実験的の線引き → B の仕様 → RC と実物確認 → 発売日が決まったら v5.0.0、の順で、4 番目まで先に終えて待つ案だった
  - 上の「実験的扱いにするもの」の表は 2026-12-25 時点の候補として残す。線引きの時に、その後に増えた機能も含めて見直す
  - M5 の期限は仮に 2027-03-31 とする（nishio の決定）。GitHub の M5 も同じ日に変更した
  - main では新機能を全部表示してよい（nishio の判断）。安定版を使いたい人は、安定版のリリースを使っているはずなので。線引きを待つ間も「実験的」と表示して既定でオフにする、という AI の案は採らない。表示と既定値は、「進める順番」の 2 で線引きをする時に見直す
- 2026-12-31: 「v5.0 を待たせなくてよいもの」のうち、Polis の参加者の散布図 [#1248](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1248) は 2026-12-25 に merge、Node をなくす [#885](https://github.com/digitaldemocracy2030/kouchou-ai/issues/885) は 2026-12-29 に close した
