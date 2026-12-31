# SEO pages: one static page per product + one page per flavour + sitemap.xml
# Runs after build.py / seo_ld.py (called from sync.py). Claude, 26.12.2026
import json, os, re, shutil, html, urllib.parse, datetime
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(__file__)); from offer_terms import OFFER_TERMS

SITE = 'https://catalog.bobashoparm.com'
WA = '37444484421'
P = json.load(open('catalog.json'))
TODAY = datetime.date.today().isoformat()

# flavour words: hy -> (slug, en, ru, hy-genitive for titles)
FL = [
 ('Արքայախնձոր','pineapple','Pineapple','Ананас'), ('Անանաս','pineapple','Pineapple','Ананас'),
 ('Մանգո-Մառակույա','mango-passion-fruit','Mango-Passion Fruit','Манго-маракуйя'),
 ('Մանգո','mango','Mango','Манго'), ('Հապալաս','blueberry','Blueberry','Черника'),
 ('Յոգուրտ','yogurt','Yogurt','Йогурт'), ('Լիմոն','lemon','Lemon','Лимон'),
 ('Ելակ','strawberry','Strawberry','Клубника'), ('Կիվի','kiwi','Kiwi','Киви'),
 ('Մառակույա','passion-fruit','Passion Fruit','Маракуйя'), ('Խնձոր','apple','Apple','Яблоко'),
 ('Դեղձ','peach','Peach','Персик'), ('Լիչի','lychee','Lychee','Личи'),
 ('Շոկոլադ','chocolate','Chocolate','Шоколад'), ('Ձմերուկ','watermelon','Watermelon','Арбуз'),
 ('Սեխ','melon','Melon','Дыня'), ('Գուավա','guava','Guava','Гуава'),
 ('Կանաչ խաղող','green-grape','Green Grape','Зелёный виноград'),
 ('Շամպայն խաղող','champagne-grape','Champagne Grape','Шампанский виноград'),
 ('Ցիտրուսային','citrus','Citrus','Цитрус'), ('Գրեյֆրուտ','grapefruit','Grapefruit','Грейпфрут'),
 ('Նարինջ','orange','Orange','Апельсин'), ('Պոմելո','pomelo','Pomelo','Помело'),
 ('Լայմ','lime','Lime','Лайм'), ('Տարո','taro','Taro','Таро'), ('Մաչա','matcha','Matcha','Матча'),
 ('Կոկոս','coconut','Coconut','Кокос'), ('Թայթի','thai','Thai','Тайский'),
 ('Ուբե','ube','Ube','Убе'), ('Դրագոնֆրուտ','dragon-fruit','Dragon Fruit','Питахайя'),
 ('Վիսկի','whisky','Whisky','Виски'), ('Ժասմին','jasmine','Jasmine','Жасмин'),
]
GEN = {'mango':'Մանգոյի','strawberry':'Ելակի','blueberry':'Հապալասի','passion-fruit':'Մառակույայի','peach':'Դեղձի',
 'pineapple':'Արքայախնձորի','melon':'Սեխի','watermelon':'Ձմերուկի','taro':'Տարոյի','matcha':'Մաչայի','coconut':'Կոկոսի',
 'chocolate':'Շոկոլադի','lemon':'Լիմոնի','kiwi':'Կիվիի','apple':'Խնձորի','lychee':'Լիչիի','orange':'Նարնջի'}
FL_HY = {'mango':'Մանգո','strawberry':'Ելակ','blueberry':'Հապալաս','passion-fruit':'Մառակույա','peach':'Դեղձ',
 'pineapple':'Արքայախնձոր','melon':'Սեխ','watermelon':'Ձմերուկ','taro':'Տարո','matcha':'Մաչա','coconut':'Կոկոս',
 'chocolate':'Շոկոլադ','lemon':'Լիմոն','kiwi':'Կիվի','apple':'Խնձոր','lychee':'Լիչի','orange':'Նարինջ'}

# product type by Armenian prefix: (hy prefix, ru type, en type)
TYPE = [('Ջուս բոլս','Поппинг боба (джус боллы)','Popping Boba'), ('Մրգային փոշի','Фруктовый порошок','Fruit Powder'),
        ('Ջեմ','Джем для бабл ти','Fruit Jam'), ('Կոնցենտրատ','Концентрат для напитков','Juice Concentrate')]
RU = {'Տապիոկա':'Тапиока для бабл ти','Եռագույն կոկոսի ժելե':'Трёхцветное кокосовое желе','Կոկոսի ժելե':'Кокосовое желе',
 'Տարո կաթնային թեյ':'Молочный чай таро (порошок)','Մաչա կաթնային թեյ':'Молочный чай матча (порошок)',
 'Թայթի կաթնային թեյ':'Тайский молочный чай (порошок)','Օրիգինալ կաթնային թեյ':'Оригинальный молочный чай (порошок)',
 'Շոկոլադե կաթնային թեյ':'Шоколадный молочный чай (порошок)','Պանրային հավելում':'Сырная пенка (порошок)',
 'Կրեմեռ':'Кример (сухие сливки)','Կոկոսի կրեմեռ':'Кокосовый кример','Պուդինգի փոշի':'Порошок для пудинга',
 'Տապակած կաթի համով փոշի':'Порошок со вкусом топлёного молока','Տարոյի օշարակ':'Сироп таро',
 'Մաչա պրեմիում':'Матча премиум','Կանաչ թեյ մաչա':'Зелёный чай матча','Կապույտ մաչա':'Голубая матча',
 'Դրագոնֆրուտ մաչա':'Розовая матча (питахайя)','Տարոյի փոշի':'Порошок таро','Ուբեյի փոշի':'Порошок убе',
 'Կանաչ ժասմին թեյ':'Зелёный чай с жасмином','Սենչա':'Сенча','Սենչա հավելումներով':'Сенча с добавками',
 'Ուլուն մանգո (դեղձ)':'Улун манго (персик)','Էրլ Գրեյ պրեմիում':'Эрл Грей премиум','Ասսամ':'Ассам',
 'Պուեր 6 տարեկան':'Пуэр 6 лет','Ցանց-գդալիկ բոբա':'Шумовка-ситечко для бобы','Բոբա Մոբա':'Boba Moba','Bubble Tea 3-ը 1-ում':'Набор Bubble Tea 3 в 1'}
CAT = {'boba':('Տապիոկա և բոբա','Тапиока и боба'),'milk':('Կաթնային թեյեր և կրեմեռներ','Молочный чай и кример'),
 'syrup':('Օշարակներ, ջեմեր և կոնցենտրատներ','Сиропы, джемы и концентраты'),'tea':('Թեյ և մաչա','Чай и матча'),
 'coffee':('Zenoffé սուրճ և թեյ','Кофе и чай Zenoffé'),'pack':('Պարագաներ','Аксессуары')}

def flavour(name):
    for hy, slug, en, ru in FL:
        if hy in name: return slug, en, ru
    return None

def names(p):
    n = p['n']; f = flavour(n)
    for hy, ru, en in TYPE:
        if n.startswith(hy) and f: return f'{ru} {f[2].lower()}', f'{en} {f[1]}'
    if n in RU: return RU[n], p['e']
    if n.startswith('Zenoffé'):
        ru = p['e'].replace('Coffee Beans','зерновой кофе').replace('Ground Coffee','молотый кофе').replace('3in1 Coffee','кофе 3 в 1')\
            .replace('Hot Chocolate','горячий шоколад').replace('Instant Tea','растворимый чай').replace('Drip Coffee','дрип-кофе')
        return ru, p['e']
    return p['e'], p['e']

def slugify(s):
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s or 'product'

def esc(s): return html.escape(str(s or ''), quote=True)

def price(v):
    return f"{v['p']:,}".replace(',', ' ') + ' ֏' if v.get('p') else 'Գինը՝ հարցումով'

CSS = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Noto Sans Armenian',Arial,sans-serif;color:#2b2510;background:#fffdf3;line-height:1.55}
a{color:#6E5F1B}.top{background:#FED104;padding:12px 0}.w{max-width:980px;margin:0 auto;padding:0 16px}.top a{font-weight:700;text-decoration:none;color:#2b2510}
.bc{font-size:14px;margin:14px 0;color:#7a6a2a}.g{display:grid;grid-template-columns:minmax(0,420px) 1fr;gap:28px;align-items:start}
.g img{width:100%;border-radius:18px;background:#fff;box-shadow:0 6px 24px rgba(0,0,0,.08)}h1{font-size:30px;line-height:1.2;margin:.2em 0}
.alt{color:#6E5F1B;margin:0 0 12px}table{border-collapse:collapse;width:100%;margin:14px 0}td,th{border-bottom:1px solid #eee2a8;padding:9px 6px;text-align:left}
.btn{display:inline-block;background:#25D366;color:#fff;font-weight:700;padding:13px 20px;border-radius:12px;text-decoration:none;margin:6px 8px 6px 0}
.btn.y{background:#FED104;color:#2b2510}.tags span{display:inline-block;background:#fff3b0;border-radius:999px;padding:4px 12px;margin:3px 4px 3px 0;font-size:14px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;margin:12px 0 30px}.cards a{display:block;background:#fff;border-radius:14px;padding:10px;text-decoration:none;color:#2b2510;box-shadow:0 3px 12px rgba(0,0,0,.06)}
.cards img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px}.cards b{display:block;font-size:15px;margin-top:6px}.cards small{color:#7a6a2a}
footer{background:#2b2510;color:#fff3b0;padding:22px 0;margin-top:40px;font-size:14px}footer a{color:#FED104}
@media(max-width:760px){.g{grid-template-columns:1fr}h1{font-size:25px}}"""

def head(title, desc, url, img, ld):
    return f"""<!doctype html><html lang="hy"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="product"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}"><meta property="og:url" content="{url}"><link rel="icon" href="/img/logo-ys.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</','<\\/')}</script><style>{CSS}</style></head><body>
<div class="top"><div class="w"><a href="/">🧋 Boba Shop · կատալոգ</a> · <a href="https://bobashoparm.com/">bobashoparm.com</a></div></div><div class="w">"""

FOOT = """</div><footer><div class="w">Boba Shop (ԲՈԲԱ ՇՈՓԱՐՄ ՍՊԸ) — Bubble Tea-ի, թեյի և սուրճի հումքի ներմուծող և մեծածախ մատակարար Երևանում · Импортёр и оптовый поставщик ингредиентов для бабл ти в Ереване.<br>
Երևան, Մովսես Խորենացու 160 · <a href="tel:+37444484421">+374 44 484421</a> · <a href="tel:+37444484423">+374 44 484423</a> · <a href="mailto:office@bobashoparm.com">office@bobashoparm.com</a> · <a href="/">Ամբողջ կատալոգը</a></div></footer></body></html>"""

def img_of(p):
    return f"{SITE}/img/p/{p['ph']}.jpg" if p.get('ph') else f"{SITE}/img/og.jpg"

for d in ('p', 'taste'):
    shutil.rmtree(d, ignore_errors=True)

cards = []
for p in P:
    vis = [v for v in p['v'] if not v.get('hide')]
    if not vis: continue
    ru, en = names(p)
    slug = f"{vis[0]['code']}-{slugify(en)}"
    p['_vis'], p['_ru'], p['_en'], p['_slug'], p['_fl'] = vis, ru, en, slug, flavour(p['n'])
    cards.append(p)

def card_html(q):
    pr = q['_vis'][0]
    return f'<a href="/p/{q["_slug"]}/"><img loading="lazy" src="/img/p/{q["ph"]}.jpg" alt="{esc(q["n"])}"><b>{esc(q["n"])}</b><small>{esc(q["_ru"])} · {price(pr)}</small></a>'



urls = []
for p in cards:
    vis, ru, en = p['_vis'], p['_ru'], p['_en']
    url = f"{SITE}/p/{p['_slug']}/"
    hy = p['n']; cat_hy, cat_ru = CAT.get(p['c'], ('Կատալոգ', 'Каталог'))
    prices = [v['p'] for v in vis if v.get('p')]
    title = f"{hy} — {ru} | Boba Shop Երևան"
    desc = (f"{hy} մեծածախ Երևանում՝ {price(vis[0])}։ {p.get('d','')[:110]} "
            f"{ru} оптом в Ереване — доставка, заказ в WhatsApp.").strip()
    offers = [{"@type": "Offer", "sku": v['code'], "name": f"{hy} {v['l']}", "price": v['p'], "priceCurrency": "AMD",
               "availability": "https://schema.org/InStock", "url": url, **OFFER_TERMS} for v in vis if v.get('p')]
    ld = ([] if not offers else [{"@context": "https://schema.org", "@type": "Product", "name": f"{hy} | {en} | {ru}", "description": p.get('d', ''),
           "sku": vis[0]['code'], "image": img_of(p), "brand": {"@type": "Brand", "name": "Boba Shop"}, "url": url,
           **({"offers": offers if len(offers) == 1 else {"@type": "AggregateOffer", "priceCurrency": "AMD", "lowPrice": min(prices),
               "highPrice": max(prices), "offerCount": len(offers), "offers": offers}} if offers else {})}]) + [
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Կատալոգ", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": cat_hy, "item": f"{SITE}/#c-{p['c']}"},
              {"@type": "ListItem", "position": 3, "name": hy, "item": url}]}]
    rows = ''.join(f"<tr><td>{esc(v['l'])}</td><td>{v['code']}</td><td><b>{price(v)}</b></td></tr>" for v in vis)
    wa_text = urllib.parse.quote(f"Բարև, ուզում եմ պատվիրել՝ {hy} ({vis[0]['l']}, կոդ {vis[0]['code']})")
    uses = ''.join(f'<span>{esc(u)}</span>' for u in p.get('u', []))
    rel = [q for q in cards if q is not p and ((p['_fl'] and q['_fl'] and q['_fl'][0] == p['_fl'][0]) or q['c'] == p['c'])]
    rel = sorted(rel, key=lambda q: 0 if (p['_fl'] and q['_fl'] and q['_fl'][0] == p['_fl'][0]) else 1)[:8]
    fl = p['_fl']
    fl_link = f'<p>Նույն համով բոլոր ապրանքները՝ <a href="/taste/{fl[0]}/">{esc(FL_HY.get(fl[0], fl[1]))} / {esc(fl[2])}</a></p>' if fl and fl[0] in FL_HY else ''
    body = f"""<div class="bc"><a href="/">Կատալոգ</a> › <a href="/#c-{p['c']}">{esc(cat_hy)}</a> › {esc(hy)}</div>
<div class="g"><img src="/img/p/{p['ph']}.jpg" alt="{esc(hy)} — {esc(ru)}" width="600" height="600">
<div><h1>{esc(hy)}</h1><p class="alt"><b>{esc(ru)}</b> · {esc(en)}</p><p>{esc(p.get('d',''))}</p>
<table><tr><th>Փաթեթավորում</th><th>ՀԾ կոդ</th><th>Մեծածախ գին</th></tr>{rows}</table>
<a class="btn" href="https://wa.me/{WA}?text={wa_text}">Պատվիրել WhatsApp-ով</a><a class="btn y" href="/#add={vis[0]['code']}">Ավելացնել հայտին</a>
{('<p class="tags">' + uses + '</p>') if uses else ''}{fl_link}
<p>{esc(ru)} оптом в Ереване от Boba Shop — импортёр ингредиентов для бабл ти, кофеен и HoReCa. Заказ: +374 44 484421 (WhatsApp, Telegram, Viber).</p></div></div>
<h2>Նմանատիպ ապրանքներ · Похожие товары</h2><div class="cards">{''.join(card_html(q) for q in rel)}</div>"""
    os.makedirs(f"p/{p['_slug']}", exist_ok=True)
    open(f"p/{p['_slug']}/index.html", 'w').write(head(title, desc, url, img_of(p), ld) + body + FOOT)
    urls.append((url, '0.8'))

# flavour pages
groups = {}
for p in cards:
    if p['_fl'] and p['_fl'][0] in FL_HY: groups.setdefault(p['_fl'][0], []).append(p)
for slug, items in groups.items():
    if len(items) < 2: continue
    _, en, ru = items[0]['_fl']; hy = FL_HY[slug]; hg = GEN[slug]
    url = f"{SITE}/taste/{slug}/"
    title = f"{hg} համով ապրանքներ Bubble Tea-ի համար — {ru}: боба, концентраты, порошки | Boba Shop"
    desc = f"{hg} համով բոլոր ապրանքները մեկ էջում՝ ջուս բոլս, կոնցենտրատ, փոշի, ջեմ։ Вкус «{ru}» для бабл ти оптом в Ереване."
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": title, "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/p/{q['_slug']}/", "name": q['n']} for i, q in enumerate(items)]}
    body = f"""<div class="bc"><a href="/">Կատալոգ</a> › Համեր › {esc(hy)}</div><h1>{esc(hg)} համով ապրանքներ</h1>
<p class="alt"><b>Вкус «{esc(ru)}» для бабл ти и напитков</b> · {esc(en)} flavour</p>
<p>{esc(hg)} համը Boba Shop-ում՝ {len(items)} ապրանք սրճարանների, բաբլ թի բարերի և HoReCa-ի համար։ Пополните меню вкусом «{esc(ru)}»: все товары с этим вкусом на одной странице.</p>
<div class="cards">{''.join(card_html(q) for q in items)}</div>
<a class="btn" href="https://wa.me/{WA}?text={urllib.parse.quote('Բարև, հետաքրքրում են ' + hg + ' համով ապրանքները')}">Հարցնել WhatsApp-ով</a>"""
    os.makedirs(f"taste/{slug}", exist_ok=True)
    open(f"taste/{slug}/index.html", 'w').write(head(title, desc, url, img_of(items[0]), ld) + body + FOOT)
    urls.append((url, '0.7'))

# crawlable links from the main catalog page
s = open('index.html').read()
nav = '<nav class="seo-links" aria-label="Բոլոր ապրանքները" style="font-size:13px;line-height:1.9;margin:18px 0">' + \
      '<b>Բոլոր ապրանքները · Все товары:</b> ' + ' · '.join(f'<a href="/p/{q["_slug"]}/">{esc(q["n"])}</a>' for q in cards) + \
      '<br><b>Ըստ համի · По вкусу:</b> ' + ' · '.join(f'<a href="/taste/{k}/">{esc(FL_HY[k])}</a>' for k in groups if len(groups[k]) > 1) + '</nav>'
s = re.sub(r'<nav class="seo-links".*?</nav>', '', s, flags=re.S)
s = s.replace('<footer><div class="wrap">', '<footer><div class="wrap">' + nav, 1)
# product URLs in the main page structured data
for q in cards:
    s = s.replace(f'"url": "{SITE}/#p-{q["_vis"][0]["code"]}"', f'"url": "{SITE}/p/{q["_slug"]}/"')
open('index.html', 'w').write(s)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      f'<url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>']
sm += [f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>' for u, pr in urls]
sm.append('</urlset>')
open('sitemap.xml', 'w').write('\n'.join(sm))
print('product pages', sum(1 for u in urls if '/p/' in u[0]), 'flavour pages', sum(1 for u in urls if '/taste/' in u[0]))
