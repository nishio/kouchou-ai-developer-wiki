---
title: "Talk to the City の現状 2026-12-29"
type: analysis
summary: "Talk to the City は、散布図つきの旧版が 2025-08 に archived になり、後継の tttc-light-js（T3C）が talktothe.city で公開中。争点の抽出や WhatsApp での聞き取りが加わり、散布図と埋め込みは使わない。新機能の開発は 2026-06 を最後に止まり、以後は依存更新と保守だけ"
sources:
  - https://github.com/AIObjectives/tttc-light-js/tree/fc44b87e
  - https://github.com/AIObjectives/talk-to-the-city-reports
  - https://talktothe.city/about
  - https://talktothe.city/privacy
  - https://futureoflife.org/grant/ai-objectives-institute-2/
  - https://toda.org/publications/policy-briefs-and-reports/report-291-full-text/
  - talk-to-the-city.md
---

## 結論

**公開サービスとしては続いているが、公開リポジトリでの機能開発は 2026-06 以降ほぼ止まっている。** 開発元の AI Objectives Institute（以下 AOI）が終了や引き継ぎを告知した記述は、読んだ範囲では見つからなかった。

読んだコードは `tttc-light-js` の `fc44b87e`（2026-12-29）。

## リポジトリ

| リポジトリ | 状態 |
|---|---|
| `talk-to-the-city-reports`（散布図つきの旧版。広聴AI の元） | archived。最後の変更は 2025-07-31 で、README を新リポジトリへ案内するもの |
| `tttc-light-js`（後継。T3C とも呼ぶ） | 公開中。Apache-2.0 |
| `elicitation_bot`（WhatsApp での聞き取り） | 最後の commit は 2026-05-12 |

## 開発の勢い

`tttc-light-js` の月ごとの commit 数（bot を除く）：

| 2025-12 | 2026-01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 91 | 74 | 19 | 10 | 8 | 12 | 1 | 0 | 4 | 0 | 2 | 4 | 0 |

- 最後の利用者向けの変更は、2026-06-07 のモバイル表示の修正。サイトの作り直しの直後
- 8 月以降の人の commit は、脆弱性対応と依存更新だけ。bot の依存更新は 12-29 も main に入っている
- 理由は公表されていない。非公開の場所で開発している可能性は否定できない

## 今の機能

- **処理の流れ**: トピック分け → 主張の抽出 → 並べ替えと重複の統合 → 要約 →（任意）争点の抽出。すべて LLM で行い、埋め込み・UMAP・散布図のコードは無い
- **争点（crux）の抽出**: サブトピックごとに、賛成と反対が最もよく分かれる主張を LLM が作り、発言者を賛否に振り分ける
- **橋渡しの採点**: Perspective API を使う（2025-11 に追加）
- **聞き取り（Studies）**: WhatsApp で AI が質問し、回答からレポートを作る。権限のある利用者だけが使える
- **モデル**: 既定は `gpt-4o-mini`。コード上の選択肢は `gpt-4o` と Claude Opus / Sonnet / Haiku 4.5。モデル選択は機能フラグつき
- **使い方の制限**: レポート作成にはログインが要る。CSV は既定 150KB、権限があれば 4MB。レポートは既定で非公開（2026-01 から）。出力言語に日本語があるが、今のコードでは LLM への指示に反映されない（[[t3c-crux-japanese-trial-2026-12-29]]）
- **料金**: 公開の価格表は無く、個別に問い合わせる形

## 使われ方と資金

- **イエメン（2025-01〜03）**: CMI が 17 県の若者 150 人に WhatsApp で 10 問を聞き、T3C で分析した。完了率は 94%。分類はおおむね正確だったが、政治用語の一部は人が直し、翻訳で文化固有の概念が縮まることがあった。[報告書](https://toda.org/publications/policy-briefs-and-reports/report-291-full-text/)（2026-03-31）は実施側の CMI の顧問が書いたもの
- **AOI が挙げる実績**: 台湾（政府が自前の環境で運用）、2024 年の東京都知事選、2025 年の欧州農村議会、米国カリフォルニア州の医療労組。第三者の資料では確かめていない
- **資金**: Future of Life Institute が、労働組合との取り組みに 206,000 ドルを助成（2026-05-12 掲載）。2023-10 掲載の 500,000 ドルに続く

## 派生

台湾の開発者による [mashbean/tttc-serverless](https://github.com/mashbean/tttc-serverless) は、同じ流れを Cloudflare Worker 1 つで書き直したもの（最終 push 2026-09-06）。AOI とは別のプロジェクト。

## 広聴AI から見て

- 「広聴AI の上流」（[[talk-to-the-city]]、[[tttc-to-analysis-core-history]]）は由来の話で、今はコードを取り込む関係にない。旧版は止まり、後継は構成が違う
- 散布図で全体を見せる系統は、広聴AI の側に残っている
- 似た位置のツールでは [[sensemaker-comparison-2026-12-29]] も参照。参考にする候補は、争点の抽出（賛否が 1 つのまとまりに混ざる問題に近い）と、聞き取りから分析までの一続きの流れ

## Open Questions

- 機能開発が止まった理由と、今後の体制
- 台湾の環境が今も使われているか

## Updates

- 2026-12-29: 争点の抽出を日本語のパブコメで試した。振り分けは正確だが、話題の分け方のせいで最大の対立を見落とす。[[t3c-crux-japanese-trial-2026-12-29]]
