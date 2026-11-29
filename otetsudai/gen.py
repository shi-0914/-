rio_items = [
 ("① 朝、分団に間に合ったら","10円","(50分までに家から出ていたら)"),
 ("② 朝ご飯準備","50円",""),
 ("③ 18時までに 風呂・宿題・明日の準備","50円",""),
 ("④ そうじき","10円",""),
 ("⑤ おつかい行ったら","50円",""),
 ("⑥ 1週間 ③をクリアできたら","50円",""),
 ("⑦ テスト100点とったら","200円",""),
]
yo_items = [
 ("♡ ほいくえんに いく","10えん",""),
 ("♡ おふろに はいる","10えん",""),
 ("♡ おべんきょう","50えん",""),
 ("♡ ほいくえんの じゅんび","10えん",""),
]
def page(cls,title,name,items,hdr_item,hdr_date,total):
    rows=""
    for t,p,s in items:
        sub=f'<div class="sub">{s}</div>' if s else ""
        cells="<td></td>"*7
        rows+=f'<tr><td class="item">{t}{sub}</td><td class="price">{p}</td>{cells}</tr>'
    heads="".join(f'<th class="d">{hdr_date}<br><span>/</span></th>' for _ in range(7))
    return f'''<section class="page {cls}"><h1>{title}</h1><div class="name">{name}</div>
<table><tr><th>{hdr_item}</th><th class="p">{"お金" if cls=="rio" else "おかね"}</th>{heads}</tr>{rows}
<tr class="tot"><td colspan="2">{total}</td><td colspan="7"></td></tr></table></section>'''
html=f'''<!doctype html><html lang="ja"><meta charset="utf-8"><title>お手伝い表</title><style>
@page{{size:A4 landscape;margin:10mm}}
*{{box-sizing:border-box}}body{{margin:0;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif}}
.page{{height:186mm;overflow:hidden;page-break-after:always;padding:4mm}}.page:last-child{{page-break-after:auto}}
h1{{margin:0;font-size:28pt;text-align:center}}.name{{text-align:right;font-size:14pt;margin:2mm 0}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}
th,td{{border:1.5px solid #333;text-align:center}}
th{{background:#f3f3f3;font-size:12pt;padding:2mm}}
th.d{{width:16mm;font-size:10pt;height:16mm;vertical-align:top}}th.d span{{color:#999}}
th.p{{width:22mm}}td.price{{font-size:15pt;font-weight:bold;color:#d33}}
td{{height:17mm}}td.item{{text-align:left;padding-left:3mm;font-size:15pt;width:90mm}}
.sub{{font-size:9pt;color:#555}}
.tot td{{height:14mm;font-size:14pt;font-weight:bold;text-align:right;padding-right:4mm}}
.yo h1{{color:#c2589a}}.yo th{{background:#fde4f1}}.yo table,.yo th,.yo td{{border-color:#c2589a}}
.yo td{{height:28mm}}.yo td.item{{font-size:21pt}}.yo td.price{{font-size:17pt}}.yo th.p{{width:30mm}}.yo th{{font-size:14pt}}
</style>
{page("rio","お手伝い表","なまえ：りお・なお",rio_items,"お手伝い","日付","ごうけい　　　　　　円")}
{page("yo","♡ おてつだいひょう ♡","なまえ：よう",yo_items,"おてつだい","ひ","ごうけい　　　　　　えん")}
</html>'''
open("otetsudai.html","w").write(html)
