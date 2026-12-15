import os, sys, shutil
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
P = "https://commagic.ai/images/"
YEAR = "2026"
ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")
import re as _re
def ic(name):
    svg = open(os.path.join(ICON_DIR, name + ".svg")).read()
    svg = _re.sub(r"<!--.*?-->", "", svg, flags=_re.S).strip()
    svg = _re.sub(r'\sclass="[^"]*"', "", svg)
    svg = svg.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1)
    svg = _re.sub(r'width="24"\s+height="24"', 'width="26" height="26"', svg)
    return svg

BEN_PH = {
 "Дешевле, чем сейчас на рынке":("a6","Стеллажи склада с товарами"),
 "Нет выгоды, нет покупки":("f8","Калькулятор и расчёты на бумаге"),
 "Видна полная стоимость":("f3","Контейнеровоз в море"),
 "Вся сделка в одном окне":("m1","Рабочий стол с ноутбуком"),
 "Решения за вами":("f7","Весы на рабочем столе"),
 "Ваши данные закрыты":("enterprise","Серверная комната"),
 "Брак остаётся на заводе":("chain","Стальные трубы на складе"),
 "Лёгкий старт":("pilot","Рукопожатие за столом переговоров"),
 "Цена ниже, чем сейчас":("chain","Стальные трубы на складе"),
 "Меньше времени снабженца":("m1","Рабочий стол с ноутбуком"),
 "Удобная оплата":("f8","Калькулятор и расчёты на бумаге"),
 "Качество под контролем":("m7","Строитель в каске и жилете на объекте"),
 "Конфиденциальность":("enterprise","Серверная комната"),
 "Одна лента до приёмки":("f1","Погрузчик на складе с пиломатериалами"),
 "Меньше лишних платежей":("f8","Калькулятор и расчёты на бумаге"),
 "Платите по договору":("f7","Весы на рабочем столе"),
 "Дешевле переводы заводу":("m2","Контейнерный порт сверху"),
 "Карты с правилами":("m1","Рабочий стол с ноутбуком"),
 "Оплата за сделанное":("m4","Инженеры на стройплощадке"),
 "Материал вовремя":("f1","Погрузчик на складе с пиломатериалами"),
 "Ошибки видны раньше":("m7","Прораб проверяет квартиру"),
 "Меньше ручной работы":("a3","Специалист работает за ноутбуком"),
 "Цена завода на этапе проекта":("a1","Команда обсуждает чертежи"),
 "Ремонт без переделок":("m6","Гостиная после ремонта"),
 "Квартира под ключ одной корзиной":("a4","Семья в новой квартире"),
 "Ипотека без сорванных сделок":("f6","Пара с ключами от дома"),
 "Ни одно обращение не теряется":("team","Команда за ноутбуками"),
 "Больше выручки и прибыли":("m3","Менеджер у экранов с данными"),
 "Доход после сдачи дома":("m5","Передача ключей от квартиры"),
 "Платите за результат":("pilot","Рукопожатие за столом переговоров"),
}

def ben_img(t):
    ph, alt = BEN_PH[t]
    return f'<div class="ben-ph"><img src="{P}{ph}.jpg" alt="{alt}" loading="lazy"></div>'

def benefits(items, cols=4):
    return f'<div class="ben ph c{cols}">' + "".join(f'<div class="card">{ben_img(t)}<div class="ben-tx"><h3>{t}</h3><p>{d}</p></div></div>' for i,t,d in items) + '</div>'

def ben_section(items, h="Что вы получаете", cols=3, white=False):
    return f'<section class="tight{" white" if white else ""}"><div class="wrap"><p class="eyebrow">Выгода для клиента</p><h2 style="margin-bottom:28px">{h}</h2>{benefits(items, cols)}</div></section>'

LOGO = '<img src="img/logo.png" alt="" width="58" height="45"><span class="wm">MAGIC <em>AI</em></span>'

NAV = [("procurement.html","Закупки"),("finance.html","Финансы"),("construction.html","Стройка"),
       ("ecosystem.html","Маркетплейсы и ремонт"),("custom.html","Продажи квартир"),("solutions.html","Для кого"),
       ("partners.html","Партнёрам"),("team.html","О компании")]

def head(title, desc, active):
    nav = "".join(f'<a href="{h}"{" class=on" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="stylesheet" href="style.css"></head><body>
<header class="hdr"><div class="wrap">
<a class="logo" href="index.html" aria-label="Magic AI, на главную">{LOGO}</a>
<nav class="nav" id="nav">{nav}</nav>
<button class="burger" aria-label="Меню" onclick="document.getElementById('nav').classList.toggle('open')">≡</button>
<a class="btn sm" href="pilot.html#join">Зарегистрироваться</a>
</div></header><main>'''

FOOT = f'''</main><footer><div class="wrap"><div class="cols">
<div><a class="logo" href="index.html" aria-label="Magic AI, на главную">{LOGO}</a>
<p style="margin-top:16px;max-width:330px">Платформа для закупок, финансов, стройки, продаж и сервиса. Работает на собственной ИИ-технологии. Начинаем со строительной отрасли Израиля.</p><p style="max-width:330px">MAGICAI LTD<br>ул. Дизенгофф 50, Тель-Авив, 6433222, Израиль</p></div>
<div><h4>Платформа</h4><a href="procurement.html">Закупки</a><a href="finance.html">Финансы и платежи</a><a href="construction.html">Стройка и процессы</a><a href="ecosystem.html">Маркетплейсы и ремонт</a><a href="integrations.html">Интеграции</a></div>
<div><h4>Для кого</h4><a href="solutions.html#dev">Застройщикам</a><a href="solutions.html#contr">Подрядчикам</a><a href="solutions.html#reno">Ремонт и отделка</a><a href="solutions.html#arch">Архитекторам</a><a href="solutions.html#hosp">Компаниям</a><a href="custom.html">Продажи квартир</a></div>
<div><h4>Компания</h4><a href="team.html">О компании</a><a href="partners.html">Партнёрам</a><a href="pilot.html">Программа пилота</a><a href="pilot.html#faq">Вопросы и ответы</a><a href="pilot.html#join">Связаться</a></div>
</div><div class="legal">Экраны продукта на сайте показаны на тестовых данных с меткой EXAMPLE. Компании, заводы и суммы на них вымышлены. Решения о платежах, финансировании и ипотеке принимают клиент и банк.<br>© {YEAR} MAGICAI LTD. Magic AI</div>
</div></footer>
<script>
document.querySelectorAll('[data-tabs]').forEach(g=>{{const b=g.querySelectorAll('.tab'),p=g.querySelectorAll('.demo-panel');b.forEach((x,i)=>x.onclick=()=>{{b.forEach(y=>y.classList.remove('on'));p.forEach(y=>y.classList.remove('on'));x.classList.add('on');p[i].classList.add('on')}})}});
document.querySelectorAll('[data-car]').forEach(c=>{{const sl=c.querySelectorAll('.hc-slide'),d=c.querySelectorAll('.hc-dots span');let i=0,t;const go=()=>{{sl[i].classList.remove('on');d[i].classList.remove('on');i=(i+1)%sl.length;sl[i].classList.add('on');d[i].classList.add('on')}};const run=()=>{{clearInterval(t);t=setInterval(()=>{{if(!document.hidden)go()}},2000)}};c.onclick=()=>{{go();run()}};run()}});
</script></body></html>'''

def page(fn, title, desc, active, body):
    with open(os.path.join(OUT, fn), "w") as f:
        f.write(head(title, desc, active) + body + FOOT)

def st(s):
    return ""

def fig(img, alt, cap="Иллюстрация на тестовых данных"):
    return f'<figure class="figure" style="margin:0"><img src="img/{img}.jpg" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

def photo(ph, alt):
    return f'<div class="photo"><img src="{P}{ph}.jpg" alt="{alt}" loading="lazy"></div>'

def sec_head(no, h, lead=""):
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="sec-head"><div class="sec-no">{no}</div><div><h2>{h}</h2>{l}</div></div>'

def dash(items):
    return '<ul class="dash">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def split(a, b, rev=False, top=False):
    c = "split" + (" rev" if rev else "") + (" top" if top else "")
    return f'<div class="{c}"><div>{a}</div><div>{b}</div></div>'

def phead(crumb, h, lead, status=None, aside=None):
    s = ""
    inner = f'<h1>{h}</h1><p class="lead">{lead}</p>{s}'
    body = split(inner, aside) if aside else inner
    return f'<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">Главная</a> / {crumb}</div>{body}</div></section>'

def closing(h="Проверьте платформу на своих закупках", p="Пилот идёт на одной категории материалов или одном модуле, на ваших проектах и ваших ценах. Результат считаем на ваших данных.", b2=("Вопросы и ответы","pilot.html#faq")):
    return f'<section class="closing"><div class="wrap"><h2>{h}</h2><p>{p}</p><div class="row-btns"><a class="btn" href="pilot.html#join">Зарегистрироваться</a><a class="link-light" href="{b2[1]}">{b2[0]} →</a></div></div></section>'

# ---------- shared blocks ----------
POOL = '''<div class="pool">
<div class="col"><div class="item users"><small>Все пользователи платформы</small><span>Застройщики</span><span>Подрядчики</span><span>Ремонт и отделка</span><span>Импортёры</span><span>Проектные менеджеры</span><span>Архитекторы и дизайнеры</span><span>Производства</span><span>Покупатели квартир</span><span>Гостиницы</span></div></div>
<div class="join"></div>
<div class="batch"><b>Общий заказ</b><span>Сотни заявок на один товар. Magic AI собирает совместимые заявки сотен компаний в одну партию и проводит тендер среди тысяч заводов со всего мира.</span></div>
<div class="join"></div>
<div class="col out">
<div class="item">Завод назначает платформе цену за весь объём партии</div>
<div class="item">Каждый участник заключает с заводом договор по своей цене. Цена зависит от объёма покупки и срочности доставки</div>
<div class="item">Гибкие условия логистики и оплаты</div>
<div class="item">Хранение и обслуживание в Израиле по гарантированной минимальной стоимости: на хранении и доставке Magic AI ничего не зарабатывает</div>
</div></div>'''

RULES3 = '''<div class="rules">
<div><span class="n">01</span><h3>Цена ниже за счёт объёма</h3><p>Новая цена стоит рядом с той, по которой вы покупаете сейчас. Она зависит от объёма заказа.</p></div>
<div><span class="n">02</span><h3>Сравнение по полной стоимости</h3><p>Цена завода, перевозка, страхование, пошлина, налоги, надзор и порт. За счёт объёма ниже и эти расходы, а также хранение и логистика внутри страны.</p></div>
<div><span class="n">03</span><h3>Нет выгоды, нет покупки</h3><p>Если общий заказ не дал цену ниже нынешней, позиция в закупку не идёт.</p></div>
</div>'''

STEPS = [("Регистрация","Бесплатно."),("Заявка","Через форму, файл Excel или каталог заводов."),("Артикулы","Magic AI приводит позиции к единым артикулам."),
         ("Тендер","Запросы уходят заводам в разных странах."),("Предложение","По каждой позиции три лучших завода."),("Договор","Клиент заключает его напрямую с заводом."),
         ("Финансирование","Решение принимает банк."),("Инспекция и доставка","Проверка партии на заводе, перевозка до порта и объекта."),("Приёмка","Документы и статус в кабинете клиента.")]
steps_html = '<div class="steps">' + "".join(f'<div><span class="n">{i+1:02d}</span><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(STEPS)) + '</div>'

PRINCIPLES = '''<div class="rules" style="margin-top:0">
<div><span class="n">01</span><h3>Решает человек</h3><p>ИИ находит, считает и предлагает. Оплату, отказ в оплате и выбор поставщика подтверждает сотрудник клиента. Каждое решение записывается в журнал.</p></div>
<div><span class="n">02</span><h3>Платите после получения заказа</h3><p>Участники пилота не вкладывают в закупку ни копейки: предоплату 20% Magic AI вносит за них, а за товар они платят после получения заказа. Рассрочку дают финансовые партнёры. Условия расчётов фиксируются в договоре.</p></div>
<div><span class="n">03</span><h3>Выгода считается один раз</h3><p>Модули видят весь путь денег, от цены завода до оплаты квартиры покупателем, поэтому одна и та же экономия не попадает в итог дважды.</p></div>
</div>'''

# status table: (group, [(status, name, page, short)])
MODS = [
 ("Закупки", [("p","Закупочная платформа Magic AI","procurement.html","Экономия более 10% от стоимости закупок, в зависимости от объёма. Если выгоды нет, позиция не покупается"),
              ("p","Каталог товаров заводов","procurement.html#catalog","Заказ без переписки с заводом, по цене общего заказа"),
              ("s","Кешбэк за объём","procurement.html#cashback","Чем больше закупаете через Magic, тем больше возврат")]),
 ("Продажи и сервис", [("p","28 функций продаж квартир","custom.html#sales","Ни одно обращение не теряется. Валовая прибыль от продажи квартир выше от 11%: больше сделок и сделки крупнее"),
              ("s","22 функции оптимизации продаж","custom.html#opt","Больше прибыли с каждой квартиры: цена и скидки по реальному спросу"),
              ("s","50 функций сервиса жильцов","custom.html#service","Доход от услуг для жильцов, а расходы на обслуживание дома ниже от 8%")]),
 ("Финансы", [("s","Банковская и платёжная система","finance.html#bank","Переводы заводу быстрее и дешевле обычного банковского перевода"),
              ("s","Проверка платежей до отправки","finance.html","Лишние, двойные и ошибочные платежи останавливаются до оплаты. Экономия около 7% расходов, на цену которых система влияет напрямую"),
              ("s","Интеграции с системами клиента","integrations.html","Ничего не нужно менять: заказ и счёт сами попадают в учёт")]),
 ("Стройка и процессы", [("s","Наблюдение за стройкой","construction.html#monitor","Подрядчику платите только за подтверждённый объём. Экономия от 1,5% стоимости стройки"),
              ("s","Планирование закупок","construction.html#plan","Список материалов из проекта и стройки уходит в тендер заранее, с расписанием поставок"),
              ("s","Стройка из модели проекта (BIM)","construction.html#bim","Одна спецификация для всех участников, позиции проекта по цене общего заказа"),
              ("s","Центр контроля","construction.html#anomaly","Ошибки на стыках модулей видны до того, как они стоят денег. Потери материалов ниже, экономия от 1% их стоимости"),
              ("s","Автоматизация процессов офиса","construction.html#auto","Меньше ручной работы: экономия от 15% фонда оплаты труда офиса и продаж")]),
 ("Маркетплейсы и ремонт", [("s","Модули для специалистов","ecosystem.html#pro","Цена завода и срок поставки видны уже на этапе проекта"),
              ("s","Управление ремонтом","ecosystem.html#reno","Смета по ценам общего заказа и меньше переделок"),
              ("s","B2C Homeservice","ecosystem.html#services","Ремонт и услуги для дома от исполнителей с рейтингом, по лучшей цене конкурса"),
              ("s","B2B-маркетплейс","ecosystem.html#goods","Компании покупают через групповую закупку и тендер среди заводов, экономия от 10% закупок"),
              ("s","B2C Marketplace","ecosystem.html#b2c","Кухня, сантехника, плитка, мебель и техника для квартиры: цена ниже от 30%"),
              ("s","Ипотека и оценка","ecosystem.html#mortgage","Банки соревнуются за покупателя, меньше сорванных сделок")]),
]
def status_table(only=None):
    rows = []
    for g, items in MODS:
        if only and g not in only: continue
        rows.append(f'<tr class="grp"><td colspan="2">{g}</td></tr>')
        for s,n,h,t in items:
            rows.append(f'<tr><td><a href="{h}">{n}</a></td><td>{t}</td></tr>')
    return '<div class="tbl-wrap"><table class="tbl"><tr><th>Модуль</th><th>Что вы получаете</th></tr>' + "".join(rows) + '</table></div>'

DEMO = [
 ("Заявка","s1-zayavka","Клиент вводит заявку","Позиции вручную или из Excel, дата поставки на объект и цена, по которой клиент покупает сейчас. Magic AI приводит строки к артикулам и спрашивает, если что-то неясно."),
 ("Тендер","s2-tender","Тендер идёт","Видно, сколько заводов участвует, на каком раунде каждая позиция и насколько общий заказ больше собственного объёма клиента."),
 ("Предложение","s3-predlozhenie","Три лучших завода","Полная стоимость с разбивкой по статьям, срок, история надёжности завода и разница с нынешней ценой клиента."),
 ("Сделка","s4-sdelka","После выбора завода","Предложения банков по финансированию, статус аккредитива, шаги от договора до доставки и все документы в одной ленте."),
]
def demo_html(items=DEMO):
    tabs = "".join(f'<button class="tab{" on" if i==0 else ""}">{t}</button>' for i,(t,*_) in enumerate(items))
    pan = "".join(f'<div class="demo-panel split{" on" if i==0 else ""}"><div><h3>{h}</h3><p class="muted">{d}</p></div><div>{fig(img,h)}</div></div>' for i,(t,img,h,d) in enumerate(items))
    return f'<div data-tabs><div class="tabs">{tabs}</div>{pan}</div>'

CLIENT_BEN = [("badge-percent","Дешевле, чем сейчас на рынке","Групповая закупка и тендер среди заводов значительно снижают цену закупки."),
 ("ban","Нет выгоды, нет покупки","Если общий заказ не дал цену ниже вашей нынешней, позиция в закупку не идёт. Вы ничем не рискуете."),
 ("scale","Видна полная стоимость","Завод, перевозка, страхование, пошлина, налоги и порт. Сравниваете то, что реально заплатите на объекте."),
 ("layout-panel-top","Вся сделка в одном окне","Заявка, тендер, договор, финансирование, доставка и документы в одной ленте, без переписки и звонков."),
 ("user-check","Решения за вами","Каждую оплату и выбор завода подтверждает ваш сотрудник."),
 ("eye-off","Ваши данные закрыты","Другие участники общего заказа не видят вашего имени, объёмов и цен. Договор и документы у вас свои."),
 ("package-check","Брак остаётся на заводе","Партию проверяют на заводе до отгрузки. Нашли брак, товар не отправляют."),
 ("rocket","Лёгкий старт","Регистрация бесплатна. Начать можно с пилота на одной категории закупок.")]

TEAM = [("ИР","Илья Розенфельд","Ilya Rosenfeld","Генеральный директор",""),
        ("ОЛ","Олег Лебедев","Oleg Lebedev","Стратегический советник по маркетингу","Chief Marketing Officer"),
        ("ВХ","Владислав Хмельницкий","Vladislav Khmelnitskiy","Вице-президент по продажам","Director Business Development"),
        ("ИБ","Илана Бистрицки","Ilana Bistritsky","Бизнес-архитектор и консультант по трансформации","Business Architect & Transformation Consultant"),
        ("ТГ","Таль Готтесман","Tal Gottesman, Adv.","Юридический советник, LL.M., Тель-Авивский университет","Master of Laws (LL.M.), Tel Aviv University")]
def team_grid():
    return '<div class="team">' + "".join(f'<div class="person"><div class="ava" aria-hidden="true">{i}</div><h3>{n}</h3><p class="role">{r}</p></div>' for i,n,l,r,re_ in TEAM) + '</div>'

# ---------- index ----------
SEGS = [("solutions.html#dev","Застройщикам","Ниже расходы на материалы и больше выручки от продаж. Покупатель квартиры остаётся вашим клиентом и после сдачи дома."),
        ("solutions.html#contr","Подрядчикам","Экономия более 10% на закупках, в зависимости от объёма. Материал приезжает к тому этапу, на котором он нужен."),
        ("solutions.html#reno","Ремонту и отделке","Повторяющиеся комплекты по цене общего заказа. Смета и заказ в одном месте, меньше переделок и простоев."),
        ("solutions.html#arch","Архитекторам и дизайнерам","Проектируете с ценой и сроком завода, а не магазина. Новые заказчики через маркетплейс."),
        ("solutions.html#hosp","Компаниям","Мебель, текстиль и расходные материалы напрямую у заводов: экономия от 10% на закупках вне стройки."),
        ("solutions.html#buyers","Покупателям квартир","Кухня, сантехника и плитка по цене общего заказа одной корзиной через застройщика.")]
rows_html = '<div class="rows">' + "".join(f'<a href="{h}"><h3>{t}</h3><p>{d}</p><span class="arr">→</span></a>' for h,t,d in SEGS) + '</div>'

HV_STEPS = [("radar","ИИ нашёл заводы","Производители под вашу заявку","done"),
    ("package-check","Объём объединён","Общий заказ с другими компаниями","done"),
    ("scale","Сравнение по полной стоимости","Завод, перевозка, страхование и пошлины до вашего объекта","done"),
    ("user-check","Решение за вами","Выберите предложение или откажитесь, если выгоды нет","now")]
HERO_CAR = [("a3","Застройщики","Руководитель компании-застройщика за ноутбуком"),
    ("m7","Подрядчики","Строитель в каске и жилете на объекте"),
    ("kitchen","Ремонт и отделка","Кухня после ремонта"),
    ("a1","Архитекторы и дизайнеры","Архитекторы обсуждают чертежи"),
    ("m2","Импортёры","Контейнерный порт: импортные грузы на терминале"),
    ("a4","Покупатели квартир","Семья в новой квартире среди коробок"),
    ("m3","Проектные менеджеры","Проектный менеджер с планшетом у экранов с данными проекта"),
    ("f2","Заводы и бренды","Цех завода"),
    ("m5","Банки и ипотека","Передача ключей после сделки"),
    ("a5","Технологические партнёры","Офисная башня технологической компании")]
HERO_VIS = ('<div class="hero-car" data-car aria-roledescription="карусель" aria-label="Клиенты и партнёры Magic AI">'
    + "".join(f'<figure class="hc-slide{" on" if i==0 else ""}"><img src="{P}{ph}.jpg" alt="{alt}"{"" if i==0 else " loading=\"lazy\""}><figcaption>{t}</figcaption></figure>' for i,(ph,t,alt) in enumerate(HERO_CAR))
    + '<div class="hc-dots" aria-hidden="true">' + "".join(f'<span{" class=on" if i==0 else ""}></span>' for i in range(len(HERO_CAR))) + '</div></div>')

# ecosystem diagram
import math as _m
def _pt(r,a):
    return (320+r*_m.cos(_m.radians(a)), 320+r*_m.sin(_m.radians(a)))
def _arc(r,a1,a2,sweep):
    x1,y1=_pt(r,a1); x2,y2=_pt(r,a2)
    return f"M{x1:.1f},{y1:.1f} A{r},{r} 0 0 {sweep} {x2:.1f},{y2:.1f}"
ECO_OUT = [("Застройщики",0),("Подрядчики",0),("Заводы",1),("Ремонт и отделка",0),
           ("Покупатели квартир",0),("Компании",0),("Банки",1),("Архитекторы и дизайнеры",0)]
ECO_IN = [("package-check","B2B-|закупки"),("landmark","Финансовая|оптимизация"),("layout-panel-top","Операционная|система"),
          ("bot","ИИ-агенты"),("hard-hat","Контроль|стройки"),("wrench","B2C|Homeservice"),("store","B2C|Marketplace"),("house","Ипотека|и оценка")]
EV_BLOCK = '<div class="ev2"><div><h3>Платформа сокращает расходы</h3><ul class="dash"><li><b>Закупочная платформа:</b> групповая закупка и тендер среди заводов снижают цену закупки: экономия более 10% в зависимости от объёма</li><li><b>Каталог товаров заводов:</b> заказ по цене общего заказа без переписки с заводом</li><li><b>Кешбэк за объём:</b> чем больше закупаете через Magic, тем больше возврат</li><li><b>Финансовая оптимизация, 22 функции:</b> экономия около 7%</li><li><b>Банковская и платёжная система:</b> переводы заводу быстрее и дешевле обычного банковского перевода</li><li><b>Проверка платежей до отправки:</b> лишние, двойные и ошибочные платежи останавливаются до оплаты</li><li><b>Наблюдение за стройкой:</b> подрядчику платите только за подтверждённый объём</li><li><b>Стройка и закупка:</b> материал приезжает вовремя, без срочных докупок</li><li><b>Стройка из модели проекта (BIM):</b> позиции проекта по цене общего заказа</li><li><b>Центр контроля:</b> ошибки на стыках модулей видны до того, как они стоят денег</li><li><b>Автоматизация офиса и ИИ-агенты:</b> меньше ручной работы с заявками, счетами и документами</li><li><b>Модули для специалистов:</b> цена завода и срок поставки видны уже на этапе проекта</li><li><b>Управление ремонтом:</b> смета по ценам общего заказа и меньше переделок</li><li><b>B2B-маркетплейс:</b> компании покупают через групповую закупку и тендер среди заводов</li></ul></div><div><h3>Платформа увеличивает доходы</h3><ul class="dash"><li><b>28 функций продаж квартир:</b> ни одно обращение покупателя не теряется вечером, ночью и в выходные</li><li><b>50 функций сервиса жильцов:</b> доход от услуг для жильцов после сдачи дома</li><li><b>B2C Marketplace:</b> покупатели квартир заказывают кухню, сантехнику, плитку, мебель и технику</li><li><b>B2C Homeservice:</b> частные клиенты заказывают ремонт и услуги для дома</li><li><b>Ипотека и оценка:</b> банки соревнуются за покупателя, меньше сорванных сделок</li></ul></div></div>'

def eco_svg():
    o=['<svg class="eco-svg" viewBox="0 0 640 640" role="img" aria-labelledby="eco-t"><title id="eco-t">Схема экосистемы Magic AI: в центре платформа, вокруг восемь направлений, снаружи участники рынка</title><defs>']
    paths=[]
    for k,(t,sup) in enumerate(ECO_OUT):
        a=-90+45*k
        bottom=_m.sin(_m.radians(a))>0.01
        if bottom: d=_arc(267,a+22,a-22,0)
        else: d=_arc(255,a-22,a+22,1)
        o.append(f'<path id="eco-p{k}" d="{d}"/>')
    o.append('</defs>')
    o.append('<circle cx="320" cy="320" r="300" fill="#131E36"/>')
    o.append('<circle cx="320" cy="320" r="222" fill="#fff"/>')
    for k in range(8):
        a=-90+45*k+22.5; x1,y1=_pt(224,a); x2,y2=_pt(300,a)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#f3f1ec" stroke-opacity=".25" stroke-width="1.5"/>')
    for k,(t,sup) in enumerate(ECO_OUT):
        col="#EA732D" if sup else "#f3f1ec"
        o.append(f'<text class="eco-out" fill="{col}"><textPath href="#eco-p{k}" startOffset="50%" text-anchor="middle">{t}</textPath></text>')
    for k in range(8):
        a=-90+45*k+22.5; x1,y1=_pt(104,a); x2,y2=_pt(220,a)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#d8d3c9" stroke-width="1.5"/>')
    for k,(icn,t) in enumerate(ECO_IN):
        a=-90+45*k; x,y=_pt(163,a)
        lines=t.split("|")
        top=y-14-9*(len(lines)-1)
        svg=ic(icn).replace('width="26" height="26"',f'x="{x-12:.1f}" y="{top-14:.1f}" width="24" height="24"',1)
        o.append(f'<g class="eco-ic">{svg}</g>')
        for j,l in enumerate(lines):
            o.append(f'<text class="eco-in" x="{x:.1f}" y="{top+27+j*16:.1f}" text-anchor="middle">{l}</text>')
    o.append('<circle cx="320" cy="320" r="100" fill="#f3f1ec" stroke="#EA732D" stroke-width="4"/>')
    o.append('<image href="img/logo.png" x="284" y="262" width="72" height="56"/>')
    o.append('<text class="eco-wm" x="320" y="344" text-anchor="middle">MAGIC <tspan fill="#EA732D">AI</tspan></text>')
    o.append('<text class="eco-sub" x="320" y="364" text-anchor="middle">одна платформа</text>')
    o.append('</svg>')
    return "".join(o)

ECO_FLOW = [("Закупки B2B и B2C","Заказы компаний и частных покупателей собираются в крупные партии. ИИ проводит тендер среди заводов, закупка идёт напрямую у производителей и брендов на эксклюзивных условиях. Групповая закупка и тендер значительно снижают цену закупки: экономия более 10% в зависимости от объёма. Вы видите полную стоимость до объекта, а партию проверяют на заводе до отгрузки."),
 ("Финансовая оптимизация","22 функции финансовой оптимизации экономят около 7% расходов, на цену которых система влияет напрямую. Платежи проверяются до отправки, лишние и двойные оплаты останавливаются, переводы заводу быстрее и дешевле. Magic AI финансирует часть стоимости закупки, а рассрочку дают финансовые партнёры."),
 ("Операционная система и ИИ-агенты","Операционная система связывает все модули и сводит их данные, поэтому потери материалов на объекте ниже: экономия от 1% стоимости материалов. Центр контроля находит ошибки на стыках: подрядчику оплачено больше, чем построено, заказ ушёл по старой цене, материал приедет раньше, чем нужен. ИИ-агенты берут на себя заявки, счета, документы и согласования и экономят от 15% фонда оплаты труда офиса и продаж."),
 ("Проектирование, BIM и стройка","Платформа интегрируется с архитектурными программами, поэтому видно, на какую сумму подрядчик предлагает закупку. BIM работает вместе с контролем стройки: материал приезжает к нужному этапу, а подрядчику платят за подтверждённый объём. Контроль стройки экономит от 1,5% стоимости стройки. Логистика от завода до объекта идёт в той же ленте."),
 ("Продажи и сервис","28 функций роста продаж и доходов: ни одно обращение покупателя не теряется, а валовая прибыль от продажи квартир растёт от 11%: больше сделок и сделки крупнее. Покупатель обставляет квартиру через B2C Marketplace по цене от 30% ниже, заказывает ремонт и услуги через B2C Homeservice и оформляет ипотеку и оценку на той же платформе."),
 ("Интеграции","SAP, Oracle, Microsoft, бухгалтерские системы, израильские интеграторы и другие. Заказ и счёт сами попадают в учёт, менять системы не нужно.")]
ECO_SEGS = [("Застройщики","Ниже расходы на материалы и больше выручки от продаж"),
 ("Подрядчики","Заводская цена и материал точно к этапу работ"),
 ("Ремонт и отделка","Комплекты по цене общего заказа и меньше переделок"),
 ("Архитекторы и дизайнеры","Цена и срок завода уже на этапе проекта"),
 ("Компании","Мебель и расходные материалы через тендер среди заводов"),
 ("Покупатели квартир","Кухня, сантехника и плитка одной корзиной")]
PILOT_IC = ["package-check","landmark","credit-card","badge-percent"]
PILOT_LEAD = "Вы не вкладываете в закупку ни копейки: предоплату 20% Magic AI вносит за вас, а за товар вы платите после получения заказа."
PILOT_EXTRA = [("user-check","Условия первого партнёра","Первые участники получают условия, которые не повторятся для тех, кто придёт позже."),("pencil-ruler","Влияние на продукт","Ваши задачи и замечания определяют, какие функции появятся в платформе в первую очередь."),("rocket","Приоритет при подключении","Новые модули вы подключаете первыми, раньше остальных клиентов.")]
def ep_cards(items, light=False):
    return f'<ul class="ep-grid{" c3" if len(items)==3 else ""}">' + "".join(f'<li><span class="ep-ic">{ic(icn)}</span><span class="ep-n">{i+1:02d}</span><p>{t}</p>{f"<small>{d}</small>" if d else ""}</li>' for i,(icn,t,d) in enumerate(items)) + '</ul>'
PILOT_TERMS = ["Оплата после получения заказа","Предоплату 20% вносит за вас Magic&nbsp;AI","Рассрочка через финансовых партнёров","Первый год без абонентской платы"]
def eco_block():
    flow="".join(f'<li><span class="n">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(ECO_FLOW))
    segs="".join(f'<div><b>{t}</b><span>{d}</span></div>' for t,d in ECO_SEGS)
    return (f'<div class="eco-grid"><div class="eco-fig">{eco_svg()}<p class="eco-legend"><span class="lg-c"></span>Клиенты <span class="lg-s"></span>Заводы и банки</p></div>'
            f'<div><ol class="eco-flow">{flow}</ol><p class="eco-note">Все 107 функций экосистемы работают на одних данных. Выгода считается один раз, решения принимает человек, а ваши данные закрыты от других участников.</p></div></div>'
            f'<h3 class="eco-sh">Что получает каждый участник</h3><div class="eco-segs">{segs}</div>'
            f'<div class="eco-pilot"><div class="ep-head"><div><h3>Основные выгоды для участников пилота</h3><p class="ep-lead">{PILOT_LEAD}</p></div><div class="ep-act"><a class="btn" href="pilot.html#join">Зарегистрироваться</a><a class="link" href="pilot.html">Программа пилота</a></div></div>{ep_cards([(PILOT_IC[i],t,"") for i,t in enumerate(PILOT_TERMS)])}</div>')


DIR2 = [("более 10%","от стоимости закупок через платформу, в зависимости от объёма","Платформа закупок","procurement.html","Подробнее о закупках",
  ["Сотни заявок на один товар собираются в общий заказ","Тендер среди тысяч заводов со всего мира","Сравнение по полной стоимости до объекта: перевозка, пошлина, налоги, порт","У каждой компании свой договор с заводом и свои документы"]),
 ("около 7%","от расходов, на цену которых система влияет напрямую","Финансовые транзакции","finance.html","Подробнее о финансах",
  ["Каждый платёж проверяется до отправки: двойные платежи, ошибки, чужие реквизиты","Счёт подрядчика сверяется с договором и актом","Платёж заводу из той же системы быстрее и дешевле обычного перевода","Magic AI финансирует часть закупки, рассрочку дают финансовые партнёры"])]
ALSO = [("Стройка и BIM","construction.html#bim","building-2"),("Планирование закупок","construction.html#plan","calendar-clock"),("Центр контроля","construction.html#anomaly","radar"),("ИИ-агенты","construction.html#auto","bot"),
 ("Продажи квартир","custom.html#sales","key-round"),("B2C Marketplace","ecosystem.html#b2c","shopping-cart"),("B2C Homeservice","ecosystem.html#services","wrench"),("Ипотека и оценка","ecosystem.html#mortgage","landmark"),("Интеграции","integrations.html","plug")]
def dir2_html():
    cols="".join(f'<div><div class="fig">{f}</div><p class="base">{bs}</p><h3><span class="d-ic">{ic(icn)}</span>{h}</h3>{dash(items)}<p style="margin-top:20px"><a class="link" href="{href}">{lk}</a></p></div>' for (f,bs,h,href,lk,items),icn in zip(DIR2,["package-check","wallet"]))
    also="".join(f'<a href="{h}">{ic(i)}{t}</a>' for t,h,i in ALSO)
    return f'<div class="dir2">{cols}</div><div class="also"><b>Также в экосистеме</b>{also}</div>'
FIN_CARDS = [("receipt","Меньше лишних платежей","Двойные платежи, ошибки в сумме и подменённые реквизиты ловятся до отправки денег."),
 ("file-check","Платите по договору","Счёт подрядчика сверяется с договором, актом и индексом. Переплата видна до оплаты."),
 ("globe","Дешевле переводы заводу","Платёж заводу из той же системы, где сделан заказ, быстрее и дешевле обычного перевода."),
 ("credit-card","Карты с правилами","Прорабам и объектам карты с лимитами, которые работают только у разрешённых продавцов.")]
FIN_MORE = ["<b>Тендеры в Израиле:</b> цены от нескольких продавцов или обратный аукцион","<b>Программы и подписки:</b> видно, сколько мест реально используется, напоминание перед продлением",
 "<b>НДС и израильские правила:</b> номер распределения счёта, налог у источника, строительный индекс","<b>Ранняя оплата:</b> подсказка, когда выгодно заплатить раньше за скидку",
 "<b>Счета и обмен валюты:</b> в Израиле и за рубежом через банки-партнёры, обмен внутри платежа","<b>Открытый банкинг:</b> счета в израильских банках на одном экране"]
PILOT_FIN = ('<div class="pbox"><h3>Только для участников пилота</h3><p>Magic&nbsp;AI вносит за вас предоплату 20%, рассрочку дают финансовые партнёры. Первый год без абонентской платы.</p>'
 '<p>Агентам: 1% от оборота закупок и 20% нашего дохода от 107 функций вместо 10% на время пилота.</p><div class="row-btns" style="margin-top:18px"><a class="btn" href="pilot.html#join">Зарегистрироваться</a><a class="link" href="pilot.html">Программа пилота</a></div></div>')
def fin_html(more_link=True):
    lk = '<p style="margin-top:20px"><a class="link" href="finance.html">Подробнее о финансах</a></p>' if more_link else ''
    return f'<div class="ep-light">{ep_cards(FIN_CARDS)}</div><div class="fin2"><div><h3>Что ещё делает система</h3>{dash(FIN_MORE)}{lk}</div>{PILOT_FIN}</div>'
MODS8 = [("от 1,5%","Наблюдение за стройкой","стоимости стройки: меньше задержек, простоя бригад и переделок","construction.html#monitor"),
 ("от 1%","Центр контроля","стоимости материалов: меньше потерь на объекте, ошибки видны заранее","construction.html#anomaly"),
 ("от 15%","ИИ-агенты","фонда оплаты труда офиса и продаж: заявки, счета, документы, согласования","construction.html#auto"),
 ("","Планирование закупок","Список материалов из архитектурных программ и систем наблюдения за стройкой уходит в тендер заранее","construction.html#plan"),
 ("от 11%","Продажи квартир, 28&nbsp;функций","валовой прибыли от продажи квартир: больше сделок и сделки крупнее","custom.html#sales"),
 ("от 8%","Сервис жильцов, 50&nbsp;функций","расходов на обслуживание дома и доход от услуг для жильцов","custom.html#service"),
 ("от 30%","B2C Marketplace","цены кухни, сантехники, плитки, мебели и техники для квартиры","ecosystem.html#b2c"),
 ("от 10%","B2B-маркетплейс","закупок компаний вне стройки: гостиницы, производства и другие","ecosystem.html#goods")]
def mods8_html():
    out=[]
    for f,t,d,h in MODS8:
        fg = f'<div class="f">{f}</div>' if f else ''
        out.append(f'<a href="{h}">{fg}<h3>{t}</h3><p>{d}</p></a>')
    return '<div class="mods8">' + "".join(out) + '</div>'
def pilot_box():
    return (f'<div class="eco-pilot"><div class="ep-head"><div><h3>Основные выгоды для участников пилота</h3><p class="ep-lead">{PILOT_LEAD}</p></div><div class="ep-act"><a class="btn" href="pilot.html#join">Зарегистрироваться</a><a class="link" href="pilot.html">Программа пилота</a></div></div>{ep_cards([(PILOT_IC[i],t,"") for i,t in enumerate(PILOT_TERMS)])}</div>')

# ---------- docs 14.12: «Одна страница RU v3» + «Для агентов RU» ----------
DOC_DIRS = [dict(no="01 / Закупки", h="Уникальная система закупок", icon="package-check", fig="более 10%",
  base="экономия от стоимости закупок (в зависимости от объёма)",
  ex="Пример: крупный израильский застройщик с продажами ₪1&nbsp;млрд в год экономит на закупках от ₪30&nbsp;млн в год.",
  txt="ИИ Magic AI собирает заявки сотен компаний на одинаковые товары в один общий заказ напрямую с завода и проводит тендер среди тысяч заводов.",
  items=["<b>Нет выгоды, нет покупки:</b> если цена не ниже нынешней, позиция в закупку не идёт","<b>Полная стоимость:</b> завод, перевозка, страхование, пошлина, налоги, надзор, порт","<b>Импорт:</b> договор с заводом у вашей компании; растаможку, проверку партии, перевозку и хранение организует Magic AI"],
  earn="более ₪3&nbsp;млн", href="procurement.html", lk="Подробнее о закупках"),
 dict(no="02 / Финансы", h="Финансовая эффективность", icon="landmark", fig="около 7%",
  base="от расходов, на цену которых система влияет напрямую",
  ex="Пример: крупный израильский застройщик с продажами ₪1&nbsp;млрд в год экономит от ₪21&nbsp;млн в год.",
  txt="", shot=("s5-schet","Сверка счёта подрядчика с договором"),
  items=["<b>Меньше лишних платежей:</b> двойные платежи и подменённые реквизиты ловятся до отправки","<b>Платите по договору:</b> счёт сверяется с договором, актом и индексом","Дешевле переводы заводу","<b>Карты с правилами</b> для прорабов и объектов","Тендеры, подписки, НДС, обмен валюты, открытый банкинг"],
  earn="более ₪0,4&nbsp;млн", href="finance.html", lk="Подробнее о финансах")]
def doc_card(d, earn=False, link=True):
    e = f'<div class="dd-earn"><small>Ваш заработок</small><b>{d["earn"]}</b></div>' if earn else ''
    if d["txt"]: t = f'<p class="dd-t">{d["txt"]}</p>'
    elif d.get("shot") and link: t = f'<div class="dd-t dd-shot"><img src="img/{d["shot"][0]}.jpg" alt="{d["shot"][1]}" loading="lazy"><span>Иллюстрация на тестовых данных</span></div>'
    else: t = '<p class="dd-t"></p>'
    l = f'<p class="dd-l"><a class="link" href="{d["href"]}">{d["lk"]}</a></p>' if link else '<p class="dd-l"></p>'
    return (f'<div class="dd"><div class="dd-h"><span class="d-ic">{ic(d["icon"])}</span><div><div class="dd-no">{d["no"]}</div><h3>{d["h"]}</h3></div></div>'
            f'<div class="dd-f"><div><div class="fig">{d["fig"]}</div><p class="base">{d["base"]}</p></div>{e}</div>'
            f'<p class="dd-ex">{d["ex"]}</p>{t}{dash(d["items"])}{l}</div>')
SECURE = f'<div class="secure"><span>{ic("shield-check")}Степень защиты на уровне банковских систем</span></div>'
DOC_MODS = [("Оптимизация бизнес-процессов","construction.html#auto","bot"),("Планирование закупок","construction.html#plan","calendar-clock"),("Контроль стройки","construction.html#monitor","hard-hat"),
 ("Продажи квартир: 28 функций","custom.html#sales","key-round"),("B2C-витрина","ecosystem.html#b2c","shopping-cart"),("Ипотека и оценка","ecosystem.html#mortgage","house"),("Интеграции: SAP, Oracle","integrations.html","plug")]
DOC_28 = "<b>Продажи квартир: 28 функций —</b> Пример: крупный застройщик с продажами ₪1&nbsp;млрд в год получает от ₪76&nbsp;млн дополнительных продаж в год."
def doc_mods(earn=False):
    chips = "".join(f'<a href="{h}">{ic(i)}{t}</a>' for t,h,i in DOC_MODS)
    e = '<div class="dd-earn"><small>Ваш заработок</small><b>более ₪1,5&nbsp;млн</b></div>' if earn else ''
    return (f'<div class="dmods"><div class="dmods-h">03 / Другие модули бизнес-оптимизации и дополнительной прибыли — 107 функций</div>'
            f'<div class="also dm">{chips}</div><div class="d28"><p>{DOC_28}</p>{e}</div></div>')
def doc_main(earn=False, link=True):
    return f'<div class="dd2">{"".join(doc_card(d, earn, link) for d in DOC_DIRS)}</div>{SECURE}{doc_mods(earn)}'
DOC_PILOT = [("package-check","Оплата после получения","за товар вы платите, когда заказ у вас"),("landmark","Предоплату 20% вносит Magic AI","за вас, а не вы"),
 ("credit-card","Рассрочка если понадобится","через финансовых партнёров"),("badge-percent","Первый год бесплатно","без абонентской платы")]
AGENTS_LINE = "<b>Агентам:</b> 1% от оборота закупок и 20% нашего дохода от 107 функций вместо 10% на время пилота."
def doc_pilot(h="Присоединяйтесь к пилоту", lead="Станьте одним из первых пользователей и получите уникальные преимущества. Вы не вкладываете в закупку ни копейки.", agents=True):
    a = f'<p class="ep-agents">{AGENTS_LINE} <a class="link" href="partners.html#agents">Партнёрам</a></p>' if agents else ''
    return (f'<div class="eco-pilot"><div class="ep-head"><div><h3>{h}</h3><p class="ep-lead">{lead}</p></div><div class="ep-act"><a class="btn" href="pilot.html#join">Зарегистрироваться</a><a class="link" href="pilot.html">Программа пилота</a></div></div>'
            f'{ep_cards(DOC_PILOT)}{a}</div>')

index = f'''<section class="hero"><div class="wrap">
<div class="hero-grid"><div>
<h1>Международная <em class="acc">AI-финансово-транзакционная платформа</em> для строительного рынка</h1>
<p class="lead"><b>Уникально:</b> ИИ объединяет заявки сотен компаний в один заказ, проводит тендер среди тысяч заводов и обеспечивает финансовую эффективность. Конкурентов в мире по полноте функционала экосистемы нет, а компания-аналог с меньшим функционалом уже стоит десятки миллиардов долларов.</p>
<div class="row-btns"><a class="btn" href="pilot.html#join">Зарегистрироваться</a></div>
</div>{HERO_VIS}</div>
</div></section>

<section id="main" class="white"><div class="wrap">
{doc_main()}</div></section>
<section id="pilot-top" class="tight"><div class="wrap">{doc_pilot()}</div></section>

<section id="pool">
<div class="wrap">{sec_head("04 / Общий заказ","Групповая закупка и тендер снижают цену","Экономия более 10% от стоимости закупок через платформу, в зависимости от объёма: общий заказ и тендер среди тысяч заводов дают цену ниже самой низкой цены в Израиле. Каждая компания остаётся отдельным покупателем.")}
{POOL}
{RULES3}
</div></section>

<section id="fin" class="white"><div class="wrap">{sec_head("05 / Финансы","Финансовая эффективность","Около 7% от расходов, на цену которых система влияет напрямую: закупки через тендер и расходы офиса.")}
{fin_html()}</div></section>

<section><div class="wrap">{sec_head("06 / Путь заказа","От заявки до приёмки в одном кабинете","Поиск заводов, рассылку, сравнение и проверку документов делает программа. Полная стоимость до объекта, срок и надёжность завода видны по каждой позиции. Любой шаг можно перевести в режим, где нужно подтверждение человека.")}
{steps_html}
<div id="demo" style="margin-top:56px">{demo_html()}</div>
<p style="margin-top:28px"><a class="link" href="procurement.html">Подробнее о закупках</a></p></div></section>

<section id="eco" class="white"><div class="wrap">{sec_head("07 / Вся экосистема","107 функций в одной системе","Стройка, процессы, продажи, маркетплейсы и сервис работают на тех же данных, что закупки и финансы. Выгода считается один раз, решения принимает человек.")}
{mods8_html()}</div></section>

<section><div class="wrap">{sec_head("08 / Для кого","Своя выгода для каждого")}
{rows_html}</div></section>

<section class="white"><div class="wrap">{split(f'<div class="sec-no" style="display:inline-block;margin-bottom:18px">09 / Продажи квартир</div><h2>Функции продаж и сервиса внутри ваших систем</h2><p class="lead" style="margin-top:16px">Для застройщиков, которым мало стандартных модулей. Функции продаж квартир и сервиса жильцов подключаются к вашей телефонии, WhatsApp, CRM и учёту. Ваша выгода: больше выручки от продаж, а покупатель остаётся вашим клиентом и после сдачи дома.</p><p style="margin-top:20px"><a class="link" href="custom.html">Как проходит внедрение</a></p>', fig("s9-obrashcheniya","Лента обращений покупателей"))}</div></section>
<section><div class="wrap">{sec_head("10 / О компании","Кто ведёт Magic AI","Magic AI — инновационная израильская компания, специализирующаяся на ИИ-решениях. Команда включает опытных специалистов в области разработки и строительного бизнеса, финансовых услуг и улучшения бизнес-процессов.")}
{team_grid()}
<p style="margin-top:28px"><a class="link" href="team.html">О компании</a></p></div></section>
{closing()}'''
page("index.html","Magic AI — платформа для строительного рынка","Закупки по цене общего объёма, финансы, стройка, продажи и сервис на одной платформе.","",index)

# ---------- procurement ----------
proc = phead("Закупки","Уникальная система закупок","Вы пишете, какой товар хотите заказать, и по каждой позиции получаете три лучших предложения заводов. Цена указана полностью, с доставкой до Израиля, и стоит рядом с ценой, по которой вы покупаете сейчас. Экономия более 10% от стоимости закупок, в зависимости от объёма: цена ниже самой низкой цены в Израиле.","p", fig("s2-tender","Ход тендера по позициям заявки"))
proc += f'<section class="white tight-b"><div class="wrap"><div class="dd1">{doc_card(DOC_DIRS[0], link=False)}</div>{SECURE}</div></section>'
proc += ben_section([("badge-percent","Цена ниже, чем сейчас","По каждой позиции три лучших завода. Позиция без цены ниже вашей нынешней в закупку не идёт."),
 ("clock","Меньше времени снабженца","Поиск заводов, рассылку, торг, сравнение и проверку документов делает программа. Человек утверждает."),
 ("receipt","Удобная оплата","С согласия клиента банк получает готовый пакет по сделке и сам решает о финансировании и отсрочке."),
 ("package-check","Качество под контролем","Партию проверяют на заводе до отгрузки. Брак остаётся на заводе и исправляется за его счёт."),
 ("eye-off","Конфиденциальность","Каждый остаётся отдельным покупателем. Другие участники не видят ваших данных."),
 ("layout-panel-top","Одна лента до приёмки","Договор, финансирование, перевозка, таможня и приёмка видны в кабинете.")], white=True)
proc += f'<section class="tight"><div class="wrap"><div class="note-box">Платформа ведёт тендеры с заводами и доводит сделку до оплаты, доставки и таможни. Банк, логистика и документы в одной ленте.</div></div></section>'
proc += f'<section style="padding-top:24px"><div class="wrap">{sec_head("Общий заказ","Несколько компаний, одна партия")}{POOL}{RULES3}</div></section>'
proc += f'<section class="white"><div class="wrap">{sec_head("Путь заказа","Каждый шаг виден в кабинете")}{steps_html}</div></section>'
proc += '<section><div class="wrap">' + split('<h2>Заявка</h2>'+dash(["<b>Форма</b> для конкретных моделей. Можно по одной позиции или загрузить файл Excel","<b>Каталог заводов</b> для выбора в несколько кликов","В заявке: товар, характеристики, количество, дата и место поставки. Нынешнюю цену можно добавить по желанию","Magic AI приводит позиции к единым артикулам и объединяет с совместимыми заявками других компаний"]), fig("s1-zayavka","Новая заявка на закупку"), top=True) + '</div></section>'
proc += '<section class="white"><div class="wrap">' + split('<h2>Предложение</h2>'+dash(["Три победителя по каждой позиции. Цена разложена на завод, перевозку, страхование, пошлину, налоги и порт","Срок, соответствие спецификации и история надёжности завода","Итог по волне: где цена определена, где тендер ещё идёт, что исключено","Выбор одной кнопкой или по каждой позиции. Договор поставки клиент заключает напрямую с заводом"]), fig("s3-predlozhenie","Предложение по заявке: три завода"), rev=True, top=True) + '</div></section>'
proc += '<section><div class="wrap">' + split('<h2>Сделка до приёмки</h2>'+dash(["<b>Финансирование.</b> С согласия клиента банк получает готовый пакет документов и решает сам","<b>Инспекция.</b> Независимая проверка партии на заводе до отгрузки. Брак остаётся на заводе","<b>Перевозка и таможня.</b> Груз отслеживается от завода до объекта","<b>Приёмка.</b> У каждого участника общего заказа свои документы на свою часть партии"]), fig("s4-sdelka","Сделка после выбора завода"), top=True) + '</div></section>'
proc += f'''<section id="catalog" class="white"><div class="wrap">{sec_head("Внутри закупки","Что делает программа и что контролирует человек")}
<div class="tbl-wrap"><table class="tbl"><tr><th>Задача</th><th>Как это устроено</th></tr>
<tr><td>Переговоры с заводами</td><td>Magic AI пишет заводам по почте, через формы на сайтах, торговые площадки, WhatsApp и WeChat. Торгуется за объём, скидку и условия.</td></tr>
<tr><td>Отбор заводов</td><td>По каждой позиции видно, сколько заводов найдено, сколько ответило и кто прошёл в следующий раунд.</td></tr>
<tr><td>Каталог</td><td>Каталоги заводов загружаются в платформу. Magic AI разбирает модели, характеристики и коды товаров.</td></tr>
<tr><td>Ходовые позиции</td><td>Тендеры по ним идут постоянно, поэтому цены известны заранее. Сравниваются заводы Китая, Европы, Индии и Вьетнама.</td></tr>
<tr><td>Перевозка</td><td>Расчёт морской и воздушной доставки, тендер логистов, склад и развоз по Израилю через партнёра. Общий груз делится на документы каждого клиента.</td></tr>
<tr id="cashback"><td>Кешбэк за объём</td><td>На первой закупке клиент получает скидку в цене. На повторных, если объём выше порога, возврат раз в квартал.</td></tr>
<tr><td>Новые категории</td><td>Кроме стройматериалов и отделки, бытовая техника и кондиционеры напрямую у заводов.</td></tr>
<tr><td>Ручной контроль</td><td>У каждого шага три режима: автоматический, с подтверждением и ручной. Ответственный может остановить шаг или заменить завод.</td></tr>
<tr><td>Конфиденциальность</td><td>Другие участники общего заказа не видят имени клиента, его объёмов и цен.</td></tr>
</table></div></div></section>''' + closing()
page("procurement.html","Закупки — Magic AI","Общий заказ, тендер среди заводов и сделка до приёмки.","procurement.html",proc)

# ---------- finance ----------
fin = phead("Финансы","Финансовая эффективность","Счета, карты, переводы, договоры, тендеры и подписки собраны в той же системе, где сделан заказ.","s", fig("s5-schet","Сверка счёта подрядчика с договором"))
fin += f'<section class="white tight-b"><div class="wrap"><div class="dd1">{doc_card(DOC_DIRS[1], link=False)}</div>{SECURE}</div></section>'
fin += ben_section([("shield-check","Меньше лишних платежей","Двойные платежи, ошибки в сумме и подменённые реквизиты ловятся до отправки денег."),
 ("file-check","Платите по договору","Счёт подрядчика сверяется с договором, актом и индексом. Переплата видна до оплаты."),
 ("globe","Дешевле переводы заводу","Платёж заводу из той же системы, где сделан заказ, быстрее и дешевле обычного банковского перевода."),
 ("credit-card","Карты с правилами","Прорабам и объектам карты с лимитами, которые работают только у разрешённых продавцов.")], cols=4, white=True)
fin += '''<section><div class="wrap">'''+sec_head("Проверки","Что система смотрит до оплаты","Тендеры и проверки до оплаты экономят около 7% расходов, на цену которых система влияет напрямую: закупок через тендер и расходов офиса.")+'''<div class="tbl-wrap"><table class="tbl"><tr><th>Проверка</th><th>Как работает</th></tr>
<tr><td>Тендеры на закупки в Израиле</td><td>Система запрашивает цены у нескольких продавцов или проводит обратный аукцион.</td></tr>
<tr><td>Счета подрядчиков</td><td>Счёт сверяется с договором: цена за единицу, объём по акту, надбавка за рост индекса, гарантийное удержание.</td></tr>
<tr><td>Двойные и ошибочные платежи</td><td>Тот же счёт под другим номером, ошибка в сумме или чужие реквизиты. Платёж останавливается до отправки.</td></tr>
<tr><td>Программы и подписки</td><td>Видно, сколько мест реально используется. Перед продлением приходит напоминание и подсказка, о чём договариваться.</td></tr>
<tr><td>Правила для карт</td><td>Карта работает только у разрешённых продавцов и в пределах лимита.</td></tr>
<tr><td>НДС</td><td>Платёж по счёту без номера распределения (מספר הקצאה) ждёт, пока номер не появится.</td></tr>
<tr><td>Ранняя оплата</td><td>Подсказка, когда выгодно заплатить раньше за скидку и где разместить свободные деньги у партнёра.</td></tr>
</table></div><p class="caption">Учтены израильские правила: номер распределения счёта, налог у источника, индексация по строительному индексу.</p></div></section>'''
fin += f'<section class="tight"><div class="wrap"><div class="fin2" style="margin-top:0"><div><h2>Условия для участников пилота</h2><p class="lead" style="margin-top:16px">Платформа берёт на себя часть финансирования закупки, а вы платите за товар после получения заказа.</p></div>{PILOT_FIN}</div></div></section>'
fin += f'''<section id="bank" class="white"><div class="wrap">{split('<h2>Платёжная система</h2><p class="lead" style="margin-top:16px">Платёжная система под брендом Magic на международной карточной сети, через лицензированных партнёров. Деньги клиента держат банки и лицензированные партнёры. Решение о каждом платеже принимает человек.</p>'+dash(["<b>Счета</b> в Израиле и за рубежом через банки-партнёры","<b>Переводы заводу</b> из той же системы, где сделан заказ. Например, израильская компания платит заводу в Китае со своего счёта в шекелях","<b>Обмен валюты</b> внутри платежа","<b>Корпоративные карты</b>, виртуальные и физические, с лимитами для офиса, прорабов и объектов","<b>Открытый банкинг.</b> Счета в израильских банках видны на одном экране","<b>Платежи от ИИ-агентов.</b> Агент готовит платёж по правилам компании, человек подтверждает"]), photo("f1","Погрузчик на складе с пиломатериалами"), top=True)}
<p class="caption" style="margin-top:28px">Крупные оплаты заводу также идут через аккредитив банка клиента. Решение о кредите принимает банк.</p></div></section>''' + closing()
page("finance.html","Финансы и платежи — Magic AI","Проверка платежей до отправки и платёжная система Magic.","finance.html",fin)

# ---------- construction ----------
con = phead("Стройка","Стройка, процессы и офис","Эти модули связывают закупки и деньги с тем, что происходит на объекте и в офисе, от модели проекта до сдачи дома.","s", fig("s6-plan-fakt","План и факт по этапам стройки"))
con += ben_section([("hard-hat","Оплата за сделанное","Перед оплатой подрядчику видно, какой объём подтверждён на объекте."),
 ("truck","Материал вовремя","Заказ уходит заранее, по цене общего заказа и без срочных докупок."),
 ("radar","Ошибки видны раньше","Система замечает расхождения между модулями до того, как они стоят денег."),
 ("bot","Меньше ручной работы","ИИ-агенты берут рутину офиса. Человек разбирает только исключения.")], cols=4, white=True)
con += '<section id="monitor"><div class="wrap">' + split('<h2>Наблюдение за стройкой</h2><p class="lead" style="margin-top:16px">Съёмка объекта сравнивается с проектом и графиком. Видно процент выполнения по этажам и видам работ, прогноз задержки и подтверждённый объём. Платформа подключается к системам съёмки и камерам клиента. Меньше задержек сдачи, простоя бригад, переделок и хранения: экономия от 1,5% стоимости стройки.</p>'+dash(["Сдвигает план поставок под реальный темп работ","Заранее готовит материал и бригаду к следующему этажу","Перед оплатой подрядчику показывает, какой объём подтверждён. Решение об оплате принимает клиент","Пересчитывает бюджет и сроки"]), fig("s5-schet","Счёт подрядчика рядом с подтверждённым объёмом"), top=True) + '</div></section>'
con += '<section id="plan" class="white"><div class="wrap">' + split('<h2>Планирование закупок</h2><p class="lead" style="margin-top:16px">Знайте, что понадобится объектам, за месяцы вперёд. Magic AI подключается к архитектурным программам и системам наблюдения за стройкой, забирает список товаров и материалов, планирует закупки по графику стройки, проверяет комплектность и пропуски и передаёт полный список с расписанием поставок в закупочную платформу. Каждую закупку подтверждаете вы.</p>'+dash(["<b>Архитектурные программы и BIM:</b> список товаров и материалов из проекта","<b>Системы наблюдения за стройкой:</b> реальный темп работ","<b>Procore, график и ведомость объёмов из Excel</b>"])+'<div style="height:16px"></div><div class="note-box">Количества и даты считают формулы. ИИ читает документы и предлагает варианты, а каждую цифру можно разложить на слагаемые.</div>', photo("chain","Стальные трубы на складе"), rev=True, top=True) + '</div></section>'
con += '<section id="bim"><div class="wrap">' + split('<h2>Стройка из модели проекта (BIM)</h2>'+dash(["<b>Объёмы.</b> Количества материалов берутся из модели Revit или IFC, без ручного пересчёта","<b>Выбор в 3D.</b> Magic AI подбирает товары заводов и показывает три варианта комплектации","<b>Изменения.</b> Заказ, цена, бюджет и график пересчитываются для всех участников","<b>План поставок</b> строится от даты, когда изделие нужно на объекте","<b>Одна спецификация</b> для сметчика, закупщика, архитектора, подрядчика, завода и банка"]), photo("f5","Строящееся здание с краном"), top=True) + '</div></section>'
con += '<section id="anomaly" class="white"><div class="wrap">' + split('<h2>Центр контроля</h2><p class="lead" style="margin-top:16px">Система над всеми модулями замечает то, что не видно внутри одного. Подрядчику оплачено больше, чем построено. Заказ ушёл по старой цене. Материал приедет раньше, чем нужен. В нескольких квартирах течёт один и тот же смеситель.</p><p class="muted">К каждой находке прилагаются доказательства и предложенное действие. Человек подтверждает, отклоняет с причиной или назначает ответственного. Потери материалов на объекте ниже: экономия от 1% стоимости материалов.</p>', fig("s7-anomalii","Центр контроля"), rev=True, top=True) + '</div></section>'
con += '<section id="auto"><div class="wrap">' + split('<h2>Автоматизация офиса</h2><p class="lead" style="margin-top:16px">ИИ-агенты работают поверх Priority, SAP, CRM, почты и WhatsApp. Собирают заявки, разносят счета, сверяют заказ с поставкой и счётом, готовят черновики договоров и писем, отчёты по объектам и следят за сроками согласований. Человек разбирает только исключения. Экономия от 15% фонда оплаты труда офиса и продаж.</p><p class="muted">Внедрение идёт по шагам: разбор доходов и расходов, первые функции, пилот, замер до и после, расширение.</p>', photo("f2","Цех завода"), top=True) + '</div></section>'
con += closing()
page("construction.html","Стройка и процессы — Magic AI","Наблюдение за стройкой, BIM, центр контроля и автоматизация офиса.","construction.html",con)

# ---------- ecosystem ----------
eco = phead("Маркетплейсы и ремонт","Специалисты, ремонт, маркетплейсы и покупатели квартир","Эти модули приводят на платформу тех, кто решает, что купить, и тех, кто покупает после сделки с квартирой. Всё выбранное уходит в общий заказ по цене завода.","s", fig("s8-vitrina","B2C Marketplace для покупателя квартиры"))
def eco_block(id_, h, txt, side, rev=False, white=False):
    return f'<section id="{id_}"{" class=white" if white else ""}><div class="wrap">' + split(f'<h2>{h}</h2><p class="lead" style="margin-top:16px">{txt}</p>', side, rev, top=True) + '</div></section>'
eco += ben_section([("pencil-ruler","Цена завода на этапе проекта","Специалист выбирает решение и сразу видит цену, срок и три производителя."),
 ("wrench","Ремонт без переделок","Смета собирается по ценам общего заказа, подрядчик получает один список с датами."),
 ("store","Квартира под ключ одной корзиной","Покупатель получает цену общего заказа, застройщик доход от комплектации."),
 ("landmark","Ипотека без сорванных сделок","Банки предлагают условия в момент выбора квартиры. Решение принимает банк.")], cols=4, white=True)
eco += eco_block("pro","Цена завода рядом с решением специалиста","У каждой роли свой модуль: 3D-визуализация интерьера у дизайнера, технические решения у инженера и технолога. Решение принимает специалист, а рядом сразу видны цена завода, срок поставки и три производителя на одно решение.", photo("m4","Инженеры на стройплощадке"))
eco += eco_block("reno","Ремонт на плане квартиры","Архитектор или дизайнер ставит метку на плане и прикрепляет товар. Заказчик утверждает или отмечает проблему. Утверждённая позиция становится строкой заказа с артикулом и ценой завода, а подрядчик получает один список с датами поставки.", photo("m1","Рабочее место дизайнера с ноутбуком и планом"), True, True)
eco += eco_block("services","B2C Homeservice","Ремонт и услуги для дома в одном месте. Частный клиент выбирает архитектора, дизайнера, подрядчика, бригаду или мастера по рейтингу и проводит конкурс среди нескольких исполнителей, чтобы получить лучшую цену. Заказ, договор, оплата и разбор споров идут внутри платформы. Материалы для работ покупаются по цене общего заказа.", photo("m7","Строитель в каске и жилете на объекте"))
eco += eco_block("goods","B2B-маркетплейс","Компании из других отраслей покупают у заводов через групповую закупку и тендер. Их заказы идут на те же заводы, общий объём растёт, и условия улучшаются для всех. Экономия от 10% стоимости закупок.", photo("a6","Стеллажи склада с товарами"), True, True)
eco += f'<section id="b2c"><div class="wrap">' + split('<h2>B2C Marketplace</h2><p class="lead" style="margin-top:16px">Покупатель квартиры собирает одной корзиной всё для квартиры: кухню, сантехнику, плитку, мебель, бытовую технику, светильники и розетки. Это товары заводов, которые уже нашла закупочная платформа, по цене общего заказа. Заказ идёт через застройщика, ремонтную бригаду или партнёра по доставке. Цена товаров для квартиры ниже от 30%.</p>'+dash(["<b>Покупателю:</b> цена общего заказа и одна корзина вместо поиска по магазинам","<b>Застройщику:</b> изменения в квартире едут в той же заводской партии, и доход от них остаётся у застройщика","<b>Платформе:</b> заказы покупателей увеличивают объём партии"]), photo("kitchen","Кухня в новой квартире"), top=True) + '</div></section>'
eco += eco_block("mortgage","Ипотека и оценка","До подписания договора банки и ипотечные компании предлагают покупателю свои условия, а лицензированный оценщик оценивает квартиру, и оценка сразу попадает в заявку. Решение по кредиту принимает банк. Модуль подходит и для вторичного жилья, и для перекредитования.", fig("s4-sdelka","Финансирование в карточке сделки"), True, True)
eco += closing()
page("ecosystem.html","Маркетплейсы и ремонт — Magic AI","Модули для специалистов, ремонта, маркетплейсов, покупателей квартир и ипотеки.","ecosystem.html",eco)

# ---------- custom (was vector1) ----------
cu = phead("Продажи квартир","Функции продаж и сервиса под процессы застройщика","Magic AI работает как ИИ-сотрудник на всём пути покупателя, от первого обращения до сервиса после сдачи дома. Он подключается к телефонии, WhatsApp, CRM и учёту застройщика. Менеджеры остаются, а функции берут на себя то, что теряется между звонком, встречей и договором.",None, fig("s9-obrashcheniya","Лента обращений покупателей"))
cu += ben_section([("phone-call","Ни одно обращение не теряется","Ответ голосом и в WhatsApp вечером, ночью и в выходные. Сделки из старой базы контактов."),
 ("trending-up","Больше выручки и прибыли","Цена и скидки по реальному спросу, бюджет рекламы туда, откуда приходят договоры."),
 ("house","Доход после сдачи дома","Покупатель остаётся вашим клиентом: услуги для жильцов и меньше расходов на обслуживание."),
 ("scale","Платите за результат","Процент от подтверждённой выгоды или подписка. Результат оценивает ваша финансовая служба.")], cols=4, white=True)
cu += f'''<section><div class="wrap"><div class="tbl-wrap"><table class="tbl"><tr><th>Набор</th><th>Что входит</th></tr>
<tr id="sales"><td>Продажи квартир, 28 функций</td><td>Ответ голосом и в WhatsApp вечером, ночью и в выходные. Сделки из старой базы. Напоминания, чтобы встречи состоялись. Допродажи. Путь от подписи до первого платежа. Валовая прибыль от продажи квартир выше от 11%: больше сделок и сделки крупнее.</td></tr>
<tr id="opt"><td>Оптимизация продаж, 22 функции</td><td>Скидки в разрешённых границах, подсказка по цене квартиры по темпу продаж и остаткам, бюджет на каналы, откуда приходят договоры, контроль отдела продаж.</td></tr>
<tr id="service"><td>Сервис жильцов, 50 функций</td><td>Консьерж круглосуточно, голосом и в WhatsApp, на иврите, русском, английском, арабском и французском. Техники, гарантия, услуги для дома, подписка на обслуживание. Расходы на обслуживание дома ниже от 8%.</td></tr>
</table></div></div></section>'''
cu += '<section class="white"><div class="wrap">' + split('<h2>Повторяющийся дефект становится претензией заводу</h2><p class="lead" style="margin-top:16px">Консьерж определяет категорию и срочность заявки, назначает техника по специализации и загрузке и следит за сроком. Если дефект повторяется в нескольких квартирах, система находит поставку и завод в закупках.</p>', fig("s10-zhilec","Заявка жильца"), rev=True) + '</div></section>'
cu += '<section class="dark"><div class="wrap">'+sec_head("Как проверяем результат","Замер с контрольной группой")+'''<div class="rules" style="margin-top:0">
<div><span class="n">01</span><h3>Разбор</h3><p>Смотрим, где теряются обращения, встречи, сделки и деньги.</p></div>
<div><span class="n">02</span><h3>Запуск на одном-двух проектах</h3><p>Архив контактов делится пополам. Одна половина работает с функциями, другая как раньше. Результат оценивает финансовая служба клиента.</p></div>
<div><span class="n">03</span><h3>Расширение</h3><p>Остальные проекты и функции. Оплата: процент от подтверждённой выгоды или подписка, по договорённости с клиентом.</p></div>
</div></div></section>''' + closing("Начните с одного проекта","Покажем, как функции продаж работают на вашей базе контактов, и договоримся о замере.")
page("custom.html","Продажи квартир — Magic AI","Функции продаж квартир и сервиса жильцов внутри систем застройщика.","custom.html",cu)
with open(os.path.join(OUT,"vector1.html"),"w") as f:
    f.write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=custom.html"><link rel="canonical" href="custom.html"><a href="custom.html">Продажи квартир</a>')

# ---------- solutions ----------
SEG = [("dev","Застройщикам","Ниже расходы на материалы, больше выручки от продаж квартир. Покупатель остаётся вашим клиентом и после сдачи дома.","Закупки, проверка платежей, наблюдение за стройкой, функции продаж, сервис жильцов.","f5","Строящееся здание с краном"),
("contr","Строительным компаниям и подрядчикам","Экономия более 10% на закупках, в зависимости от объёма. Материал приезжает к тому этапу, на котором он нужен. Перед оплатой субподрядчику видно, какой объём подтверждён.","Закупки, проверка платежей, наблюдение за стройкой, автоматизация офиса.","m4","Инженеры на стройплощадке"),
("reno","Компаниям по ремонту, отделке и комплектации","Повторяющиеся комплекты по цене общего заказа. Смета и заказ в одном месте, меньше переделок и простоев.","Закупки и каталог, управление ремонтом, маркетплейс услуг.","m7","Прораб в квартире"),
("arch","Архитекторам, дизайнерам и инженерам","Проектируете с ценой и сроком завода, а не магазина. Три производителя на одно решение. Новые заказчики через маркетплейс.","Модули для специалистов, маркетплейс услуг, стройка из модели проекта.","m3","Специалист у мониторов с проектом"),
("hosp","Компаниям из других отраслей","Мебель, текстиль и расходные материалы через групповую закупку и тендер среди заводов. Счета и подписки проверяются до оплаты.","B2B-маркетплейс, проверка платежей, платёжная система.","f2","Цех завода"),
("imp","Импортёрам и дистрибьюторам","Ваш объём объединяется с объёмом других покупателей. Один пакет спроса, один тендер, одна сделка. Переводы заводу дешевле обычного банковского.","Закупки, платёжная система.","f3","Контейнеровоз в море"),
("buyers","Покупателям квартир, через застройщика","Кухня, сантехника и плитка по цене общего заказа одной корзиной. Ипотека готовится одновременно с выбором квартиры.","B2C Marketplace, ипотека и оценка, сервис жильцов.","kitchen","Кухня в новой квартире")]
sol = phead("Для кого","Выгода для каждого","Задачи у всех разные, но основа одна: групповая закупка и тендер среди заводов значительно снижают цену закупки.")
for i,(id_,h,hook,mods,ph,alt) in enumerate(SEG):
    sol += f'<section id="{id_}"{" class=white" if i%2 else ""}><div class="wrap">' + split(f'<p class="eyebrow">Ваша выгода</p><h2>{h}</h2><p class="lead" style="margin-top:16px">{hook}</p><p class="eyebrow" style="margin-top:22px">С чего начать</p><p>{mods}</p>', photo(ph,alt), rev=i%2==1) + '</div></section>'
sol += closing()
page("solutions.html","Для кого — Magic AI","Застройщики, подрядчики, ремонт, архитекторы, компании и покупатели квартир.","solutions.html",sol)

# ---------- partners ----------
par = phead("Партнёрам","Партнёры платформы","Заводы, банки, страховщики, логисты и интеграторы ERP работают с Magic как партнёры. Мы даём им поток структурированных сделок с полным пакетом документов и предсказуемый объём.")
PAR = [("Заводам","Заказ нескольких компаний одной партией, единые артикулы и понятная спецификация."),
       ("Банкам","Готовый пакет по сделке: досье, договор, проформа, сведения о заводе. Решение принимает банк."),
       ("Страховщикам","Страхование грузов и сделок в той же ленте документов."),
       ("Логистике и таможне","Тендер перевозчиков, статусы груза и документы в сделке без звонков."),
       ("Интеграторам ERP","Подключение Magic к Priority, SAP и другим системам клиентов."),
       ("Специалистам и оценщикам","Заказы через маркетплейс услуг и ипотечный модуль."),
       ("Агентам","1% от оборота закупок и 20% нашего дохода от 107 функций вместо 10% на время пилота.")]
par += f'''<section id="agents" class="white"><div class="wrap">
<p class="ag-line">{AGENTS_LINE}</p>
<h2>Станьте нашим агентом-партнером, приводите клиентов и заработайте</h2>
<div class="ag-hero"><b>более ₪4,9&nbsp;млн в год</b><p>ваш заработок, если вы привели одного крупного застройщика с продажами ₪1&nbsp;млрд в год, и он работает со всеми 3 направлениями: закупки, финансы и продажи квартир (28 функций)</p></div>
<p class="ag-life">Клиент остается вашим пожизненно</p>
{doc_main(earn=True)}
{doc_pilot("Подключайте клиентов к пилоту на эксклюзивных условиях","Ваши клиенты как первые пользователи получают уникальные преимущества. Они не вкладывают в закупку ни копейки", agents=False)}
</div></section>'''
par += '<section><div class="wrap"><div class="tbl-wrap"><table class="tbl"><tr><th>Кому</th><th>Что даёт Magic</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in PAR) + '</table></div></div></section>'
par += closing("Обсудим партнёрство","Напишите, чем занимается ваша компания, и мы расскажем, как может выглядеть работа с платформой.",("Программа пилота","pilot.html"))
page("partners.html","Партнёрам — Magic AI","Заводы, банки, страховщики, логисты и интеграторы ERP.","partners.html",par)

# ---------- integrations ----------
INT = [("Учёт и ERP","Priority, SAP S/4HANA и Business One, Oracle, Microsoft Dynamics, Hashavshevet, NetSuite","Заказ, поставка и счёт попадают в учёт без ручного ввода"),
("Израильские интеграторы","Bynet, Matrix и другие","Подключение через интегратора, с которым компания уже работает"),
("Строительные системы","Ramdor, Ziv, Procore, сметы ConWize и Dekel","Рядом с ведомостью объёмов появляется кнопка «Получить цену Magic». Бюджет и график объекта превращаются в заказ"),
("Наблюдение за стройкой","Системы съёмки объекта, камеры клиента","Подтверждённый объём работ для оплаты и плана поставок"),
("Проектирование","Revit, IFC","Количества материалов из модели проекта"),
("Деньги и налоги","Банки (пакеты Masav, выписки), открытый банкинг, номер распределения налоговой","Платёж проверен до отправки, НДС под контролем"),
("Продажи и связь","CRM, телефония, WhatsApp, почта, сайт проекта","Функции продаж и сервиса работают в привычных каналах"),
("Логистика","Системы перевозчиков, таможенных брокеров и складов","Статус груза и документы в сделке без звонков")]
it = phead("Интеграции","Magic работает внутри ваших систем","Менять учётную систему не нужно. Заказ и счёт сами попадают в учёт, а потребность в материалах видна заранее.","s")
it += '<section><div class="wrap"><div class="tbl-wrap"><table class="tbl"><tr><th>Группа</th><th>Системы</th><th>Что даёт клиенту</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in INT) + '</table></div><p class="caption">Если у системы нет современного API, платформа подключается через обмен файлами, XML или почту. Клиент видит тот же экран.</p></div></section>' + closing()
page("integrations.html","Интеграции — Magic AI","Priority, SAP, Hashavshevet, Procore, Revit и банки.","integrations.html",it)

# ---------- pilot ----------
FAQ = [("С чего начать?","С одной категории закупок или одного модуля на ваших проектах и ваших ценах. Остальные модули подключаются, когда они нужны вашей компании."),
("Как считается результат?","На ваших позициях и ваших ценах. В закупках мы сравниваем полную стоимость общего заказа с ценой, по которой вы покупаете сейчас. Для функций продаж используем контрольную группу, а результат оценивает ваша финансовая служба."),
("Сколько стоит?","Регистрация бесплатна. За закупку берётся вознаграждение за организацию сделки, отдельным счётом. Внедрение функций продаж и сервиса оплачивается процентом от подтверждённой выгоды или подпиской. Если вы подключаете подписку, первый год без абонентской платы. Условия согласуем после разбора данных клиента."),
("Как платить за закупку в пилоте?","Вы не вкладываете в закупку ни копейки: предоплату 20% Magic AI вносит за вас, а за товар вы платите после получения заказа. Рассрочку дают наши финансовые партнёры. Условия расчётов фиксируются в договоре."),
("Кто принимает решения?","Сотрудник клиента. ИИ находит, считает и предлагает. Оплату, отказ в оплате и выбор поставщика подтверждает человек."),
("Нужно ли менять системы?","Нет. Magic подключается к учёту, ERP, строительным системам и банкам, которые у компании уже есть."),
("Видят ли другие участники общего заказа мои данные?","Нет. Каждый клиент остаётся отдельным покупателем. Другие участники не видят его имени, объёмов и цен."),
("Работает ли Magic вне строительства?","Да. Компании из других отраслей покупают у заводов через B2B-маркетплейс.")]
pil = phead("Программа пилота","Пилот на ваших закупках","Пилот проходит на одной категории закупок или одном модуле, на выбранных проектах и в течение согласованного срока. Экономию считаем на ваших позициях и ваших ценах.")
pil += '<section><div class="wrap"><div class="eco-pilot" style="margin-top:0"><div class="ep-head"><div><h3>Основные выгоды для участников пилота</h3><p class="ep-lead">'+PILOT_LEAD+'</p></div><div class="ep-act"><a class="btn" href="#join">Зарегистрироваться</a></div></div>'+ep_cards([(PILOT_IC[i],t,"") for i,t in enumerate(PILOT_TERMS)])+'</div></div></section>'
pil += '<section class="white"><div class="wrap">'+sec_head("Выгоды","Дополнительные выгоды для участников пилота","Зачем быть первыми: участники пилота получают то, чего не будет у тех, кто подключится позже.")+'<div class="ep-light">'+ep_cards(PILOT_EXTRA)+'</div></div></section>'
pil += '<section class="dark"><div class="wrap">'+sec_head("Правила","Что не меняется ни в одном модуле")+PRINCIPLES+'</div></section>'
pil += '<section id="faq"><div class="wrap" style="max-width:900px"><h2 style="margin-bottom:28px">Вопросы и ответы</h2>' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ) + '</div></section>'
pil += '''<section id="join" class="white"><div class="wrap">''' + split('<h2>Заявка на пилот</h2><p class="lead" style="margin-top:16px">Оставьте контакты. Менеджер Magic свяжется с вами и расскажет, как может выглядеть пилот в вашей компании.</p>', '''<form class="form" name="pilot" method="POST" data-netlify="true" netlify-honeypot="bot" action="thanks.html">
<input type="hidden" name="form-name" value="pilot"><p style="display:none"><input name="bot"></p>
<label>Имя *<input name="name" required autocomplete="name"></label><label>Компания *<input name="company" required autocomplete="organization"></label>
<label>Телефон или email *<input name="contact" required></label>
<label>Чем занимается компания<select name="segment"><option>Застройщик</option><option>Генподрядчик или подрядчик</option><option>Ремонт и отделка</option><option>Архитектура и дизайн</option><option>Компания из другой отрасли</option><option>Импорт и дистрибуция</option><option>Другое</option></select></label>
<label>Сайт компании (необязательно)<input name="website"></label>
<label class="chk"><input type="checkbox" required> Я согласен(а) на обработку персональных данных в соответствии с политикой конфиденциальности.</label>
<div><button class="btn" type="submit">Зарегистрироваться</button></div></form>''', top=True) + '</div></section>'
tm = phead("О компании","О компании Magic AI","Magic AI — инновационная израильская компания, специализирующаяся на ИИ-решениях. Команда включает опытных специалистов в области разработки и строительного бизнеса, финансовых услуг и улучшения бизнес-процессов. MAGICAI LTD, ул. Дизенгофф 50, Тель-Авив, 6433222, Израиль.")
tm += f'<section><div class="wrap"><h2 style="margin-bottom:28px">Руководство</h2>{team_grid()}</div></section>' + closing("Хотите обсудить проект с командой?","Зарегистрируйтесь, и менеджер Magic AI свяжется с вами.",("Вопросы и ответы","pilot.html#faq"))
page("team.html","О компании — Magic AI","Magic AI — израильская компания, ИИ-решения для строительного рынка. Руководство MAGICAI LTD.","team.html",tm)
page("pilot.html","Программа пилота — Magic AI","Пилот Magic AI на ваших закупках и ваших ценах.","",pil)
page("thanks.html","Заявка отправлена — Magic AI","","",'<section class="phead"><div class="wrap"><h1>Заявка отправлена</h1><p class="lead">Спасибо. Менеджер Magic свяжется с вами.</p><div class="row-btns"><a class="btn" href="index.html">На главную</a></div></div></section>')

shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),"style.css"), os.path.join(OUT,"style.css"))
print("ok")
