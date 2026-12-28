---
title: 広聴AIを使う人向けのSkills案
type: analysis
summary: AIエージェントに自由記述の分析を任せるCLI Skillを先に試し、結果を根拠つきで読む手順をサーバ版でも使う案。CLI Skill（`skills/kouchou-ai-analyze`）は 2026-11-25 に本体 main に入った。
sources:
  - github-dev-docs.md
  - source-code.md
---

2026-11-25 に、本体の保存済み `main`（`afde1cb9`）で開発者向けの architecture・development・testing の3本と、利用者向けの CLI クイックスタートを確認した。利用者向け Skill の出発点は「この自由記述を広聴AIにかけて、主な論点と件数が少なくても確認したい声を根拠つきで返して」という依頼。[[github-dev-docs]]・[CLI クイックスタート](https://github.com/digitaldemocracy2030/kouchou-ai/blob/afde1cb9a19cb8471fc353b54ae07a4710336299/docs/user-guide/cli-quickstart.md)より。

## 最初に試すCLI Skill

1. 元データを手元に残し、分析用CSVを別に作る。本文とIDの列を対応づけ、取り込み対象の件数と除外した行の理由を記録する。
2. 実際に入っている版の `--help` を見て、設定を作り `--dry-run` で入力と実行計画を確かめる。分析先と出力先を特定し、準備だけの依頼なら検証結果を返す。分析の依頼なら実行して完了を確認する。[[cli]]より。
3. 手元の `report.html` と結果JSONの場所、再実行に使う設定、短い所見を渡す。所見には論点ごとの根拠と確認できる意見IDを添える。入力コメント数と抽出意見数を区別し、件数が少なくても見過ごすと困る論点を拾う。[[analysis-stance]]・[[usage-modes]]より。

試作は本体の `skills/kouchou-ai-analyze/` に置く案。インストールと設定項目はクイックスタートを参照し、Skill 本文には依頼を受けてから成果物を返すまでの手順を書く。架空または既に公開されたCSVで、列の対応づけ・事前検証・分析完了・根拠への照合まで、短い依頼文から進められるかを試す。

## サーバ版で使う場面

「このレポートで何が出ていた？」には、閲覧できる既存レポートを読み、CLIと同じ手順で根拠つきの所見を作る。レポートしか参照できない場合は、そこから確かめられる範囲を示す。「昨夜の分析でどれが失敗した？」は管理側の用途で、外部連携向けの参照権限が整ったら一覧・進捗をAPIやMCPから取得する。Skill は取得した結果の読み方と返し方を定める。[[server-admin-api-and-mcp-2026-11-25]]より。

## Open Questions

- 最初に繰り返し使うのは、アンケートCSVからの分析、既存レポートの読解、サーバ版の進捗確認のどれか。試作で繰り返し使われた依頼に合わせて手順を絞る。

## Updates

- 2026-11-25 に本体の `codex/kouchou-ai-analyze-skill`（`ae37537d`）で `skills/kouchou-ai-analyze/` を試作した。架空CSVの15行から空欄1行を除き、先頭ゼロ付きのIDを保って14件を `--dry-run` で検証し、ローカルの `qwen3:4b` とローカル埋め込みで分析を完了した。抽出意見16件、上位3クラスタ、HTMLとJSONを生成。全意見を `relations.csv` から元コメントに照合し、報告に使った抜粋10箇所を原文で確認した。
- 夜間の避難情報が届かないという1件は、ごみ収集関連の大分類に入った。抽出意見には問題の記述が残り、元コメントにあった文字・振動での通知案は落ちた。少数の論点と具体策を拾うため、クラスタの下を調べ、抽出済みの意見からも元コメントに戻る手順をSkillに入れた。
- 入力・設定・実行出力・所見は `raw/experiments/kouchou-ai-cli-skill-sample-2026-11-25/` に固定した。`manifest.json` の SHA-256 は `b26ee971f32d56bc2e20179883f2c629f578e7ffbed737233fc03a68d2ba4294`。
- 2026-11-25 に本体の [PR #1251](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1251) を作成した。本文に架空CSVの実機検証と、避難情報の通知方法を元回答から確認できた例を記載した。
- 2026-12-29: [PR #1251](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1251) は 2026-11-25 に main に入った。`skills/kouchou-ai-analyze/` にある
