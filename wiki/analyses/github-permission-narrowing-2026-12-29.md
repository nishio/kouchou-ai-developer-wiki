---
title: GitHub の権限を絞る時の考え方（Owner と非公開 repo、workflow の権限） 2026-12-29
type: analysis
summary: organization の Owner には、その中の非公開 repo を repo 側の設定で隠せない。見せる相手を限るなら Owner を絞るか、organization の外に置く。あわせて、workflow の GITHUB_TOKEN を必要なジョブだけ書き込みにした #1382 の手順と、既定を read にした後に workflow を足す時の書き方をまとめる
---

# GitHub の権限を絞る時の考え方

想定読者は、dd2030 のような GitHub organization で repo を管理する人と、広聴AI に GitHub Actions の workflow を足す人。

## 非公開 repo は Owner から隠せない

organization の Owner は、その organization のすべての repo に管理者としてアクセスできる。非公開にしても、Team やコラボレーターの設定を変えても、Owner だけを外すことはできない。

| 対象 | repo の設定で見えなくできるか |
|---|---|
| Owner | できない。Owner の人数を絞るしかない |
| Owner 以外のメンバー | できる。ただし organization の基本権限（base permissions）を No permission にし、見せる人だけを Team などで足す必要がある |

限られた人だけの資料を置く時の選択肢は次のとおり。

| 置き場所 | 見られる人 | 注意点 |
|---|---|---|
| 同じ organization の非公開 repo | 招待した人と、すべての Owner | 先に Owner と基本権限を整理する |
| 別の organization | 招待した人だけ | 管理する organization が増える。Owner を 2 人以上にすると、1 人が抜けても続く |
| 個人アカウントの非公開 repo | 本人と招待した人だけ | その人のアカウントに依存し、引き継ぎにくい |
| 共有ドライブ | 共有した相手だけ | 変更の履歴やレビューは repo より弱い |

どこに置いても、パスワードや API キーの値は書かない。置くのは手順、構成、「誰に渡したか」の記録までにする。

## workflow の書き込みは、必要なジョブだけに書く

[#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382)（2026-12-28 merge）で、すべての workflow に `permissions:` を明記した。repo の既定も read に変えた（2026-12-29）。これから workflow を足す時は次のように書く。

- 先頭に `contents: read` を書く。書き込みが要るジョブにだけ、`issues: write` などを足す
- ジョブに `permissions:` を書くと、書かなかった権限はなしになる。checkout するジョブなら `contents: read` も書く
- 再利用 workflow（`workflow_call`）を呼ぶジョブには、呼ばれる側が求める以上の権限を渡す。足りないと起動に失敗する
- `GITHUB_TOKEN` で PR を作る・承認することはできない

既定を下げる時は、順番が大事になる。

1. 全 workflow に権限を明記する PR を入れる
2. main で、PR の CI では動かないもの（docs の公開など）が成功するのを見る
3. 最後に repo の既定を read にする

この順なら、既定を変える時点で既定に頼る workflow がなく、失敗した時の原因も分けやすい。

## environment の秘密の値は、ブランチも制限する

GitHub の environment に秘密の値を置いても、それだけでは使えるブランチは限られない。ブランチの制限がなければ、書き込み権限のある人が別のブランチに置いた workflow からも使える。Deployment branches で、使えるブランチを決めておく。変える前に、過去のデプロイがどのブランチから動いたかを API で数えると、止まるものがないか分かる。

ただし、repo の管理者はこの制限を外せる。効かせるには、管理者の人数も絞る。

## 点検をやり直す時は、前回の「済み」も確かめ直す

セキュリティ点検を 9 日後に別の版の手順でやり直すと、前回の記録に誤りと見落としが見つかった。

- 前回の「済み」と「指摘」は、結論を写さず、今のコードで確かめ直す
- 人の「設定していないはず」という記憶は、設定そのものを読んで確かめる。名前だけを読めば、秘密の値を見ずに有無が分かる
- 点検の結果は、対策が済むまで公開の場所に置かない（[[security-maintenance]] の公開境界）

## Updates

- 2026-12-31: Issue の Status を更新するジョブは、[#1382](https://github.com/digitaldemocracy2030/kouchou-ai/pull/1382) の後も動いている。担当者の割り当てを受けて Status を In Progress に更新した記録がある（[2026-12-29 01:34 JST の実行](https://github.com/digitaldemocracy2030/kouchou-ai/actions/runs/52338130547)）。Open Questions から外した
- 2027-01-01: dd2030 の organization で、Owner と基本権限を実際に絞った。きっかけ、外す人を決めた基準、設定を変える順番は [[github-org-permission-cleanup-2027-01-01]]
