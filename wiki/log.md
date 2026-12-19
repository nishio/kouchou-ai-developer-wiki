# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-19 14:20] filing-back | レポートの生成バージョンと日時の記録を Issue と PR にした

- 結果の JSON にバージョンが無く、日時も実行状態の混入（タイムゾーンなし）だけだと main `e48f1d59` で確かめた。Issue `#1290`、PR `#1291`（未 merge）で `generator` を足す
- [[meeting-report-draft]] に進行中として記録。本体のリリース番号・commit は Docker で取れないので範囲外
