"""Builds catalog.json (for the page) and sheet_rows.json (for the CATALOG sheet).
Card metadata lives here for the first build; later builds read the CATALOG sheet export (catalog_sheet.json) if present."""
import json, os, sys

# price per code (wholesale 01) from PRICELIST, 13.12.2026; unit 'գ' means price per gram
PRICE = {'1001':(5500,'կգ'),'1002':(4500,'հատ'),'1003':(16500,'հատ'),'1030':(13750,'հատ'),'1031':(13750,'հատ'),
 '1049':(16500,'հատ'),'1050':(5500,'հատ'),'1048':(5500,'հատ'),'2020':(25,'գ'),'5008':(11000,'հատ'),'5009':(8000,'հատ'),
 '5019':(8,'գ'),'5011':(8,'գ'),'5020':(8,'գ'),'6001':(15,'հատ'),'7002':(7000,'հատ')}
for c in range(5022,5027): PRICE[str(c)]=(8000,'հատ')
for c in range(1032,1045): PRICE[str(c)]=(5500,'հատ')
for c in range(4007,4024): PRICE[str(c)]=(8500,'հատ')
for c in ['5012','5013','5015','5016','5017','5018']: PRICE[c]=(8000,'հատ')

FL={'mango':'#ffb000','blueberry':'#4b5bd6','yogurt':'#f2efe6','orange':'#ff8a1f','lemon':'#f2d20a','strawberry':'#ff3d5a','kiwi':'#7cc242','passion':'#8a3f9e','apple':'#9bd34a','peach':'#ffa98a','lychee':'#f5b8c4','choc':'#6b3e26','dragon':'#e5007e','pine':'#ffd23f','pom':'#c0122e','rasp':'#e3165b','whisky':'#c27c2c','melon':'#e8d46a','water':'#ff5a6e','coco':'#f4efe4','guava':'#ff7a8a','grape':'#a6c94a','champ':'#e8dc8a','citrus':'#ffb020','grapef':'#ff7f5c','pomelo':'#f6e27a','lime':'#5fbf2a','banana':'#ffe15a','caramel':'#c47a2c','vanilla':'#f3e2b3','taro':'#b39ad8','ube':'#7b4bb7','matcha':'#6ea33d','bmatcha':'#2f6fd6','black':'#2b2b2b','tea':'#a2602b','green':'#8fae4b','red':'#b3262e','coffee':'#4a2c1d','milk':'#f4ece0','cheese':'#f6d27a','brown':'#8a4f22','pink':'#f05a9c'}

G=[]  # cards
def card(c,n,e,k,col,v,d,u,r,o=''):
    G.append(dict(c=c,n=n,e=e,k=k,col=col,o=o,d=d,u=u,r=r,v=[{'code':a,'l':b} for a,b in v]))

JB_D='Գնդիկներ բարակ թաղանթով և հյութալի միջուկով, որոնք պայթում են բերանում։ Պատրաստ են օգտագործման, եփել պետք չէ։'
JB_U=['Մրգային թեյեր և լիմոնադներ','Սառեցված յոգուրտ, պաղպաղակ, աղանդեր','Կոկտեյլներ և սմուզիներ']
card('boba','Bubble Tea 3-ը 1-ում','Bubble Tea Kit 3 in 1','cup','#ff5c93',[('7004','Հավաքածու՝ 3 բաժակ')],'Bubble Tea տանը՝ 3 բաժակ 1-ի գնով։',['Տանը','Նվեր','Երեկույթ'],['fruit'])
card('boba','Տապիոկա','Tapioca Pearls','pearl','#2a160c',[('1001','կգ-ով'),('1002','500 գ'),('1003','3 կգ')],'Սև տապիոկայի գնդիկներ՝ դասական Bubble Tea-ի գլխավոր բաղադրիչը։ Եփելուց հետո դառնում են փափուկ և ծամվող։',['Կաթնային թեյեր և Brown Sugar ըմպելիքներ','Մրգային թեյեր և սմուզիներ','Աղանդեր, պաղպաղակ և վաֆլիներ'],['tap','milk','bsm'])
card('boba','Բոբա հավելում','Boba Topping','pearl','#5a3220',[('1019','կգ-ով')],'Համային հավելում հյութերի և ըմպելիքների համար։',['Կաթնային և մրգային թեյեր','Սառը ըմպելիքներ'],['milk'])
JB=[('mango','Մանգո','Mango',[('1004','կգ-ով'),('1032','1.2 կգ')]),('blueberry','Հապալաս','Blueberry',[('1005','կգ-ով'),('1033','1.2 կգ')]),('yogurt','Յոգուրտ','Yogurt',[('1006','կգ-ով'),('1034','1.2 կգ')]),('orange','Նարինջ','Orange',[('1007','կգ-ով'),('1035','1.2 կգ')]),('lemon','Լիմոն','Lemon',[('1008','կգ-ով'),('1036','1.2 կգ')]),('strawberry','Ելակ','Strawberry',[('1009','կգ-ով'),('1037','1.2 կգ')]),('kiwi','Կիվի','Kiwi',[('1010','կգ-ով'),('1038','1.2 կգ'),('1045','3.2 կգ')]),('passion','Մառակույա','Passion Fruit',[('1011','կգ-ով'),('1039','1.2 կգ'),('1018','Մինի, կգ-ով')]),('apple','Խնձոր','Apple',[('1012','կգ-ով'),('1040','1.2 կգ'),('1046','3.2 կգ')]),('peach','Դեղձ','Peach',[('1013','կգ-ով'),('1041','1.2 կգ')]),('lychee','Լիչի','Lychee',[('1014','կգ-ով'),('1042','1.2 կգ')]),('choc','Շոկոլադ','Chocolate',[('1015','կգ-ով'),('1043','1.2 կգ'),('1049','3.4 կգ')]),('dragon','Դրագոնֆրուտ','Dragon Fruit',[('1016','կգ-ով')]),('pine','Արքայախնձոր','Pineapple',[('1017','կգ-ով'),('1044','1.2 կգ')]),('pom','Նուռ','Pomegranate',[('1048','1.2 կգ')]),('rasp','Ազնվամորի','Raspberry',[('1050','1.1 կգ')]),('whisky','Վիսկիի համ','Whisky Flavour',[('1047','3.4 կգ')])]
for f,n,e,v in JB: card('boba','Ջուս բոլս '+n,'Popping Boba '+e,'balls',FL[f],v,JB_D,JB_U,['fruit','lemo'])
card('boba','Ժելեի տեսականի','Assorted Jelly','jelly','#ffb000',[('1029','կգ-ով')],'Մրգային ժելեի խորանարդիկներ ըմպելիքների և աղանդերի համար։',['Մրգային և կաթնային թեյեր','Աղանդեր և մրգային աղցաններ'],['jelly'])
card('boba','Եռագույն կոկոսի ժելե','Rainbow Coconut Jelly','jelly','#ff3d6e',[('1030','2.5 կգ')],'Գունավոր կոկոսի ժելե՝ վառ տեսքի և թեթև ծամվող հյուսվածքի համար։',['Մրգային թեյեր','Կաթնային թեյեր և աղանդեր'],['jelly'])
card('boba','Կոկոսի ժելե','Coconut Jelly','jelly','#f4efe4',[('1031','2.5 կգ')],'Դասական կոկոսի ժելե նատա դե կոկո ոճով։',['Մրգային և կաթնային թեյեր','Սմուզիներ և աղանդեր'],['jelly'])
FP_D='Մրգային փոշի կաթնային և մրգային ըմպելիքների համար։ Արագ լուծվում է և տալիս է հարուստ համ ու գույն։'
FP_U=['Կաթնային թեյեր և միլքշեյքեր','Սառեցված ըմպելիքներ և ֆրապեներ','Աղանդեր և կրեմներ']
for code,f,n in [('5022','water','Ձմերուկ'),('5023','mango','Մանգո'),('5024','blueberry','Հապալաս'),('5025','strawberry','Ելակ'),('5026','melon','Սեխ')]:
    card('boba','Մրգային փոշի '+n,'Fruit Powder','powder',FL[f],[(code,'փաթեթ')],FP_D,FP_U,['smooth','milk'])
card('boba','Մրգային փոշիներ կգ-ով','Fruit Powders','powder','#ff8a1f',[('5021','գրամով')],FP_D,FP_U,['smooth'])

MT_D='Պատրաստի կաթնային թեյի փոշի. բավական է լուծել ջրում։ Կայուն համ յուրաքանչյուր բաժակում։'
for code,n,e,f,o in [('5019','Տարո կաթնային թեյ','Taro Milk Tea','taro','Թայվան'),('5011','Մաչա կաթնային թեյ','Matcha Milk Tea','matcha','Թայվան'),('5020','Թայթի կաթնային թեյ','Thai Milk Tea','orange','Թայվան'),('5012','Օրիգինալ կաթնային թեյ','Original Milk Tea','tea','Չինաստան'),('5013','Շոկոլադե կաթնային թեյ','Chocolate Milk Tea','choc','Չինաստան')]:
    card('milk',n,e,'bag',FL[f],[(code,'1 կգ')],MT_D,['Տաք և սառը կաթնային թեյեր','Ֆրապեներ և միլքշեյքեր'],['taro','milk'] if f=='taro' else ['milk','bsm'],o)
card('milk','Պանրային հավելում','Cheese Foam Powder','bag',FL['cheese'],[('5008','1 կգ, Թայվան'),('5009','1 կգ, Չինաստան')],'Փոշի աղի-քաղցր պանրային փրփուրի համար, որը դրվում է թեյի վրա։',['Cheese Foam թեյեր','Մաչա և մրգային ըմպելիքներ'],['cheese'])
card('milk','Կրեմեռ','Creamer','bag',FL['milk'],[('5005','կգ-ով'),('5017','1 կգ, Չինաստան')],'Չոր կրեմեռ, որը տալիս է կաթնային ըմպելիքներին կրեմային հյուսվածք։',['Կաթնային թեյեր','Սուրճ և տաք շոկոլադ','Միլքշեյքեր'],['milk','smooth'])
card('milk','Կոկոսի կրեմեռ','Coconut Creamer','bag',FL['coco'],[('5016','700 գ, Չինաստան')],'Կոկոսի կրեմեռ՝ նուրբ կոկոսային համով։',['Կաթնային և մրգային թեյեր','Սմուզիներ','Աղանդեր'],['milk','smooth'])
card('milk','Պուդինգի փոշի','Pudding Powder','bag',FL['vanilla'],[('5015','1 կգ')],'Կաթնային պուդինգ բաբլ թիի հավելման համար։',['Կաթնային թեյեր','Աղանդեր'],['pud'])
card('milk','Տապակած կաթի համով փոշի','Roasted Milk Tea Powder','bag',FL['caramel'],[('5018','1 կգ')],'Տապակած կաթի համով կաթնային թեյի փոշի՝ կարամելային խորը նոտաներով։',['Կաթնային թեյեր','Միլքշեյքեր և լատտե'],['milk'])
card('milk','Կաթ Lactel','Lactel Milk','carton','#2f6fd6',[('5001','հատ')],'Երկարաժամկետ պահպանման կաթ։',['Կաթնային թեյեր, լատտե, միլքշեյքեր'],['matcha','latte'])
card('milk','Ըմպելիք նշի հիմքով','Almond Drink','carton','#c9a27a',[('5006','1 լ')],'Բուսական կաթ նշի հիմքով։',['Բուսական կաթնային թեյեր և լատտե'],['matcha'])
card('milk','Ըմպելիք կոկոսի հիմքով','Coconut Drink','carton','#f4efe4',[('5007','1 լ')],'Բուսական կաթ կոկոսի հիմքով։',['Բուսական կաթնային թեյեր և սմուզիներ'],['matcha'])
card('milk','Սերուցք Président 33%','Cream 33%','carton','#e6eef8',[('5003','հատ')],'Հեղուկ սերուցք 33% յուղայնությամբ։',['Պանրային փրփուր','Աղանդեր և սոուսներ'],['cheese'])
card('milk','Հարած սերուցք Cremio','Whipped Cream','carton','#ffffff',[('5002','250 գ')],'Պատրաստի հարած սերուցք։',['Տաք շոկոլադ, սուրճ, միլքշեյքեր'],['choc'])
card('milk','Շոկոլադի կրեմ Irka','Hazelnut Chocolate Spread','jar',FL['choc'],[('5004','կգ-ով')],'Շոկոլադե կրեմ պնդուկի համով։',['Միլքշեյքեր և ֆրապեներ','Վաֆլիներ և աղանդեր'],['smooth'])

for code,f,n in [('4001','caramel','Կարամել'),('4002','coco','Կոկոս'),('4003','strawberry','Ելակ'),('4004','peach','Դեղձի թեյ'),('4036','pink','Բաբլ գամ'),('4037','banana','Բանան')]:
    card('syrup','Օշարակ Teisseire '+n,'Teisseire Syrup','bottle',FL[f],[(code,'շիշ')],'Ֆրանսիական օշարակ ըմպելիքներին համ տալու համար։',['Լիմոնադներ և սառը թեյեր','Լատտե և սուրճ','Միլքշեյքեր'],['lemo','latte'])
for code,f,n in [('4005','mango','Մանգո'),('4006','strawberry','Ելակ')]:
    card('syrup','Պյուրե Teisseire '+n,'Teisseire Purée','bottle',FL[f],[(code,'շիշ')],'Մրգային պյուրե՝ բնական մրգի հյուսվածքով։',['Սմուզիներ և միլքշեյքեր','Մրգային թեյեր','Կոկտեյլներ'],['smooth','fruit'])
for code,f,n in [('4024','vanilla','Վանիլ'),('4025','peach','Դեղձի թեյ'),('4026','strawberry','Ելակ'),('4027','caramel','Կարամել'),('4028','rasp','Ազնվամորի'),('4029','coco','Կոկոս')]:
    card('syrup','Օշարակ Monin '+n,'Monin Syrup','bottle',FL[f],[(code,'1 լ')],'Monin պրոֆեսիոնալ օշարակ սրճարանների համար։',['Լատտե և սառը սուրճ','Լիմոնադներ և թեյեր','Միլքշեյքեր'],['latte','lemo'])
for code,f,n in [('4030','mango','Մանգո'),('4031','passion','Մառակույա'),('4032','banana','Բանան'),('4033','strawberry','Ելակ')]:
    card('syrup','Պյուրե Monin '+n,'Monin Purée','bottle',FL[f],[(code,'1 լ')],'Monin մրգային պյուրե։',['Սմուզիներ','Մրգային թեյեր','Կոկտեյլներ'],['smooth','fruit'])
for code,f,n in [('4007','strawberry','Ելակ'),('4008','guava','Գուավա'),('4009','mango','Մանգո'),('4010','passion','Մառակույա')]:
    card('syrup','Ջեմ '+n,'Fruit Jam','jar',FL[f],[(code,'հատ')],'Մրգային ջեմ մրգի կտորներով՝ մրգային թեյերի համար։',['Մրգային թեյեր','Յոգուրտ և աղանդեր'],['fruit'])
for code,f,n in [('4011','mango','Մանգո-Մառակույա'),('4012','mango','Մանգո'),('4013','passion','Մառակույա'),('4014','peach','Դեղձ'),('4015','pine','Անանաս'),('4016','grape','Կանաչ խաղող'),('4017','champ','Շամպայն խաղող'),('4018','citrus','Ցիտրուսային միքս'),('4019','grapef','Գրեյֆրուտ'),('4020','orange','Նարինջ'),('4021','melon','Սեխ'),('4022','pomelo','Պոմելո'),('4023','lime','Լայմ')]:
    card('syrup','Կոնցենտրատ '+n,'Juice Concentrate','jar',FL[f],[(code,'հատ')],'Խտացված հյութ. քիչ քանակով տալիս է ուժեղ մրգային համ և գույն։',['Մրգային թեյեր','Լիմոնադներ և մոխիտոներ','Սառույցով ըմպելիքներ'],['fruit','lemo'])
card('syrup','Շագանակագույն շաքարի օշարակ','Brown Sugar Syrup','bottle',FL['brown'],[('4034','հատ')],'Խիտ կարամելային օշարակ՝ Brown Sugar ըմպելիքների համար։',['Brown Sugar կաթ','Տապիոկայի պահում','Սուրճ'],['bsm','tap'])
card('syrup','Տարոյի օշարակ','Taro Syrup','bottle',FL['taro'],[('4038','2.5 կգ')],'Տարոյի համով օշարակ։',['Տարո կաթնային թեյ','Միլքշեյքեր'],['taro'])
card('syrup','Մրգային օշարակների տեսականի','Fruit Syrups','bottle',FL['rasp'],[('4035','1 կգ')],'Մրգային օշարակներ տարբեր համերով։',['Լիմոնադներ','Թեյեր'],['lemo'])

PW_D='Նուրբ փոշի գունավոր և համեղ լատտեների ու կաթնային թեյերի համար։'
for code,n,e,f,s in [('2012','Մաչա','Matcha','matcha','գրամով'),('2007','Մաչա պրեմիում','Premium Matcha','matcha','գրամով'),('2001','Կանաչ թեյ մաչա','Green Tea Matcha','matcha','100 գ'),('2010','Կապույտ մաչա','Blue Matcha','bmatcha','գրամով'),('2011','Սև մաչա','Black Matcha','black','գրամով'),('2013','Դրագոնֆրուտ մաչա','Pink Pitaya Powder','dragon','գրամով'),('2006','Տարոյի փոշի','Taro Powder','taro','գրամով'),('2020','Ուբեյի փոշի','Ube Powder','ube','գրամով')]:
    card('tea',n,e,'powder',FL[f],[(code,s)],PW_D,['Լատտե և կաթնային թեյեր','Աղանդեր և թխվածք','Սմուզիներ'],['taro'] if f in ('taro','ube') else ['matcha'])
for code,n,e,f in [('2008','Կանաչ ժասմին թեյ','Jasmine Green Tea','green'),('2004','Ժասմին պրեմիում','Premium Jasmine','green'),('2015','Սենչա','Sencha','green'),('2019','Սենչա հավելումներով','Flavoured Sencha','green'),('2005','Ուլուն մանգո (դեղձ)','Mango Oolong','tea'),('2003','Էրլ Գրեյ պրեմիում','Earl Grey','tea'),('2018','Ասսամ','Assam','tea'),('2009','Սև թեյ','Black Tea','tea'),('2016','Պուեր 6 տարեկան','Pu-erh','coffee'),('2014','Կարկադե','Hibiscus','red'),('2017','Մրգային թեյ','Fruit Tea','rasp')]:
    card('tea',n,e,'leaf',FL[f],[(code,'գրամով')],'Տերևային թեյ՝ որպես բաբլ թիի և ըմպելիքների հիմք։',['Մրգային և կաթնային թեյեր','Սառը թեյեր','Տաք թեյ մատուցելու համար'],['tea','fruit' if f=='green' else 'milk'])
card('tea','Անչան թեյ','Butterfly Pea Tea','leaf','#2f4fd6',[('2002','գրամով')],'Կապույտ թեյ, որը թթվի հետ փոխում է գույնը մանուշակագույնի։',['Գույնը փոխող լիմոնադներ','Կոկտեյլներ','Կապույտ լատտե'],['anchan'])

ZD2='Boba Shop-ը Zenoffé-ի բացառիկ գործընկերն է Հայաստանում։'
ZD='Zenoffé՝ Grade 1 կանաչ հատիկ 15+ երկրից, տապակում տաք օդի հոսքով իտալական IMA Petroncini գծերում։ Boba Shop-ը Zenoffé-ի բացառիկ գործընկերն է Հայաստանում։'
for code0,n,e,mix,col,pr in [('3038','Ambrosia','Ambrosia','100% Արաբիկա','#7a4a2a',(12800,6870,3600)),('3041','Elysia','Elysia','80% Արաբիկա / 20% Ռոբուստա','#6b3e26',(11700,6240,3280)),('3044','Aurelia','Aurelia','70% Արաբիկա / 30% Ռոբուստա','#5a3424',(11160,5930,3120)),('3047','Harmonia','Harmonia','50% Արաբիկա / 50% Ռոբուստա','#4a2c1d',(10100,5310,2890)),('3050','Lunaria','Lunaria','30% Արաբիկա / 70% Ռոբուստա','#3a2216',(8970,4680,2580))]:
    c=int(code0); vs=[(str(c),'1 կգ'),(str(c+1),'500 գ'),(str(c+2),'250 գ')]
    for (k,_),p in zip(vs,pr): PRICE[k]=(p,'հատ')
    card('coffee','Zenoffé '+n+' հատիկավոր սուրճ','Zenoffé '+e+' Coffee Beans','bean',col,vs,mix+'։ '+ZD+' Փաթեթը դեգազացիոն փականով է։',['Էսպրեսսո, կապուչինո, լատտե','Սրճարաններ և HoReCa','Bubble Tea մենյուի սուրճային ըմպելիքներ'],['latte'],'Zenoffé')
GR=[('3053','Nectar · 100% Արաբիկա',1210),('3054','Euphoria · 70/30',1070),('3055','Elixir · 50/50',970),('3056','Noor · 30/70',870),('3057','Nocturne · 100% Ռոբուստա',724)]
for k,_,p in GR: PRICE[k]=(p,'հատ')
card('coffee','Zenoffé աղացած սուրճ 100 գ','Zenoffé Ground Coffee 100 g','bean','#6b3e26',[(k,l) for k,l,_ in GR],'100% բնական աղացած սուրճ՝ առանց գարու, ոլոռի կամ այլ խառնուրդների։ Զիփ-լոք փաթեթ, լցված ազոտով՝ թարմությունը պահելու համար։ '+ZD,['Ջեզվե, մոկա, ֆիլտր','Տուն և գրասենյակ'],['latte'],'Zenoffé')
TI=[('3058','3-ը 1-ում Classic · 1 հատ',110),('3077','3-ը 1-ում Classic · տուփ 24',2640),('3059','3-ը 1-ում Caramel · 1 հատ',125),('3078','3-ը 1-ում Caramel · տուփ 24',3000),('3060','3-ը 1-ում Hazelnut · 1 հատ',125),('3079','3-ը 1-ում Hazelnut · տուփ 24',3000)]
for k,_,p in TI: PRICE[k]=(p,'հատ')
card('coffee','Zenoffé սուրճ 3-ը 1-ում','Zenoffé 3in1 Coffee','cap','#c47a2c',[(k,l) for k,l,_ in TI],'Լուծվող սուրճային ըմպելիք փաթեթիկներով՝ դասական, կարամելի և պնդուկի համով։ '+ZD2,['Գրասենյակներ, վենդինգ, հյուրանոցներ','Միջոցառումներ'],['latte'],'Zenoffé')
for k,p in [('3061',125),('3062',3000)]: PRICE[k]=(p,'հատ')
card('coffee','Zenoffé տաք շոկոլադ','Zenoffé Hot Chocolate','cap',FL['choc'],[('3061','1 հատ'),('3062','տուփ 24')],'Լուծվող տաք շոկոլադ փաթեթիկներով։ '+ZD2,['Գրասենյակներ, վենդինգ','Մանկական և ձմեռային մենյու'],['choc'],'Zenoffé')
TE=[('3063','Raspberry & Black Currant · 1 հատ',94),('3064','Raspberry & Black Currant · տուփ 24',2256),('3065','Peach · 1 հատ',94),('3066','Peach · տուփ 24',2256),('3067','Lemon · 1 հատ',94),('3068','Lemon · տուփ 24',2256),('3069','Moroccan Mint · 1 հատ',94),('3070','Moroccan Mint · տուփ 24',2256)]
for k,_,p in TE: PRICE[k]=(p,'հատ')
card('coffee','Zenoffé լուծվող թեյ','Zenoffé Instant Tea','cap',FL['rasp'],[(k,l) for k,l,_ in TE],'Լուծվող թեյ փաթեթիկներով՝ ազնվամորի և սև հաղարջ, դեղձ, կիտրոն, մարոկյան անանուխ։ '+ZD2,['Գրասենյակներ, վենդինգ','Սառը թեյեր'],['fruit'],'Zenoffé')
DR=[('3076','Brazil · տուփ 10',2190),('3075','Brazil · 1 հատ',219),('3074','Honduras · տուփ 10',2340),('3073','Honduras · 1 հատ',234),('3072','Peru · տուփ 10',2500),('3071','Peru · 1 հատ',250)]
for k,_,p in DR: PRICE[k]=(p,'հատ')
card('coffee','Zenoffé դրիփ սուրճ','Zenoffé Drip Coffee','cap','#8a4f22',[(k,l) for k,l,_ in DR],'Դրիփ-փաթեթներ մեկ ծագման սուրճով՝ Brazil, Honduras, Peru։ Բավական է եփել տաք ջրով անմիջապես բաժակում։ '+ZD,['Հյուրանոցներ և գրասենյակներ','Take-away սուրճ'],['latte'],'Zenoffé')
card('coffee','Հատիկավոր սուրճ De Rocchis','De Rocchis Beans','bean',FL['coffee'],[('3026','Կրեմոսո 1 կգ'),('3027','Էլիտ 1 կգ'),('3028','Պրեստիժ 1 կգ')],'Իտալական հատիկավոր սուրճ սրճարանների համար։',['Էսպրեսսո, կապուչինո, լատտե'],['latte'])
card('coffee','Հատիկավոր սուրճ','Coffee Beans','bean','#5a3424',[('3013','Espresso Casa 0.5 կգ'),('3014','Intermezzo 0.5 կգ'),('3015','Selezione Crema 1 կգ'),('3016','Extra Mild 1 կգ'),('3017','Extra Strong 1 կգ'),('3001','Highland Nature 1 կգ')],'Հատիկավոր սուրճի տարբեր խառնուրդներ՝ մեղմից մինչև ուժեղ։',['Էսպրեսսո և սուրճի ըմպելիքներ'],['latte'])
card('coffee','Աղացած սուրճ','Ground Coffee','bean','#6b3e26',[('3008','Massimo 200 գ'),('3009','Le Origini Costa Rica 250 գ'),('3010','Le Origini Brazil 250 գ'),('3011','Le Origini Peru 250 գ'),('3012','Intermezzo 250 գ')],'Աղացած սուրճ, այդ թվում մեկ ծագման Le Origini շարքը։',['Ֆիլտր, մոկա, ջեզվե'],['latte'])
card('coffee','Կապսուլներ Nespresso','Nespresso Capsules','cap','#c47a2c',[('3002','Classico'),('3003','100% Arabica'),('3004','Intenso'),('3005','Ristretto'),('3006','Peru'),('3007','Brasile'),('3029','De Rocchis Intenso'),('3030','De Rocchis Elite'),('3031','De Rocchis Cremoso'),('3037','De Rocchis Decaf')],'Nespresso համատեղելի կապսուլներ, 10 հատ տուփում։',['Գրասենյակներ, հյուրանոցներ, տուն'],['latte'])
card('coffee','Կապսուլներ Dolce Gusto','Dolce Gusto Capsules','cap','#b3262e',[('3032','Կապուչինո'),('3033','Տաք շոկոլադ'),('3034','Կրեմոսո'),('3035','Ինտենսո'),('3036','Էլիտ')],'Dolce Gusto համատեղելի կապսուլներ De Rocchis, 16 հատ տուփում։',['Գրասենյակներ, հյուրանոցներ, տուն'],['latte'])
card('coffee','Լուծվող սուրճ','Instant Coffee','cap','#8a4f22',[('3022','Pronto 100 գ'),('3023','Փաթեթներ 1.6 գ'),('3024','Առանց կոֆեինի 1.6 գ'),('3025','Ֆիկա 3-ը 1-ում 22 գ')],'Լուծվող սուրճ տարբեր փաթեթավորմամբ։',['Գրասենյակներ, վենդինգ, միջոցառումներ'],['latte'])
card('coffee','Տաք շոկոլադ Hot Ciok','Hot Chocolate','cap',FL['choc'],[('3019','Classic 25 գ'),('3020','Classic 1 կգ'),('3018','Fondente 23 գ'),('3021','Fondente 1 կգ')],'Խիտ իտալական տաք շոկոլադ՝ դասական և մուգ։',['Տաք շոկոլադ','Մոկա և միլքշեյքեր'],['choc'])

card('pack','Բաժակ պլաստիկ օվալ','Plastic Cup','cup','#ffffff',[('6003','350 մլ'),('6004','500 մլ')],'Թափանցիկ բաժակ սառը ըմպելիքների համար։',['Բաբլ թի, լիմոնադներ, սմուզիներ'],[])
card('pack','Կափարիչ','Lid','cup','#dfeffc',[('6005','Սֆերա'),('6006','Տափակ, խաչաձև անցքով')],'Կափարիչներ օվալ բաժակների համար։',['Բաբլ թի և սառը ըմպելիքներ'],[])
card('pack','Ձողիկ բոբա','Boba Straw','tool','#ff3d6e',[('6001','հատ')],'Լայն ձողիկ տապիոկայի և ջուս բոլսի համար։',['Բաբլ թի'],[])
card('pack','Ձողիկ ֆրեշ','Straw','tool','#4b5bd6',[('6002','հատ')],'Ստանդարտ ձողիկ հյութերի և լիմոնադների համար։',['Ֆրեշ, լիմոնադներ'],[])
card('pack','Ցանց-գդալիկ բոբա','Boba Strainer','tool','#9aa0a6',[('7002','հատ')],'Ցանցավոր գդալ տապիոկան ջրից հանելու համար։',['Տապիոկայի եփում'],['tap'])
card('pack','Ձեռնոց սինթետիկ սև','Gloves','tool','#2b2b2b',[('6007','M, 100 հատ'),('6008','S, 100 հատ')],'Միանգամյա ձեռնոցներ բարի համար։',['Սննդի պատրաստում'],[])
card('pack','Բոբա Մոբա','Boba Moba','cup','#ffc83d',[('6011','Բաժակ'),('6009','Տոպրակ'),('6010','Տուփ')],'Բոբա Մոբա բրենդային տարաներ և պատրաստի փաթեթ։',['Մատուցում և վերցնել տանելու համար'],[])
card('pack','Գազավորված ջուր','Sparkling Water','carton','#bfe6f5',[('7001','0.5 լ')],'Գազավորված ջուր լիմոնադների համար։',['Լիմոնադներ և մոխիտոներ'],['lemo'])

def price_of(code):
    if code not in PRICE: return None,''
    p,u=PRICE[code]
    if u=='գ': return int(round(p*1000)),'կգ'
    return int(round(p)),u

# ---- CATALOG sheet overrides (catalog_sheet.json = export of CATALOG!A2:L, one list per row) ----
CATK={'Տապիոկա և բոբա':'boba','Կաթնային թեյեր և կրեմեռներ':'milk','Օշարակներ և կոնցենտրատներ':'syrup','Թեյ և մաչա':'tea','Սուրճ և տաք շոկոլադ':'coffee','Տարաներ և պարագաներ':'pack'}
KIND={'boba':'pearl','milk':'bag','syrup':'bottle','tea':'leaf','coffee':'bean','pack':'cup'}
def num(x):
    try: return float(str(x).replace(' ','').replace(',','.'))
    except: return 0
SHEET={}
if os.path.exists('catalog_sheet.json'):
    for r in json.load(open('catalog_sheet.json')):
        r=(list(r)+['']*12)[:12]
        if r[0]: SHEET[str(r[0]).strip()]=r
known={v['code'] for g in G for v in g['v']}
if SHEET:
    for g in G:
        for v in g['v']:
            r=SHEET.get(v['code'])
            if not r: continue
            if r[3]: v['l']=r[3]
            pe,unit,pm=num(r[4]),str(r[5]).strip().lower(),num(r[11])
            if pm>0: PRICE[v['code']]=(pm,'100 գ' if '100 գ' in str(r[10]) else ('կգ' if unit=='կգ' else 'հատ'))
            elif pe>0: PRICE[v['code']]=(pe,'գ' if unit=='գրամ' else ('կգ' if unit=='կգ' else 'հատ'))
            else: PRICE.pop(v['code'],None)
            v['hide']=str(r[9]).strip()=='Ոչ'
            if r[8]: v['img']=r[8]
        r0=next((SHEET[v['code']] for v in g['v'] if v['code'] in SHEET),None)
        if r0:
            if r0[2]: g['n']=r0[2]
            if r0[1] in CATK: g['c']=CATK[r0[1]]
            if r0[6]: g['d']=r0[6]
            if r0[7]: g['u']=[x.strip() for x in str(r0[7]).split(';') if x.strip()]
            if r0[8]: g['img']=r0[8]
    # new codes added in the sheet -> new cards grouped by card name
    newc={}
    for code,r in SHEET.items():
        if code in known: continue
        newc.setdefault((r[1],r[2]),[]).append(r)
    for (sec,name),rs in newc.items():
        c=CATK.get(sec,'pack')
        card(c,name,'',KIND[c],'#ffd600',[(r[0],r[3] or 'հատ') for r in rs],rs[0][6] or 'Մանրամասների համար գրեք մեզ։',[x.strip() for x in str(rs[0][7]).split(';') if x.strip()],[])
        for r in rs:
            pe,unit,pm=num(r[4]),str(r[5]).strip().lower(),num(r[11])
            p=pm or pe
            if p>0: PRICE[str(r[0])]=(p,'գ' if unit=='գրամ' else ('կգ' if unit=='կգ' else 'հատ'))
        G[-1]['v']=[dict(v,hide=str(r[9]).strip()=='Ոչ') for v,r in zip(G[-1]['v'],rs)]
for g in G: g['v']=[v for v in g['v'] if not v.get('hide')]
G[:]=[g for g in G if g['v']]

# recipe library: link to cards and export
import sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recipes import R as RX, GROUPS as RG
for key,r in RX.items():
    for code in r['p']:
        for g in G:
            if any(v['code']==code for v in g['v']) and key not in g['r']:
                g['r']=[key]+g['r']; break
for g in G: g['r']=g['r'][:5]
json.dump({'g':RG,'r':{k:{x:r[x] for x in ('n','g','v','i','s','k')} for k,r in RX.items()}},open('recipes.json','w'),ensure_ascii=False,separators=(',',':'))
PH={os.path.splitext(f)[0] for f in os.listdir('img/p')} if os.path.isdir('img/p') else set()
out=[]
for i,g in enumerate(G):
    g['id']='p%d'%i
    ph=[v['code'] for v in g['v'] if v['code'] in PH]
    if ph: g['ph']=ph[0]
    for v in g['v']:
        if v['code'] in PH: v['ph']=v['code']
    for v in g['v']:
        v['p'],v['u']=price_of(v['code'])
    out.append(g)
json.dump(out,open('catalog.json','w'),ensure_ascii=False,separators=(',',':'))

CATN={'boba':'Տապիոկա և բոբա','milk':'Կաթնային թեյեր և կրեմեռներ','syrup':'Օշարակներ և կոնցենտրատներ','tea':'Թեյ և մաչա','coffee':'Սուրճ և տաք շոկոլադ','pack':'Տարաներ և պարագաներ'}
rows=[['ՀԾ կոդ','Բաժին','Քարտի անվանում','Անգլերեն','Տարբերակ','Գին (֏) — PRICELIST-ից','Միավոր','Նկարագրություն','Կիրառություն (;)','Բաղադրատոմսեր','Նկարի ֆայլ (Drive)','Ծագում','Գույն','Պատկերի ձև','Ցուցադրել']]
for g in out:
    for v in g['v']:
        rows.append([v['code'],CATN[g['c']],g['n'],g['e'],v['l'],'', 'կգ' if PRICE.get(v['code'],(0,''))[1]=='գ' else '',g['d'],'; '.join(g['u']),', '.join(g['r']),'',g['o'],g['col'],g['k'],'Այո'])
json.dump(rows,open('sheet_rows.json','w'),ensure_ascii=False)
print(len(out),'cards',len(rows)-1,'rows',sum(1 for g in out for v in g['v'] if v['p']),'priced')

# ---- CATALOG_SETTINGS (catalog_settings.json = export of CATALOG_SETTINGS!A2:B) -> settings.json ----
if os.path.exists('catalog_settings.json'):
    S={str(a).strip():str(b).strip() for a,b,*_ in [list(r)+['',''] for r in json.load(open('catalog_settings.json'))]}
    import re
    def phone(x): return re.sub(r'\D','',x)
    out_s=dict(title=S.get('Վերնագիր',''),sub=S.get('Ենթավերնագիր',''),
        c1=S.get('Հիմնական գույն','#FFD600') if re.fullmatch(r'#[0-9A-Fa-f]{6}',S.get('Հիմնական գույն','')) else '#FFD600',
        c2=S.get('Երկրորդ գույն','#6E5F1B') if re.fullmatch(r'#[0-9A-Fa-f]{6}',S.get('Երկրորդ գույն','')) else '#6E5F1B',
        banner=S.get('Բանների տեքստ',''),channel=S.get('WhatsApp ալիք',''),
        ph1=phone(S.get('WhatsApp/Telegram/Viber 1','')),ph2=phone(S.get('WhatsApp/Telegram/Viber 2','')),
        insta=S.get('Instagram','').lstrip('@'),mail=S.get('Էլ. փոստ',''),addr=S.get('Հասցե',''),hours=S.get('Աշխատանքային ժամեր',''),
        order=[x.strip() for x in S.get('Կատեգորիաների հերթականություն','').split(';') if x.strip()],
        prices=S.get('Ցույց տալ գները','Այո')!='Ոչ',offer=S.get('Հատուկ առաջարկ',''))
    json.dump(out_s,open('settings.json','w'),ensure_ascii=False)
    print('settings ok')
