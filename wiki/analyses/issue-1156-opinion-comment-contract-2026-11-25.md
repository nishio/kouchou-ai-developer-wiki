---
title: 意見と元コメントの多対多契約をLeanで仕様化する案 2026-11-25
type: analysis
summary: "Issue #1156を出典の多対多関係と束ね方に分け、Leanで決定的な規則を仕様化し、PythonとTSの実コードを正規化後の関係・型・件数・公開範囲で照合する案。出典の複数参照は公開 JSON v2 として 2026-11-25 に main に入り、束ね方・属性の扱い・件数の表示が残る"
sources:
  - source-code.md
  - issue-56-original-comments-opt-in-2026-10-29.md
  - lean-verification-trial-2026-11-24.md
  - serverless-shared-contract-mutations-2026-11-24.md
---

[Issue #1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) は、意見が複数の元回答を参照できることと、いつ同じ意見や回答を束ねるかを扱う。先に仕様をLeanで小さく定義し、その実行結果をPython・TSそれぞれの差分テストの基準にする案が合っている。

2026-11-25に、Issue本文・コメント（0件）、関連open PR、および本体main `afde1cb9`、org版main `7a9c921` を確認した。Issue本文は起票時の旧serverlessの挙動を記述している。現在のorg版は [PR #2](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/2) 以降、本体と同じく、同一回答内で同文の意見をまとめ、別回答の同文は別に保持する。両方の公開JSONの `arguments[].comment_id` は単一値（この確認の時点。同じ日に公開JSON v2で複数参照を持てるようになった。下の Updates）。新しい多対多は現状の再現ではなく設計変更になる。[[source-code]]、[[serverless-remaining-divergences-2026-11-24]]より。

## 仕様として先に決めること

最初に回答と意見の出典を、文字列IDで表した有限の辺の集合 `(opinion_id, comment_id)` とする。束ねるかどうかは別の規則にする。複数回答の同じ意見を表示で1つに束ねても、別回答である事実や元の属性、意見ごとのスコアを失わないようにする。

| 決めるもの | 仕様案と境界例 |
|---|---|
| 出典の辺とID | 辺の重複は同じ対応として扱う。参照先不明の辺をどう扱うか決める。IDは文字列として扱い、`"001"` と `"1"`、`"9007199254740992"` と `"9007199254740993"` を区別する |
| 束ね方 | 完全一致など、合意した同一性の規則を独立に定義する。最初のモデルでは同値であるかを決めるキーを入力として与えられるようにする。意味類似度やクラスタリングの挙動はその外に置く |
| 件数と属性 | 入力回答数、抽出された意見の出現数、束ねた意見の数を区別する。クラスタ内のユニークな回答数を出すなら、子の件数の和でなく出典IDの和集合で数える。複数回答の属性を最初に現れた値へ潰さない |
| 公開と互換 | 原文公開OFFでも原文のない古いJSONを読める。公開する本文と、出典関係・出典リンク・件数をどこまで公開するかを別々に決める。旧単一 `comment_id` と複数参照を併存させるなら、矛盾時の扱いと代表IDの選び方を明記する |

反例に使える小さい入力。回答 A と B は本文が同じだが、ID・属性が違う。A から意見 X と Y、B から X が出たとき、辺は `{(X,A),(Y,A),(X,B)}`、入力回答は2件、意見の出現は3件、束ねた意見は2群。X と Y を同じクラスタに置いたとき、クラスタが参照するユニークな回答は2件。元コメント本文を非公開にしても、出典が存在しなかったことにはならない。

## 差分テストの組み方

1. Leanで出典の辺、決定的な束ね規則、件数、公開変換を表し、「束ねても元の出典を追える」「同じ辺を二重に記録しても対応数は増えない」「公開OFFでは本文が出ない」など合意済みの性質を証明する。既存の [#1239](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1239) のようにJSONを受け取り結果を返す実行器にできる。同PRは観測時点で未mergeで、対象は依存解決・再実行・クラスタの木。
2. 同じ生成入力をLean、実際のPythonの関係・公開JSON処理、実際のTSの読込・集計・書出しに通す。辺の集合、合意した件数、公開項目、旧形式の読込結果を、**各実装からLeanへ**照合する。表示順や生成IDの表記などを比較する場合は、契約上必要かを先に確認する。
3. IDの型などの約束は生JSONで確認してから、順序の違いを取り除く。比較前にすべてを文字列へ変えるとID型の不具合を隠してしまう。欠落した辺、重複加算、公開OFFの本文混入を変異させ、テストが検出することも確かめる。[[serverless-shared-contract-mutations-2026-11-24]]より。

最初の成果物は、上の小さい例と、公開ON/OFF・旧形式の各ケースを含む仕様案とLeanの最小モデル。LLMの抽出結果や文言を実装間で比較する必要はない。Leanはモデルの性質を証明し、差分テストは実コードとモデルの対応を生成例で確認する。

## Open Questions

- 最初の版で束ねるのは完全一致か、何らかの正規化後の一致か。本文が同じ別回答を投稿数としてどう表示するか。
- 公開OFF時に参照IDと多重度をどこまで出すか。束ねた意見に異なる属性値が付く場合の絞り込み・表示をどうするか。

## Updates

### 2026-11-25 出典保存の実装と差分検査

- 進行中の本体 [PR #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) に Lean の実行仕様と Python の集計・公開変換、org版 [PR #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) に TS の集計・公開・再分析の読込と、同じ Lean 仕様への差分テストを追加した。
- `relations.csv` の各行で1対応を表し、同じ意見への複数参照を保持する。公開JSON v1 に `comment_ids` を省略可能な項目として加え、出典が複数のとき全IDを入れる。従来の `comment_id` は先頭のIDで、読み込み時に両方あれば `comment_ids` を優先する。同梱の旧レポートに安全整数範囲を超える数値IDがあり、TSはJSONの元の桁から直接文字列化する。
- 公開OFFで原文がなくても出典IDを保持し、ONでは公開する意見に紐づいた原文だけを含める。入力件数を、意見数、出典の種類数、意見と出典の組数から独立に扱う。Lean側で出典保持・代表ID・原文の条件を証明し、差分テストがPythonによる公開条件の無視とTSによる出典の切り詰めを検出することを確認した。
- PRのCIは本体の仕様コミットを固定して使い、org版の定期検査は本体mainを参照する。マージ順は本体の後にorg版。観測時点では双方未マージ。回答をまたぐ束ね方、複数出典の属性やリンクの表示、クラスタの件数定義は別に決める。

### 2026-11-25 マージ前に確認した互換性の残件

- 本体 [PR #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246)、org版 [PR #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) はCI成功・未マージ。本体は承認が必要。
- 旧v1では数値の `comment_id` をそのまま返す経路があり、文字列への統一をv1のまま出すと既存の利用者に型変更が発生する。互換性ルールに従い、新しい公開JSONをv2とし、旧v1も読める形が候補。API・ビューア・静的書き出しとorg版の互換テストを合わせて見直す。
- 旧JSONの `comment_id: 7.0` をLean実行器へ渡すとエラーを返すことを再現した。PythonとTSでは `"7"` になる。整数値の小数表記、端数あり、安全整数範囲を超える旧IDを共通の差分テストに入れてから、両PRを本体、org版の順に進める。

### 2026-11-25 公開JSON v2と旧数値IDの互換修正

- [本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) の `1fd2be9a` と [org版 #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) の `e1113f6` で公開JSONの出力をv2にした。旧v1・版番号なしの読込を維持し、公開APIでは旧レポートの長い整数IDを桁を保って文字列化する。
- Leanの旧ID変換に安全整数範囲内の整数値の小数表記を追加した。差分テストはv1読込からv2再出力および再分析の参照復元まで通し、`7.0`、負の値、安全整数の境界、端数と範囲外の小数表記を確認する。
- ローカルではPython 991件（1件スキップ）、公開API 13件、TS 275件、共有契約16件が成功。両PRのGitHub Actionsも成功。本体mainへのマージは承認1件が必要で、両PRは未マージ。

### 2026-11-25 CodeRabbitの再レビューで指数表記の差を確認

- [本体 #1246の再レビュー](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246#discussion_r4682682415) は、Leanが旧IDの整数リテラルと指数表記を区別できていない点を指摘した。本体 `1fd2be9a` とorg版 `e1113f6` で再現した。
- 旧JSONの `comment_id: 1e16` はPythonとTSで拒否されるが、Leanは `"10000000000000000"` として受理する。同じ値の整数リテラル `10000000000000000` は3者で受理する。Leanのパース後の `exponent` はJSONの元の表記を表さない。
- 旧IDを変換する際に元の表記の区別を仕様に持たせ、差分テストに生のJSONで両表記を渡す必要がある。前回指摘のv2化と `7.0` は修正済み。

### 2026-11-25 旧出典IDの整数表記と指数表記を区別

- [本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) の `b971387` で、LeanのJSON読込が `arguments[].comment_id` の数値リテラルを取得するようにした。整数表記は任意精度で保持し、小数・指数表記にはPython・TSと同じ倍精度と安全整数の条件を適用する。
- [org版 #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) の `9963a56` で、同じ数値リテラルを生のJSONで3者に渡す回帰テストを追加した。`1e16` と `1E+16` は拒否し、`10000000000000000` は桁を保って受理する。安全な指数表記、端数、丸め境界、文字列IDも検査する。
- ローカルの共通契約23件が成功し、旧Lean仕様では `1e16` の回帰テストが失敗することを確認した。org版の差分テストCIも成功し、CodeRabbitの3件のスレッドは解決済み。両PRは未マージ。

### 2026-12-29 両PRのマージを反映

- [本体 #1246](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1246) と [org版 #11](https://github.com/digitaldemocracy2030/kouchou-ai-serverless/pull/11) は、どちらも 2026-11-25 に main に入った。公開JSONの複数参照の形は決着した。v2で、`comment_id` は先頭の出典ID、`comment_ids` は出典が2件以上のときの全ID。両方あれば `comment_ids` を優先し、旧数値IDは桁を保って文字列にする（本体 `docs/development/public-result.md`）。
- Issue [#1156](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1156) は open。残るのは束ね方、複数出典の属性の扱い、件数の表示。
