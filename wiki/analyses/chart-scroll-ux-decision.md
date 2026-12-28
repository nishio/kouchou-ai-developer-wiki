---
title: "散布図スクロール誤操作対策のUX判断"
type: analysis
summary: "ScatterChart のスクロール誤操作対策では、click-to-enable より「短い遅延付きの自動ロック解除」と視覚フィードバックが好まれ、preview 環境不足が実装収束を妨げた"
sources:
  - issue-493-pr-597-discussion.md
  - open-pr-snapshot-2026-05-18.md
---

`PR #597` 自体は stale として close されたが、`Issue #493` と PR コメントの議論からは **kouchou-ai のチャート UX が何を嫌い、どこに妥協しようとしていたか** が読める。要点は、**Google Maps 型の click-to-enable は中核機能には重い**、しかし **完全透明ロックは状態が見えない** ので、**短い遅延で自動解除される視覚付きロック** が中間解として支持された、ということ。[[issue-493-pr-597-discussion]]より

ただし、この議論はほぼ全面的に **PC のマウス / ホイール操作** を前提にしている。モバイルのタッチ UI まで含めた包括的な interaction policy が決まったわけではない。[[issue-493-pr-597-discussion]]より

## Findings

### 「誤操作防止」と「主機能の即時性」の両立が主題だった

この議論は単に wheel event を止める話ではなく、**誤操作防止のためにどこまで摩擦を許すか** の話だった。クリック必須化は安全だが、チャートを主役として見せたいプロダクトには重い。逆に無表示ロックは軽いが、なぜ効かないのか伝わらない。議論参加者はその中間を探していた。[[issue-493-pr-597-discussion]]より

### この結論をスマホにそのまま持ち込まない方がよい

ここで議論されている誤操作は、主に wheel と hover を持つ desktop browser のもの。スマホでは hover も cursor も存在せず、誤操作の形は「縦スクロール中にチャートが奪う」「ピンチや drag と干渉する」など別の形をとる可能性がある。したがって、PC 向けに好まれた「500ms 前後のフェード付き自動解除ロック」は、モバイルでは再検証なしに採用しない方がよい。[[issue-493-pr-597-discussion]]より

### スマホの入口は階層リストで決着した（画像案は採らない）

2026-05 時点では、モバイルでは散布図を最初からインタラクティブ widget として出すより、まず縮小画像や静的サムネイルで見せ、タップ時だけ全体ビューへ遷移する案が検討された（[[issue-493-pr-597-discussion]]より）。その後 [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) は PR [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)（2026-09-08 UTC merge）で決着した。初期表示を指定していないレポートは、幅 600px 以下で階層リストを入口にする（hover 不要で、グループを展開して意見を読める）。図は通常の表示切替から選べ、defaultChart などの明示設定を優先し、回転・リサイズで利用者の選択を戻さない。専用画像の生成や新しいレポート形式は導入しない（kouchou-ai `docs/development/mobile-reading.md`）。

### 暫定合意に最も近かったのは「ホワイト系オーバーレイ + 約500ms + カーソル切替」

design review 上は、終盤の `dentaro` 提案が最も通っていた。ここで重要なのは、「グレーをかけるか」そのものより **視覚的に切り替え状態が伝わること** と **待ち時間が長すぎないこと** だった点。将来この問題を再実装するなら、まずはこのパラメータ帯を default 仮説として再検証するのが筋が良い。[[issue-493-pr-597-discussion]]より

### shared preview の欠如が UI 議論を止めやすい

この一件では、GitHub に動画を貼ってもなお「実際に触ってみないと判断しきれない」が繰り返し出ている。`PR #597` が stale 化した直接原因を 1 つに還元はできないが、少なくとも **UI の微妙な体感差を詰める共有プレビュー導線が無かった** ことは、実装が合意まで到達しにくい環境要因だった。[[issue-493-pr-597-discussion]]より

## Practical Read

- ScatterChart UX を再検討する時は、`PR #597` のコードより `Issue #493` の議論を先に読む価値がある
- PC のホイール誤操作は、click-to-enable ではなく「自動解除される一時ロック」で実装された（[#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162)、2026-11-11 merge）。ホイールはまずページのスクロールに使い、止まって 600ms 後に図の拡大縮小へ切り替える。その間は白い半透明の覆いを出す
- UI の操作感を詰める作業は、コードレビューだけで完結させず preview 導線を最初に確保した方がよい
- ただし上の結論は PC 前提であり、スマホ UX は別トラックで考えた方がよい
- モバイルの既定は、幅 600px 以下で階層リストを入口にする形で決着した（PR [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933)、専用画像は作らない）。散布図そのものの縦長表示（[#121](https://github.com/digitaldemocracy2030/kouchou-ai/issues/121)、2026-12-01 close）とラベル重なり（[#266](https://github.com/digitaldemocracy2030/kouchou-ai/issues/266)、open）は別の課題

## Open Questions

- 共有 preview が今も弱いなら、同種の UI PR はまた stale 化しやすいのではないか
- モバイルではこの問題をどのイベント境界で捉えるべきか。scroll / drag / pinch のどれが主要衝突点なのか
- 階層リストを入口にした後、利用者のフィードバックを受けて幅の閾値と既定表示をどう見直すか

## Updates

- 2026-05-18: 初版作成
- 2026-05-18: この議論は PC 前提で、スマホ UX にはそのまま一般化しない方がよいことを追記
- 2026-05-18: スマホ代替案として「最初は画像、必要なら全体ビュー」を追記
- 2026-10-21: スマホの既定表示が [#872](https://github.com/digitaldemocracy2030/kouchou-ai/issues/872) / PR [#933](https://github.com/digitaldemocracy2030/kouchou-ai/issues/933) で決着した（幅 600px 以下は階層リストを初期表示し、専用画像は作らない）ことを反映し、「最初は画像、必要なら全体ビュー」案の記述（Findings・Practical Read・Open Questions）を書き直した。PC のホイール誤操作（[#493](https://github.com/digitaldemocracy2030/kouchou-ai/issues/493)）は 2026-10-21 時点で open のまま
- 2026-12-29: PC のホイール誤操作は [#1162](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1162)（2026-11-11 merge）で解決し、[#493](https://github.com/digitaldemocracy2030/kouchou-ai/issues/493) は 2026-11-16 に close。形は、議論で支持されていた「白い覆い + 短い遅延で自動解除」とほぼ同じ
