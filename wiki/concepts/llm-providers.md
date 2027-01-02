---
title: "対応 LLM プロバイダ"
name: llm-providers
summary: "対応 LLM プロバイダ — OpenAI / Azure OpenAI / Gemini / OpenRouter / LocalLLM (Ollama/LM Studio 等)。Windows local 完結 route では Foundry Local / Chrome built-in AI / Windows AI APIs も候補だが、2026-05-31 時点では未実装"
type: concept
sources:
  - github-dev-docs.md
  - meeting-minutes.md
  - source-code.md
  - windows-native-local-ai-docs-2026-05-31.md
  - chrome-built-in-ai-docs-2026-05-31.md
---

## 対応プロバイダ

| プロバイダ | 主な env var | 備考 |
|---|---|---|
| OpenAI | `OPENAI_API_KEY` | デフォルト想定 |
| Azure OpenAI | `AZURE_CHATCOMPLETION_*`, `AZURE_EMBEDDING_*` | **`AZURE_OPENAI_*` ではない** ([[gotchas]]) |
| Gemini | `GEMINI_API_KEY` | AkioPonkotu さんの PR 由来、継続改善（例: 思考トークンを出力トークンとして計上。PR [#1037](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1037)） |
| OpenRouter | `OPENROUTER_API_KEY` | 他社モデルへのルーティング |
| LocalLLM (Ollama) | `--profile ollama` | 既定でダウンロードされるモデルは `gemma4:e4b`（[#1193](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1193)、2026-11-11 merge）。思考型なので、`.env` に `LOCAL_LLM_REASONING_EFFORT=none` を入れて思考を止める。以前の既定 ELYZA-JP-8B は、プロンプトの入出力例を出力に写すことがあり、本体の docs は勧めていない（[[team-mirai-local-llm-quality-2026-11-10]]） |
| LM Studio 等 | "LOCAL LLM" 扱い | PR [#422](https://github.com/digitaldemocracy2030/kouchou-ai/issues/422) で [[tokoroten]] が一般化 |

## Local provider の次候補 (未実装)

Windows 単一実行ファイル / API 契約不要 route では、Foundry Local が current `provider="local"` に最も接続しやすい候補である。Foundry Local は Python SDK、OpenAI-compatible local endpoint、embedding API、model download/cache 管理を持つため、既存の OpenAI-compatible local LLM 経路に近い。ただし 2026-05-31 時点では広聴AI main には未実装で、model catalog の日本語品質、license / redistribution、first-run download UX、preview maturity の確認が必要。[[windows-native-local-ai-docs-2026-05-31]]より [[source-code]]より

Chrome Prompt API / Gemini Nano は browser 内 local model として有望だが、Python/FastAPI の batch pipeline から直接使う provider ではない。client-side 補助や browser-only 実験には向くが、分析 backend として使うには browser tab lifecycle と user activation を抱える。[[chrome-built-in-ai-docs-2026-05-31]]より

Phi Silica / Windows AI APIs は Copilot+ PC / NPU 向けの Windows native local model route だが、experimental channel や supported device 制約があるため、現時点では primary provider ではなく future option として観測する。[[windows-native-local-ai-docs-2026-05-31]]より

## なぜ複数プロバイダ対応か

[[meeting-minutes]] 2025-04 〜 2025-08 で繰り返し議論されている：

- 日本の自治体は **クレジットカード／$ 決済／海外 API 利用ルール** で OpenAI 直契約が困難
- 郡山市など LGWAN 環境では外部 API そのものが使えない（→ 結局非対応）
- OpenRouter / LocalLLM はその回避策
- API キー入力フォーム（PR [#660](https://github.com/digitaldemocracy2030/kouchou-ai/issues/660)）も同文脈

## LOCAL LLM の HTTPS 対応

[[meeting-minutes]] 2026-05-18 見出し / PR [#824](https://github.com/digitaldemocracy2030/kouchou-ai/issues/824)：

> OpenAI や Azure AI Service ではないモデルを叩くとき「LOCAL LLM」という扱いになっているが、これが HTTP を暗黙に仮定してたので **HTTPS の別サービスを叩くことができない**。

当初（`main@3809a7a`）は、分析パイプライン（analysis-core の `services/llm.py`）と管理画面のモデル一覧取得（api の `services/llm_models.py`）が、どちらも `http://{host}:{port}/v1` を固定で組み立てていた。その後、次の順に直った。[[source-code]]より [[pr-824-local-llm-https-observation-2026-05-19]]より

- PR [#824](https://github.com/digitaldemocracy2030/kouchou-ai/issues/824)（2026-05-18 merge）: パイプラインが `https://...` のような完全な URL と、接続先に送る API キー `LOCAL_LLM_API_KEY` に対応した
- PR [#1037](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1037)（2026-10-19 merge）: `host[:port]` の解析を厳密にした。解析できないアドレスを `localhost:11434` に黙って差し替えず、エラー（`ValueError`）にする
- PR [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038)（2026-10-19 merge）: 管理画面の「モデル取得」（`/admin/models`）も、パイプラインと同じ `resolve_local_llm_base_url`（旧名 `_resolve_local_llm_base_url` は別名として残る）と `LOCAL_LLM_API_KEY` を使うようになった。解析できないアドレスは 400 エラーで返る
- PR [#1139](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1139)（2026-10-26 merge、v4.2.0）: `LOCAL_LLM_API_KEY` を、`LOCAL_LLM_ALLOWED_BASE_URLS` に書いた接続先にだけ送れるようにした。管理画面は入力途中のアドレスでもモデル一覧を自動で取りに行くので、打ち間違えた先へ鍵が届きえた。モデル一覧・接続確認・チャット・埋め込みが同じ判定（`resolve_local_llm_api_key`）を通る
  - **空のままだと、どの接続先にも鍵を付け、ログで警告する**。閉じる側を既定にすると、組織内のゲートウェイで使っている環境が、更新しただけで認証エラーになるため。鍵を使うなら必ず設定する
  - `,` のような区切りだけの値は空とみなさず、どこにも送らない。読めない項目は、値に認証情報が混ざりうるので、ログには番号だけを出す

main での接続先の決め方は、`host[:port]` なら `http://host:port/v1`（port を省くと 11434）、`scheme://...` ならそのまま使い、末尾に `/v1` が無ければ補う。したがって main では、分析とモデル一覧の両方で HTTPS の OpenAI 互換ゲートウェイを扱える。ただし作成画面の入力欄の例と説明は、今も `ollama:11434` のような `host:port` 形式だけを案内している。

"LOCAL" という命名が実装にバイアスを与えていた古典的なケースであり、今後も類似の hidden assumption を疑う材料。

## 埋め込みモデル

- 既定は `text-embedding-3-small`（hierarchical / llm_grouping の両 spec の既定値）
- small より精度の高い埋め込みを選びたいという要望（Issue [#450](https://github.com/digitaldemocracy2030/kouchou-ai/issues/450)）を受けて、PR [#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984)（2026-10-13 merge）で、作成画面からチャットモデルとは別に埋め込みモデルを選べるようになった。選んだ値は config の `embedding.model` に入る。複製・再利用では元レポートの埋め込みモデルを引き継ぐ（PR [#1017](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1017)。複製・再利用の画面には選択欄が無い）
- プロバイダごとの選択肢:
  - OpenAI: `text-embedding-3-small` / `text-embedding-3-large`。それ以外の名前は analysis-core が拒否する
  - Gemini: `gemini-embedding-001`。OpenAI のモデル名や未指定のときも、自動でこれに置き換わる。100 件ずつまとめて送り、429（rate limit）は指数バックオフで再試行する（PR [#1037](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1037)）
  - OpenRouter: 選べる埋め込みモデルが無い（analysis-core も `NotImplementedError`）。作成画面では、サーバ内埋め込みを ON にしないと送信できない
  - LocalLLM: 作成画面ではサーバ内埋め込みが強制的に ON になる
  - Azure: 選択欄は無効。サーバ設定の `AZURE_EMBEDDING_DEPLOYMENT_NAME` で決まる
- サーバ内埋め込み（ローカル）のモデルは `paraphrase-multilingual-mpnet-base-v2` に固定（[[offline-local-clustering]]）
- `WITH_GPU=true` でビルドすると、API イメージに入る torch が CPU 版から PyPI 既定版（CUDA 対応）に変わる。ただし `compose.yaml` で GPU を予約しているのは ollama サービスだけで、api サービスには GPU の割り当てが無い

[[source-code]]より

## API キーフォーム入力

PR [#660](https://github.com/digitaldemocracy2030/kouchou-ai/issues/660)（Issue [#633](https://github.com/digitaldemocracy2030/kouchou-ai/issues/633) への対応、2025-08-13 merge）で、OpenAI / OpenRouter のキーを管理者画面の新規作成フォームから渡せるようになった。デモ環境の「公開のためにはユーザ自身のキーを入れさせる」要件（2025-06-23 board）に対応。その後 PR [#698](https://github.com/digitaldemocracy2030/kouchou-ai/issues/698)（2025-09-24 merge）で Gemini が選択肢に加わり、現行の作成画面では OpenAI / OpenRouter / Gemini でキーを入力できる。LocalLLM と Azure にはキー欄が無い。欄を空にすると、サーバに設定されたキーを使う。[[source-code]]より

## API キー不要ルートの候補（未実装・観測中）

OpenAI の **Sign in with ChatGPT (SIWC)** は、OSS / local-hosted アプリがサインインしたユーザの ChatGPT プラン枠で推論を回せる OAuth 機能で、「API キーを配らず、ユーザ自身のプランでサインインさせる」という PR [#660](https://github.com/digitaldemocracy2030/kouchou-ai/issues/660) とは別の回避ルートになりうる。広聴AIは OSS なので概念上は対象カテゴリに合致する。ただし **(1) plan 共有は Responses API に明示限定で embedding は docs 範囲外（2026-10-12 確認）＝embedding はクラスタリングの中核なので SIWC 単独ではキー不要にならず別キー/別プロバイダが要る、(2) preview、(3) 有料・リモートホスト型は別申請で Azure デモのような hosted には素直に使えない、(4) OAuth loopback flow の統合コスト、(5) OpenAI ロックイン、(6) Responses API でも `temperature` / `max_output_tokens` 等の field が未対応**という制約があり、多プロバイダで自治体制約を回避してきた本方針とは逆向き。現時点は future option として観測に留める。[[openai-siwc-token-sharing-docs-2026-10-12]]より

**Claude / Anthropic** を同じ文脈で足す案も 2026-10 の Slack で出ている（Max プランの月次 API credit を labelling に充てる）。ただし chat 側は `gemini` 同型で追加できる一方、**Anthropic は自前の embedding モデルを持たず**（公式 docs は Voyage AI を薦める）、SIWC と同じく embedding の壁に当たる。current main (`083593ba`) に `anthropic` 分岐は chat / embed とも 0 件。詳細と経済性・切り分けは [[claude-provider-connection-proposal-2026-10-17]]。

## Open Questions

- Embedding モデルのデフォルト変更（精度 vs コスト vs 一貫性）
- 「LOCAL LLM」というカテゴリ名そのものを「self-hosted endpoint」等にリネームすべきか
- Foundry Local を `provider="local"` の単なる endpoint として扱うか、first-class provider として model download/cache/progress UI まで持つか

## Updates
- 2026-12-31: LocalLLM では、**本体は出力の上限（`max_tokens`）を送らない**（main `6cc85b90` の `request_to_local_llm` で確認。`temperature` 0・`seed` 0 は固定で送る）。gemma-4 は温度 0 で、自由記述の欄に同じ文を書き続けて止まらなくなることがある（[[team-mirai-local-llm-quality-2026-11-10]] の「温度 0 での繰り返しのループ」）
  - 意見の抽出には自由記述の欄が無いが、ラベル付けの `description` は自由記述なので起こりうる。本体のラベル付けで実際に起きた例は確かめていない
  - いまの手当ては、配信する側で上限を付けること（`llama-server` なら `-n 2048`）。上限で切れた応答は JSON が閉じず、本体はそのクラスタだけを送り直し、3 回とも切れるとラベル付けが止まる
  - 小さいモデルがプロンプトの入出力例を出力に写す誤りも、本体には検知する仕組みが無い。どちらも本体で直すための Issue は見当たらない（2026-12-31 に検索）
- 2026-12-31: `LOCAL_LLM_ALLOWED_BASE_URLS`（[#1139](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1139)）の判定と、空の時に互換の動きを残した理由を「LOCAL LLM」の節に追記
- 2026-12-30: Claude を足す PR [#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) を、偽の応答で点検した（2026-12-31 03:28 時点で未 merge、実際の API は未確認）：
  - **拒否された回答だけを除いて続けるのは、意見の抽出だけ**。`opinion_stance` は、3 件中 1 件が拒否されると分析全体が止まった。`opinion_classification` も、途中で切れた応答が 1 件あると止まった（拒否では試していない）。工程の作りはほかのプロバイダでも同じ
  - **1 回の応答は 16,000 token まで**。`llm_grouping.use_all_arguments: true` で件数が多いと、割り当ての応答が途中で切れて止まり、その token は集計に入らない。止まり始める件数は測っていない。既定（25 件ずつ）に戻せば避けられる見込み
  - この 2 つの注意は、同じ PR の `docs/user-guide/cli-quickstart.md` に足した。ほかの PR との兼ね合いは [[remaining-five-issues-design-2026-12-28]]
- 2026-12-29: Anthropic (Claude) を CLI のチャット用に足す PR [#1415](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1415) を出した（未 merge、実際の API は未確認。確認のお願いは [#1414](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1414)）。上の表にはまだ入れていない。10-17 の項の「main に anthropic 分岐 0 件」は merge までの状態。実装で分かった、ほかのプロバイダとの違い：
  - **埋め込みは手元で計算する**（`is_embedded_at_local: true` が必須）。Voyage は使わない。SDK は任意の依存（extra の `anthropic`）で、`full` と Docker イメージには入れない
  - **JSON の応答には正式な構造化出力（`output_config.format`）を使う**。SDK の `messages.parse()` は、途中切れもスキーマ違反も同じ `ValidationError` にして token 数を渡さない。`messages.create()` で受け取り、本文より先に `stop_reason` を見る
  - **拒否は HTTP 200 で返る**（`stop_reason: refusal`）。コンテンツフィルタと同じく、その回答だけを除いて続ける（意見の抽出だけ。ほかの工程は 2026-12-30 の項）。拒否された応答自体の token は数えない
  - **429 には 2 種類ある**。月の利用上限（`error_code` が `enforced_spend_limit_reached`）は待っても直らないので送り直さない。クレジット切れの HTTP 番号は未確認で、400 と 402 の両方で残高の確認を促す
  - **`temperature` と `seed` は送れない**ので、同じ入力でも結果が変わりうる
  - **一番上の `model` は必須**。省略すると既定の GPT のモデル名になり、公開されるレポートの冒頭にも出てしまう
- 2026-12-29: Ollama の既定モデルを ELYZA-JP-8B から `gemma4:e4b` に直した（[#1193](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1193)）
- 2026-11-10: Azure OpenAI で推論を国内に収めるにはデプロイ種別を Standard（リージョン単位）か Regional Provisioned にする必要があり（Global は任意のリージョン、Data Zone の APAC は国外を含む）、Japan East の従量課金で使えるチャットモデルは gpt-4o（2024-11-20）と gpt-4.1-mini だけで 2027-04-14 に廃止予定、と公式で確認。本体の Gemini 対応（Developer API）は地域を指定できない。国内完結の選択肢の比較 → [[domestic-data-residency-options-2026-11-10]]、Issue [#1190](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1190)
- 2026-12-24（lint）: OpenAI を直接使う場合、gpt-5.6-terra / luna などの対応モデルは、既定で自動的に Flex（安いが遅い処理区分）に送られる。混雑時は標準処理に切り替わる（混雑のエラーコードの判定は PR [#1307](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1307) で修正、2026-12-21 merge）。実際に Flex で処理されたかと請求額は、2026-12-21 時点で未照合（[#1131](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1131)）。経緯は [[meeting-report-draft]] と [[pr-934-flex-review-2026-09-09]]

- 2026-10-21: main `b71e0b79` と照合して訂正。LOCAL LLM は PR [#1037](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1037) / [#1038](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1038) で管理画面のモデル一覧取得もパイプラインと同じ接続先解決・認証になり、2026-10-18 の項の「http 固定が残るのはモデル一覧取得だけ」は解消した。埋め込みモデル節を、作成画面で選べる現状（PR [#984](https://github.com/digitaldemocracy2030/kouchou-ai/issues/984) / [#1017](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1017) / [#1037](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1037)）に更新し、`WITH_GPU` は torch の種類を切り替えるだけと明記。[#660](https://github.com/digitaldemocracy2030/kouchou-ai/issues/660) は Issue ではなく PR で、merge は 2025-08-13（2025-07-30 の議事メモの時点ではまだマージ待ち）と訂正し、現行の作成画面では Gemini もキー入力の対象と追記
- 2026-10-18: main `083593ba` で analysis-core の `_resolve_local_llm_base_url` は `scheme://host[:port]` 形式（HTTPS ゲートウェイ）を受け付ける。http 固定が残るのは `apps/api/src/services/llm_models.py` のモデル一覧取得だけ。OpenRouter は embedding 非対応（`NotImplementedError`）
- 2026-10-17: Slack `#2_開発_広聴ai` の「Claude を接続する案」を考察し [[claude-provider-connection-proposal-2026-10-17]] を作成。「API キー不要ルートの候補」節に Claude/Anthropic の note を追記（chat は追加可・embedding は Anthropic 非提供で Voyage 依存、main に anthropic 分岐 0 件）
- 2026-10-12: OpenAI SIWC (Sign in with ChatGPT) token-sharing docs を ingest し「API キー不要ルートの候補」節を追記。リンク先 docs 確認で **plan 共有は Responses API 限定・embedding は docs 範囲外**と確定（embedding 中核のため SIWC 単独ではキー不要にならない）。preview・hosted 不適合も caveat に未実装観測 → [[openai-siwc-token-sharing-docs-2026-10-12]]
- 2026-10-07: 小型ローカルモデル（Qwen3 4B）で他言語の短文から意見抽出すると、処理は終わっても主張の主体の逆転などの意味の書き換えが起きた観察を [[local-llm-extraction-faithfulness-2026-10-05]] に記録
- 2026-05-31: Windows local 完結 route の候補として Foundry Local / Chrome Prompt API / Phi Silica を追記。Foundry Local は現行 OpenAI-compatible local endpoint に接続しやすいが未実装
- 2026-05-17: 初回作成
- 2026-05-17: `main@3809a7a` を確認し、LOCAL LLM の HTTPS 対応は「議事メモ上の報告あり・main 反映は要再確認」という書き方に修正
- 2026-12-24: gpt-5.6-luna の費用（通常単価・Flex 単価での gpt-4o-mini との比）、Flex に送られる仕組み、精度が未測定であることを [[gpt-5-6-luna-cost-and-flex-2026-12-21]] にまとめた
- 2026-12-31: Gemini 2.5 Pro も終了している。Google の[公式ページ](https://aistudio.google.com/docs/deprecations)（2026-12-28 確認）では、2.5 Flash と同じ 2026-12-01 に終了し、以後の呼び出しは `gemini-3.8-flash` へ自動で転送される。本体の [#1363](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1363) が選べなくしたのは 2.5 Flash だけである。2.5 Pro（Gemini を直接使う場合）はカタログに行が無く、Google のモデル一覧に残っていれば「動作未検証」の選択肢として出る作りになっている（main `6cc85b90` のコードを読んだ。実際に出るかは未確認）。選ぶと、名前と違うモデルで分析し、料金は不明と出る。OpenRouter の `google/gemini-2.5-pro-preview` は、カタログで選べるまま残っている（OpenRouter 側で使えるかは未確認）。終了を検知する仕組みは [#1304](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1304)
- 2027-01-02: 選べるモデルの提供終了を調べる手順と 1 回目の結果を [[model-deprecation-check-2027-01-01]] に書いた。OpenRouter 経由の 3 モデルに対応が要りそう
