---
title: API・管理画面・公開ビューアのミューテーションテスト 2026-12-25
type: analysis
summary: "apps/api・apps/admin・apps/public-viewer に初めてミューテーションテストをかけた。テストが気づけた割合は API 51.5%、管理画面 39.9%、公開ビューア 43% 以上。PR #1326・#1327・#1328 のテストで 73.9%・68.5%・59% 以上になる。別の意見グループを上書きする保存や、効かないチェックボックスなど、本体の不具合も見つかった"
sources:
  - source-code.md
  - mutation-testing-llm-grouping-classification-2026-12-25.md
---

# API・管理画面・公開ビューアのミューテーションテスト 2026-12-25

対象: kouchou-ai main `1bbcca6d`。[[source-code]]より

ミューテーションテストは、コードを 1 か所ずつ機械的に壊し、既存のテストが気づくかを数える手法。これまでは analysis-core だけにかけていた（[[mutation-testing-llm-grouping-classification-2026-12-25]]）。

## 結果

| アプリ | 壊した数 | 元のテストが気づけた数 | テスト追加後 | PR |
|---|---|---|---|---|
| API | 7,805 | 4,021（51.5%） | 5,769（73.9%） | [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326) |
| 管理画面 | 6,389 | 2,546（39.9%） | 4,377（68.5%） | [#1327](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1327) |
| 公開ビューア | 6,577 | 2,825（43%）以上 | 3,895（59%）以上 | [#1328](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1328) |

- PR は 3 本ともテストだけを足している（2026-12-25 に 3 本とも merge）。追加後の数は、足したテストを流して新しく気づけた数を元の数に加えたもの
- 公開ビューアは、判定を保留した 1,099 か所を気づけた数に入れていないので、下限の値
- UI の土台（`components/ui`・テーマ・アイコン）、`ChartCore.tsx`、`ClientProvider.tsx`、JSX 属性の文字列は対象外

## 塞いだ穴

- **API**：スプレッドシート系ルートの認証、読み取り専用 MCP（テストが 0 件だった）、ストレージへの退避と復元、複製のロックと後片付け、YouTube の取り込み内容
- **管理画面**：Basic 認証のユーザー名の照合、管理キーの中継、公開状態の切り替え、再利用ページでの設定の引き継ぎ、操作メニュー、PowerPoint の中身
- **公開ビューア**：キャッシュ失効 API の秘密の比較、レポート取得時の失効用タグ、散布図の点と意見の対応、数値フィルターの境目、グループの切り直し

## 見つかった本体の不具合

テストを書く途中で見つかり、別の担当が再現した。上の 3 本の PR では直していない（その後、別の PR で 23 件とも直した。Updates を参照）。影響の大きいもの：

- **管理画面の意見グループ編集**：階層を切り替えた直後に保存すると、選択欄に見えているグループに、別のグループのタイトルと説明を上書きする
- **管理画面の再利用**：第 2 階層が 10 未満のレポートは、何も変えなくてもグループ数が 10 に変わる。モデル一覧の取得中に開始すると、モデルが空のまま送られる
- **管理画面の新規作成**：選んだ CSV が後から読めなくなると、理由を出す代わりに画面全体が壊れ、入力も消える
- **公開ビューアの散布図**：フィルタなしの表示で同じ点を 2 回描いている。上に重なる点のホバーには、元コメントと出典の案内が無い
- **公開ビューアの属性フィルター**：値の文字やチェックボックスを押すと、2 回に 1 回効かない

先に修正 PR を出した 4 件を除く 19 件の一覧は、[#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)（管理画面）・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)（API）・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335)（公開ビューア）にある。

## 次に使える知見

- **穴は「つなぎ目」と「丸ごと未到達」に偏る**。画面から API へ渡す値、認証、失敗時の表示が多い
- **変異の仕分けは不具合探しにもなる**。「ここが壊れたら利用者に何が起きるか」を 1 つずつ考えてテストを書くと、今の振る舞いが既におかしい箇所に当たる
- **変異を 1 つのプロセスの中で切り替えて数える時は、変異なしでも繰り返して通ることを確かめる**。繰り返すと落ちるテストがあると、気づいていない変異まで「気づけた」と数えてしまう
- 計測の作業フォルダは `/tmp` に置かない。大量の一時ファイルで容量の上限に達し、結果が 2 回失われた
- 1 回の計測に数時間かかるので、CI には向かない。常設するなら PR で変わったファイルだけにする

## 道具がそのまま使えなかった点と回避策

StrykerJS 10.2.0（TypeScript）も mutmut 3.8.1（Python）も変異を作るところだけを使い、テストは自作の仕組みで流した。1 つのプロセスの中で変異を切り替え、その変異を通るテストだけを繰り返す。

### StrykerJS（管理画面・公開ビューア）

- **そのままでは遅い**。管理画面の 2 ファイル・94 変異で 4 分 32 秒かかった（並列 3）。公開ビューアは最初のテスト実行で失敗した（原因は特定していない）
- **回避策**：`@stryker-mutator/instrumenter` で変異をソースに埋め込み、自作の jest 環境（`testEnvironment`）で切り替えた
- **jest-runner を設定ファイルと別の場所に入れた時は、`plugins` に `dist/src/index.js` の絶対パスを渡す**。`require.resolve("@stryker-mutator/jest-runner")` は `mixin-jest-environment.cjs` を返し、プラグインとして読み込まれない
- **`next/dynamic` を呼ぶファイルは変異から外す**。第 2 引数がオブジェクトリテラルでないとコンパイルできず、変異を埋め込むとそのファイルを読むテストが動かなくなる。`ChartCore.tsx` と `ClientProvider.tsx` を対象外にしたのはこのため

### mutmut（API）

- **FastAPI のルートが丸ごと対象外になる**。mutmut は、`staticmethod` か `classmethod` が 1 つだけ付いた関数を除き、デコレータの付いた関数を飛ばす。`router`・`server`・`app` のデコレータが 1 つ付いた関数も変異させ、複製からはデコレータを外すように、mutmut を書き換えた
- **`src.` で始まるモジュール名を受け付けない**。API のテストは `src.` から import するが、mutmut の集計はこの名前を assert で拒む。テストが通った関数の記録先を、自作の pytest プラグインに差し替えて避けた

## Open Questions

- API の `shell_export`（書き出し時の noindex、重複 slug の検出など）に、塞ぐ価値のある穴が残っている
- 下の Updates（2026-12-31）の「直していない動き」を直すか。どれも Issue にはしていない
- MCP のテストは `FastMCP` を偽物に差し替えている。実物の `mcp` パッケージとの結合は未確認

## Updates

- 2026-12-25: [#1327](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1327)（管理画面）と [#1328](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1328)（公開ビューア）を merge した。[#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326)（API）は CI が通り、未 merge
- 2026-12-25: [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326) で、テスト中の保存先を `conftest.py` でローカルに固定した。開発者の `.env` が Azure 向けだと、テスト用のレポート一覧で実際のストレージを上書きしうるという CodeRabbit の指摘による
- 2026-12-25: [#1326](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1326)（API）も merge した。3 本とも main に入った
- 2026-12-25: 見つかった不具合 23 件のうち 4 件の修正 PR を出した（未 merge）。残り 19 件は、管理画面 [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・API [#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・公開ビューア [#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335) の Issue にまとめた
  - [#1329](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1329)：意見グループの編集で、別のグループの内容で上書きされる
  - [#1330](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1330)：キー除去スクリプトの再実行で、ストレージに残ったファイルも上書きする
  - [#1331](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1331)：属性フィルターのチェックが 2 回に 1 回効かない
  - [#1332](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1332)：フィルターなしの散布図で、ホバーに元コメントと出典の案内が出ない
  - 公開ビューアの 2 件は、修正前と修正後のビューアを並べて起動し、Chromium で同じ操作をして確かめた
- 2026-12-25: [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333) の 1 件目、再利用でグループ数が黙って変わる件の修正 PR [#1336](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1336) を出した（未 merge）。再利用ページに意見グループ数の欄も出す
- 2026-12-26: 修正 PR 5 本（[#1329](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1329)・[#1330](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1330)・[#1331](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1331)・[#1332](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1332)・[#1336](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1336)）を merge した（main `b18c4afa`）。残りは [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335)
  - [#1336](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1336) のレビューで、LLM 直接グルーピングでは意見グループ数の指定が使われないと分かった。再利用ページでは欄を出さないようにし、新規作成の画面の分は [#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333) に足した
- 2026-12-26: 残り 19 件の修正 PR を 5 本出した（未 merge）。管理画面の再利用 [#1338](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1338)・新規作成 [#1339](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1339)、API の設定とメタデータ [#1340](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1340)・取り込み [#1341](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1341)、公開ビューア [#1342](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1342)
  - 再利用は、提供終了のモデルのままでは進められないようにした。API が再利用のたびに要約を作り直し、何も変えなくてもモデルを使うため
- 2026-12-26: 上の 5 本を merge し（main `aa609b9b`）、[#1333](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1333)・[#1334](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1334)・[#1335](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1335) を閉じた。見つかった不具合 23 件の修正がすべて main に入った
- 2026-12-26: [#1340](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1340) のレビューで、設定ファイルの無い古いレポートは複製でも `hidden_properties` が消えると分かり、修正 PR [#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343) を出した（未 merge）
  - 確かめる途中で、`hidden_properties` を指定した新しい分析が最後の集計でエラーになることも分かった。抽出が属性の列を `args.csv` に書かなくなった（2025-03-30 の `745f34ab`）のに、集計はその列を求めるため。未修正で、[#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344) にした。設定の意味を決める [#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) と合わせて考える
- 2026-12-26: [#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343) を merge した（main `b17b1b13`）
- 2026-12-26: `hidden_properties` は「本文だけを隠す」設定に決まり（nishio、[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180)）、[#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344) の修正 PR [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) を出した（未 merge）
  - ガイドの例どおり数値で値を書くと何も隠れないことも分かり、一緒に直した。CSV は全列を文字列で読むため。エラーだけを直していたら、隠したつもりの本文が黙って公開されていた。テストが `args.csv` を手で作っていて、抽出が書かなくなった列に気づけなかった
  - 最初の修正は文字列に揃えて比べていて、CSV の `10.0` と設定の `10` が一致せず、本文が公開されるままだった（別セッションと CodeRabbit の指摘）。数値は数として比べ、1 件も当たらない値は警告するようにした。足したテストの 1 件が単独実行では落ちることも分かり、直した
- 2026-12-26: `extraction.categories` も同じ箇所でエラーになるので、始める前に止めて `opinion_classification` を案内する PR [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346) を出した（未 merge）。分類の処理は 2025-07-27 に消えていて、設定とガイドだけが残っていた。分類済みの古いレポートの再集計には要るので、設定項目は残した
- 2026-12-27: [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345)（`c435a871`）と [#1346](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1346)（`a128a77a`）を merge し、[#1344](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1344) が閉じた。[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は、設定を改名するかが未決なので open のまま
  - merge 後の main（`a128a77a`）の CI はデプロイまですべて通った。ただし PyPI の最新版 analysis-core 0.4.0（2026-12-25）は 2 件の修正より前なので、PyPI から入れた CLI では `hidden_properties` を指定した分析がまだ最後の集計でエラーになる。`hidden_properties` は CLI の設定でしか使えないので、届けるには analysis-core の次の版が要る（出すかは未定）
- 2026-12-29: `hidden_properties` は [#1347](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1347)（2026-12-27 merge）で `hide_original_comments_where` に改名し、旧名も使える。[#1180](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1180) は同じ日に close
- 2026-12-31: StrykerJS と mutmut がそのまま使えなかった点と回避策を足した
- 2026-12-31: [#1340](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1340)・[#1343](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1343) の後も残っていること。設定ファイル（`configs/<slug>.json`）の無い古いレポートを編集・複製すると、意見の分類・賛否／新規性スコア・`random_seed`・工程ごとのモデルなどの設定は、今も警告なしに落ちる（main `6cc85b90`）。どこまで引き継ぐかを決めずに残したもので、[#1340](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1340) の本文に書いてある。戻る設定と落ちる設定は [[gotchas]] にまとめた
- 2026-12-31: 担当のエージェントの報告にあり、まとめに入れていなかったことを足した。2026-12-25〜26 の会話記録による。main `6cc85b90` のコードを読んで今も当てはまるものだけを載せ、画面での再現はしていない
  - **直していない動き**
    - 新規作成で、スプレッドシートの「クリア」の処理中に別のタブへ移ると、クリアが終わった時に、移った先の列の候補と選択が消える。取り込みの方は開いているタブを見るように直してあるが、クリア（`useInputData.ts` の `handleClearSpreadsheetData`）は見ていない
    - グループ数の欄を空にして離れると、元の数に戻らず、0 とみなして下限に変わる（`ClusterSettingsSection.tsx`）
    - 公開ビューアの FAQ ページ（`app/faq/page.tsx`）は、`metadata.json` の取得が失敗の応答でも、その本文をフッターの情報として使う。トップページは [#1342](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1342) で直したが、このページは対象外だった
  - **使われていない画面の部品**：管理画面の `DuplicateReportDialog.tsx`（再利用は `/reuse` の画面が担い、使われているのは同じフォルダの `actions` だけ）と、公開ビューアの `ClusterBreadcrumb.tsx`。どこからも呼ばれていないのでテストは足していない。消すかは決めていない
  - **テストがまだ見ていない所**：読み取り専用 API の 401・404 の応答に付く `Cache-Control: no-store`、推定コストが負や非有限の時に出さない判定、PowerPoint の書き出し中に画面を閉じられないこと
  - `shell_export` の「気づけなかった」数は、実際の穴より大きく見えている。子プロセスで動かす既存の CLI のテストが、この計測には入らないため
