"""Сайт беттерінің шаблондары. build.py арқылы іске қосылады."""
import os
from datetime import date

NAV = [("academy/","Erzat Academy"),("about/","Мен туралы"),("science/","Ғылым"),("projects/","Жобалар"),("awards/","Марапаттар")]
VER = "9"

def page(path, title, desc, body, active=None, search=""):
    depth = path.count("/")
    pre = "../" * depth
    def L(p): return pre + p if p else (pre or "./")
    links = "".join(f'<a href="{L(p)}"{" aria-current=page" if active==p else ""}>{n}</a>' for p,n in NAV)
    links += f'<a class="cta" href="{L("contact/")}"{" aria-current=page" if active=="contact/" else ""}>Байланыс</a>'
    canon = SITE + path.replace("index.html","")
    full = title if title.startswith("Ерзат Нұсыратұлы") else f"{title} — Erzat Academy"
    body = body.replace("{{P}}", pre)
    html = f'''<!DOCTYPE html>
<html lang="kk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="claude:search" content="{search or desc}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}assets/og.jpg">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<link rel="canonical" href="{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f3fbf'/%3E%3Ctext x='32' y='43' font-family='monospace' font-weight='700' font-size='28' fill='%23fff' text-anchor='middle'%3E%7BE%7D%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/site.css?v={VER}">
<script>(function(d){{d.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)d.dataset.theme=t}}catch(e){{}}}})(document.documentElement)</script>
</head>
<body>
<nav aria-label="Негізгі мәзір"><div class="wrap">
 <a class="logo" href="{L('')}" aria-label="Erzat Academy — басты бет"><i>{{E}}</i><b>erzat<em>.academy</em></b></a>
 <div class="tools"><button class="tbtn" id="cmdbtn" type="button" aria-label="Сайттан іздеу (Ctrl+K)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span class="lbl">Іздеу</span> <kbd class="lbl">Ctrl K</kbd></button>
 <button class="tbtn" id="theme" type="button" aria-label="Ашық тақырып"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/></svg></button></div>
 <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Мәзірді ашу"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
 <div class="links" id="menu">{links}</div>
</div></nav>
{body}
<footer><div class="fwrap">
 <span>© {date.today().year} Ерзат Нұсыратұлы · Erzat Academy</span>
 <span class="fl"><a href="{L('academy/')}">Курстар</a><a href="{L('about/')}">Мен туралы</a><a href="{L('projects/')}">Жобалар</a><a href="{IG}">Instagram</a><a href="{L('contact/')}">Байланыс</a></span>
</div></footer>
<div class="cmdk" id="cmdk" hidden role="dialog" aria-modal="true" aria-label="Сайттан іздеу"><div class="box"><input type="search" placeholder="Бет, курс немесе жоба атауын жазыңыз…" aria-label="Іздеу"><ul></ul><div class="hint"><span>↑↓ таңдау</span><span>Enter ашу</span><span>Esc жабу</span></div></div></div>
<script type="application/json" id="cmd-data">{cmd_json(L)}</script>
<script src="{pre}assets/site.js?v={VER}"></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf8").write(html)
    return canon

def phero(title, lead, crumbs, extra="", img=None, alt=""):
    cr = '<a href="{{P}}">Басты бет</a>' + "".join(
        (f'<span><a href="{{{{P}}}}{p}">{n}</a></span>' if p else f'<span>{n}</span>') for p,n in crumbs)
    inner = f'<div class="crumbs">{cr}</div><h1>{title}</h1><p class="lead2">{lead}</p>{extra}'
    if img:
        return f'<header class="band phero"><div class="wrap phgrid"><div>{inner}</div><figure><img src="{{{{P}}}}{img}" alt="{alt}" width="1200" height="800"></figure></div></header>'
    return f'<header class="band phero"><div class="wrap">{inner}</div></header>'

def tl(rows):
    return "".join(f'<li><span class="yr">{y}</span><h3>{r}</h3><p>{o}</p></li>' for y,r,o in rows)

def ctaband(title, text, href, label):
    return f'<section class="band"><div class="wrap"><div class="ctaband rv"><div><h2>{title}</h2><p>{text}</p></div><a class="btn p" href="{href}">{label}</a></div></div></section>'

def igblock(sub="Сабақтан, конференциялардан және жобалардан жаңалықтар"):
    return f'''<div class="ig rv">
  <a class="igcard" href="{IG}"><span class="igava">{SOC["ig"]}</span><b>{IGNAME}</b><span>{sub}</span><em>Жазылу →</em></a>
  <div class="igframe"><iframe src="{IG}embed" title="Instagram: {IGNAME} соңғы жарияланымдары" loading="lazy" scrolling="no"></iframe>
   <p class="igfall">Жарияланымдар жүктелмесе, <a href="{IG}">Instagram-да ашыңыз</a>.</p></div>
 </div>'''

def course_card(c):
    return f'''<a class="card link ccard rv" href="{{{{P}}}}academy/{c["slug"]}/"><figure><img src="{{{{P}}}}{c["img"]}" alt="{c["alt"]}" width="1200" height="800" loading="lazy"></figure>
 <div class="in"><span class="ctag" style="align-self:start;margin:0">{c["tag"]}</span><h3>{c["title"]}</h3><p>{c["short"]}</p><span class="more">Толығырақ</span></div></a>'''

def signup(c):
    return wa("Сәлеметсіз бе! Erzat Academy-дің «"+c["title"]+"» курсы туралы білгім келеді.")

def cmd_json(L):
    import json
    it = [dict(t="Басты бет",g="бет",u=L(""),i="~")] + [dict(t=n,g="бет",u=L(p),i="/") for p,n in NAV] + [dict(t="Байланыс",g="бет",u=L("contact/"),i="/")]
    it += [dict(t=c["title"],g="курс",u=L(f"academy/{c['slug']}/"),i="▸") for c in COURSES]
    it += [dict(t=x["t"],g="жоба",u=x.get("url") or L("projects/")+"#"+x["id"],i="◆") for x in PROJECTS]
    it += [dict(t="Оқу-әдістемелік құралдар",g="ғылым",u=L("science/")+"#books",i="§"),dict(t="Шәкірттердің жетістіктері",g="марапат",u=L("awards/"),i="★"),dict(t="WhatsApp-қа жазу",g="байланыс",u=f"https://wa.me/{WA}",i="@"),dict(t="Instagram "+IGNAME,g="байланыс",u=IG,i="@")]
    return json.dumps(it,ensure_ascii=False).replace("</","<\\/")

# ---------- pages ----------
def home():
    cicons = ["brain","bot","code"]
    courses = "".join(f'<a class="citem" href="{{{{P}}}}academy/{c["slug"]}/"><span class="ic">{ic(cicons[i%3])}</span><span><b>{c["title"]}</b><small>{c["short"]}</small></span></a>' for i,c in enumerate(COURSES))
    def kind(x):
        m=" ".join(x["meta"])
        if "Куәлік" in m: return ("c","куәлік")
        if x.get("url"): return ("","live")
        return ("w","desktop")
    proj = "".join(f'<a class="pitem" href="{x.get("url") or "{{P}}projects/#"+x["id"]}"><i class="st {kind(x)[0]}"></i><span><b>{x["t"]}</b></span><span class="ty">{kind(x)[1]}</span></a>' for x in PROJECTS)
    cats = [(n,sum(1 for a in AWARDS if a[2]==c)) for c,n in AWARD_CATS if c!="all"]
    mx = max(v for _,v in cats)
    bars = "".join(f'<div><span>{n}</span><i style="--w:{v*100//mx}%"></i><b>{v}</b></div>' for n,v in cats)
    tops = [("2021","ҚР Білім және ғылым министрінің Алғысы"),("2022","«Қазақстан ұстазы» І дәрежелі диплом"),("2022","Abilympics, DeafSkills бас сарапшысы")]
    alist = "".join(f'<div class="aitem"><span class="yr2">{y}</span><span>{t}</span></div>' for y,t in tops)
    p0 = PUBS[0]
    body = f"""<header class="hero2" id="top"><div class="wrap bento">
 <section class="tile t-prof rv" aria-label="Профиль">
  <div class="pic"><span class="badge"><i class="dot"></i>Ынтымақтастыққа ашықпын</span><img src="{{{{P}}}}{PORTRAIT}" alt="Ерзат Нұсыратұлының портреті" width="900" height="869"></div>
  <div class="pinfo">
   <span class="kick">информатика педагогі · әзірлеуші</span>
   <h1>Ерзат Нұсыратұлы</h1>
   <p class="role">Абай атындағы ҚазҰПУ аға оқытушысы, «8D01507 – Информатика» докторанты. Оқу платформалары мен бағдарламаларды өзім әзірлеймін, ЖИ мен робототехниканы сабаққа енгіземін.</p>
   <div class="ptags"><span>Python</span><span>AI / LLM</span><span>Web</span><span>LEGO EV3</span><span>EdTech</span><span>SQL</span></div>
   <div class="btns"><a class="btn p" href="{{{{P}}}}academy/">Курстар</a><a class="btn g" href="{{{{P}}}}projects/">Жобалар</a><a class="btn g" href="{{{{P}}}}contact/">Байланыс</a></div>
  </div>
 </section>
 <section class="tile t-ide ide rv" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span class="tab">teacher.py</span><span class="br">⎇ main</span></div><pre id="code"></pre></section>
 <section class="tile t-stats rv" aria-label="Қысқаша көрсеткіштер">
  <div class="stat"><b>14<em>+</em></b><span>жыл педагогикалық тәжірибе</span></div>
  <div class="stat"><b>{len(PROJECTS)}</b><span>IT жоба мен платформа</span></div>
  <div class="stat"><b>5</b><span>авторлық куәлік</span></div>
  <div class="stat"><b>{len(PUBS)}<em>+{len(BOOKS)}</em></b><span>жарияланым және оқу құралы</span></div>
  <div class="stat"><b>{len(AWARDS)}</b><span>марапат пен алғыс хат</span></div>
 </section>
 <section class="tile t-courses rv"><h2>Erzat Academy <a class="more" href="{{{{P}}}}academy/">барлығы</a></h2><div class="clist">{courses}</div></section>
 <section class="tile t-proj rv"><h2>Жобалар <span class="mono">{len(PROJECTS)} repo</span></h2><div class="plist">{proj}</div>
  <div class="legend"><span><i style="background:var(--gr)"></i>live — сайт жұмыс істеп тұр</span><span><i style="background:var(--yl)"></i>авторлық куәлік</span><span><i style="background:var(--vi)"></i>Windows бағдарламасы</span></div></section>
 <section class="tile t-aw rv"><h2>Марапаттар <a class="more" href="{{{{P}}}}awards/">{len(AWARDS)}</a></h2><div class="bars">{bars}</div><div class="alist">{alist}</div></section>
 <section class="tile t-pub pub1 rv"><h2>Соңғы жарияланым <a class="more" href="{{{{P}}}}science/">{len(PUBS)}</a></h2><div class="m">{p0[0]}</div><h3>{p0[1]}</h3><p>Абай атындағы ҚазҰПУ хабаршысы, №1 (93), 2026.</p><a class="more" href="{p0[3]}">DOI</a></section>
 <section class="tile t-sci rv"><h2>Оқу құралдары <a class="more" href="{{{{P}}}}science/#books">ISBN</a></h2><div class="alist">{"".join(f'<div class="aitem"><span class="yr2">{b["ic"]}</span><span>{b["t"]} · {b["pages"]} бет</span></div>' for b in BOOKS)}</div></section>
 <section class="tile t-contact rv"><h2>Байланыс <span class="mono">WhatsApp · Instagram</span></h2><div class="qlinks">
  <a href="https://wa.me/{WA}">{SOC["wa"]}<span>WhatsApp<small>{PHONE}</small></span></a>
  <a href="tel:+{WA}">{SOC["tel"]}<span>Телефон<small>қоңырау шалу</small></span></a>
  <a href="{IG}">{SOC["ig"]}<span>Instagram<small>{IGNAME}</small></span></a>
  <a href="{{{{P}}}}contact/">{SOC["mail"]}<span>Хат жазу<small>форма</small></span></a></div></section>
</div></header>
<section class="band soft"><div class="wrap">
 <div class="head rv"><h2>Instagram</h2><p>Сабақтан, конференциялардан және жобалардан жаңалықтар.</p></div>
 {igblock()}
</div></section>"""
    return page("index.html","Ерзат Нұсыратұлы — Erzat Academy",
        "Ерзат Нұсыратұлы — Абай атындағы ҚазҰПУ аға оқытушысы, «8D01507 – Информатика» докторанты, оқу платформалары мен бағдарламалардың әзірлеушісі. Erzat Academy: жасанды интеллект, робототехника және IT біліктілікті арттыру курстары.",
        body, search="Информатика педагогі әрі әзірлеушінің жеке сайты: developer-dashboard стиліндегі басты бет, профиль, код редакторы, көрсеткіштер, курстар, жобалар, марапаттар, байланыс; қараңғы/ашық тақырып және Ctrl+K іздеу.")

def academy():
    rows = "".join(f'''<article class="course rv{" rev" if i%2 else ""}">
  <figure><img src="{{{{P}}}}{c["img"]}" alt="{c["alt"]}" width="1200" height="800" loading="lazy"></figure>
  <div class="cbody"><span class="ctag">{c["tag"]}</span><h3>{c["title"]}</h3><p>{c["lead"]}</p>
   <ul>{"".join(f"<li>{m[1]}</li>" for m in c["mods"])}</ul>
   <div class="btns"><a class="btn p" href="{{{{P}}}}academy/{c["slug"]}/">Курс туралы толығырақ</a></div></div>
 </article>''' for i,c in enumerate(COURSES))
    body = phero("Erzat Academy","Педагогтерге, студенттер мен оқушыларға арналған авторлық курстар. Курстар 2012 жылдан бергі педагогикалық тәжірибеме, университеттегі ғылыми зерттеуіме және робототехника чемпионаттарындағы сарапшылық жұмысыма сүйенеді.",[("","Erzat Academy")]) + \
        f'''<section class="band academy"><div class="wrap">{rows}
 <p class="note">Курстың форматы, кестесі және бағасы туралы білу үшін <a href="{{{{P}}}}contact/">хабарласыңыз</a>.</p></div></section>'''
    return page("academy/index.html","Erzat Academy курстары",
        "Erzat Academy: жасанды интеллект, робототехника және педагогтерге арналған IT біліктілікті арттыру курстары. Авторы — Ерзат Нұсыратұлы.", body, active="academy/")

def course(c):
    mods = "".join(f'<div class="mod rv"><div class="ic">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>' for k,t,d in c["mods"])
    aud = "".join(f'<div>{t}<small>{d}</small></div>' for t,d in c["aud"])
    about = "".join(f"<p>{p}</p>" for p in c["about"])
    extra = ""
    if c["extra"]:
        extra = ('<section class="band"><div class="wrap"><h2 class="sec-title rv">Шәкірттерімнің нәтижелері</h2><div class="grid">'
          + "".join(f'<article class="card rv"><div class="place">{p}</div><h3>{t}</h3></article>' for p,t in c["extra"])
          + '</div><p class="note">Бұл жүлделер — білім алушылардың жетістігі, оларға жетекші ретінде дайындадым.</p></div></section>')
    others = "".join(course_card(o) for o in COURSES if o is not c)
    btns = f'<div class="btns"><a class="btn p" href="{signup(c)}">Курсқа жазылу</a><a class="btn g" href="#program">Бағдарлама</a></div>'
    body = phero(c["title"], c["lead"], [("academy/","Erzat Academy"),("",c["title"])], btns, c["img"], c["alt"]) + f'''
<section class="band"><div class="wrap two">
 <div class="lead rv"><h2 class="sec-title">Курс туралы</h2>{about}</div>
 <div class="rv"><h2 class="sec-title">Кімге арналған</h2><div class="aud">{aud}</div></div>
</div></section>
<section class="band soft" id="program"><div class="wrap"><h2 class="sec-title rv">Не үйренесіз</h2><div class="mods">{mods}</div></div></section>
{extra}
<section class="band"><div class="wrap">
 <div class="author rv"><img src="{{{{P}}}}{PORTRAIT}" alt="Ерзат Нұсыратұлы" width="160" height="160" loading="lazy">
  <div><span class="kick">Курс авторы</span><h3 style="font-size:22px">Ерзат Нұсыратұлы</h3><p>Абай атындағы ҚазҰПУ аға оқытушысы, «8D01507 – Информатика» докторанты, педагогика ғылымдарының магистрі. 2012 жылдан бері білім беру саласында.</p><a class="more" href="{{{{P}}}}about/">Мен туралы</a></div></div>
</div></section>
<section class="band soft"><div class="wrap"><h2 class="sec-title rv">Басқа курстар</h2><div class="grid">{others}</div></div></section>
{ctaband("Курсқа жазылу","Курстың форматы, кестесі және бағасы туралы WhatsApp арқылы хабарласыңыз, толық ақпарат беремін.",signup(c),"WhatsApp-қа жазу")}'''
    return page(f"academy/{c['slug']}/index.html", c["title"], c["short"]+" Erzat Academy, авторы — Ерзат Нұсыратұлы.", body, active="academy/")

def about():
    body = phero("Мен туралы","Информатика педагогі, зерттеуші және білім беру саласындағы басшы. Технология мен педагогиканы бір арнаға тоғыстырып, оқытуды заманауи әрі түсінікті етуге ұмтыламын.",[("","Мен туралы")],
                 '<div class="btns"><a class="btn p" href="{{P}}contact/">Байланысу</a></div>') + f'''
<section class="band"><div class="wrap">
 <div class="about">
  <div class="lead rv">
   <p>Сәлеметсіз бе! Мен — Ерзат Нұсыратұлы, информатика педагогімін.</p>
   <p>Кәсіби жолымды 2012 жылы «Абылай-Т» гимназиясында информатика мұғалімі болып бастадым. Кейін Алматы электромеханикалық колледжінде арнайы пәндерден сабақ бердім, Алматы технология және флористика колледжінде оқу-өндірістік шеберден директордың оқу ісі, кейін өндірістік оқыту жөніндегі орынбасарына дейін өстім.</p>
   <p>2023 жылдан бері Абай атындағы Қазақ ұлттық педагогикалық университетінде аға оқытушымын. Болашақ информатика мұғалімдерін даярлаймын және «8D01507 – Информатика» бағдарламасы бойынша докторантурада педагогтерді IT-микробіліктіліктерге оқытатын адаптивті EdTech-платформаларды зерттеймін.</p>
   <p>Робототехника бойынша Abilympics пен DeafSkills чемпионаттарында бас сарапшы болдым. Ерекше білім беру қажеттілігі бар білім алушылармен жұмыс — мен үшін маңызды бағыт: технология әр баланың мүмкіндігін ашуға қызмет етуі керек деп санаймын.</p>
 <div class="vals">
    <div class="val rv"><h3>Оқыту — практика арқылы</h3><p>Бағдарламалау мен робототехниканы нақты жобалар мен жарыстар арқылы үйретемін: білім алушы өз қолымен жасағанын жақсы түсінеді.</p></div>
    <div class="val rv"><h3>Технология — құрал</h3><p>Жасанды интеллект пен цифрлық платформалар мұғалімнің орнын баспайды, оның жұмысын күшейтеді. Осы ұстаныммен EdTech шешімдерін зерттеп, әзірлеймін.</p></div>
    <div class="val rv"><h3>Әркімге мүмкіндік</h3><p>Инклюзивті білім беру мен көп деңгейлі дифференциация — әр білім алушыға өз қарқынымен даму жолын ашады.</p></div>
   </div>
  </div>
  <aside class="aside-col rv"><figure class="me-photo"><img src="{{{{P}}}}assets/erzat-about.webp" alt="Ерзат Нұсыратұлы" width="717" height="777" loading="lazy"><figcaption><b>Ерзат Нұсыратұлы</b><span>Информатика педагогі · Алматы</span></figcaption></figure>
  <div class="facts"><dl>
   <dt>Лауазымы</dt><dd>Аға оқытушы, Абай атындағы ҚазҰПУ</dd>
   <dt>Ғылыми дәрежесі</dt><dd>Педагогика ғылымдарының магистрі</dd>
   <dt>Қазіргі зерттеуім</dt><dd>Докторантура, «8D01507 – Информатика»</dd>
   <dt>Зерттеу тақырыбы</dt><dd>Педагогтерге арналған адаптивті IT-микробіліктілік платформалары</dd>
   <dt>Тілдер</dt><dd>Қазақ тілі — ана тілі · орыс, қытай тілдері — орта деңгей · ағылшын тілі — бастапқы деңгей</dd>
   <dt>Қала</dt><dd>Алматы, Қазақстан</dd>
  </dl></div></aside>
 </div>
 <div class="chips">{"".join(f"<span>{d}</span>" for d in DIRS)}</div>
</div></section>
<section class="band soft"><div class="wrap two">
 <div class="rv"><h2>Кәсіби жол</h2><ol class="tl">{tl(WORK)}</ol></div>
 <div class="rv"><h2>Білімім</h2><ol class="tl">{tl(EDU)}</ol></div>
</div></section>
{ctaband("Ғылыми жұмыстарым","Жарияланымдарым мен зерттеу бағытым туралы толығырақ.","{{P}}science/","Ғылым бетіне өту")}'''
    return page("about/index.html","Мен туралы","Ерзат Нұсыратұлының өмірбаяны: кәсіби жолы, білімі, тілдер және ұстанымдары.", body, active="about/")

def science():
    def pub(m,t,s,u,l):
        a = f'<a href="{u}">{l}</a>' if u else ""
        return f'<article class="card rv"><div class="m">{m}</div><h3>{t}</h3><p>{s}</p>{a}</article>'
    def book(b):
        return f'''<article class="book rv"><div class="cover {b["c"]}"><span class="ic">{b["ic"]}</span><b>{b["t"]}</b><small>Ерзат Нұсыратұлы · Алматы, 2022</small></div>
  <div class="bi"><h3>{b["t"]}</h3><p class="sub">{b["sub"]}</p><p>{b["d"]}</p><div class="meta"><span>{b["pages"]} бет</span><span>ISBN {b["isbn"]}</span></div></div></article>'''
    body = phero("Ғылыми жұмыстар","Негізгі зерттеу бағытым — педагогтердің цифрлық құзыреттілігін үздіксіз дамытуға арналған адаптивті оқыту және IT-микробіліктіліктер.",[("","Ғылым")]) + f'''
<section class="band"><div class="wrap two">
 <div class="lead rv"><h2 class="sec-title">Зерттеу бағыты</h2>
  <p>Докторантурада («8D01507 – Информатика», Абай атындағы ҚазҰПУ) педагогтерді IT-микробіліктіліктерге оқытуға арналған адаптивті EdTech-платформаларды зерттеймін. Мақсатым — әр педагогтің өз деңгейі мен қажеттілігіне бейімделетін, қысқа модульдерден тұратын үздіксіз кәсіби даму жүйесін ұсыну.</p>
  <p>Бұған дейін ерекше білімді қажет ететін тұлғаларды оқытудағы көп деңгейлі дифференциация технологиясын зерттедім. Зерттеу нәтижелері Erzat Academy курстарында және авторлық бағдарламаларымда қолданылады.</p></div>
 <aside class="facts rv"><dl>
  <dt>Докторантура</dt><dd>«8D01507 – Информатика», Абай атындағы ҚазҰПУ</dd>
  <dt>Ғылыми дәрежесі</dt><dd>Педагогика ғылымдарының магистрі</dd>
  <dt>Жарияланымдар</dt><dd>{len(PUBS)} мақала мен баяндама, {len(BOOKS)} оқу-әдістемелік құрал</dd>
  <dt>Авторлық куәліктер</dt><dd>5 компьютерлік бағдарлама</dd>
 </dl></aside>
</div></section>
<section class="band soft"><div class="wrap"><div class="head rv"><h2>Жарияланымдар</h2><p>Ғылыми мақалалар, конференция баяндамалары және республикалық басылымдардағы әдістемелік мақалалар.</p></div><div class="grid">{"".join(pub(*p) for p in PUBS)}</div></div></section>
<section class="band" id="books"><div class="wrap"><div class="head rv"><h2>Оқу-әдістемелік құралдар</h2><p>Алматы технология және флористика колледжінің әдістемелік кеңесі ұсынған, ISBN берілген авторлық құралдар (құрастырушы — Ерзат Нұсыратұлы, 2022).</p></div>
 <div class="books">{"".join(book(b) for b in BOOKS)}</div></div></section>
{ctaband("IT жобаларым","Зерттеу нәтижесінде әзірленген бағдарламалар мен порталдар.","{{P}}projects/","Жобаларды көру")}'''
    return page("science/index.html","Ғылыми жұмыстар","Ерзат Нұсыратұлының ғылыми жарияланымдары мен зерттеу бағыты: адаптивті EdTech-платформалар, IT-микробіліктіліктер, инклюзивті білім беру.", body, active="science/")

def projects():
    def row(p):
        meta = "".join(f"<span>{m}</span>" for m in p["meta"])
        url = f'<a class="more" href="{p["url"]}">{p["ul"]}</a>' if p.get("url") else ""
        feat = ("<ul class=\"feat\">" + "".join(f"<li>{x}</li>" for x in p["f"]) + "</ul>") if p.get("f") else ""
        note = f'<p class="pnote">{p["n"]}</p>' if p.get("n") else ""
        return f'<article class="proj-row rv" id="{p["id"]}"><div class="ic">{p["ic"]}</div><div><h3>{p["t"]}</h3><div class="meta">{meta}</div><p>{p["d"]}</p>{feat}{note}{url}</div></article>'
    chips = "".join(f'<a href="#{p["id"]}">{p["t"]}</a>' for p in PROJECTS)
    body = phero("IT жобалар","Сабақта және зерттеуде пайдалануға арналған бағдарламалар, оқу платформалары мен сайттар. Олардың бесеуіне Қазақстан Республикасының авторлық құқық объектісіне куәлік берілген.",[("","Жобалар")],
                 f'<div class="jump">{chips}</div>') + f'''
<section class="band"><div class="wrap"><div class="pgrid">{"".join(row(p) for p in PROJECTS)}</div></div></section>
{ctaband("Бірлескен жоба жасайық","Білім беруге арналған цифрлық өнім, портал немесе ЖИ-шешім бойынша идеяңыз болса, хабарласыңыз.","{{P}}contact/","Байланысу")}'''
    return page("projects/index.html","IT жобалар","Ерзат Нұсыратұлының IT жобалары: IT Қадам, Абай әлемі, Сөз мұрасы, 100 Ойын, Қазақ ою-өрнегі, Ата мұра ойындары, CodeEval AI, Education Robots, Ертегі әлемі.", body, active="projects/")

def awards():
    lab = dict(AWARD_CATS)
    def fig(i,x):
        k,y,c,t,title,why = x
        yy = y if y.isdigit() else ""
        return (f'<figure class="aw-card rv" data-cat="{c}"><button type="button" data-i="{i}" data-src="{{{{P}}}}assets/awards/{k}.webp" aria-label="Үлкейту: {title}">'
                f'<img src="{{{{P}}}}assets/awards/t/{k}.webp" alt="{title}" loading="lazy" decoding="async"></button>'
                f'<figcaption><span class="awt">{t}{" · "+yy if yy else ""}</span><b>{title}</b>{"<span class=why>"+why+"</span>" if why else ""}</figcaption></figure>')
    cnt = {c:sum(1 for x in AWARDS if x[2]==c) for c,_ in AWARD_CATS}; cnt["all"]=len(AWARDS)
    chips = "".join(f'<button type="button" class="fchip{" on" if c=="all" else ""}" data-f="{c}" aria-pressed="{"true" if c=="all" else "false"}">{n} <i>{cnt[c]}</i></button>' for c,n in AWARD_CATS)
    gal = "".join(fig(i,x) for i,x in enumerate(AWARDS))
    st = "".join(f'<article class="card rv"><div class="place">{p}</div><h3>{t}</h3><div class="m">{y}</div></article>' for p,t,y in STUD)
    body = phero("Марапаттар мен алғыс хаттар","Мемлекеттік, қалалық және қоғамдық ұйымдардың бағалауы, чемпионаттардағы сарапшылық жұмыс және шәкірттерімнің жетістіктері. Әр құжатты басып, үлкейтіп көруге болады.",[("","Марапаттар")]) + f'''
<section class="band"><div class="wrap">
 <div class="hl" style="margin-bottom:44px">
  <div class="card rv"><b class="big">2021</b><h3>Министрдің Алғысы</h3><p>ҚР Білім және ғылым министрі А. Аймағамбетов — ТжКБ жүйесін дамытуға қосқан жеке үлесі үшін.</p></div>
  <div class="card rv"><b class="big">І</b><h3>«Қазақстан ұстазы»</h3><p>Республикалық журналдың І дәрежелі дипломдары, 2021 және 2022 жылдар.</p></div>
  <div class="card rv"><b class="big">2022</b><h3>Бас сарапшы</h3><p>Abilympics Almaty және DeafSkills Almaty чемпионаттары, «Робототехника» құзыреттілігі.</p></div>
 </div>
 <div class="head rv"><h2>Барлық марапаттар</h2><p>{len(AWARDS)} құжат, жылы бойынша реттелген.</p></div>
 <div class="filters rv" role="group" aria-label="Марапат түрі">{chips}</div>
 <div class="awg" id="awg">{gal}</div>
</div></section>
<section class="band soft"><div class="wrap">
 <div class="head rv"><h2>Шәкірттерімнің жетістіктері</h2><p>Жетекшілік еткен және жарысқа дайындаған білім алушыларымның нәтижелері.</p></div>
 <div class="grid">{st}</div>
 <p class="note">Бұл жүлделер — білім алушылардың жетістігі. Шәкірттердің жеке деректерін қорғау үшін дипломдардың суреттері жарияланбады.</p>
</div></section>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Құжатты қарау">
 <button type="button" class="lb-x" aria-label="Жабу">×</button>
 <button type="button" class="lb-p" aria-label="Алдыңғы">‹</button>
 <figure><img alt=""><figcaption></figcaption></figure>
 <button type="button" class="lb-n" aria-label="Келесі">›</button>
</div>
{ctaband("Робототехника курсы","Шәкірттерімді жарыстарға дайындаған тәжірибем негізінде жасалған курс.","{{P}}academy/robotics/","Курс туралы")}'''
    return page("awards/index.html","Марапаттар","Ерзат Нұсыратұлының марапаттары мен алғыс хаттары: министрдің Алғысы, «Қазақстан ұстазы» дипломдары, Abilympics пен DeafSkills бас сарапшысы, шәкірттердің жетістіктері.", body, active="awards/")

def contact():
    opts = "".join(f"<option>{c['title']}</option>" for c in COURSES) + "<option>Ғылыми ынтымақтастық</option><option>Бірлескен жоба</option><option>Семинар немесе дәріс</option><option>Басқа сұрақ</option>"
    body = phero("Байланыс","Курсқа жазылу, ғылыми ынтымақтастық, бірлескен жоба немесе семинар бойынша хабарласыңыз. Ең жылдам жол — WhatsApp.",[("","Байланыс")]) + f'''
<section class="band"><div class="wrap ctwo">
 <div class="rv"><h2 class="sec-title">Байланыс деректері</h2>{contacts(light=True)}</div>
 <form class="form rv" id="waform" novalidate>
  <h2 class="sec-title" style="margin:0">WhatsApp-қа хат жазу</h2>
  <label>Атыңыз<input id="f-name" name="name" autocomplete="name" required></label>
  <label>Тақырып<select id="f-topic" name="topic">{opts}</select></label>
  <label>Хабарлама<textarea id="f-msg" name="msg" placeholder="Сұрағыңызды жазыңыз"></textarea></label>
  <button class="btn p" type="submit">WhatsApp-та ашу</button>
  <small id="f-note">Батырманы басқанда WhatsApp ашылады, хабарламаңыз дайын тұрады. Жіберу батырмасын өзіңіз басасыз.</small>
 </form>
</div></section>
<section class="band soft"><div class="wrap">
 <div class="head rv"><h2>Instagram</h2><p>Сабақтан, конференциялардан және жобалардан жаңалықтарымды осы парақшада бөлісемін.</p></div>
 {igblock("Instagram парақшам")}
</div></section>'''
    return page("contact/index.html","Байланыс","Ерзат Нұсыратұлымен байланыс: WhatsApp, телефон, Instagram.", body, active="contact/")

def notfound():
    body = phero("Бет табылмады","Сіз іздеген бет жоқ немесе басқа мекенжайға көшірілген.",[("","404")],
                 '<div class="btns"><a class="btn p" href="/">Басты бетке</a><a class="btn g" href="/academy/">Курстар</a></div>')
    page("404.html","Бет табылмады","Бет табылмады.", body)
    f = os.path.join(ROOT, "404.html"); s = open(f, encoding="utf8").read()
    s = s.replace('href="assets/','href="/assets/').replace('src="assets/','src="/assets/').replace('href="./"','href="/"')
    for pth,_ in NAV + [("contact/","")]:
        s = s.replace(f'href="{pth}"', f'href="/{pth}"')
    open(f, "w", encoding="utf8").write(s)

def assets():
    css = open(os.path.join(B,"style.css"),encoding="utf8").read()
    open(os.path.join(ROOT,"assets","site.css"),"w",encoding="utf8").write(css)
    js = open(os.path.join(B,"site.js"),encoding="utf8").read().replace("__WA__", WA)
    open(os.path.join(ROOT,"assets","site.js"),"w",encoding="utf8").write(js)

def seo(urls):
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
    open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nDisallow: /_build/\nSitemap: {SITE}sitemap.xml\n")
    llms()

def llms():
    """llms.txt: ChatGPT сияқты ЖИ-ассистенттер сайтты оңай оқуы үшін бүкіл мазмұнның мәтіндік нұсқасы."""
    L = ["# Ерзат Нұсыратұлы — Erzat Academy", "",
         "> Информатика педагогі, Абай атындағы Қазақ ұлттық педагогикалық университетінің аға оқытушысы, «8D01507 – Информатика» докторанты, педагогика ғылымдарының магистрі. Erzat Academy авторы: жасанды интеллект, робототехника және педагогтерге арналған IT біліктілікті арттыру курстары. Алматы, Қазақстан.", "",
         f"Сайт: {SITE}", f"Байланыс: телефон / WhatsApp {PHONE}" + (f", пошта {MAIL}" if MAIL else "") + f", Instagram {IG}", "",
         "## Беттер"] + [f"- {u}" for u in PAGES_FOR_LLMS] + ["", "## Кәсіби жол"]
    L += [f"- {y}: {t} — {o}" for y,t,o in WORK] + ["", "## Білімі"] + [f"- {y}: {t} — {o}" for y,t,o in EDU]
    L += ["", "## Erzat Academy курстары"] + [f"- {c['title']}: {c['short']} ({SITE}academy/{c['slug']}/)" for c in COURSES]
    L += ["", "## Жарияланымдар"] + [f"- {m}. «{t.strip('«»')}». {d}" + (f" {u}" if u else "") for m,t,d,u,_ in PUBS]
    L += ["", "## Оқу-әдістемелік құралдар"] + [f"- «{b['t']}», Алматы, 2022, {b['pages']} бет, ISBN {b['isbn']}. {b['d']}" for b in BOOKS]
    L += ["", "## IT жобалар және авторлық куәліктер"] + [f"- {x['t']} ({', '.join(x['meta'])}): {x['d']}" + (f" {x['url']}" if x.get('url') else "") for x in PROJECTS]
    L += ["", "## Марапаттар мен алғыс хаттар"] + [f"- {y if y.isdigit() else 'Жылы көрсетілмеген'}: {t} — {ti}" + (f" ({w})" if w else "") for k,y,c,t,ti,w in AWARDS]
    L += ["", "## Шәкірттердің жетістіктері (жетекшісі — Ерзат Нұсыратұлы)"] + [f"- {p}: {t} ({y})" for p,t,y in STUD]
    L += ["", "## Кәсіби бағыттар", ", ".join(DIRS), ""]
    open(os.path.join(ROOT,"llms.txt"),"w",encoding="utf8").write("\n".join(L))

def build_all(G):
    globals().update({k:v for k,v in G.items() if not k.startswith("__")})
    assets()
    urls = [home(), academy()] + [course(c) for c in COURSES] + [about(), science(), projects(), awards(), contact()]
    notfound()
    globals()["PAGES_FOR_LLMS"] = urls
    seo(urls)
    print("built", len(urls), "pages", "(email shown)" if MAIL else "(no email)")
