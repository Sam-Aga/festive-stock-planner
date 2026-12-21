import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,datetime as dt,statistics as st
d=json.load(open(os.path.join(ROOT,'data','trends_raw.json')))
S={k:list(map(int,v.split(','))) for k,v in d['v'].items()}
n=d['n']; d0=dt.date(1970,1,1)+dt.timedelta(seconds=d['start'])
def wk(s): return (dt.date.fromisoformat(s)-d0).days//7
SEASONS=[("2022","2022-09-23","2022-10-24"),("2023","2023-10-08","2023-11-12"),("2024","2024-09-27","2024-10-31"),("2025","2025-09-23","2025-10-20"),("2026","2026-10-09","2026-11-08")]
for k in ['smartwatch','sneakers','lehenga']: S.pop(k)
for k in ['home decor','toys','cookware']:
    for i in (216,217): S[k][i]=round((S[k][215]+S[k][218])/2)
META={'smartphone':('Smartphones','Electronics'),'earbuds':('Earbuds','Electronics'),'laptop':('Laptops','Electronics'),'smart tv':('Smart TVs','Electronics'),
'air fryer':('Air fryers','Appliances'),'washing machine':('Washing machines','Appliances'),'refrigerator':('Refrigerators','Appliances'),'mixer grinder':('Mixer grinders','Appliances'),
'saree':('Sarees','Fashion'),'kurta':('Kurtas','Fashion'),'jewellery':('Jewellery','Fashion'),
'diya':('Diyas','Festive & gifting'),'gift hamper':('Gift hampers','Festive & gifting'),'dry fruits':('Dry fruits','Festive & gifting'),'home decor':('Home décor','Home & kitchen'),'cookware':('Cookware','Home & kitchen'),
'perfume':('Perfume','Beauty'),'lipstick':('Lipstick','Beauty'),'toys':('Toys','Kids')}
cats=[]
for k,a in S.items():
    seas=[]
    for y,s,dw in SEASONS:
        si,di=wk(s),wk(dw)
        base=st.median(a[si-16:si-4])
        seas.append({'y':y,'sale':round(st.mean(a[si:si+2])/base,3),'run':round(st.mean(a[si+2:di+1])/base,3),'peak':round(max(a[si-1:di+2])/base,3)})
    cats.append({'id':k,'name':META[k][0],'group':META[k][1],'term':k,'w':a,'seasons':seas,
      'sale':round(st.median(x['sale'] for x in seas),3),'run':round(st.median(x['run'] for x in seas),3),'peak':round(st.median(x['peak'] for x in seas),3),
      'glitch':[216,217] if k in ('home decor','toys','cookware') else []})
out={'start':str(d0),'n':n,'pulled':'2026-12-21','seasons':[{'y':y,'sale':s,'diwali':dw,'si':wk(s),'di':wk(dw)} for y,s,dw in SEASONS],'cats':cats}
js=json.dumps(out,separators=(',',':'),ensure_ascii=False)
open(os.path.join(ROOT,'data','site_data.json'),'w').write(js)
tpl=open(os.path.join(ROOT,'scripts','template.html')).read()
open(os.path.join(ROOT,'index.html'),'w').write(tpl.replace('__DATA__',js))
print('Built index.html')
for c in sorted(cats,key=lambda c:-c['peak']): print(c['name'],c['sale'],c['run'],c['peak'])
