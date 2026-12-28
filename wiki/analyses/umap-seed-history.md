---
title: "UMAP seed固定の経緯と見直し"
type: analysis
summary: "UMAP / k-means の seed 固定は「完全再現性を実現した仕組み」ではなく、「見た目の揺れを少しでも抑えたい要求」から生まれ、後に並列性とのトレードオフとして見直された"
sources:
  - seed-reproducibility-history.md
  - source-code.md
  - slack-kouchouai-algorithm-dev.md
---

# UMAP / k-means の seed 固定は、再現性の仕組みではなかった

`seed` 固定の経緯を読むと、これは「厳密な deterministic pipeline を設計した結果」ではなく、**出力の揺れに対する実務的不満に押されて入った安定化策** と見るのが適切である。[[seed-reproducibility-history]]より

## 1. 固定の出発点は、統計的厳密性より「同じものがもう一度出てほしい」

2025-05 の Slack / issue 群では、「同じ入力でも結果が毎回違う」「前に良かった結果を再現できない」という不満が主で、問題設定はかなりユーザ実務寄りである。  
ここで欲されていたのは、数学的に厳密な再現性というより、**人間が見て“同じレポートだ”と感じられる程度の安定性** だった。[[seed-reproducibility-history]]より

そのため `UMAP(random_state=42)` や `KMeans(..., random_state=42)` は、「揺れそうなところはとりあえず固定する」という自然な応答になっている。

## 2. ただし導入当時から、後段固定だけでは不十分だと理解されていた

重要なのは、2025-05 の時点で既に「OpenAI の `seed` を固定しても決定的ではない」「extraction 結果そのものが変わりうる」という認識が出ていることだ。  
つまり開発側は、**seed 固定が再現性問題の完全解ではない** と分かったうえで、それでも局所的な改善として採用していた。[[seed-reproducibility-history]]より

この意味で、後の `PR #810` は昔の判断を単純に否定したのではなく、当時から残っていた留保を前景化したものと言える。

## 3. 本当に欲しかったのは seed 固定より「比較可能性」だった

同じ時期に「UMAP を固定したい」「一度作った UMAP を使い回したい」という話が出ている。これは seed 固定の別表現であり、開発側が求めていたのは単なる乱数固定ではなく、

- 前回のレポートと今回のレポートを比較したい
- 散布図の見た目が大きく飛ばないでほしい
- 良かった配置を再利用したい

という **座標系の継続性** だった。[[seed-reproducibility-history]]より

したがって、この経緯を「再現性か並列化か」という二択だけで読むと少し浅い。裏には「レポートの比較可能性をどう作るか」という別の要求がある。

## 4. `PR #810` の opt-in 案は採られず、固定そのものを外した

2025-07 以降は、「前段が非決定的なのに後段だけ seed 固定しても得るものが薄い」「そのわりに UMAP の並列性を失っている」という見方が強くなる。  
PR [#810](https://github.com/digitaldemocracy2030/kouchou-ai/issues/810) の案は、この再評価を受けて **再現性を default から opt-in に落とす** ものだった。[[seed-reproducibility-history]]より

ただし 2026-05-18 の定例では、opt-in の切り替えも要らないと判断された。seed 固定は研究者向けの機能で、WebUI に切り替えを入れる手間に見合わない、という理由である。この PR は merge されずに close され、UMAP / KMeans の `random_state=42` を外すだけの PR [#829](https://github.com/digitaldemocracy2030/kouchou-ai/issues/829)（2026-05-19 merge）に置き換わった。既定は今も seed なしで動く。2026-11-25 からは、CLI の任意設定 `random_seed` で固定できる（PR [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1254)）。[[seed-reproducibility-history]]より

ここで重要なのは、再現性要求そのものを消したわけではない点である。比較のために何を固定・記録するかは Issue [#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513)（2026-11-25 完了）で扱い、別レポートの UMAP 平面を使い回す比較可能性は、PR [#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988)（2026-10-12 merge）の `reuse_umap_model`（CLI）で実現した。  
つまり判断は「再現性は不要」ではなく、**seed 固定は既定の経路に置くほど強い要件ではなく、比較可能性は別の仕組みで満たす** へ変わった。

## 5. 新規コントリビュータ向けには、「seed 固定はアルゴリズムの正しさの証拠ではない」と理解した方がよい

歴史を読むと、かつての `random_state=42` は「このパイプラインは再現性設計が完成している」という印ではなかった。  
むしろ、

- upstream の LLM / extraction は非決定的
- downstream の UMAP / k-means は見た目の揺れを少しでも抑えるため固定されていた
- しかしその固定は並列性と衝突する

という **現実的な折衷の痕跡** である。[[source-code]] / [[seed-reproducibility-history]]より

この理解を持つと、`PR #810` の方向転換と、最終的に固定そのものを外した PR [#829](https://github.com/digitaldemocracy2030/kouchou-ai/issues/829) の判断も自然に読める。seed を固定しない既定の動きの落とし穴（再実行でクラスタ番号・境界・散布図の配置が揺れること）は [[gotchas]] にある。

## Open Questions

- 比較可能性を本当に欲しいなら、seed 固定より UMAP モデル再利用や別の座標安定化手法の方が本筋ではないか（UMAP モデル再利用は 2026-10-12 に CLI の `reuse_umap_model` で実装済み。WebUI 対応の Issue [#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) は、CLI 専用と決めて 2026-12-28 に見送り）

## Updates

- 2026-12-29: 4 節と Open Questions を今の状態に直した。既定は seed なしで、CLI の `hierarchical_clustering.random_seed` / `llm_grouping.random_seed` で固定できる。再現性の選び方の問いは、WebUI に出さず CLI の設定にする形で決着した。[#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513) と [#809](https://github.com/digitaldemocracy2030/kouchou-ai/issues/809) は完了、[#989](https://github.com/digitaldemocracy2030/kouchou-ai/issues/989) は見送り。
- 2026-11-25 11:09 JST、[PR #1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) を `main` に反映（`14ff24ce`）。GitHub CI が成功し、旧設定辞書を `PipelineOrchestrator` に直接渡す回帰テスト2件もローカルで成功した。省略可能な設定を未定義キーで停止するワークフロー補間に追加すると、設定ファイルの読み込みや `from_dict` のテストが通っても、既存の Python 呼び出しが止まる。設定を追加するときは既定値の補完を経ない入口も検証する。

- 2026-11-25 の修正。[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) に `b5bfbfd2` を反映した。組み込みプラグインが任意の `random_seed` を設定から直接読むことで、シードを含まない設定辞書でもワークフローが実行できる。階層クラスタリングと LLM 直接グルーピングの両方で、修正前に失敗し、修正後に保存済み30意見からクラスタCSVが出ることを回帰テストで確認した。analysis-core の全テストは998件成功、1件スキップ。

- 2026-11-25 の独立レビュー。[#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) の `8c3b7f21` では、`random_seed` を省略した設定辞書を `PipelineOrchestrator(config).run_default()` に直接渡すと、ワークフローの設定参照が未定義キーをエラーにする。保存済みの合成意見30件と埋め込みで、main `d6095ec3` はクラスタCSVを出力し、PR版は出力前に停止した。
  設定ファイルと `from_dict` は既定値の補完を通り、PR版の関連テスト63件は成功した。次はシードを省略できる扱いを直接呼び出す経路にも適用し、旧形式の設定辞書での回帰テストを追加する。

- 2026-11-25 の更新。CLI でクラスタリングの乱数シードを指定する [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254) を通常 PR に切り替えた。

- 2026-11-25 の更新。[#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513) の担当者と進行中の PR が空いていること、本体 main `afde1cb9` に指定がないことを確認し、CLI の任意設定として `random_seed` を実装した（進行中のドラフト PR [#1254](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1254)）。通常実行では UMAP の並列性を保つ。階層クラスタリングでは UMAP の学習と KMeans、LLM 直接グルーピングでは散布図の UMAP 学習が対象。保存済み UMAP モデルを指定した場合は投影にモデルの設定を使う。
  同じ30件と埋め込みのもとで同じシードの出力 CSV が一致し、シード変更・解除で埋め込みを再利用して対象工程を再実行する計画を確認した。比較には同じ入力順と実行環境を控え、実行時のシードは `hierarchical_status.json` から確認する。LLM 直接グルーピングのテストでは割り当てを固定して座標を検証した。

- 2026-10-21: 結末（2026-05-18 の定例で opt-in 案を採らず、PR [#829](https://github.com/digitaldemocracy2030/kouchou-ai/issues/829) で固定 seed を除去。比較可能性は PR [#988](https://github.com/digitaldemocracy2030/kouchou-ai/issues/988) の `reuse_umap_model` で実現）を 4・5 節と Open Questions に反映し、もう出ない UMAP warning への参照を、seed が無い現在の落とし穴への参照に訂正
- 2026-05-18: `seed` 固定の経緯を「再現性要求の発生 → 限界認識 → 並列性との再評価」という流れで整理


## Updates — 2026-09-09 01:00 current mainと旧Issueの整合

[[issue-backlog-audit-2026-09-09]]より、current main `2dd5adc` ではUMAP/KMeansに固定random_stateがない。commit `8fa8ee7` の意図的変更と照合し、[#513](https://github.com/digitaldemocracy2030/kouchou-ai/issues/513)の「全箇所seed設定済み」という古いコメントを現在の完了根拠にしない。[#809](https://github.com/digitaldemocracy2030/kouchou-ai/issues/809)の並列性と、保存済み入力を使う比較時の再現性選択を別に追跡する。
