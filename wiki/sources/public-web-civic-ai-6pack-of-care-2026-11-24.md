---
title: "Civic AI（6-Pack of Care）公開サイトの要約 2026-11-24"
type: source
summary: "Audrey Tang・Caroline Green の Civic AI（6-Pack of Care、civic.ai）のトップと Pack 1〜6 を読んだ要約。broad listening・Polis・Community Notes を道具や例に使う。読んだ範囲に広聴AI・日本の broad listening 事例への言及はないが、講演録や FAQ には安野・チームみらい・Talk to the City が出てくる（2026-12-28 追記）"
last_checked: 2026-12-28 JST
coverage: "civic.ai のトップと /1/〜/6/ のみ。/measures/・/faq/・/glossary/・/kami/・/sources/ などは未読。raw/ に固定 snapshot なし。2026-12-28 に読み足した範囲は Updates を参照"
sources:
  - https://civic.ai/
  - https://aiethicsafp.web.ox.ac.uk/node/4460246
---

## 何か

Audrey Tang と Caroline Green が Oxford の Institute for Ethics in AI（Accelerator Fellowship Programme）で進めている研究プロジェクト「Civic AI — 6-Pack of Care」の公開サイト。目標は「影響を受ける人々が確かめ、直し、止められる AI」。本『The 6-Pack of Care』は Wiley から 2027 年 2 月刊行予定で、第 3〜8 章が Pack 1〜6 に当たる。2026-03-25 に Oxford で Civic AI Conference を開いている。サイトは CC0。

Pack 1〜4 の 4 段階はケアの倫理（Fisher・Tronto 1990、van Wynsberghe 2013）に由来し、Pack 5・6 が足されている。地域で動かす AI を「Kami」と呼び、約 1,000 語の指示で既存のモデルを地域の手伝い役にする構成を示す。指示は「お願いしかできない」ので、絶対に起きてはならないことはソフトウェアの設定で止める、と明記している。

## 6 つの Pack

| Pack | 問い | 主な道具・例 |
|---|---|---|
| 1 Attentiveness | 問題に一番近い人に見えていて、制度が見落としているものは何か | broad listening、Polis による bridging map、「Bridge first, decide second」。台湾の Uber 規制の pol.is 協議 |
| 2 Responsibility | 誰が、どの権限で責任を負い、失敗したらどうなるか | 範囲・義務・止め方・救済を書く Engagement Contract、停止できる独立監督。台湾の 2024 年ディープフェイク詐欺の Alignment Assembly（447 人）。その後の法律は議論より狭かったと自ら書いている |
| 3 Competence | 実際に機能するか。監査でき、説明でき、安全に失敗できるか | 影で動かしてから段階的に広げる、判断の痕跡、止める手段。Community Notes。台湾・カリフォルニア・日本は市民インフラが整った「土壌」なので、成果をそのまま持ち込めないと警告 |
| 4 Responsiveness | 影響を受けた人が異議を出し、直させられるか | 「返事の権利は何かを変えなければならない」。異議の期限案（24 時間・7 日・30 日、未計測の提案と明記）、Weval。支援団体のプラットフォーム経由で届いた 2 万件超の反対コメントの例で、作られた世論に警告 |
| 5 Solidarity | 協力・離脱・公開の説明責任が報われる生態系か | 持ち出し・乗り換えの権利、連合、「表現は拡散ではない」 |
| 6 Symbiosis | 地域に閉じ、範囲を限り、終われるか | 目的・上限・終了日を持つこと、地域で動くオープンウェイトのモデル、「data as soil, not oil」。vTaiwan・Polis を続いていく仕組みの例に |

## 広聴AI との接点

- 広聴AI・Talk to the City・チームみらい・安野への言及はない
- 日本への言及は 2 か所だけ（Pack 2 の規制当局の検討、Pack 3 の「土壌」の警告）
- broad listening を Pack 1 の道具として名指しし、Polis と Community Notes を例に使う。広聴AI 論文で手本にしている先行事例と同じ。[[role-model-papers-polis-birdwatch]]より
- この 6 観点で広聴AI の docs を点検した結果は [[civic-ai-6pack-docs-mapping-2026-11-24]]

## 注意

- サイト自身が、架空の合成事例（洪水対応のボット）や未計測の提案（異議の期限、trust-under-loss テスト）を含むと明記している。実績と提案を区別して引用する
- 本の刊行前なので、論文で引くときはサイトと章番号の対応が変わりうる

## Updates

- 2026-12-28：GitHub の [commit `264b6db`](https://github.com/audreyt/civic.ai/tree/264b6db1452552bcfe2c4d33d694a397978b68f4) で、Measures と Pack 1〜6 の主要部を読み、残りのページは日本と broad listening に関わる語で検索した。
  - 訂正：上の「言及はない」は、トップと Pack 1〜6 に限った話。`manifesto`・`faq`・`sources`・`outrage-to-overlap` などが安野の都知事選とチームみらいを、`ai-crisis-diplomacy` が Talk to the City を取り上げている。`software-freedom-as-civic-care` には dd2030 の詐欺広告データベースへのリンクがある。広聴AI の名前は無い
  - Measures は、Pack ごとに 1 つの公開指標（representation gap、promise fidelity、verified execution rate、trust-under-loss、uncommon-ground index、exit readiness）と、「Civic AI と呼ぶ前に」の 6 つの問いを置く。著者自身が、測定の基準としては検証されていない提案だと書いている
  - 広聴AI への当てはめは [[kouchou-ai-place-in-civic-ai-2026-12-28]]
