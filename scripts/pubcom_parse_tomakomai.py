"""苫小牧市の結果公表 PDF（pdftotext -bbox）から、項目・№・提出人数・意見・反映区分を取り出す

[[pubcom-table-trial-2026-12-20]] の苫小牧市の 42 件を作ったもの。2026-12-20 に取った PDF のレイアウト（列の位置）に合わせてあり、ほかの資料には使えない。

usage: pdftotext -bbox tomakomai_2022.pdf bbox.html && python3 scripts/pubcom_parse_tomakomai.py bbox.html > items.json
"""
import re,sys,json,html
s=open(sys.argv[1]).read()
items=[]; heading=None
for pg in s.split('<page ')[1:]:
    ws=[(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',pg)]
    ws.sort(key=lambda w:(w[1],w[0]))
    markers=[w for w in ws if w[4].startswith('（原文・整理要約')]
    heads=[w for w in ws if w[0]<36 and w[1]>150 and w[4] not in('項目',)]
    bounds=[m[1] for m in markers]+[1e9]
    for i,m in enumerate(markers):
        y0,y1=m[1],bounds[i+1]
        hs=[h for h in heads if h[1]<y0]
        if hs: heading=hs[-1][4]
        blk=[w for w in ws if y0<w[1]<y1 or (i==0 and False)]
        # № と人数は区画の中ほどにある
        no=[w[4] for w in ws if 38<w[0]<50 and y0<w[1]<y1]
        ppl=[w[4] for w in ws if 70<w[0]<85 and y0<w[1]<y1]
        cat=[w[4] for w in ws if w[0]>775 and y0-20<w[1]<y1]
        txt=''.join(w[4] for w in sorted([w for w in ws if 90<w[0]<425 and y0<w[1]<y1 and not w[4].startswith('有・無') and not w[4].startswith('（原文')],key=lambda w:w[1]))
        items.append(dict(heading=heading,no=no[:1],people=ppl[:1],category=cat[:1],text=txt))
json.dump(items,sys.stdout,ensure_ascii=False,indent=1)
