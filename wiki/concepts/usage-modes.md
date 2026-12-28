---
title: "広聴AIの3つの使い方と仕組み"
name: usage-modes
summary: "CLI版・サーバー版・ブラウザ完結版を、設定方法、分析の実行場所、結果の保存先から図解する"
type: concept
sources:
  - meeting-minutes.md
  - github-dev-docs.md
  - source-code.md
  - analysis-core-web-ui-separation-decision-2026-05-23.md
  - pr-825-standalone-html-observation-2026-05-19.md
  - report-html-non-web-canonical-decision-2026-05-23.md
  - meeting-brand-compass-information-strategy-2026-06-30.md
  - serverless-relationship-2026-09-08.md
---

## 3つの使い方

![CLI版は設定ファイルとコマンドで分析コアを実行。サーバー版はブラウザのGUIからサーバー上の同じ分析コアを起動し、レポートを蓄積。ブラウザ完結版はブラウザ内で分析し、端末に保存する。](../assets/usage-modes.png)

- **CLI版**は研究者などが分析条件を細かく変えて実験する用途に向く。コマンドラインから設定ファイルを渡して分析コアを実行し、結果をファイルで受け取る。分析コアは自動処理や別のプログラムにも組み込める。[[cli]]より。
- **サーバー版**はブラウザのGUIで設定し、複数人でレポートを共有したいときに向く。サーバーがCLI版と同じ分析コアを起動し、レポートを蓄積する。チームで同じレポートを閲覧でき、公開レポートはURLで共有できる。[[analysis-core-and-web-ui]]より。
- **ブラウザ完結版**はサーバーを用意せず最初に試したいときに向く。GUIで設定し、ブラウザ向けの実装で分析して結果を端末に保存・書き出しできる。設定に応じて外部AI APIを利用する。[[serverless-implementation-2026-11-24]]より。

## なぜ分けて考えるか

`kouchou-ai` には「同じ解析コアを別の入口から使う」複数モードがある。これを混ぜると、**ある PR が Web プロダクト改善なのか、CLI / 研究用途の改善なのか** を誤読しやすい。特に `PR #825` のような「CLI では重要だが Web の主経路は変えない」変更は、利用モードを分けていないと整理を誤る。

この分岐は後付けの分類ではなく、**TTTC の clone / CUI 前提 → Web UI 包装 → `analysis-core` / PyPI への再切り出し** という歴史の結果でもある。詳細は [[tttc-to-analysis-core-history]]。[[meeting-minutes]]より
歴史ではなく現在の設計判断として読むなら [[analysis-core-and-web-ui]]。[[analysis-core-web-ui-separation-decision-2026-05-23]]より

## 広聴AI本体の2つのモード

### 1. 非専門家向け Web UI モード

対象:

- 自治体・政党・運用担当者
- CSV をアップロードして試行錯誤したい人
- 分析結果を共有 URL や公開レポートとして扱いたい人
- Git や CLI を前提にせず使いたい人

主経路:

- `apps/admin/` でレポート作成
- `apps/api/` が `analysis-core` を subprocess 実行
- `apps/api/` の `/reports/{slug}` が、正本の `hierarchical_result.json` から公開してよい項目だけに絞った JSON を返し、`apps/public-viewer/` がそれを描画

関心事:

- 公開 / 非公開 / unlisted
- 共有・ホスティング・静的配布
- admin での再利用、権限、運用フロー
- 非エンジニアが迷わない UI
- できるだけ Web UI だけで完結すること
- 配布時に `Zip` 展開と `setup.bat` 起動程度で始められること

典型成果物:

- `hierarchical_result.json`
- `hierarchical_overview.txt`
- `public-viewer` での表示結果

注意点:

- Web の主経路は **JSON + `public-viewer`** であり、CLI が出す `report.html` ではない
- `apps/api/src/services/report_launcher.py` が `python -m analysis_core ... --without-html` を固定しているのは、CLI 変更への追随漏れではなく、この artifact 契約を守るための意図的な分岐として読むのが自然
- `apps/api/src/services/report_sync.py` の保持対象もこの前提で決まっている
- 理想の入口は「Git clone して手で環境を組む」ことではなく、最小限のローカル操作で Web UI を起動し、その後は UI 上で試行錯誤できること
- このモードでは、CLI を前提にするより **`Zip` で配布物を落として `setup.bat` を起動すれば試せる** くらいの friction が目標に近い

### 2. 研究者・データサイエンティスト向け CLI モード

対象:

- 研究者
- データサイエンティスト
- AI coding agent / 開発者
- ローカルで分析条件を変えながら再実行したい人

主経路:

- `kouchou-analyze` / `python -m analysis_core`
- `packages/analysis-core/` を直接使う
- 必要なら出力物を手元で読む、加工する、再配布する

関心事:

- 再現実験
- `config.json` / 中間成果物 / 速度 / コスト
- LLM provider 切替
- 分析手順の差し替えや新方式の試作

典型成果物:

- `args.csv`
- `embeddings.pkl`
- `hierarchical_clusters.csv`
- `hierarchical_result.json`
- `report.html` (`PR #825` 以降の観察用HTML)

注意点:

- `report.html` は **CLI 側の自己完結型観察用HTML**。Web の主経路とは別
- 2026-05-23 の maintainer 判断でも、`report.html` は Web canonical にしない。Web は引き続き `hierarchical_result.json` + `public-viewer` を canonical path とする。[[report-html-non-web-canonical-decision-2026-05-23]]より
- したがって `CLI 既定では HTML を生成するのに、なぜ API は `--without-html` 固定なのか` という疑問への答えは、「同じ解析コアでも利用モードごとに保持・配信したい artifact が違うから」である
- CLI の改善が、そのまま Web プロダクトの改善とは限らない
- このモードでは `Mac` / `Linux` で CLI を使えることをほぼ前提にしてよい
- `Windows` 利用者でも研究者・開発者側のユースケースなら、ネイティブ対応を最優先せず `WSL2` か `Docker` を使ってください、という運用で割り切る余地が大きい

## 運用上の含意

- 研究者・データサイエンティスト向けには、カスタマイズ性の高い CLI パイプラインがあればよい
- 非エンジニアの試行錯誤ユースケースでは、CLI 作業は最小限にし、レポート作成から確認まで Web UI で閉じる必要がある
- したがって「CLI をきれいにする」と「非エンジニア向け入口を良くする」は別問題として優先度を付けた方がよい
- A/B/C/D の分類は、実装の配布形態だけでなく対外説明にも使える。研究者向け ipynb、エンジニア向け pip、デプロイできる組織向け Web UI、エンジニアがいない組織向け hosted trial は、8/2 や [#564](https://github.com/digitaldemocracy2030/kouchou-ai/issues/564) の説明で混ぜずに出すと、誰に何を提供しているかが伝わりやすい。[[meeting-brand-compass-information-strategy-2026-06-30]]より

## サーバー版とCLI版の共有コア

両モードは完全に別製品ではなく、**共通コアは `packages/analysis-core/`**。分岐するのは主に「入口」と「表示経路」。

- 共通:
  extraction → embedding → clustering → labelling → aggregation
- Web UI 側の分岐:
  API / `public-viewer` / visibility / hosting
- CLI 側の分岐:
  ローカル実行 / 中間成果物 / `report.html` / 実験的再利用

## PR や論点をどう分類するか

まず「どちらの利用モードの改善か」を見る。

- **Web UI 側改善**
  `public-viewer`、`admin`、`/reports/{slug}`、公開設定、ホスティング、共有 UX
- **CLI 側改善**
  `analysis-core` CLI、PyPI、`config.json`、中間成果物、standalone `report.html`
- **両方に跨る改善**
  `analysis-core` の分析品質、provider 対応、出力スキーマ

`PR #825` は、この分類では **CLI 側改善**。  
`PR #824` は **共通コア改善**（分析パイプラインが完全な URL・HTTPS ゲートウェイと `LOCAL_LLM_API_KEY` に対応）。ただし管理画面のモデル一覧取得（`/admin/models`）は当時 `http://host:port/v1` 固定で API キーも送らず、追随していなかった。PR [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038)（2026-10-19 merge）で、analysis-core と同じ接続先解決と `LOCAL_LLM_API_KEY` を使う形に揃った（入力欄の例と説明は今も `host:port` 形式だけ）。共通コアの改善が Web UI の補助経路へ自動では届かない例として読む。詳細は [[llm-providers]]。

## この整理を使うページ

- プロジェクト全体像: [[kouchou-ai]]
- ランタイム構成: [[architecture-overview]]
- 解析手順: [[pipeline]]
- CLI の使い方: [[cli]]
- Web 配信 / ホスティング: [[deployment]]
- 未着地論点: [[open-decisions]]

## Open Questions

- Jupyter Notebook を本体のCLI版の一部として案内するか、独立した利用モードとして扱うか
- 非専門家向け配布形として、`Zip + setup.bat + browser open` をどこまで正式サポート対象にするか — 段階整理は [[windows-distribution-options]]

## Updates

- 2026-12-29: 公開 API が返すのは `hierarchical_result.json` そのものではなく、公開用に絞った JSON だと改めた（[#1187](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1187)、2026-11-08 merge）
- 2026-11-25: [本体 PR #1269](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1269) が main にマージされた。[公式「始め方の選び方」](https://digitaldemocracy2030.github.io/kouchou-ai/user-guide/choosing-how-to-start.html)で、「まず、何をしたいか」直前の図と原寸画像へのリンクをPC・スマホ幅で確認。
- 2026-11-25: 公式ドキュメント「始め方の選び方」の「まず、何をしたいか」直前へ同じ図を追加する [本体 PR #1269](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1269) を提出。
- 2026-11-25: CLI版・サーバー版・ブラウザ完結版の関係を図解。各版の利用場面と、設定・分析・保存をどこで行うかを冒頭に追加。
- 2026-10-21: main `b71e0b79` と照合し、`PR #824` の分類例を更新。管理画面のモデル一覧取得は PR [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038) でパイプラインと同じ接続先解決・認証に揃った
- 2026-06-30: [[meeting-brand-compass-information-strategy-2026-06-30]] を追加し、A/B/C/D 分類は実装構成だけでなく Brand Compass / 情報発信上の説明軸でもあると追記。
- 2026-05-19: 初版作成。Web UI と CLI / analysis-core を分ける軸を明文化
- 2026-05-19: 研究者・データサイエンティスト向けは `Mac/Linux + CLI` を正規入口とし、`Windows` は `WSL2/Docker` 寄せでよい一方、非専門家向けは `Zip + setup.bat + Web UI` に近い入口を目標形として追う整理を追記
- 2026-05-19: 会話中の整理を反映し、「研究者向けの CLI 改善」と「非エンジニア向け Web UI 完結導線」は別の最適化問題だと明記
- 2026-05-23: この二分が生まれた歴史的経緯への導線として [[tttc-to-analysis-core-history]] を追加
- 2026-05-23: maintainer 判断 [[report-html-non-web-canonical-decision-2026-05-23]] を反映し、`report.html` は Web canonical にしないと明記


### 2026-09-08 17:45: ブラウザ版を含めて入口を考える

[[serverless-relationship-2026-09-08]] より、上記の「共通コアを使うWeb UIとCLI」は既存kouchou-ai本体の整理であり、独立したTypeScript再実装のkouchou-ai-serverlessにはそのまま適用しない。serverless版はPythonのanalysis-coreを呼ぶ第三のUIではなく、独自の分析処理と対話的再クラスタリングを持つ。

初回利用・個人の試行にはブラウザ版、組織運用には既存Web UI、分析手法の交換・比較にはCLI / analysis-coreを候補とする作業方針を [[serverless-product-direction-2026-09-08]] に整理した。これは本流化の正式決定ではなく、既存の「Zip + setup.bat」という配布目標も、ブラウザ版との使い分けを踏まえて再評価する対象となる。

新しい変更は「どの利用者の行動を改善するか」「別実装に既にあるか」「結果を持ち出した後も必要な情報が残るか」で分類する。配布方式と分析方式は別軸であり、共有すべきものは実行コードだけでなく、出力の意味・公開範囲・失敗ケースの検証条件でもある。
