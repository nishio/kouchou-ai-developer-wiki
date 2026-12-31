---
title: ブラウザ版の結果をサーバ版で読めるという互換の約束 2026-11-26
type: analysis
summary: "ブラウザ版で作った結果のうち experimental と印を付けたもの以外はサーバ版で読める、という片方向の約束だけを守れば、両版は足並みを揃えずに発展できるという西尾の方針案。約束として回すために決めること（読めるの定義、印の付け方、昇格時の手順、公開範囲）を、2026-11-26 の両 repo の実装に照らして整理する。2026-12-25 までに印の書き方が決まり、約束は本体の docs、ブラウザ版の README と CI に入った"
sources:
  - source-code.md
  - serverless-integration-options-2026-11-24.md
  - serverless-product-direction-2026-09-08.md
  - serverless-shared-contract-mutations-2026-11-24.md
---

## 方針案（2026-11-26、西尾）

ブラウザ版とサーバ版の間の約束を、次の 1 つに絞る。

> ブラウザ版で作ったもののうち、experimental と印を付けたもの以外は、サーバ版で読むことができる。

この約束を守っていれば、両版は足並みを揃えずに、ある程度好き勝手に発展してよい。ブラウザ版の側（tokoroten）も、思いつきを experimental と印を付けて自由に投入できる。

チームの決定ではなく、西尾の方針案。[#921](https://github.com/digitaldemocracy2030/kouchou-ai/issues/921) の論点（本流にするか、所有、repo 統合）は、この案とは別に残る。

## 今の約束との違い

今の 2 版は「同じ入力なら同じように振る舞う」という振る舞いの一致を目標にしてきた。初期の適合性テストは本体の期待値と完全一致を比べ、一致しない点を既知の不一致リストに載せていた（[[serverless-integration-options-2026-11-24]]）。

方針案はこれを、**ブラウザ版からサーバ版へ、データの形だけを約束する片方向の約束**に置き換える。両版の実装の中身（抽出の仕方、クラスタの分け方、画面）は約束の外に出る。

org 版の共通契約テストは、すでにこの方向に動いている。org 版 main（`ec0c88a`）の `conformance/README.md` によると、期待値 JSON と既知の不一致リストは廃止され、Hypothesis が生成した入力で両実装の出力の性質（参照の整合、件数、公開範囲）を同じ検査器で確かめる形になった（[[serverless-shared-contract-mutations-2026-11-24]]）。

## 約束として回すために決めること

### 1. 「読める」が何を指すか

本体 main（`efbd0f28`）には、結果 JSON を受け取る入口がまだない。入力として取り込めるのは CSV だけ。したがって当面の「読める」は、利用者の操作ではなくテストで定義するしかない。候補は次の 3 段で、どこまで含めるかを決める。

- 本体の検査 `validate_output` と公開用変換 `build_public_result` を通る
- 本体の閲覧画面で描画できる
- 本体で再分析（再クラスタリングなど）の入力にできる

### 2. experimental の印をどこに付けるか

2 段に分けると扱いやすい。

- **フィールド単位**: 決まった場所（例: `experimental` という 1 つのキーの下）に入れ、サーバ版はそこを無視する。本体の `build_public_result` は「列挙していないキーは、どの深さにあっても出力に含めない」作りなので、未知のフィールドはもともと落ちる。この性質をそのまま約束に使える
- **レポート全体**: 階層や意見と出典の関係といった骨格に手を入れる時は、ファイル全体に印を付ける。印の付いたファイルは、サーバ版が読めなくてよい

ブラウザ版の書き出しは現在 `public_result.json` の schema_version 2 を出している（org 版 `src/lib/publicResult.ts`）。印のない出力は、サーバ版が対応している schema_version に限る、という形で版番号とも結び付けられる。

### 3. 昇格の時にだけ足並みを揃える

experimental の印を外す前に、サーバ版がその形を読めるようにし、共通契約テストに検査を足す。普段は別々に動き、昇格の時だけ両版の作業が要る。この手順を明文化しておかないと、印のないまま新しい形が出て約束が崩れる。

### 4. 公開範囲は experimental でも例外にしない

元コメント本文は、レポートで公開を指定した時だけ出す（[#1155](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1155)）。experimental の場所を通ってこの決まりを素通りされないよう、experimental の中身もブラウザ版の公開用変換で絞る対象に含める。サーバ版で落ちるから安全、ではなく、ブラウザ版の単一 HTML や JSON 書き出しの時点で公開範囲を守る。

## 約束に入らないもの

- **逆向き（サーバ版の出力をブラウザ版で読む）**: 方針案には入っていない。今の共通契約テストはこの方向も検査しているが、約束としては任意だと書いておくと、どこまでが約束かがはっきりする
- **振る舞いの一致**: 4 つのプロンプトの逐語一致や ward の合わせ方（[[serverless-implementation-2026-11-24]]）は、「サーバ版が読める」とは別の品質の判断になる。続けるかは、両版の結果を比べたい時に改めて決める

## Open Questions

- 「読める」を 3 段のどこまでにするか。本体に結果 JSON の取り込み口を作るなら、その時に利用者の操作としての定義に置き換える
- tokoroten がこの約束を受け入れるか（org 版は tokoroten の repo の fork で、tokoroten の repo も別に残っている）
- 昇格を誰が判断するか。org 版の maintainer か、本体の maintainer か

## Updates

- 2026-11-26: 初版。西尾の発言を方針案として記録し、org 版 main（`ec0c88a`）の共通契約テストと公開用変換、本体 main（`efbd0f28`）の `build_public_result` と結果の取り込み口の有無を確認した。ブラウザ版を動かしての確認はしていない
- 2026-11-28: 同日の Slack の続き。「experimental な機能はブランチで試すのとどう違うか」という質問に対し、言語が違うので monorepo にはせず、それぞれのリポジトリは main 1 本で進める、と西尾が答えた。質問者も、ブランチは自動でデプロイされない（利用者に試してもらえない）点が違いだと確認した。[[slack-logs-repository]]より
- 2026-12-24: 両版の最新の main（org 版 `7ee94fc`、本体 `78b869bc`）で、約束が今どこまで成り立つかを確かめた。[[source-code]]より
  - **通常レポートは読める**。ブラウザ版のサンプル（意見 7,491・クラスタ 111）をブラウザ版の公開用変換に通し、本体の `validate_output` と `build_public_result` に渡した。検査の指摘は 0 件で、本体の変換の前後で内容は変わらなかった。元コメントの公開を指定した場合もしない場合も同じ。確かめたのは上の 3 段の 1 段目だけで、本体の画面での表示と再分析は確かめていない
  - **`experimental` というキーは、今のコードのままでも本体に漏れない**。レポート全体と意見の 1 件に `experimental` を足して本体の変換に通すと、どちらも落ちた。ただしブラウザ版の公開用変換でも落ちる。書き出したファイルに experimental の内容を残したいなら、ブラウザ版の変換に、出してよい項目として足す作業が要る
  - **賛否スペクトラムの保存ファイルは、今すでに本体で読めない**。`.stance-spectrum.json` は意見・タグ・候補グラフ・座標を持つ別の形式で、`clusters` も `arguments` もない。`validate_output` なら止まるが、`build_public_result` だけを通すと、エラーにならずに意見 0 件のレポートになる。約束に従うなら experimental と印を付ける最初の対象になる。取り込み口を作る時は、変換の前に必ず検査を通す
  - **約束の向きの検査が、共通契約テストにはまだない**。今のテストは、両版の出力を同じ検査器に通し、本体の公開 JSON をブラウザ版で読むところまで確かめている。ブラウザ版の公開 JSON を本体のコードに渡す検査はない。今回の手順をテストに足せば、約束そのものを CI で守れる
  - **約束の土台になる決まりは本体の docs にある**。`docs/development/public-result.md` は、省略可能なキーを足すのは互換な変更で、読む側は知らないキーを無視する、キーを消したり意味や型を変えたりする時は `schema_version` を上げる、と定めている。experimental の書き方の正本も、ここに足すのが自然
  - 本体の main に合わせて毎週走る共通契約テストは、11-30 から 12-21 までの 4 回とも成功した。この間にブラウザ版へ入った変更は、輪郭の分割（[ブラウザ版 PR #17](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/17)）の 1 本だけで、公開 JSON の形は変えていない
  - ブラウザ版に experimental の印はまだなく、本体に結果 JSON の取り込み口もまだない。Open Questions のうち、印の置き場所は上の docs が候補になり、残りは未決のまま
- 2026-12-24（続き）: 約束の向きの検査を共通契約テストに足す [ブラウザ版 PR #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18) を作った（`test/browser-report-readable-by-server`、未 merge）。ブラウザ版の公開 JSON を本体の `validate_output` と `build_public_result` に渡し、参照の問題がなく、変換の前後で内容が変わらないことを確かめる。通常の分析・再クラスタリング・多対多の出典の 3 つのテストで使う（多対多の出典はクラスタのないデータなので、変換の検査だけ）
  - ブラウザ版の変換にサーバ版が知らない項目をわざと足すと、従来のテストは通り、新しい検査だけが失敗した
  - この検査は、公開 JSON に増えた項目をすべて止める。experimental の印の書き方を決めたら、印の付いた項目を検査から外す。それまでは、項目を足すたびに本体側の対応か印の決定が要る
- 2026-12-24（続き 2）: experimental の印の書き方を [[serverless-experimental-marker-proposal-2026-12-24]] に案としてまとめた（未決）。上の「2. experimental の印をどこに付けるか」のうち、項目の印は一番上の `experimental` 1 か所に置く。レポート全体の印は、旗ではなく別の形式で包む形にする。旗だけだと、サーバ版が意味の変わった値を普通のレポートとして読むため
- 2026-12-24（続き 3）: 西尾の判断で、印の書き方を案のとおり反映する PR を出した（[ブラウザ版 #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18)・[#19](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/19)、本体 [#1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318)、いずれも未 merge）。印の書き方の正本は、契約としての扱いを本体の `docs/development/public-result.md`、使い方をブラウザ版の README に置く
- 2026-12-24（続き 4）: [ブラウザ版 #18](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/18)・[#19](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/19) を merge した。ブラウザ版の公開 JSON をサーバ版のコードで読めることは、ブラウザ版の main と PR の CI で検査される。`experimental` の下に置いた項目だけは検査から外れる。本体の docs（[#1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318)）は未 merge
- 2026-12-25: 本体の docs（[#1318](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1318)）も merge した。約束は、本体の公開契約、ブラウザ版の README、ブラウザ版の CI の 3 か所に入った。サーバ版の画面での表示と再分析は、まだ検査していない
- 2026-12-29: Open Questions から「印の書き方と正本の置き場所」を外した。書き方は [[serverless-experimental-marker-proposal-2026-12-24]] の案に決まり、正本は本体の `docs/development/public-result.md`（契約としての扱い）とブラウザ版の README（使い方）に置いた。
