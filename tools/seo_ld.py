import json,re,sys
R=''
s=open(R+'index.html').read();P=json.load(open(R+'catalog.json'))
items=[]
for i,p in enumerate(P):
    v=p['v'][0]
    it={"@type":"Product","name":f"{p['e']} | {p['n']}","description":p['d'],"sku":v['code'],"brand":{"@type":"Brand","name":"Boba Shop"},"url":f"https://catalog.bobashoparm.com/#p-{v['code']}"}
    if p.get('ph'): it["image"]=f"https://catalog.bobashoparm.com/img/p/{p['ph']}.jpg"
    if v.get('p'): it["offers"]={"@type":"Offer","price":v['p'],"priceCurrency":"AMD","availability":"https://schema.org/InStock"}
    items.append({"@type":"ListItem","position":i+1,"item":it})
a=s.index('<script type="application/ld+json">')+len('<script type="application/ld+json">');b=s.index('</script>',a)
ld=json.loads(s[a:b].replace('<\\/','</'));ld[1]['itemListElement']=items
s=s[:a]+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+s[b:]
open(R+'index.html','w').write(s);print('ld items',len(items))
