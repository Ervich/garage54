# Генератор index.html. Все данные сайта (услуги, цены, направления, подписи фото) — в блоке DATA ниже.
# Запуск из корня проекта: python3 tools/build.py   (нужен Pillow)
import html, os, re
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ===== DATA =====
# (id, название, описание, цена «от», фото, позиция кадра, ширина в колонках)
S=[('diag','Диагностика','Компьютерная и ручная проверка: ошибки, датчики, подвеска, тормоза.',1500,'service-diagnostics.jpg','50% 40%',2),
('engine','Ремонт двигателя','Устранение течей, замена ГРМ, капитальный ремонт.',4000,'service-engine.jpg','50% 55%',1),
('chassis','Ходовая часть','Рычаги, ШРУСы, ступицы, рулевые тяги, развал-схождение.',1200,'service-chassis.jpg','45% 60%',1),
('elec','Автоэлектрика','Поиск неисправностей проводки, генератор, стартер, свет.',1500,'service-electrics.jpg','50% 50%',1),
('oil','Масло и жидкости','Замена масла, фильтров, антифриза, тормозной жидкости.',900,'service-oil.jpg','40% 50%',1),
('brakes','Колодки и диски','Замена колодок и дисков, прокачка, проверка суппортов.',1400,'service-brakes.jpg','50% 45%',2),
('to','Техобслуживание','Плановое ТО по регламенту производителя с чек-листом.',2500,'service-maintenance.jpg','50% 55%',2),
('susp','Ремонт подвески','Амортизаторы, пружины, сайлентблоки, стойки стабилизатора.',1800,'service-suspension.jpg','50% 55%',2)]
P=[('Диагностика',[('Компьютерная диагностика',1500),('Диагностика подвески',900),('Диагностика тормозов',700),('Проверка перед покупкой',3500)]),
('Двигатель',[('Замена ремня ГРМ',6000),('Замена прокладки ГБЦ',12000),('Замена свечей зажигания',1200),('Устранение течи масла',3000)]),
('Ходовая часть',[('Замена рычага',1800),('Замена ступичного подшипника',2200),('Замена ШРУСа',2000),('Развал-схождение',2500)]),
('Тормозная система',[('Замена колодок (ось)',1400),('Замена дисков (ось)',2200),('Замена тормозной жидкости',1500),('Прокачка тормозов',1000)]),
('Автоэлектрика',[('Поиск неисправности',1500),('Замена генератора',2500),('Замена стартера',2500),('Установка доп. оборудования',2000)]),
('Техническое обслуживание',[('Замена масла и фильтра',900),('ТО по регламенту',2500),('Замена салонного фильтра',500),('Сезонная проверка',1800)])]
# направления специализации (вместо вымышленных сотрудников): (название, описание, фото, позиция)
D=[('Диагностика и двигатель','Компьютерная диагностика, поиск причин неисправностей, ремонт и обслуживание двигателя.','service-engine.jpg','50% 45%'),
('Ходовая часть и подвеска','Рычаги, амортизаторы, ступицы, рулевое управление и развал-схождение.','service-chassis.jpg','45% 60%'),
('Автоэлектрика','Проводка, генератор, стартер, освещение и электронные системы автомобиля.','service-electrics.jpg','50% 50%')]
# галерея: (подпись, фото, класс сетки, позиция)
G=[('Кузовной ремонт: до и после','work-engine.jpg','p1','50% 50%'),('Подготовка автомобиля','work-suspension.jpg','p2','50% 50%'),('Здание автосервиса','work-diagnostics.jpg','p3','50% 50%'),('Рабочая команда','work-brakes.jpg','p4','50% 30%'),
('Тормозная система','service-brakes.jpg','p5','50% 45%'),('Подъёмники','service-suspension.jpg','p6','50% 55%'),('Замена масла','service-oil.jpg','p7','40% 50%'),('Диагностика','service-diagnostics.jpg','p8','50% 40%')]
# мастерская: (название, подпись, фото, класс, позиция)
W=[('Подъёмники','Профессиональные подъёмники для работы с легковыми автомобилями','work-inspection.jpg','w1','50% 50%'),('Рабочие посты','Просторные посты с хорошим освещением','shop-lifts.jpg','w2','50% 45%'),
('Диагностика','Диагностическое оборудование: проверка электроники и систем двигателя','service-diagnostics.jpg','w3','50% 40%'),('Инструмент','Инструмент всегда под рукой','shop-tools.jpg','w4','50% 25%'),('Зона ожидания','Комфортное место, пока автомобиль в работе','shop-reception.jpg','w5','50% 62%')]
# ===== /DATA =====
e=html.escape
rub=lambda n:f'{n:,}'.replace(',','\u00a0')+'\u00a0₽'
def img(f,alt,pos='50% 50%',lazy=True):
    w,h=Image.open(f'{ROOT}/assets/images/{f}').size
    return f'<img src="assets/images/{f}" alt="{e(alt)}" width="{w}" height="{h}" style="object-position:{pos}"{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}>'
def ic(body):return f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
IC=dict(calendar='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
search='<circle cx="11" cy="11" r="7"/><path d="m21 21-4.300-4.300"/>',
doc='<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="m9 15 2 2 4-4"/>',
car='<path d="M4 15l1.600-4.800A2 2 0 0 1 7.500 8.800h9a2 2 0 0 1 1.900 1.400L20 15"/><rect x="3" y="15" width="18" height="4" rx="1.500"/><path d="M7 19v2M17 19v2"/>',
wrench='<path d="M14.700 6.300a1 1 0 0 0 0 1.400l1.600 1.600a1 1 0 0 0 1.400 0l3.770-3.770a6 6 0 0 1-7.940 7.940l-6.910 6.910a2.120 2.120 0 0 1-3-3l6.910-6.910a6 6 0 0 1 7.940-7.940l-3.760 3.760z"/>',
tag='<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.500" cy="8.500" r="1.200"/>',
chip='<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
shield='<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>',
check='<circle cx="12" cy="12" r="9"/><path d="m8 12.500 2.700 2.700L16 9.500"/>',
phone='<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
pin='<path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.500"/>',
clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
prev='<path d="m15 5-7 7 7 7"/>',next='<path d="m9 5 7 7-7 7"/>')
svc=''.join(f'''<article class="sv s{s[6]}" id="s-{s[0]}"><div class="sv-img">{img(s[4],s[1],s[5])}</div><div class="sv-b"><h3>{s[1]}</h3><p>{s[2]}</p><div class="sv-f"><span class="price"><small>от</small> {rub(s[3])}</span><a class="link" href="#contacts" data-book="{s[1]}">Записаться</a></div></div></article>''' for s in S)
chips=''.join(f'<a href="#s-{s[0]}">{s[1]}</a>' for s in S)
pr=''.join(f'<div class="pc"><h3>{c}</h3>'+''.join(f'<div class="pr"><span>{n}</span><i></i><b><s>от</s> {rub(v)}</b></div>' for n,v in rows)+'</div>' for c,rows in P)
gal=''.join(f'<button class="g {g[2]}" type="button" data-src="assets/images/{g[1]}" data-cap="{e(g[0])}" aria-label="Открыть фото: {e(g[0])}">{img(g[1],g[0],g[3])}<span>{g[0]}</span></button>' for g in G)
ws=''.join(f'<figure class="wi {w[3]}">{img(w[2],w[0],w[4])}<figcaption><b>{w[0]}</b><small>{w[1]}</small></figcaption></figure>' for w in W)
dr=''.join(f'<article class="dc"><div class="dc-i">{img(d[2],d[0],d[3])}</div><div class="dc-b"><span class="tg">Направление</span><h3>{d[0]}</h3><p>{d[1]}</p></div></article>' for d in D)
opts='<option value="" disabled selected>Выберите услугу</option>'+''.join(f'<option>{s[1]}</option>' for s in S)+'<option>Другое / нужна диагностика</option>'
fsv=''.join(f'<li><a href="#s-{s[0]}">{s[1]}</a></li>' for s in S)
tpl=open(f'{ROOT}/tools/template.html',encoding='utf8').read()
rep=dict(SVC=svc,CHIPS=chips,PRICES=pr,GAL=gal,WS=ws,DIRS=dr,OPTS=opts,FOOTSVC=fsv,
 HERO=img('hero-workshop.jpg','Красные подъёмники и мастера в современном автосервисе','68% 50%',False).replace('<img ','<img fetchpriority="high" decoding="async" '),
 PVPHOTO=img('work-suspension.jpg','Автомобиль на обслуживании в тёмной мастерской','50% 50%'),
 CSS=open(f'{ROOT}/tools/style.css',encoding='utf8').read(),JS=open(f'{ROOT}/tools/main.js',encoding='utf8').read())
for k,v in rep.items():tpl=tpl.replace('{{'+k+'}}',v)
tpl=re.sub(r'\{\{IC_(\w+)\}\}',lambda m:ic(IC[m.group(1)]),tpl)
assert '{{' not in tpl,re.findall(r'\{\{[^}]*\}\}',tpl)
open(f'{ROOT}/index.html','w',encoding='utf8').write(tpl);print('ok',len(tpl))
