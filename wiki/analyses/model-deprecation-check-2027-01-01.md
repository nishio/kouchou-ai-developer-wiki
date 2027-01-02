---
title: "選べるモデルの提供終了を調べる：手順と 1 回目の結果 2027-01-01"
type: analysis
summary: "管理画面で選べる 10 モデルを、OpenAI・Google の公式ページと OpenRouter の公開 API に照らした記録。OpenAI と Gemini の直接利用は急ぎの対応なし。OpenRouter 経由の 3 モデルは、既に無い・2027-01-14 に使えなくなりそう・不明だった。OpenRouter は提供元まで見ないと気づけない"
sources:
  - source-code.md
  - https://developers.openai.com/api/docs/deprecations.md
  - https://ai.google.dev/gemini-api/docs/deprecations
  - https://openrouter.ai/api/v1/models
---

想定読者: モデルカタログを保守する人と、提供終了の確認を任されたエージェント。

モデルの提供終了に気づくのが遅れると、選んだモデルでレポートを作れなくなる（[#1304](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1304)）。GitHub Actions を新しく作る前に Kami で試してはどうか、という提案があり、nishio が「Kami がやってよい」とした（2027-01-01）。[[kami-of-kouchou-ai-charter-2026-12-20]] の憲章にはまだ書かれておらず、コミュニティの合意もまだ。

## 1 回目の結果

2027-01-01 21 時ごろ、本体の main `a0937078` の `model_catalog.json` で `available: true` の 10 モデルを調べた。モデルの API は呼んでいない（料金はかかっていない）。

| 経由 | モデル | 分かったこと |
|---|---|---|
| OpenRouter | `google/gemini-2.5-pro-preview` | 一覧に無く、個別に問い合わせても 404。選べるままだが、使えない可能性が高い |
| OpenRouter | `openai/gpt-4o-mini-2024-07-18` | 提供元が OpenAI だけ。OpenAI が 2027-01-14 に終えるので、同じ日に使えなくなる可能性が高い |
| OpenRouter | `openai/gpt-4o-2024-08-06` | 提供元は OpenAI と Azure。1 月 14 日の後に Azure 経由で残るかは不明 |
| OpenAI | `gpt-5.6-luna`、`gpt-5.6-terra`、`text-embedding-3-small`、`text-embedding-3-large` | 終了予定の表に無い |
| Gemini | `gemini-3.5-flash-lite`、`gemini-3.8-flash` | 終了日の発表なし |
| Gemini | `gemini-embedding-001` | 早ければ 2028-05-14 に終了。後継は `gemini-embedding-2` |

OpenRouter の 2 つは、画面の既定値にも使われている。

- 管理画面で OpenRouter を選ぶと、カタログの先頭にある `openai/gpt-4o-2024-08-06` が初期値になる
- モデルを省略した接続確認は `openai/gpt-4o-mini-2024-07-18` を呼ぶ（`apps/api/src/routers/admin_report.py` の `model_map`）

[#1396](https://github.com/digitaldemocracy2030/kouchou-ai/issues/1396) の単価も見た。料金ページは予告どおり 2027-01-01 から入力 1.50・出力 7.50 ドルで、カタログの処理もこの値を返した。管理画面の表示は見ていない。

## 調べ方

1. `model_catalog.json` から `available: true` の行を抜く。埋め込みモデルも含める
2. OpenAI: 終了のページは Markdown で読める。モデル名を、終了予定の表と完全に一致するかで照らす
3. Gemini: 終了のページの表を読む。日付は「早ければこの日」の意味。終了後に別のモデルへ自動で転送されるものもあるので、注記まで読む
4. OpenRouter: `/api/v1/models` に ID があるかと、`/api/v1/models/<ID>/endpoints` の提供元を見る。どちらも鍵は要らない
5. 見つかったモデルが、初期値や接続確認の既定に使われていないかをコードで見る
6. ページを読めない・表の形が変わった時は、「変更なし」とせず、読めなかったと書く

**OpenRouter で間違えやすい点**

- 一覧に載っていることは、終了しない根拠にならない。`expiration_date` は、OpenAI が 13 日後に終えるモデルでも空だった
- 逆に、OpenAI が終えても残ることがある。`gpt-4o-2024-05-13` は OpenAI では 2026-10-23 に終わったが、OpenRouter には Azure の提供で残っていた
- カタログの行は、提供元の一覧から消えても自動では外れない。画面の一覧は、カタログに提供元の一覧を足すだけで、引かない（`enrich_models`）

## Open Questions

- OpenRouter の 3 モデルを選べなくするか、初期値を何に替えるか。1 月 14 日までに決めたい
- 週に 1 回、だれが動かすか。毎朝の知らせ（[[kami-daily-notice-with-devin-2027-01-01]]）とは別の仕事になる

## Updates

- 2027-01-02: 初回作成
