import json,re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from offer_terms import OFFER_TERMS
R=''
s=open(R+'index.html').read();P=json.load(open(R+'catalog.json'))
items=[]
for p in P:
    v=p['v'][0]
    if not (p.get('ph') and v.get('p')): continue  # Google requires image + offers for Product rich results
    it={"@type":"Product","name":f"{p['e']} | {p['n']}","description":p['d'],"sku":v['code'],"brand":{"@type":"Brand","name":"Boba Shop"},"url":f"https://catalog.bobashoparm.com/#p-{v['code']}"}
    if p.get('ph'): it["image"]=f"https://catalog.bobashoparm.com/img/p/{p['ph']}.jpg"
    if v.get('p'): it["offers"]={"@type":"Offer","price":v['p'],"priceCurrency":"AMD","availability":"https://schema.org/InStock",**OFFER_TERMS}
    items.append({"@type":"ListItem","position":len(items)+1,"item":it})
a=s.index('<script type="application/ld+json">')+len('<script type="application/ld+json">');b=s.index('</script>',a)
ld=json.loads(s[a:b].replace('<\\/','</'));ld[1]['itemListElement']=items
s=s[:a]+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+s[b:]
open(R+'index.html','w').write(s);print('ld items',len(items))
