# Log

> 直近 7 日分のみ。全件 compact 履歴は [log.txt](log.txt)、それより古い entry の詳細は `git log -- wiki/log.md` で参照。
> 更新は `python3 scripts/refresh_logs.py` で log.txt と log.md を再生成する。

## [2026-12-20 04:07] filing-back | パブコメの手続きと広聴AIが手伝える範囲を整理した

- 法的な位置づけ（国は行政手続法の義務、自治体は第 46 条の努力義務で条例・要綱が根拠）、工程ごとの労力、件数の実態を [[public-comment-process-and-kouchou-ai]] にまとめた
- 広聴AIが手伝うのは整理工程の分割・分類と csv出力モードだけ。受付・個人情報の除去・考え方の作成・公表書式は未対応で、自治体の大半を占める少件数のパブコメには散布図が効きにくい
- 次は公開されている「意見の概要と市の考え方」を 10〜20 件集め、件数分布と表の列を CSV 出力と突き合わせる

## [2026-12-19 14:20] filing-back | レポートの生成バージョンと日時の記録を Issue と PR にした

- 結果の JSON にバージョンが無く、日時も実行状態の混入（タイムゾーンなし）だけだと main `e48f1d59` で確かめた。Issue `#1290`、PR `#1291`（未 merge）で `generator` を足す
- [[meeting-report-draft]] に進行中として記録。本体のリリース番号・commit は Docker で取れないので範囲外
