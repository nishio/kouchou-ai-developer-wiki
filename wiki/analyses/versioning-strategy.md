---
title: "v4凍結・v5 plugin化のリリース戦略"
name: versioning-strategy
summary: "2025-12-13 に決めた v4 凍結 / v5 plugin 化のリリース戦略（書籍出版とのリスク調整）と、その後の実際。リファクタは main 上で段階的に進み、v4.1.0 を 2026-10-13、v4.2.0 を 2026-10-26 に main から、修正だけを足した v4.2.1 を 2026-12-25 に保守用の枝から発行した。v5.0 は書籍の発売に合わせて出す予定で、2026-12-29 時点で未リリース"
type: analysis
sources:
  - meeting-minutes.md
  - github-dev-docs.md
  - source-code.md
  - kouchou-ai-direction-2025-12-06.md
  - kouchou-ai-direction-2-2025-12-13.md
  - kensuzuki-broad-listening-insight-types-2025-11-29.md
---

## 決定事項（[[meeting-minutes]] 2025-12-13）

「広聴 AI の方向性について 第 2 回」で確認：

- **書籍出版までの間、大規模リファクタは入れない**
- **書籍出版時の `main` を stable v4.x としてタグ付け**
- **v5.0（[[plugin-system]] 本格化）は 2026 年 6 月目標**

これは 2025-12-13 時点の決定。実際には v4.0.0 は書籍出版を待たずに 2025-12 末に打たれ、大リファクタも 2026-01 から main 上で進んだ（下の「その後の実際」）。

## 動機

- 書籍出版（[[broad-listening-book]]）と連動するコード安定性が必要
- 大規模リファクタは安定性のリスクが大きい
- 「互換性を保ちたい vs 新機能を実験したい」のジレンマを、**バージョン軸の分割** で吸収

この判断は 2025-12-13 に突然出たものではない。[[kouchou-ai-direction-2025-12-06]] では、鈴木健ブログ [[kensuzuki-broad-listening-insight-types-2025-11-29]] を踏まえて「ブロードリスニングは用途ごとに欲しいインサイトが違う」「現行散布図方式はアジェンダ発見には有効だが万能ではない」「GUI ノードエディタより config の方が現実的」という問題設定が共有された。続く [[kouchou-ai-direction-2-2025-12-13]] では、現行広聴AIを stable に保ちながら次世代探索を別軸へ出す 4 番案が実務的な落とし所として固まっている。[[kouchou-ai-direction-2025-12-06]]より [[kouchou-ai-direction-2-2025-12-13]]より

## v4.0.0 リリース

2025-12-27（UTC。JST では 12-28 の 0 時台）に [[ohki-shingo]] が annotated tag を作成し、GitHub release を公開した。議事メモでは 2025-12-29 の回の共有事項として記録されているが（[[meeting-minutes]]）、日付は GitHub の tag / release に合わせている。[[github-dev-docs]]より

## v4.1.0 リリース（2026-10-13）

2026-10-13 に [[nishio]] が main の `6ad727ee`（PR [#1001](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1001) の merge commit）にタグを打ち、release を公開した。v4.0.0 以降の約 160 PR をまとめたマイナーリリースで、v4 用の保守ブランチではなく main から直接切っている。内容は [[kouchou-ai-v4-1-0-release-2026-10]]、版の切り方を決めた経緯は [[kouchou-ai-docs-improvement-roadmap-2026-10-13]] の Updates（バージョン方針の項）を参照。本体は `vMAJOR.MINOR.PATCH` の release tag で版を切り、`analysis-core` は `analysis-core-vX.Y.Z` の別系統で版を切る。[[github-dev-docs]]より

## その後の実際（2026-12-29 時点）

- v4.0.0 は「書籍出版時の main」ではなく、2025-12 末の main に打たれた
- 2026-01-19 の時点では、大リファクタ（`packages/analysis-core` の切り出し、PyPI 登録など）は refactoring ブランチ上で進んでおり、PR [#746](https://github.com/digitaldemocracy2030/kouchou-ai/issues/746) で 2026-01-23 に main に入った。Web UI を壊さないまま CLI 版を並行させる段階移行で、2026-05-20 に Web UI も analysis-core を使う形に切り替え、2026-05-23 の旧コード掃除を経て 2026-05-24 に完了した。[[meeting-minutes]]より [[refactoring-status]]より
- v4.1.0 はこのリファクタを含めて main から発行された。v4.2.0 までは v4 用の保守ブランチは無く、v4.2.1 を出す時に v4.2.0 から `release/4.2` を切った
- v5.0 は未リリースで、最新の版は v4.2.1（2026-12-25、`release/4.2` から。2026-12-29 に `gh release list` で確認）。[[github-dev-docs]]より

## v5.0 の中身（想定）

[[plugin-system]] 参照：

- 入力／解析／可視化が 3 軸 plugin 化
- `pip install` で CLI / Python import で使える形（PyPI の配布名は `kouchou-ai-analysis-core`。[[kouchou-ai]] の「4 つの配布形態」節）
- CLI quickstart / import quickstart / plugin guide ドキュメント整備
- 旧アルゴリズムは「デフォルト」、新規は「オプションプラグイン」（[[meeting-minutes]] 2026-02-09）

## リファクタの実行戦略 — 別リポジトリ案は採用されなかった

[[meeting-minutes]] 2025-10-08 で [[nishio]]：

> 今のコードがあちこち動かなくなると思うので、今のリポジトリで開発するより、**リポジトリ自体を複製して必要なコードだけ残して削って開発する** といい

= [[talk-to-the-city|TTTC]] からの kouchou-ai フォークと同じ「drastic 変更は別リポジトリ」パターン。

**実際の運用は別リポジトリではなく main 上の Phase 段階移行** だった。旧コードに `DeprecationWarning` を貼って共存させながら `apps/` → `packages/analysis-core/` への canonical 移行を Phase 単位で進め、2026-05-23 に旧コードを掃除して 2026-05-24 に完了した。詳細は [[refactoring-status]]。

`main@3809a7a` を見る限り、`analysis-core` パッケージ、workflow engine、frontend 側の chart plugin 基盤、レポート再利用機能など、**「v5 で入るはずだったもの」のかなりの部分は既に in-tree**。したがって現在の論点は「v5 のコードが存在するか」よりも、**どこまでを stable / default / supported と見なすか** に寄っている。

## Open Questions

- v5.0 をどの条件で切るかは未定。時期は、書籍の発売に合わせると決まっている（2026-12-01）。条件の案は [[v5-stable-release-readiness-2026-12-25]]
- v4.2.1 は `release/4.2` に修正を足して出した。v5.0 を出した後、v4 系へのバックポートをいつまで続けるか
- 本体の `v*` は、マイナー / メジャーの切り方の基準が明文化されていない（[[kouchou-ai-v4-1-0-release-2026-10]] の Open Questions と同じ論点）

書籍リリースを 2026-09 ごろと見込んだ場合の具体的な開発優先順位案は [[book-release-development-plan-2026-09]] に整理した。[[meeting-minutes]]より [[refactoring-status]]より

## Updates

- 2026-05-17: 初回作成
- 2026-05-17: `main@3809a7a` を参照し、「v5 は未着手の未来機能」ではなく main にかなり流入済みだと補足
- 2026-05-18: 2026-09 ごろの書籍リリース前提での実務計画ページ [[book-release-development-plan-2026-09]] への導線を追加
- 2026-05-25: 2025-12-06 / 2025-12-13 の方向性メモと、出発点になった鈴木健ブログを source として分離し、v4 / v5 分離判断の前史を補強
- 2026-10-21: GitHub の tag / release と照合し、v4.0.0 の日付を 2025-12-27 に訂正。v4.1.0 の節と「その後の実際」を足し、リファクタ完了と Open Questions を現状に合わせ、[[kouchou-ai]] への見出しリンクと PyPI の配布名を直した
- 2026-10-29: v4.2.0（2026-10-26、セキュリティ修正を含む）の後、v4.2.1 は出さないと nishio が決めた（2026-10-28）。[#1149](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1149)〜[#1152](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1152) などの修正は次のリリースに入る。この repo では `v*` のタグはすべて GitHub Release と対になっていて（v2.0.1 のようなパッチ版も同じ）、本体の版番号はタグにしか無い（`package.json` などは 0.1.0 のまま）。タグをきっかけに動く workflow は `analysis-core-v*`（PyPI 公開）だけなので、本体のタグだけを打っても自動では何も起きないが、説明のない版ができるので、タグを打つならリリースも出す
- 2026-11-03: summary・「その後の実際」・Open Questions の「最新タグ v4.1.0」を v4.2.0 に更新（`gh release list` で v4.2.0 が Latest、2026-10-26）
- 2026-11-03（2 周目）: 「その後の実際」の見出しの時点を、内容に合わせて 2026-10-21 から 2026-11-03 に改めた
- 2026-11-07: Open Questions の現状を更新 — 「v5 をいつ・どの条件で切るかは未定。2026-06 の目標は達成されず、2026-10-21 時点の最新タグは v4.1.0」。local mainにはv4.2.0のtagがある。v5のrelease条件は未決のまま。（根拠: kouchou-ai local tag v4.2.0（git tag / cat-fileで確認））。
- 2026-11-11: v5.0 用のマイルストーン M5 の期限が 2026-07-01 のまま過ぎていたので、nishio の指示で 2026-12-31 に変えた。同じ日に「これまでの貢献者」一覧を作る Issue [#1199](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1199) を M5 に入れた（コード以外の貢献も載せる）
- 2026-11-24: 公開 JSON の出力と文書化は main で確認済み。`public_result.json`（`schema_version: 1`）を外部ツール向けに告知する文案を [#1178](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1178) に追記し、M5 に追加した。リリースノートへの掲載が残件。[[issue-resolution-candidates-2026-11-24]]
- 2026-12-20: レポートの結果 JSON が、生成した analysis-core の版と UTC の生成時刻を `generator` に持つようになった（PR [#1291](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1291)、2026-12-19 merge）。本体の版番号はタグにしかないので、レポートにはまだ入らない。[[report-generator-provenance-2026-12-19]]
- 2026-12-24（lint）: 上の 2026-11-24 の項の `schema_version: 1` は当時の版。main の公開形式は、2026-12-24 の照合では 2（1 の旧レポートもある。[[embedding-public-results]]）。リリースノートに載せる時は版を確かめる
- 2026-12-25（lint）: Open Questions の「v5 をいつ切るか」は、2026-12-01 に nishio が、中身を綺麗にしてから書籍の発売に合わせて出すと決めた。何を満たしたら出せるかは未定のまま。[[long-term-strategy-2026-11-02]]より
- 2026-12-25: v5.0 を長期の安定版として出す想定で、それまでにやることと実験的扱いにするものを洗い出した（AI の案、未決）。M5 の期限（2026-12-31）は、書籍の発売日が決まっていないので延びる見込み（nishio）。[[v5-stable-release-readiness-2026-12-25]]
- 2026-12-27: 次のリリースノートを、本体の GitHub Releases に非公開の下書きとして作った（版は未定、main `a128a77a` まで）。続きを書く人向けの注意：
  - v4.2.1 は main からでなく、v4.2.0 から切った `release/4.2` に修正を足した版。次のリリースの変更点は「v4.2.1 より後の日付の PR」ではなく、v4.2.0 より後に main に入った PR から、v4.2.1 に入れた分を除いて数える
  - 仮のタグ名は `next-release-draft`（git のタグは無い）。公開する時に、タグ名・タイトル・末尾の比較リンク（今は `v4.2.1...main`）を直す
  - 下書きを API で更新する時は、本文だけでなく `tag_name`・`target_commitish`・`draft` も送る。本文だけを送ったら、タグ名が `untagged-…` に変わった。下書きの URL は更新で変わることがあるので、リンクを控えず Releases の一覧から開く
  - 後から入った修正で、前に書いた説明が古くなることがある（[#1343](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1343) の「エラーで止まることがある」は [#1345](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1345) で不要になった）。足すだけでなく、関係する項目を読み直す
- 2026-12-29: v4.2.1 の公開を反映した。2026-10-28 の「v4.2.1 は出さない」という決定は、GPT-4 系の提供終了（2027-01-14）に v5.0 を待たず対応するため、2026-12-25 に nishio が変えた。同じ日に `release/4.2` から公開している。[[v5-stable-release-readiness-2026-12-25]]より
- 2026-12-29: v5.0 に向けた収束フェーズをいったんやめ、実験的に実装するフェーズにした。安定版に入れるものは、v5.0 の時期の目処が立ってから決める。M5 の期限は仮に 2027-03-31 とする（どちらも nishio の決定）。[[v5-stable-release-readiness-2026-12-25]]
- 2026-12-31: 修正版用のブランチを切る時は、先に CI を直す。v4.2.0 のタグから切った `release/4.2`（[#1320](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1320)）では、3 つの手当てが要った
  - **PR で CI が走らない**：workflow が `branches: [main]` 限定だった。必要な workflow に `"release/**"` を足した。main `6cc85b90` でも、PR で動く 21 本はすべて main 限定なので、main から新しく切る時にも要る
  - **Action が拒否される**：repo の設定が、commit SHA で固定していない Action を拒否した（2026-12-25 時点の観測）。`@v4` のような指定を、同じメジャー版の SHA に置き換えた（`27575aa6`）。main の workflow は固定済み
  - **Playwright が Chromium を入れられない**：`ubuntu-latest` が 26.04 に移り、v4.2 系の Playwright は対応していなかった。Playwright を使う 2 本を `ubuntu-24.04` にした（`d0dbd082`）。main は対応済みで、手当てが要るのは古いタグから切る時（main 側の経緯は [[testing]]）
- 2026-12-31: Open Questions の「マイナー / メジャーの切り方の基準は明文化されていない」は、本体の `v*` の話。PyPI の analysis-core には規則がある（本体の `docs/development/pypi-release.md`。バグ修正と docs はパッチ、後方互換の新機能はマイナー）。2026-10 の 2 回はどちらもパッチ版の予定だったが、前の版の後に main に入った新機能を数えて、0.1.4 を 0.2.0 に、0.2.1 を 0.3.0 に変えた。版を決める前に、前のタグからの差分に新機能が無いかを見る
