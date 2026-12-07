# -*- coding: utf-8 -*-
import os, json, shutil, re, html
from data import *
OUT='site'; SRC='src'
E=html.escape
def J(o): return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
I=lambda d,fill=False:f'<svg viewBox="0 0 24 24" fill="{"currentColor" if fill else "none"}" stroke="{"none" if fill else "currentColor"}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
IC={
 'phone':I('<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',True),
 'text':I('<path d="M12 3C6.5 3 2 6.6 2 11c0 2.4 1.3 4.6 3.4 6.1L4.5 21l4.3-2.4c1 .3 2.1.4 3.2.4 5.5 0 10-3.6 10-8s-4.5-8-10-8z"/>',True),
 'mail':I('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 'clear':I('<path d="M3 20h18M5 20l3-7 3 4 3-6 5 9"/><circle cx="17" cy="6" r="2"/>'),
 'haul':I('<path d="M2 16V8h11v8M13 11h4l4 3v2h-8"/><circle cx="6" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>'),
 'fence':I('<path d="M5 21V6l2-3 2 3v15M15 21V6l2-3 2 3v15M3 10h18M3 16h18"/>'),
 'stairs':I('<path d="M3 21h5v-5h5v-5h5V6h3M3 21V9"/>'),
 'demo':I('<path d="M14 4l6 6-3 3-6-6zM11 7L3 15l6 6 8-8"/><path d="M6 18l3 3"/>'),
 'tools':I('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>'),
 'check':I('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
 'pin':I('<path d="M12 22s7-7.5 7-13A7 7 0 0 0 5 9c0 5.5 7 13 7 13z"/><circle cx="12" cy="9" r="2.5"/>'),
 'clock':I('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'menu':I('<path d="M4 7h16M4 12h16M4 17h10"/>'),
 'down':I('<path d="M6 9l6 6 6-6"/>'),
 'left':I('<path d="M15 5l-7 7 7 7"/>'),'right':I('<path d="M9 5l7 7-7 7"/>'),
 'fb':I('<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v7h4v-7h3l1-4h-4V8z"/>',True),
 'x':I('<path d="M6 6l12 12M18 6L6 18"/>'),
 'arrow':I('<path d="M4 12h15M13 6l6 6-6 6"/>'),
}
TELH=f'tel:{TEL}'; SMS=f'sms:{TEL}'
def btn_call(cls='bl',label=None): return f'<a class="btn {cls}" href="{TELH}">{IC["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_text(cls='gh',label=None): return f'<a class="btn {cls}" href="{SMS}">{IC["text"]}<span>{label or "Text H1 a photo"}</span></a>'
def img(key,cls='',eager=False,sizes='(max-width:760px) 92vw, 44vw'):
    alt,w,h=P[key]
    ld='loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="img/{key}-800.webp" srcset="img/{key}-800.webp 800w, img/{key}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {ld} decoding="async">'
def fig(key,cls='ph',eager=False,sizes='(max-width:760px) 92vw, 44vw'):
    return f'<figure class="{cls}">{img(key,eager=eager,sizes=sizes)}</figure>'
NAV=[('services.html','Services'),('reviews.html','Reviews'),('photos.html','Photos'),('about.html','About'),('contact.html','Contact')]
def brand(dark=False):
    return f'<a class="brand" href="index.html" aria-label="{E(NAME)} home"><img src="img/{"emblem-blue-light" if dark else "emblem-blue"}.svg" alt="" width="48" height="48"><span><b>H1 SERVICES</b><small>Conroe, Texas</small></span></a>'
def header(cur):
    dd=''.join(f'<a href="services/{s["slug"]}.html"><span class="ico">{IC[s["icon"]]}</span><span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span></a>' for s in S)
    links=''
    for h,l in NAV:
        ac=' aria-current="page"' if cur==h else ''
        if h=='services.html':
            links+=f'<div class="dd"><a href="{h}"{ac}>{l}</a><button class="dd-btn" type="button" aria-expanded="false" aria-label="Show all services">{IC["down"]}</button><div class="dd-panel">{dd}</div></div>'
        else: links+=f'<a href="{h}"{ac}>{l}</a>'
    msub=''.join(f'<a href="services/{s["slug"]}.html">{E(s["name"])}</a>' for s in S)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="tape" aria-hidden="true"><i></i></div>
<header class="hd"><div class="wrap">{brand()}
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hd-r"><span class="open"><i></i>Open 24 hours</span><a class="btn bl hcall" href="{TELH}">{IC["phone"]}<span><small>Call or text</small><em>{PHONE}</em></span></a><button class="mtog" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu">{IC["menu"]}</button></div></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><a href="index.html">Home</a><button class="acc" type="button" aria-expanded="false">Services {IC["down"]}</button><div class="sub" hidden><a href="services.html">All services</a>{msub}</div><a href="reviews.html">Reviews</a><a href="photos.html">Photos</a><a href="about.html">About</a><a href="contact.html">Contact</a><div class="ctas">{btn_call()}{btn_text()}</div></nav>'''
def footer(cta,qh):
    sv=''.join(f'<li><a href="services/{s["slug"]}.html">{E(s["name"])}</a></li>' for s in S)
    return f'''<section class="cta-band" aria-labelledby="cta-h"><div class="ghost" aria-hidden="true">BUILD IT ONCE</div><div class="wrap">
<p class="kick pen">Measure twice, call once</p>
<h2 id="cta-h">{E(cta[0])}</h2><p class="lead">{E(cta[1])}</p>
<div class="ctas">{btn_call('bl xl')}{btn_text('lt xl','Text H1 a photo')}<a class="btn gh xl" href="{qh}"><span>Get a price</span></a></div>
</div></section>
<footer class="ft"><div class="wrap"><div class="cols">
<div class="fbx">{brand(True)}<p>Land clearing, debris pickup, fencing, porches and ramps, demolition, cleanouts and property maintenance, based in Conroe, Texas.</p><p class="socs"><a class="soc" href="{FB}" rel="noopener">{IC["fb"]}<span>H1 Services on Facebook</span></a><a class="soc" href="{YELP}" rel="noopener"><span>H1 Services on Yelp</span></a></p></div>
<div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Pages</h4><ul><li><a href="index.html">Home</a></li><li><a href="services.html">All services</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="photos.html">Photos</a></li><li><a href="about.html">About H1</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Call or text</h4><a class="big" href="{TELH}">{PHONE}</a><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Open 24 hours, 7 days a week</p><p>Conroe, TX 77306</p></div>
</div><div class="legal"><span>© <span data-year>2026</span> {E(NAME)}. Conroe, Texas.</span><span class="egg">psst… type “measure”</span></div></div></footer>
<div class="mbar" role="region" aria-label="Call, text or get a price">{btn_call('bl','Call')}{btn_text('lt','Text')}<a class="btn gh" href="{qh}"><span>Get a price</span></a></div>
<div class="demo">Design preview by RGWebD <button type="button" aria-label="Dismiss design preview label">×</button></div>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800;900&family=Barlow:ital,wght@0,400;0,500;0,600;0,700;1,500&family=Caveat:wght@600;700&display=swap" rel="stylesheet">'
DAYS=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
def biz():
    return {"@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":NAME,"url":BASE,"telephone":"+1-936-520-9639","email":EMAIL,
     "image":[BASE+"img/rampdeck.webp",BASE+"img/crew.webp"],"logo":BASE+"img/logo-h-light.png","priceRange":"$",
     "address":{"@type":"PostalAddress","addressLocality":"Conroe","addressRegion":"TX","postalCode":"77306","addressCountry":"US"},
     "areaServed":{"@type":"City","name":"Conroe, TX"},
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":DAYS,"opens":"00:00","closes":"23:59"}],
     "sameAs":[FB,YELP],"description":"Land clearing and site prep, debris pickup and hauling, fencing and gates, porches, decks, ramps and stairs, demolition and cleanouts, and property maintenance in Conroe, Texas.",
     "slogan":"Quality Work & Reliable Service","knowsAbout":[s['name'] for s in S],
     "contactPoint":[{"@type":"ContactPoint","telephone":"+1-936-520-9639","contactType":"customer service","email":EMAIL,"areaServed":"US-TX","availableLanguage":"English"}],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"H1 Services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+f"services/{s['slug']}.html"}} for s in S]}}
def reviews_ld():
    return [{"@type":"Review","itemReviewed":{"@id":BASE+"#business"},"author":{"@type":"Person","name":n},"datePublished":d,"reviewBody":t,"publisher":{"@type":"Organization","name":"Facebook"}} for n,d,t in R.values()]
def faq_ld(items): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def md(t): return E(t).replace(E(PHONE),f'<a href="{TELH}">{E(PHONE)}</a>')
def faq_html(items,hid='faq-h',title='Questions people ask H1'):
    qs=''.join(f'<details class="fq" data-r><summary><h3>{E(q)}</h3><span class="kn" aria-hidden="true"></span></summary><p>{md(a)}</p></details>' for q,a in items)
    return f'<section class="sec faq" aria-labelledby="{hid}"><div class="wrap narrow"><p class="kick pen">Straight answers</p><h2 id="{hid}">{E(title)}</h2>{qs}</div></section>'
def chalk(): return '<svg class="chalk" viewBox="0 0 400 14" preserveAspectRatio="none" aria-hidden="true"><path d="M2 8 L398 6" stroke="#1F5BD1" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 0"/><path d="M30 10 l6 -4 M140 9 l4 3 M260 5 l5 4 M350 8 l4 -3" stroke="#1F5BD1" stroke-width="2" opacity=".5"/></svg>'
def page(path,title,desc,body,cur='',ld=None,cta=('Got a job that needs doing?','Call or text a photo and the address. You’ll get a quick answer and a price before any work starts.'),crumbs=None,home=False,ptype='WebPage'):
    assert 46<=len(title)<=62,(path,len(title),title)
    assert 115<=len(desc)<=155,(path,len(desc),desc)
    depth=path.count('/'); pre='../'*depth
    canon=BASE+('' if path=='index.html' else path)
    graph=[biz(),{"@type":"WebSite","@id":BASE+"#website","name":NAME,"url":BASE,"publisher":{"@id":BASE+"#business"},"inLanguage":"en-US"}]
    wp={"@type":ptype,"@id":canon+"#webpage","url":canon,"name":title,"description":desc,"inLanguage":"en-US","isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#business"},"primaryImageOfPage":{"@type":"ImageObject","url":BASE+"img/og.jpg"},"dateModified":"2026-12-07"}
    if re.search(r'class="[^"]*\banswer\b',body): wp["speakable"]={"@type":"SpeakableSpecification","cssSelector":[".answer","h1"]}
    graph.append(wp)
    if crumbs: graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+(u if u!='index.html' else '')} for i,(n,u) in enumerate(crumbs)]})
    if ld: graph+=ld
    qh='#quote' if 'id="quote"' in body else 'contact.html#quote'
    intro=''
    if home:
        intro=f'''<div class="snap" hidden aria-hidden="true"><button class="sk" type="button">Skip</button><svg class="cl" viewBox="0 0 1000 40" preserveAspectRatio="none"><line x1="0" y1="20" x2="1000" y2="20"/></svg><div class="dust"></div><img class="ens" src="img/emblem-blue.svg" alt="" width="200" height="200"><p class="st"><span>Measure twice.</span> <span>Build once.</span></p></div>'''
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#141414">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="icon" href="img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/favicon-180.png">
{FONTS}<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":graph})}</script></head>
<body{' class="home"' if home else ''}>{intro}<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".012 .32" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .16  0 0 0 .55 0"/></filter></svg>{header(cur)}<main id="main">{body}</main>{footer(cta,qh)}<script src="script.js" defer></script></body></html>'''
    h=h.replace('href="index.html"','href="__HOME__"')
    if depth:
        h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|\.\./|/|__HOME__)([^"]+)"',lambda m:f'{m.group(1)}="{pre}{m.group(2)}"',h)
        h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+', '.join(pre+x.strip() for x in m.group(1).split(','))+'"',h)
        h=re.sub(r"url\('img/",f"url('{pre}img/",h)
    h=h.replace('href="__HOME__"','href="'+(pre or './')+'"')
    os.makedirs(os.path.dirname(os.path.join(OUT,path)) or OUT,exist_ok=True)
    open(os.path.join(OUT,path),'w').write(h)
def crumbs_html(cr):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{E(n)}</a>' if i<len(cr)-1 else f'<span aria-current="page">{E(n)}</span>' for i,(n,u) in enumerate(cr))+'</nav>'
def note(k,i=0):
    n,d,t=R[k]
    rot=[-1.6,1.2,-.8,1.8][i%4]
    return f'<figure class="note" style="--r:{rot}deg" data-r><span class="nail" aria-hidden="true"></span><span class="nail r" aria-hidden="true"></span><p class="nh pen" aria-hidden="true">Recommends H1 ✓</p><blockquote>{E(t)}</blockquote><div class="who"><span class="av" aria-hidden="true">{E(n[0])}</span><span>{E(n)}<small>Facebook recommendation · {E(d)}</small></span></div></figure>'
def notes(keys): return '<div class="notes">'+''.join(note(k,i) for i,k in enumerate(keys))+'</div>'
def quote_form(svc=None,hid='quote-h',title='Get a price from H1'):
    opts='<option value="">Choose a service</option>'+''.join(f'<option value="{E(x["name"])}"{" selected" if x["slug"]==svc else ""}>{E(x["name"])}</option>' for x in S)+'<option value="A few different jobs">A few different jobs</option>'
    return f'''<form class="qf" id="quote" action="{SMS}" method="get" data-qf aria-labelledby="{hid}">
<div class="qf-h"><span class="ltag" aria-hidden="true">H1<br><small>No. 1</small></span><div><h2 id="{hid}">{E(title)}</h2><p>Fill this in and it opens a text to {PHONE} with everything written out. Add photos in your messages app before you send.</p></div></div>
<div class="row"><div><label for="q-name">Your name</label><input id="q-name" name="name" type="text" autocomplete="name" required></div><div><label for="q-phone">Phone number</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="row"><div><label for="q-svc">What do you need?</label><select id="q-svc" name="service">{opts}</select></div><div><label for="q-where">Address or area</label><input id="q-where" name="where" type="text" autocomplete="street-address" placeholder="e.g. Conroe, TX 77306"></div></div>
<div><label for="q-msg">Tell H1 about the job</label><textarea id="q-msg" name="message" rows="4" placeholder="How big, what’s there now, what you’d like done…"></textarea></div>
<div class="qf-b"><button class="btn bl" type="submit">{IC["text"]}<span>Text my job to H1</span></button><a class="btn gh" href="mailto:{EMAIL}" data-mail>{IC["mail"]}<span>Email it instead</span></a></div>
<p class="fine">No middleman. Your message goes straight to the H1 Services phone.</p></form>'''
def gate(keys,eager=True):
    n=7
    data=E(J([{"s":f"img/{k}-800.webp","a":P[k][0]} for k in keys]))
    pk=''.join(f'<span class="pk" style="--i:{i}"><i class="f"></i><i class="b"></i></span>' for i in range(n))
    return f'''<div class="gate" data-gate='{data}' role="region" aria-roledescription="carousel" aria-label="H1 job photos">
<span class="post l" aria-hidden="true"></span><span class="post r" aria-hidden="true"></span>
<div class="panel" style="--n:{n};--img:url('img/{keys[0]}-800.webp')" role="img" aria-label="{E(P[keys[0]][0])}">{pk}</div>
<link rel="preload" as="image" href="img/{keys[0]}-800.webp">
<div class="gate-ctl"><button type="button" data-gnav="-1" aria-label="Previous photo">{IC["left"]}</button><span class="gn" aria-live="polite"><b data-n>1</b> / {len(keys)}</span><button type="button" data-gnav="1" aria-label="Swing the gate to the next photo">{IC["right"]}</button></div></div>'''
def fence_tool():
    kinds=['New privacy fence','Other new fence','Fence repair','Paint or stain','Weatherproofing']
    ch=''.join(f'<label class="chip"><input type="radio" name="fk" value="{E(k)}"{" checked" if i==0 else ""}><span>{E(k)}</span></label>' for i,k in enumerate(kinds))
    return f'''<div class="ftool" data-ftool>
<div class="ft-tape" aria-hidden="true"><span class="case"><img src="img/emblem-light.svg" alt="" width="40" height="40"></span><span class="blade"><i></i></span><span class="hook"></span></div>
<div class="ft-ctl">
<label for="ft-len" class="lbl">How many feet of fence? <output id="ft-out" for="ft-len"><b>120</b> ft</output></label>
<input id="ft-len" type="range" min="10" max="600" step="10" value="120">
<div class="ft-row"><span class="lbl" id="ft-g-l">Gates</span><div class="step" role="group" aria-labelledby="ft-g-l"><button type="button" data-g="-1" aria-label="One fewer gate">−</button><output id="ft-g">1</output><button type="button" data-g="1" aria-label="One more gate">+</button></div></div>
<fieldset><legend class="lbl">What kind of fence job?</legend><div class="chips">{ch}</div></fieldset>
<p class="ft-sum" aria-live="polite" data-fsum>About 120 ft of new privacy fence with 1 gate.</p>
<div class="ctas"><a class="btn bl" href="{SMS}" data-fsms>{IC["text"]}<span>Text this to H1</span></a><button type="button" class="btn gh" data-fform><span>Add it to the quote form</span></button></div>
<p class="fine">This doesn’t price anything. It just writes the text for you, so H1 has the numbers to give you a real price.</p></div></div>'''
def svc_card(s,ph=True,i=0):
    p=f'<div class="bimg">{img(ph,sizes="(max-width:760px) 92vw, 30vw")}</div>' if ph else ''
    return f'<a class="board" href="services/{s["slug"]}.html" data-r style="--d:{i*70}ms">{p}<span class="stamp" aria-hidden="true">H1 · No.{i+1}</span><span class="bico">{IC[s["icon"]]}</span><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="go">See the work {IC["arrow"]}</span></a>'
MARQ=['Land clearing','Debris pickup','Fencing & gates','Porches','Wheelchair ramps','Stairs & railings','Decks','Demolition','Cleanouts','Site prep & grading','Gutter cleaning','Yard cleanup']
def marquee():
    items=''.join(f'<span>{E(m)}</span><b aria-hidden="true">H1</b>' for m in MARQ)
    return f'<div class="stampband" aria-label="Services"><div class="sb-t"><div class="sb-in">{items}</div><div class="sb-in" aria-hidden="true">{items}</div></div></div>'
def counters():
    c=[('4','of 4','recommend H1 on Facebook'),('24','hrs','open, as listed on Facebook'),('7','days','a week, call or text'),('1','number','for every job: call or text')]
    return '<div class="meas">'+''.join(f'<div class="m" data-r><div class="mv"><b data-count="{v}">{v}</b><span>{E(u)}</span></div><i class="ticks" aria-hidden="true"></i><p>{E(t)}</p></div>' for v,u,t in c)+'</div>'
PROC=[('Message or call','Call or text '+PHONE+' with the job, the address and a photo or two.'),('Quick response','You hear back fast. Reviewers mention it.'),('Price you agree on','You get a price and agree on it before work starts.'),('Show up & do it','H1 shows up with the truck, trailer and tools and does the job right.'),('Clean up & haul','The mess leaves on the dump trailer. You keep the finished work.')]
def process():
    st=''.join(f'<li data-r style="--d:{i*90}ms"><span class="mk">{i+1}</span><h3>{E(a)}</h3><p>{md(b)}</p></li>' for i,(a,b) in enumerate(PROC))
    return f'<ol class="proc">{st}</ol>'
def home():
    gk=['rampdeck','porch','crew','cleared','deckpool','gutted']
    bk={'land-clearing':'field','debris-pickup':'brush','fencing':'lattice','porches-decks-ramps':'stairs','demolition-cleanouts':'deckdemo','property-maintenance':'overgrown'}
    cards=''.join(svc_card(s,bk[s['slug']],i) for i,s in enumerate(S))
    work=''.join(f'<a class="wk" href="photos.html">{img(k,sizes="(max-width:760px) 46vw, 22vw")}</a>' for k in ['ramp','steps','scrap','emptyroom','lawn','porchbuild'])
    body=f'''<section class="hero" aria-labelledby="h1"><div class="wrap hero-g">
<div class="hero-c"><p class="kick pen">Conroe, TX · open 24 hours</p>
<h1 id="h1"><span class="sr">H1 Services: land clearing, debris pickup, fencing and construction in Conroe, TX. </span><span aria-hidden="true" class="hl"><span>Clear it.</span> <span>Haul it.</span> <span class="b">Build it.</span></span></h1>
{chalk()}
<p class="lead answer">H1 Services is a Conroe, Texas outfit that clears land, picks up and hauls debris, and builds fences, porches, ramps and stairs. Call or text <a href="{TELH}">{PHONE}</a> any time with a photo of the job and get a quick answer and a price you agree on.</p>
<div class="ctas">{btn_call('bl xl')}{btn_text('gh xl')}<a class="btn ln" href="#quote"><span>Get a price</span></a></div>
<ul class="trust"><li>{IC["check"]}4 of 4 recommend on Facebook</li><li>{IC["clock"]}Open 24 hours, 7 days</li><li>{IC["pin"]}Based in Conroe, TX 77306</li></ul></div>
<div class="hero-p">{gate(gk)}</div></div></section>
{marquee()}
<section class="sec" aria-labelledby="svc-h"><div class="wrap"><div class="sh"><p class="kick pen">Six trades, one number</p><h2 id="svc-h">What does H1 Services do?</h2>
<p class="answer">H1 Services does six kinds of work around Conroe: land clearing and site prep, debris pickup and hauling, fencing and gates, porches, decks, ramps and stairs, demolition and cleanouts, and property maintenance and repairs. Their own flyer sums it up as “Quality Work &amp; Reliable Service.”</p></div>
<div class="boards">{cards}</div><p class="more"><a class="btn ln" href="services.html"><span>See all H1 services</span></a></p></div></section>
<section class="sec measure" aria-labelledby="ft-h"><div class="wrap two"><div><p class="kick pen">Size up your fence</p><h2 id="ft-h">How much fence do you need?</h2>
<p class="answer">Pull the tape out to roughly how many feet of fence you need, add your gates and pick the kind of job. It writes a text to H1 with the numbers, and you get a real price back.</p>
<p>H1 builds new fences for homes and businesses, including privacy fences, and repairs, paints, stains and weatherproofs the ones you already have. A rough length is plenty to start with; you can always send a photo of the yard with it.</p></div>
{fence_tool()}</div></section>
<section class="sec ink" aria-labelledby="m-h"><div class="wrap"><p class="kick pen">By the numbers, measured honestly</p><h2 id="m-h">Why do neighbors call H1?</h2>
<p class="answer">Because H1 answers quickly, agrees on a price up front and does the job right. All four people who left a Facebook recommendation recommend H1, and their words are below, unedited.</p>{counters()}</div></section>
<section class="sec" aria-labelledby="rv-h"><div class="wrap"><div class="sh"><p class="kick pen">Notes from the job site</p><h2 id="rv-h">What do customers say about H1 Services?</h2>
<p class="answer">Customers call H1 reliable, fast, professional and affordable. One wrote that she “couldn’t be happier” with her new privacy fence; another said she got a quick response and a price she agreed to before the work began.</p></div>
{notes(['brenda','ladawn','vickie','glenna'])}<p class="more"><a class="btn ln" href="reviews.html"><span>Read every review</span></a></p></div></section>
<section class="sec paper" aria-labelledby="pr-h"><div class="wrap"><div class="sh"><p class="kick pen">Snap the line, then cut</p><h2 id="pr-h">How does a job with H1 work?</h2>
<p class="answer">You message or call H1, get a quick response and agree on a price. Then H1 shows up, does the work and hauls the mess away. That order comes straight from a customer’s review.</p></div>{process()}</div></section>
<section class="sec" aria-labelledby="wk-h"><div class="wrap"><div class="sh"><p class="kick pen">Fresh off the trailer</p><h2 id="wk-h">What does H1 work look like?</h2><p>Real photos from H1 jobs around Conroe: ramps, steps, scrap haul-offs, cleanouts, cleared yards and a porch rebuild in progress.</p></div>
<div class="works">{work}</div><p class="more"><a class="btn ln" href="photos.html"><span>See all the job photos</span></a></p></div></section>
{faq_html(HOME_FAQ)}
<section class="sec qsec" aria-label="Get a price"><div class="wrap narrow">{quote_form()}</div></section>'''
    page('index.html','H1 Services | Land Clearing, Fencing & Hauling, Conroe TX',
         'Land clearing, debris pickup, fencing, porches, ramps and demolition in Conroe, TX. Open 24 hours. Call or text H1 Services at (936) 520-9639.',
         body,home=True,ld=[faq_ld(HOME_FAQ)]+reviews_ld(),cur='index.html')
def services_hub():
    cards=''.join(svc_card(s,s['hero'],i) for i,s in enumerate(S))
    fl=['Land Clearing','Debris Pickup','Site Preparation & Grading','Excavation & Dirt Work','Structure Demolition','Concrete & Hardscaping','Foundation & Framing','Cleanup & Waste Removal','Fencing (Residential & Commercial)','Final Cleanup & Hauling']
    yl=['Fence and gate installation','Fence and gate painting or staining','Fence and gate repair','Fence and gate weatherproofing','Handyman assembly']
    ml=['Fence repair','Porch repairs','Gutter cleaning','General property maintenance']
    li=lambda l:''.join(f'<li>{IC["check"]}{E(x)}</li>' for x in l)
    cr=[('Home','index.html'),('Services','services.html')]
    fq=[('Which service should I pick if I need a few things done?','Pick “A few different jobs” in the quote form, or just text your list to (936) 520-9639. One price can cover clearing, hauling and a repair in the same trip.'),('Does H1 Services do construction work?','Yes. Their flyer lists concrete and hardscaping and foundation and framing alongside site prep, and most of their job photos show porches, ramps, decks and stairs.'),('Can H1 haul off what’s left after a job?','Yes. Debris pickup, cleanup and waste removal and final cleanup and hauling are all part of H1’s work.')]
    body=f'''<section class="phead"><div class="wrap">{crumbs_html(cr)}<p class="kick pen">Clear it · Haul it · Build it</p><h1>H1 Services in Conroe, TX</h1>{chalk()}
<p class="lead answer">H1 Services handles six kinds of work in and around Conroe, Texas: land clearing and site prep, debris pickup and hauling, fencing and gates, porches, decks, ramps and stairs, demolition and cleanouts, and property maintenance and repairs. Call or text {md(PHONE)} for a price.</p></div></section>
<section class="sec"><div class="wrap"><div class="boards">{cards}</div></div></section>
<section class="sec paper" aria-labelledby="ls-h"><div class="wrap"><div class="sh"><h2 id="ls-h">What’s on the H1 list, in their own words?</h2><p class="answer">These lists are copied from H1’s own flyers and business pages, so you can see every job they say they take on.</p></div>
<div class="lists"><div class="lst" data-r><h3>From the H1 services flyer</h3><ul class="ticks">{li(fl)}</ul></div><div class="lst" data-r><h3>From the maintenance flyer</h3><ul class="ticks">{li(ml)}</ul></div><div class="lst" data-r><h3>From their Yelp business page</h3><ul class="ticks">{li(yl)}</ul></div></div>
<p>Not sure which page your job belongs on? It doesn’t matter much. H1 is the kind of operation where one message covers it all: text what you need, where it is and a photo or two, and you’ll hear back with a price. Land clearing jobs often turn into hauling jobs, demolition jobs turn into rebuilds, and a repair list can be knocked out in a single trip.</p></div></section>
{faq_html(fq)}
<section class="sec qsec" aria-label="Get a price"><div class="wrap narrow">{quote_form()}</div></section>'''
    page('services.html','Services | Clearing, Fencing, Porches & Ramps | H1 Services',
         'Every H1 Services job in Conroe, TX: land clearing, debris hauling, fencing, porches, decks and ramps, demolition, cleanouts and property maintenance.',
         body,cur='services.html',crumbs=cr,ld=[faq_ld(fq)])
def svc_page(i,s):
    cr=[('Home','index.html'),('Services','services.html'),(s['name'],f"services/{s['slug']}.html")]
    inc=''.join(f'<li>{IC["check"]}{E(x)}</li>' for x in s['inc'])
    gal=''.join(fig(k,'ph',sizes='(max-width:760px) 92vw, 30vw') for k in s['ph'])
    other=''.join(f'<li><a href="services/{o["slug"]}.html">{IC[o["icon"]]}<span>{E(o["name"])}</span></a></li>' for o in S if o is not s)
    extra=''
    if s['slug']=='fencing':
        extra=f'<section class="sec measure" aria-labelledby="ft-h"><div class="wrap two"><div><p class="kick pen">Size up your fence</p><h2 id="ft-h">How much fence do you need?</h2><p class="answer">Pull the tape to roughly how many feet you need, add gates and pick the job. It writes a text to H1 with the numbers so you can get a real price back.</p></div>{fence_tool()}</div></section>'
    hero_img=fig(s['hero'],'ph hero-ph',eager=True)
    body=f'''<section class="phead svc"><div class="wrap two">
<div>{crumbs_html(cr)}<p class="kick pen">{IC[s["icon"]]} {E(s["short"])}</p><h1>{E(s["h1"])}</h1>{chalk()}
<p class="lead answer">{md(s["answer"])}</p><div class="ctas">{btn_call('bl')}{btn_text('gh')}</div></div>
{hero_img}</div></section>
<section class="sec" aria-labelledby="w-h"><div class="wrap two"><div><h2 id="w-h">What does {E(s["name"].lower())} from H1 include?</h2>{"".join(f"<p>{E(p)}</p>" for p in s["intro"])}</div>
<div class="lst" data-r><h3>On the list</h3><ul class="ticks">{inc}</ul></div></div></section>
{extra}
<section class="sec paper" aria-labelledby="g-h"><div class="wrap"><div class="sh"><h2 id="g-h">What does this work look like?</h2><p>Real photos from H1 Services jobs, straight from their Facebook page.</p></div><div class="gal">{gal}</div></div></section>
<section class="sec" aria-labelledby="h-h"><div class="wrap narrow"><h2 id="h-h">How do I get a price for this job?</h2><p class="answer">{md(s["how"])}</p>{process()}</div></section>
{faq_html(s["faq"])}
<section class="sec qsec" aria-label="Get a price"><div class="wrap narrow">{quote_form(s["slug"],title="Get a price on "+s["name"].lower())}</div></section>
<section class="sec rel" aria-labelledby="o-h"><div class="wrap"><h2 id="o-h">What else does H1 do?</h2><ul class="olist">{other}</ul></div></section>'''
    sl=[{"@type":"Service","name":s['name'],"serviceType":s['name'],"provider":{"@id":BASE+"#business"},"areaServed":{"@type":"City","name":"Conroe, TX"},"url":BASE+f"services/{s['slug']}.html","description":s['answer']}]
    page(f"services/{s['slug']}.html",s['title'],s['desc'],body,cur='services.html',crumbs=cr,ld=[faq_ld(s['faq'])]+sl)
def about_page():
    cr=[('Home','index.html'),('About','about.html')]
    fq=[('Who runs H1 Services?','H1 Services is a small, hands-on Conroe, Texas business. In the reviews, the same person who answers the message and agrees on the price is the one who comes out to do the job.'),('Where is H1 Services based?','Conroe, Texas, ZIP code 77306. Call or text (936) 520-9639 with your address.'),('What equipment does H1 bring?','The job photos show a pickup with an H1 decal and a gooseneck dump trailer for hauling, and one review mentions tractor work around a customer’s yard.')]
    body=f'''<section class="phead"><div class="wrap two"><div>{crumbs_html(cr)}<p class="kick pen">Quality work &amp; reliable service</p><h1>About H1 Services, Conroe, TX</h1>{chalk()}
<p class="lead answer">H1 Services is a small, hands-on business in Conroe, Texas that clears land, hauls debris and builds fences, porches, ramps and stairs. You message, you get a quick response and a price you agree on, and H1 shows up to do the work and hauls the mess away.</p></div>
{fig('crew','ph hero-ph',eager=True)}</div></section>
<section class="sec" aria-labelledby="a1"><div class="wrap two"><div><h2 id="a1">What kind of business is H1 Services?</h2>
<p>H1 Services is the kind of outfit a lot of people around Conroe go looking for and have trouble finding: one number that answers, and one crew that can clear the lot, haul the junk, tear out the old deck and build the new porch. Their Facebook page describes the work simply as land clearing, debris pickup, landscaping and fencing, and their flyers add site prep and grading, dirt work, structure demolition, concrete and hardscaping, foundation and framing, porch repairs, gutter cleaning and general property maintenance.</p>
<p>Look through their job photos and the carpentry stands out. There are covered front porches, long wheelchair ramps with railings on both sides, steps and landings for mobile homes and new deck framing, all in fresh pressure-treated lumber. Next to those are the dirtier jobs: brush lots cleared to sand, old roofing stacked for haul-off, a building gutted to the studs, and a garage emptied to bare concrete.</p></div>
<div>{fig('porch','ph')}</div></div></section>
<section class="sec paper" aria-labelledby="a2"><div class="wrap narrow"><h2 id="a2">How do customers describe working with H1?</h2>
<p class="answer">Reviewers say H1 is reliable, fast, professional, affordable, respectful and good at communicating. They mention a quick response, a price agreed up front and work done right from start to finish.</p>
<p>The shortest version came from Vickie Marsh: “Fast, professional, affordable, great service.” Glenna Haynes said H1 is “very reliable” and does “quality work,” and La Dawn described the whole process, from her first message to the porch railing and the tractor work in her yard. Facebook also lists the business as always open, and its price range is marked as a single dollar sign.</p>
{process()}</div></section>
{faq_html(fq)}
<section class="sec qsec" aria-label="Get a price"><div class="wrap narrow">{quote_form()}</div></section>'''
    page('about.html','About H1 Services | Hands-On Contractor in Conroe, TX',
         'Meet H1 Services, a hands-on Conroe, TX business for land clearing, hauling, fencing, porches and ramps. Quick replies, fair prices. (936) 520-9639.',
         body,cur='about.html',crumbs=cr,ld=[faq_ld(fq)],ptype='AboutPage')
def reviews_page():
    cr=[('Home','index.html'),('Reviews','reviews.html')]
    fq=[('Where are H1 Services reviews posted?','On the H1 Services Facebook page, where all four people who left a recommendation recommend the business.'),('What do customers like most about H1?','Reliability and communication come up most, along with quality work, quick responses and fair prices.'),('How can I leave H1 a review?','Open the H1 Services Facebook page and choose the reviews tab to recommend the business.')]
    body=f'''<section class="phead"><div class="wrap">{crumbs_html(cr)}<p class="kick pen">Pencil notes from the job site</p><h1>H1 Services reviews from Conroe customers</h1>{chalk()}
<p class="lead answer">All four people who left H1 Services a recommendation on Facebook recommend them. Customers call H1 reliable, fast, professional and affordable, and describe a quick response, a fair price agreed up front and work done right. Every review below is copied word for word.</p></div></section>
<section class="sec"><div class="wrap">{notes(['brenda','glenna','vickie','ladawn'])}</div></section>
<section class="sec paper" aria-labelledby="r2"><div class="wrap two"><div><h2 id="r2">What jobs are these reviews about?</h2><p>The reviews cover a new privacy fence, porch railings, tractor work around a yard, and general jobs around the house. Between them they touch most of what H1 does: fencing, carpentry and yard work.</p><p>The common thread is how the job runs. People mention that H1 communicates throughout the project, answers quickly, settles on a price before starting and makes sure everything is done right. If you’ve used H1 Services, a Facebook recommendation is the best way to help the next neighbor find them.</p><p><a class="btn ln" href="{FB}" rel="noopener"><span>Recommend H1 on Facebook</span></a></p></div>{fig('rampdeck','ph')}</div></section>
{faq_html(fq)}'''
    page('reviews.html','H1 Services Reviews | Fencing & Carpentry, Conroe, TX',
         'Read word-for-word Facebook reviews of H1 Services in Conroe, TX: privacy fences, porch railings and yard work. Reliable, fast and affordable.',
         body,cur='reviews.html',crumbs=cr,ld=[faq_ld(fq)]+reviews_ld())
GD={'Porches, ramps & stairs':'Most of the H1 photo album is carpentry: covered porches, long wheelchair ramps with railings on both sides, stairs and landings at mobile home doors, new deck framing, lattice skirting and a porch rebuild from the ground up. Nearly all of it is built in fresh pressure-treated lumber.','Clearing & hauling':'Brush lots and overgrown yards cleared back to sand and grass, scrap boards and old metal roofing stacked for pickup, and the pickup and gooseneck dump trailer that hauls it all away.','Demolition & cleanouts':'An old deck pulled apart, a rotted backyard structure coming down, a building taken back to the studs, a room stripped to the subfloor, and a cluttered storage room and garage emptied out.','Yards & maintenance':'Overgrown side yards and lots before cleanup, plus a covered patio with a wooden privacy fence behind it.'}
GROUPS=[('Porches, ramps & stairs',['rampdeck','ramp','porch','stairs','steps','steps2','deckbuild','porchbuild','lattice','deckpool']),('Clearing & hauling',['brushlot','cleared','field','scrap','brush','crew','lawn']),('Demolition & cleanouts',['deckdemo','demotools','gutted','floor','cleanout','emptyroom']),('Yards & maintenance',['overgrown','mhyard','patio'])]
def photos_page():
    cr=[('Home','index.html'),('Photos','photos.html')]
    secs=''; n=0
    for g,ks in GROUPS:
        b=''
        for k in ks:
            b+=f'<button type="button" class="gbtn" data-full="img/{k}.webp" data-alt="{E(P[k][0])}" aria-label="Open larger photo: {E(P[k][0])}">{img(k,sizes="(max-width:760px) 46vw, 24vw")}</button>'; n+=1
        secs+=f'<section class="pgrp" aria-label="{E(g)}"><h2>{E(g)}</h2><p>{E(GD[g])}</p><div class="pgrid">{b}</div></section>'
    fq=[('Are these real H1 Services job photos?','Yes. Every photo on this page comes from the H1 Services Facebook page. None are stock photos.'),('Can I send photos of my own job?','Yes. Text them to (936) 520-9639 with the address. Photos are the quickest way to get a price.')]
    body=f'''<section class="phead"><div class="wrap">{crumbs_html(cr)}<p class="kick pen">Straight off the job site</p><h1>H1 Services job photos, Conroe, TX</h1>{chalk()}
<p class="lead answer">These are real photos of H1 Services work from their Facebook page: porches, wheelchair ramps, stairs and decks in fresh treated lumber, brush lots cleared to bare ground, debris hauled off, and buildings gutted and cleaned out. Tap any photo to see it larger.</p></div></section>
<section class="sec"><div class="wrap">{secs}
<h2>What should I send H1 to get a price?</h2><p>The same kind of photos you see here. Stand back far enough to show the whole area, take one or two close-ups of anything broken, rotted or in the way, and text them to {md(PHONE)} with your address. It saves a trip and gets you a price faster.</p></div></section>
<dialog class="lb" aria-label="Photo viewer"><button class="lb-x" type="button" aria-label="Close">{IC["x"]}</button><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt=""><button class="lb-p" type="button" aria-label="Previous photo">{IC["left"]}</button><button class="lb-n" type="button" aria-label="Next photo">{IC["right"]}</button></dialog>
{faq_html(fq)}'''
    page('photos.html','H1 Services Photos | Porches, Ramps & Clearing, Conroe TX',
         f'Real job photos from H1 Services in Conroe, TX: porches, wheelchair ramps, stairs, decks, cleared lots, haul-offs, demolition and cleanouts.',
         body,cur='photos.html',crumbs=cr,ld=[faq_ld(fq)])
def contact_page():
    cr=[('Home','index.html'),('Contact','contact.html')]
    fq=[('What is the best way to reach H1 Services?','Call or text (936) 520-9639. Texting lets you send photos of the job, which is the fastest way to a price.'),('Can I email H1 Services?','Yes, at '+EMAIL+'. The quote form on this page can also write the email for you.'),('When is H1 Services open?','Their Facebook page lists them as always open, so you can call or text any time.')]
    body=f'''<section class="phead"><div class="wrap">{crumbs_html(cr)}<p class="kick pen">One number for the whole job</p><h1>Contact H1 Services in Conroe, TX</h1>{chalk()}
<p class="lead answer">Call or text H1 Services at {md(PHONE)}, any time; their Facebook page lists them as always open. Send the address, the job and a photo or two, and you’ll get a quick response and a price you can agree on. You can also use the form below or email {E(EMAIL)}.</p>
<div class="ctas">{btn_call('bl xl')}{btn_text('gh xl')}</div></div></section>
<section class="sec"><div class="wrap two"><div>{quote_form()}</div>
<div class="cards"><div class="ccard" data-r>{IC["phone"]}<h2>Call or text</h2><p><a class="big" href="{TELH}">{PHONE}</a></p><p>Texting photos is the fastest way to a price.</p></div>
<div class="ccard" data-r>{IC["mail"]}<h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="ccard" data-r>{IC["clock"]}<h2>Hours</h2><p>Open 24 hours, 7 days a week, as listed on Facebook.</p></div>
<div class="ccard" data-r>{IC["pin"]}<h2>Location</h2><p>Conroe, TX 77306</p><p><a href="{FB}" rel="noopener">Facebook</a> · <a href="{YELP}" rel="noopener">Yelp</a></p></div></div></div></section>
<section class="sec paper" aria-labelledby="c2"><div class="wrap narrow"><h2 id="c2">What should I include in my message?</h2><p class="answer">Your name, the address or area, what you need done and a couple of photos. For fences, add roughly how many feet and how many gates; for clearing, about how big the area is.</p><p>That’s all H1 needs to come back with a price. If you have several jobs, put them in one message; one reviewer did exactly that and had both a porch railing and some tractor work done.</p></div></section>
{faq_html(fq)}'''
    page('contact.html','Contact H1 Services | Call or Text (936) 520-9639, Conroe',
         'Call or text H1 Services at (936) 520-9639, any time, for land clearing, hauling, fencing or porch work in Conroe, TX, or send the quick quote form.',
         body,cur='contact.html',crumbs=cr,ld=[faq_ld(fq)],ptype='ContactPage')
def nf_page():
    body=f'''<section class="nf"><div class="wrap narrow"><p class="kick pen">Error 404</p><h1>This board’s been cut too short.</h1>{chalk()}<p class="lead">The page you were looking for isn’t here. Somebody measured once and cut twice. Try one of these instead, or skip straight to the phone.</p>
<div class="ctas"><a class="btn ink" href="index.html"><span>Back to the home page</span></a><a class="btn ln" href="services.html"><span>See all services</span></a>{btn_call('bl')}</div>
<p>H1 Services handles land clearing, debris pickup and hauling, fencing and gates, porches, decks, ramps and stairs, demolition and cleanouts, and property maintenance in Conroe, Texas. You can browse real job photos, read customer reviews or send the quick quote form on the contact page.</p></div></section>'''
    page('404.html','Page Not Found | H1 Services, Conroe TX Land & Fencing',
         'This board’s been cut too short. Head back to H1 Services for land clearing, hauling, fencing, porches and ramps in Conroe, TX. (936) 520-9639.',body)
    t=open(OUT+'/404.html').read()
    t=t.replace('<meta name="viewport"',f'<meta name="robots" content="noindex"><base href="/{REPO}/"><meta name="viewport"')
    open(OUT+'/404.html','w').write(t)
def seo():
    urls=['','services.html']+[f"services/{s['slug']}.html" for s in S]+['reviews.html','photos.html','about.html','contact.html']
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-07</lastmod></url>\n' for u in urls)+'</urlset>\n')
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
    L=[f'# {NAME}','',f'> Land clearing, debris pickup and hauling, fencing and gates, porches, decks, ramps and stairs, demolition and cleanouts, and property maintenance in Conroe, Texas. Open 24 hours. Call or text {PHONE}.','','## Key facts',f'- Phone (call or text): {PHONE}',f'- Email: {EMAIL}','- Hours: open 24 hours, 7 days a week (as listed on Facebook)','- Location: Conroe, TX 77306','- Reviews: 4 Facebook recommendations, all recommend',f'- Facebook: {FB}',f'- Yelp: {YELP}','','## Services']
    L+=[f'- [{s["name"]}]({BASE}services/{s["slug"]}.html): {s["answer"]}' for s in S]
    L+=['','## Pages',f'- [All services]({BASE}services.html)',f'- [Reviews]({BASE}reviews.html)',f'- [Photos]({BASE}photos.html)',f'- [About]({BASE}about.html)',f'- [Contact]({BASE}contact.html)','','## FAQ']
    for q,a in HOME_FAQ: L+=[f'**{q}**',a,'']
    open(OUT+'/llms.txt','w').write('\n'.join(L))
def assets():
    os.makedirs(OUT+'/img',exist_ok=True)
    for f in os.listdir(SRC+'/img'): shutil.copy(SRC+'/img/'+f,OUT+'/img/'+f)
    for f in ['emblem.svg','emblem-light.svg','emblem-blue.svg','emblem-blue-light.svg','favicon.svg','favicon-16.png','favicon-32.png','favicon-180.png','favicon-192.png','favicon-512.png','favicon.ico','logo-h-light.png','logo-h-light.svg','logo-h-dark.svg']:
        shutil.copy('logo/'+f,OUT+'/img/'+f)
    shutil.copy('logo/favicon.ico',OUT+'/favicon.ico')
    shutil.copy(SRC+'/styles.css',OUT+'/styles.css'); shutil.copy(SRC+'/script.js',OUT+'/script.js')
    from PIL import Image
    import cairosvg, io
    og=Image.new('RGB',(1200,630),'#141414'); ph=Image.open(SRC+'/img/rampdeck.webp').convert('RGB').resize((630,630)); og.paste(ph,(570,0))
    lg=Image.open(io.BytesIO(cairosvg.svg2png(url='logo/logo-stacked-dark.svg',output_width=460))).convert('RGBA'); og.paste(lg,(55,(630-lg.height)//2),lg)
    og.save(OUT+'/img/og.jpg',quality=86)
    open(OUT+'/.nojekyll','w').write('')
if __name__=='__main__':
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f)
            if f=='.git': continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True); assets()
    home(); services_hub(); about_page()
    for i,s in enumerate(S): svc_page(i,s)
    reviews_page(); photos_page(); contact_page(); nf_page(); seo()
    print('built',sum(len(f) for _,_,f in os.walk(OUT)),'files')
