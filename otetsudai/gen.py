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
HAM='<svg class="ham" viewBox="0 0 100 90" xmlns="http://www.w3.org/2000/svg"><circle cx="24" cy="22" r="11" fill="#e8a24a"/><circle cx="24" cy="22" r="5.5" fill="#f7c6c0"/><circle cx="76" cy="22" r="11" fill="#e8a24a"/><circle cx="76" cy="22" r="5.5" fill="#f7c6c0"/><ellipse cx="50" cy="52" rx="42" ry="35" fill="#f2b95c"/><path d="M50 18 q-6 8 0 14 q6 -6 0 -14z" fill="#d98a2e"/><ellipse cx="50" cy="62" rx="30" ry="22" fill="#fff6e0"/><circle cx="22" cy="60" r="8" fill="#ffb3a7" opacity=".75"/><circle cx="78" cy="60" r="8" fill="#ffb3a7" opacity=".75"/><circle cx="36" cy="47" r="4.5" fill="#3a2a1a"/><circle cx="64" cy="47" r="4.5" fill="#3a2a1a"/><circle cx="37.5" cy="45.5" r="1.4" fill="#fff"/><circle cx="65.5" cy="45.5" r="1.4" fill="#fff"/><ellipse cx="50" cy="56" rx="3.5" ry="2.6" fill="#e07a7a"/><path d="M50 58.5 q-4 5 -9 2 M50 58.5 q4 5 9 2" stroke="#8a5a3a" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M14 56 l-9 -2 M14 62 l-9 3 M86 56 l9 -2 M86 62 l9 3" stroke="#8a5a3a" stroke-width="1.2" stroke-linecap="round"/><ellipse cx="36" cy="86" rx="9" ry="4" fill="#f2b95c"/><ellipse cx="64" cy="86" rx="9" ry="4" fill="#f2b95c"/></svg>'
SEED='<svg class="seed" viewBox="0 0 20 30" xmlns="http://www.w3.org/2000/svg"><path d="M10 2 C18 8 18 22 10 28 C2 22 2 8 10 2z" fill="#d9c9a3" stroke="#6b5a3a" stroke-width="1.5"/><path d="M10 6 V24" stroke="#6b5a3a" stroke-width="1"/></svg>'
FLW='<svg class="ham" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50.0" cy="23.0" r="20" fill="#9fcfff" stroke="#4a90d9" stroke-width="2"/><circle cx="75.7" cy="41.7" r="20" fill="#9fcfff" stroke="#4a90d9" stroke-width="2"/><circle cx="65.9" cy="71.8" r="20" fill="#9fcfff" stroke="#4a90d9" stroke-width="2"/><circle cx="34.1" cy="71.8" r="20" fill="#9fcfff" stroke="#4a90d9" stroke-width="2"/><circle cx="24.3" cy="41.7" r="20" fill="#9fcfff" stroke="#4a90d9" stroke-width="2"/><circle cx="50" cy="50" r="13" fill="#ffe066" stroke="#e0a800" stroke-width="2"/></svg>'
def page(cls,title,name,items,hdr_item,hdr_date,total):
    ICON=HAM if cls=="rio" else FLW
    DEC=SEED if cls=="rio" else FLW.replace("ham","seed")
    rows=""
    for t,p,s in items:
        sub=f'<div class="sub">{s}</div>' if s else ""
        cells="<td></td>"*31
        rows+=f'<tr><td class="item">{t.replace("♡ ",FLW.replace("ham","ic")+" ") if cls=="yo" else t}{sub}</td><td class="price">{p}</td>{cells}</tr>'
    wd="月火水木金土日"
    heads="".join(f'<th class="d{" we" if (datetime.date(2026,12,d).weekday()>=5) else ""}">{d}<br><span>{wd[datetime.date(2026,12,d).weekday()]}</span></th>' for d in range(1,32))
    return f'''<section class="page {cls}"><h1><span class="hl">{ICON}</span>{title}<small>　2026年12月</small><span class="hr">{ICON}</span></h1><div class="name">{name}</div>
<table><tr><th class="i">{hdr_item}</th><th class="p">{"お金" if cls=="rio" else "おかね"}</th>{heads}</tr>{rows}
<tr class="tot"><td colspan="2">{total}</td><td colspan="31" class="deco">{DEC}{ICON}{DEC}　{DEC}{ICON}{DEC}　{DEC}{ICON}{DEC}</td></tr></table></section>'''
html=f'''<!doctype html><html lang="ja"><meta charset="utf-8"><title>お手伝い表</title><style>
@page{{size:A4 landscape;margin:6mm}}
*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
*{{box-sizing:border-box}}body{{margin:0;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif}}
.page{{height:196mm;overflow:hidden;page-break-after:always;padding:3mm 3mm 0}}.page:last-child{{page-break-after:auto}}
h1{{margin:0 0 1mm;font-size:28pt;text-align:center}}.name{{text-align:right;font-size:14pt;margin:2mm 0}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}
th,td{{border:1.5px solid #d9a300;text-align:center}}
th{{background:#ffe680;font-size:10pt;padding:1mm;color:#6b4200}}
th.d{{font-size:8pt;padding:1mm 0;height:11mm}}th.d span{{font-size:7pt;color:#8a6a2a}}th.we{{background:#ffd0a0}}h1 small{{font-size:14pt;color:#a86a00}}
th.p{{width:13mm}}th.i{{width:44mm}}td.price{{font-size:10pt;font-weight:bold;color:#d2691e}}
td{{height:18.5mm;background:#fffdf0}}td.item{{text-align:left;padding:0 2mm;font-size:9.5pt;color:#4a3000}}
.sub{{font-size:9pt;color:#7a6020}}
.tot td{{height:14mm;font-size:11pt;font-weight:bold;text-align:right;padding-right:4mm;background:#fff4b8;color:#6b4200}}
.tot td.deco{{text-align:center;padding:0}}.deco svg{{vertical-align:middle}}.deco .ham{{height:11mm}}.deco .seed{{height:7mm}}
.page{{background:#fff9d6;border:2.5px dashed #f0b400;border-radius:6mm}}
h1{{color:#e08a00;display:flex;align-items:center;justify-content:center;gap:4mm;line-height:1}}
.ham{{height:15mm}}.name{{padding-right:4mm;color:#6b4200}}
.yo td{{height:28mm}}.yo td.item{{font-size:10.5pt}}.yo td.price{{font-size:9.5pt}}.yo th.p{{width:15mm}}.yo th{{font-size:11pt}}.yo th.d{{font-size:8pt}}
.ic{{height:4.5mm;vertical-align:middle;margin-right:1mm}}.yo .seed{{height:7mm}}
.yo.page{{background:#eaf4ff;border-color:#5aa2e6}}.yo h1{{color:#2f7bd0}}.yo h1 small{{color:#3a6ea8}}
.yo th,.yo td{{border-color:#5aa2e6}}.yo th{{background:#bcdcff;color:#1d4a80}}.yo th.d span{{color:#3a6ea8}}.yo th.we{{background:#a9ccf5}}
.yo td{{background:#fbfdff}}.yo td.item{{color:#1d3a5c}}.yo td.price{{color:#2a6fc2}}.yo .name{{color:#1d4a80}}.yo .tot td{{background:#d7eaff;color:#1d4a80}}
</style>
{page("rio","お手伝い表","なまえ：りお・なお",rio_items,"お手伝い","日付","ごうけい　　　円")}
{page("yo","おてつだいひょう","なまえ：よう",yo_items,"おてつだい","ひ","ごうけい　　　えん")}
</html>'''
open("otetsudai.html","w").write(html)
