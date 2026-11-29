import datetime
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
        cells="<td></td>"*31
        rows+=f'<tr><td class="item">{t}{sub}</td><td class="price">{p}</td>{cells}</tr>'
    wd="月火水木金土日"
    heads="".join(f'<th class="d{" we" if (datetime.date(2026,12,d).weekday()>=5) else ""}">{d}<br><span>{wd[datetime.date(2026,12,d).weekday()]}</span></th>' for d in range(1,32))
    return f'''<section class="page {cls}"><h1>{title}<small>　2026年12月</small></h1><div class="name">{name}</div>
<table><tr><th class="i">{hdr_item}</th><th class="p">{"お金" if cls=="rio" else "おかね"}</th>{heads}</tr>{rows}
<tr class="tot"><td colspan="2">{total}</td><td colspan="31"></td></tr></table></section>'''
html=f'''<!doctype html><html lang="ja"><meta charset="utf-8"><title>お手伝い表</title><style>
@page{{size:A4 landscape;margin:10mm}}
*{{box-sizing:border-box}}body{{margin:0;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif}}
.page{{height:186mm;overflow:hidden;page-break-after:always;padding:4mm}}.page:last-child{{page-break-after:auto}}
h1{{margin:0;font-size:28pt;text-align:center}}.name{{text-align:right;font-size:14pt;margin:2mm 0}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}
th,td{{border:1.5px solid #333;text-align:center}}
th{{background:#f3f3f3;font-size:10pt;padding:1mm}}
th.d{{font-size:8pt;padding:1mm 0;height:11mm}}th.d span{{font-size:7pt;color:#666}}th.we{{background:#e8eefc}}h1 small{{font-size:14pt}}
th.p{{width:16mm}}th.i{{width:60mm}}td.price{{font-size:11pt;font-weight:bold;color:#d33}}
td{{height:17mm}}td.item{{text-align:left;padding:0 2mm;font-size:10.5pt;width:52mm}}
.sub{{font-size:9pt;color:#555}}
.tot td{{height:14mm;font-size:14pt;font-weight:bold;text-align:right;padding-right:4mm}}
.yo h1{{color:#c2589a}}.yo th{{background:#fde4f1}}.yo th.d{{font-size:8pt}}.yo table,.yo th,.yo td{{border-color:#c2589a}}
.yo td{{height:26mm}}.yo td.item{{font-size:12pt}}.yo td.price{{font-size:11pt}}.yo th.p{{width:18mm}}.yo th.i{{width:60mm}}th.i{{width:60mm}}.yo th{{font-size:11pt}}
</style>
{page("rio","お手伝い表","なまえ：りお・なお",rio_items,"お手伝い","日付","ごうけい　　　　　　円")}
{page("yo","♡ おてつだいひょう ♡","なまえ：よう",yo_items,"おてつだい","ひ","ごうけい　　　　　　えん")}
</html>'''
open("otetsudai.html","w").write(html)
