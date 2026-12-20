#!/usr/bin/env python3
import os, json, html as _h
D=os.path.dirname(os.path.abspath(__file__))
FB="https://www.facebook.com/AutoRRcarwash"; MSG="https://m.me/AutoRRcarwash"
IG="https://www.instagram.com/autorrceramiccoating/"; TEL="+639173215962"; PHONE="0917 321 5962"
ADDR="72 Sct. De Guia St., Brgy. Laging Handa, Quezon City 1103"
MAP="https://www.google.com/maps/place/AUTO+RR+CERAMIC/@14.6317392,121.0315667,17z"
PAGES=[("index.html","Entrance","Home","Start here"),("services.html","Protection Bay","Services","PPF · coating · tint"),
("packages.html","Price Board","Packages","Prices in the open"),("work.html","The Lineup","Work","Real cars, real bay"),
("about.html","The Shop","About","Scout De Guia, QC"),("faq.html","Questions","FAQ","Before you book"),
("book.html","Book a Slot","Book","Message or call"),("contact.html","Find Us","Contact","Map & hours")]
def panel(cls,num,word,style=""):
    return f'<div class="panel {cls}" style="{style}"><span class="pnum">{num}</span><div class="pword">{word}</div></div>'
def head(title,desc):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Auto RR Car Care, Quezon City</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title} — Auto RR Car Care"><meta property="og:description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:image" content="og.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%234a3226'/%3E%3Ctext x='32' y='42' font-family='Georgia' font-size='26' fill='%23c8a87e' text-anchor='middle'%3ERR%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..800;1,6..96,400..800&family=Archivo:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=1"></head><body>
<div id="loader"><div class="frame"><div class="mono">R<i>R</i></div></div><small>Auto RR · Quezon City</small><button id="skip">Skip intro</button></div>
<div id="curtain"><div class="mono">R<i>R</i></div></div><div id="viewBadge">View</div>
<header><a class="logo" href="index.html"><span class="mark">RR</span><span><b>AUTO RR</b><span>Car Care · QC</span></span></a>
<nav class="main"><a href="services.html">Services</a><a href="packages.html">Packages</a><a href="work.html">Work</a><a href="book.html">Book</a></nav>
<button id="menuBtn">Menu<span class="lines"><i></i><i></i></span></button></header>
<div id="menu"><div class="mhead"><a class="logo" href="index.html"><span class="mark">RR</span><span><b>AUTO RR</b><span>Bay plan</span></span></a>
<button id="menuClose">Close ✕</button></div><div class="mgrid"><div id="bayplan">
""" + "".join(f'<a class="bay" data-sync="m{i}" href="{p[0]}"><span class="bn">BAY 0{i+1}</span><span class="bt">{p[1]}</span><span class="bs">{p[3]}</span></a>' for i,p in enumerate(PAGES[:6])) + """
</div><nav id="mindex">""" + "".join(f'<a data-sync="m{i}" href="{p[0]}"><small>0{i+1}</small>{p[2]}</a>' for i,p in enumerate(PAGES)) + f"""
<div class="mfoot">{ADDR}<br><a href="tel:{TEL}">{PHONE}</a> · Mon–Sat, call to confirm hours</div>
</nav></div></div>"""
def foot():
    return f"""<footer><div class="eyebrow" style="color:var(--tan)">Auto RR Car Care</div>
<div class="signoff">We protect <i>your investment.</i></div>
<form class="news" id="newsForm"><input type="email" placeholder="Email for seasonal offers" aria-label="Email"><button type="submit">Join →</button></form>
<div class="fgrid"><div><h4>The shop</h4><p>Premier paint protection in Quezon City — PPF, ceramic &amp; graphene coating, nano ceramic tint and detailing at {ADDR}.</p></div>
<div><h4>Explore</h4><a href="services.html">Services</a><a href="packages.html">Packages</a><a href="work.html">Work</a><a href="about.html">About</a></div>
<div><h4>Book</h4><a href="book.html">Book a slot</a><a href="{MSG}" target="_blank" rel="noopener">Message on Facebook</a><a href="tel:{TEL}">Call {PHONE}</a><a href="faq.html">FAQ</a></div>
<div><h4>Follow</h4><a href="{FB}" target="_blank" rel="noopener">Facebook @AutoRRcarwash</a><a href="{IG}" target="_blank" rel="noopener">Instagram @autorrceramiccoating</a><a href="{MAP}" target="_blank" rel="noopener">Google Maps</a><a href="contact.html">Contact</a></div></div>
<div class="legal"><span>© 2026 Auto RR Car Care Detailing Shop, Quezon City.</span><span>Prices &amp; offers as published by the shop — confirm current rates when booking.</span></div></footer>
<script src="vendor/gsap.min.js"></script><script src="vendor/ScrollTrigger.min.js"></script><script src="vendor/lenis.min.js"></script>
<script src="main.js?v=1"></script></body></html>"""
def marquee(items,light=False):
    seq="".join(f"<span>{x}</span>" for x in items)
    return f'<div class="marquee{" light" if light else ""}"><div class="mtrack">{seq}{seq}</div></div>'
def ihero(crumb,title,sub,cls,num,word):
    return f"""<div class="ihero">{panel(cls,num,word)}<div class="in"><div class="crumb">{crumb}</div>
<h1>{title}</h1><p>{sub}</p></div></div>"""
def write(name,html):
    open(os.path.join(D,name),"w").write(html); print(name,len(html))

# ---------- INDEX ----------
slides=[("","01 / PPF","Film"),("olive","02 / Coating","Gloss"),("tan","03 / Tint","Shade"),("","04 / Detailing","Detail")]
rows=[("01","Paint Protection Film","Quezon City"),("02","Ceramic & Graphene","Scout De Guia"),("03","Nano Ceramic Tint","Laging Handa"),("04","Detailing & Restoration","The Bay")]
hero='<div class="hero">'+"".join(f'<div class="slide{" on" if i==0 else ""}">{panel(c,n,w)}<div class="bigword">{w}</div></div>' for i,(c,n,w) in enumerate(slides))+f"""
<div class="hero-in"><div><div class="eyebrow" style="color:var(--tan)">72 Scout De Guia · Quezon City</div>
<h1><span class="line"><span>Not every shine</span></span><span class="line"><span>is <em class="it">protected.</em></span></span></h1>
<p class="sub">PPF, ceramic and graphene coating, nano ceramic tint and detailing — inspected under the lights first, quoted honestly, done inside the bay. Free paint inspection, no pressure.</p>
<div class="hero-cta"><a class="btn" href="book.html">Book free inspection →</a><a class="btn ghost" href="packages.html">See packages</a></div></div>
<div id="indexRows">"""+"".join(f'<button class="irow{" on" if i==0 else ""}"><span>{r[0]}</span><b>{r[1]}</b><span>{r[2]}</span><span class="prog"></span></button>' for i,r in enumerate(rows))+"</div></div></div>"
tabs_data=[
 ("PPF","Impact protection","","01 / PPF","Film, <i>not wax.</i>","Paint Protection Film","For chips, road debris and daily-driver wear. Auto RR installs 8.5&nbsp;mil TPU self-healing PPF, including Avery Dennison® film, with premium prep before the film goes on. Coverage and warranty terms are confirmed per package when you message for a quote.","services.html"),
 ("Ceramic","Easier maintenance","olive","02 / Ceramic","Gloss that <i>stays.</i>","Ceramic & graphene coating","Ceramic coating from ₱7,499, plus graphene and glass coating options. The paint is inspected under the lights first — swirls, chips and oxidation shown to you before anyone recommends a package.","packages.html"),
 ("Tint","Privacy & heat","tan","03 / Tint","Shade, <i>done right.</i>","Nano ceramic tint","Nano ceramic tint for privacy and a cooler cabin, published with an 8-year warranty in the shop September 2026 carousel. Shades and coverage are quoted per vehicle.","services.html"),
 ("Interior","Cabin restoration","light","04 / Interior","Inside <i>matters.</i>","Interior detailing","Deep cleaning and cabin restoration — like the Nissan Patrol interior restoration the shop posted in November 2026. Every corner, not just the seats you can see.","work.html"),
 ("Exterior","Paint correction","","05 / Exterior","Correction <i>first.</i>","Exterior detailing & restoration","Paint correction, refinishing, body repair and painting works, finished with coating when the surface is ready. Full restoration work is documented with before & after photos.","work.html"),
 ("Care","Weekly upkeep","olive","06 / Care","Wash, <i>properly.</i>","Premium care wash","Care Wash at ₱200, premium carwash, undercoat and mags restoration — the upkeep that keeps a coating or film performing between visits.","packages.html")]
tabs_html='<div class="tabs">'+"".join(
 f'<button class="tab{" on" if i==0 else ""}" data-tab=\'{json.dumps({"cls":t[2],"num":t[3],"word":t[4],"title":t[5],"body":t[6].replace("&nbsp;"," "),"href":t[7]})}\'><small>0{i+1} · {t[1]}</small><b>{t[0]}</b></button>'
 for i,t in enumerate(tabs_data))+"</div>"
t0=tabs_data[0]
index=head("Paint Protection, Coating & Detailing","Auto RR Car Care in Quezon City: PPF, ceramic coating from ₱7,499, nano ceramic tint, detailing. Free paint inspection at 72 Scout De Guia.")+hero
index+=marquee(["Scout De Guia <i>·</i> Quezon City","Free paint inspection","Ceramic from <i>₱7,499</i>","Care Wash <i>₱200</i>","Message “QUOTE” to start","Seasonal sales — <i>ask what's on</i>"])
index+=f"""<section><div class="wrap"><div class="split"><div class="rv"><div class="eyebrow">The shop</div>
<h2 class="title">Inspect the paint.<br>Then decide <em class="it">together.</em></h2>
<p class="lede">Some cars need impact protection. Some need easier maintenance. Some just need the right service done properly the first time. Auto RR starts with a free paint inspection under the lights — swirls, chips and oxidation shown plainly, with free before &amp; after photo documentation.</p>
<p style="margin-top:26px"><a class="xlink" href="about.html">Inside the shop →</a></p></div>
<div class="rv">{panel("","The Bay","Hex lights, <i>honest paint.</i>","aspect-ratio:4/3")}</div></div>
<div class="stats">
<div class="stat rv"><b data-count="16680">0</b><span>Facebook followers</span></div>
<div class="stat rv"><b data-count="12">0</b><span>Services in the bay</span></div>
<div class="stat rv"><b><span data-count="8.5" data-dec="1">0</span><small style="font-size:22px"> mil</small></b><span>PPF film thickness</span></div>
<div class="stat rv"><b>₱<span data-count="7499">0</span></b><span>Ceramic coating, from</span></div></div></div></section>"""
index+=marquee(["Paint Protection Film","Graphene Coating","Ceramic Coating","Nano Ceramic Tint","Glass Coating","Detailing","Body Repair","Painting Works","Undercoat","Mags Restoration"],light=True)
index+=f"""<section style="padding-top:70px"><div class="wrap"><div class="eyebrow rv">Finish by finish</div>
<h2 class="title rv">What does your car <em class="it">actually</em> need?</h2>
<p class="lede rv">Protection from chips, easier washing, better gloss, or more privacy — that question is where the right service starts.</p>
{tabs_html}<div class="tabstage" id="tabStage">{panel(t0[2],t0[3],t0[4])}
<div class="tabcopy"><h3>{t0[5]}</h3><p>{t0[6]}</p><a class="xlink" href="{t0[7]}">Explore →</a></div></div></div></section>
<section id="pinWrap"><div id="pinStage"><div id="pinHead"><div class="eyebrow" style="justify-content:center">Featured bay</div>
<h2 class="title">Scroll into <em class="it">the lineup.</em></h2></div>
<div id="pinImg">{panel("","Full schedule","Full house. <i>Full force.</i>")}</div>
<div id="pinMeta"><div class="eyebrow" style="color:var(--tan)">November 2026 · Scout De Guia</div>
<h2>Every slot,<br><em class="it">scheduled.</em></h2><p style="max-width:460px;color:#e8dcc8;margin:16px 0 24px">Daily drivers to premium rides under the hexagonal lights — each vehicle inspected, recommended, and finished inside the shop.</p>
<a class="btn" href="work.html">See the work →</a></div></div></section>"""
svc=[("","01 / Protect","Paint Protection Film","8.5 mil TPU self-healing film, including Avery Dennison® PPF. Crystal-clear, high-gloss, built for rock chips and road debris."),
("olive","02 / Coat","Ceramic & Graphene","Ceramic from ₱7,499. Graphene and glass coating for gloss, depth and easier maintenance after proper paint prep."),
("tan","03 / Shade","Nano Ceramic Tint","Privacy and heat rejection with nano ceramic film, published with an 8-year warranty. Quoted per vehicle and shade.")]
index+='<section><div class="wrap"><div class="eyebrow rv">Services</div><h2 class="title rv">Three ways to <em class="it">protect it.</em></h2><div class="cards3">'
for c,n,t,b in svc:
    index+=f'<article class="card rv" data-view>{panel(c,n,t.split(" &")[0])}<div class="cbody"><h3>{t}</h3><p>{b}</p><a class="xlink" href="services.html">Explore service →</a></div></article>'
index+="</div></div></section>"
pkgs=[("","Care Wash","₱200","per visit","The upkeep wash",["Premium care wash","Keeps coating performing","Message to book"],"book.html","Book a wash"),
("olive","Ceramic Coating","₱7,499","from, as published","Gloss + easier maintenance",["Free paint inspection first","Before & after documentation","Graphene option — ask"],"book.html","Book inspection"),
("tan","PPF Package","Quote","per vehicle","Impact protection",["8.5 mil self-healing TPU","Avery Dennison® film available","Warranty terms per package — ask"],"book.html","Message “QUOTE”")]
index+='<section style="background:var(--paper);border-block:1px solid var(--line)"><div class="wrap"><div class="eyebrow rv">Packages & pricing</div><h2 class="title rv">Prices in <em class="it">the open.</em></h2><p class="lede rv">Only published prices are printed. Everything else starts with the free inspection and a quote for your exact vehicle — no invented menu.</p><div class="cards3">'
for c,t,p,s,tag,items,href,cta in pkgs:
    index+=f'<article class="card rv"><div class="cbody"><span class="tag">{tag}</span><h3>{t}</h3><div class="price">{p} <small>{s}</small></div><ul>'+"".join(f"<li>{i}<span>—</span></li>" for i in items)+f'</ul><a class="xlink" href="{href}">{cta} →</a></div></article>'
index+="</div></div></section>"
index+=f"""<div class="philo">{panel("olive","Philosophy","")}<div class="in"><div class="eyebrow rv" style="color:var(--tan);justify-content:center">Your ride deserves premium care</div>
<h2 class="rv">“Hindi lahat ng makintab, <em class="it">protektado.</em>”</h2>
<p class="rv">Not everything shiny is protected. That is the whole philosophy — inspect first, recommend the right protection, do the job inside the shop on real customer vehicles.</p>
<a class="btn rv" href="book.html">Start with inspection →</a></div></div>"""
trend=[("Nissan Patrol","Interior restoration & deep cleaning, Nov 2026"),("Ford Bronco","In the September shop-vehicle carousel"),("Nissan GT-R","Protection chosen per unit, not per promo"),
("Toyota Land Cruiser","Different unit, same inspection-first process"),("BMW","Gloss, depth, documented before & after"),("Full lineup","Full schedule, full house — Nov 2026")]
index+='<section><div class="wrap"><div class="eyebrow rv">Now in the bay</div><h2 class="title rv">Real cars. <em class="it">Real slots.</em></h2></div><div class="trend"><div class="ttrack">'
cards="".join(f'<article class="tcard" data-view>{panel(["","olive","tan","light"][i%4],f"0{i+1} / Bay",t)}<div class="cbody"><h3>{t}</h3><p>{b}</p><a class="xlink" href="work.html">See work →</a></div></article>' for i,(t,b) in enumerate(trend))
index+=cards+cards+"</div></div></section>"
steps=[("Inspect","Free paint inspection under the lights — swirls, chips, oxidation shown to you."),
("Recommend","Chips, washing, gloss or privacy? The answer picks PPF, coating, tint or detailing."),
("Quote","Message your car model and what you want done; get the package for your unit."),
("Protect","Prep first, then film, coating or tint — done inside the shop, slot scheduled."),
("Document","Free before & after photo documentation so the difference is clear.")]
index+='<section style="padding-top:20px"><div class="wrap"><div class="eyebrow rv">How it works</div><h2 class="title rv">Five steps, <em class="it">no guessing.</em></h2><div class="steps">'
for i,(t,b) in enumerate(steps):
    index+=f'<div class="step rv"><div class="n">0{i+1}</div><h3>{t}</h3><p>{b}</p></div>'
index+="</div></div></section>"
car=[("“Reflections of perfection. Finished with precision.”","Shop post · November 2026","Gloss",""),
("“Full schedule. Full house. Full force!”","Shop post · November 2026","Lineup","olive"),
("“Walang bayad. Walang pilitan. Paint inspection muna bago ka mag-decide.”","Free inspection post · September 2026","Inspect","tan")]
index+='<section style="background:var(--paper);border-block:1px solid var(--line)"><div class="wrap"><div class="eyebrow rv">From the bay</div><h2 class="title rv">In their <em class="it">own words.</em></h2><div class="car rv">'
for i,(q,w,word,c) in enumerate(car):
    index+=f'<div class="cslide{" on" if i==0 else ""}"><div><blockquote>{q}</blockquote><div class="who">{w}</div></div>{panel(c,f"0{i+1} / Post",word)}</div>'
index+='<div class="carbar"><button class="prev" aria-label="Previous">←</button><span class="cnt">01 / 03</span><button class="next" aria-label="Next">→</button></div></div></div></section>'
index+=f"""<section><div class="wrap"><div class="split"><div class="rv">{panel("tan","The studio","Scout <i>De Guia.</i>","aspect-ratio:4/3")}</div>
<div class="rv"><div class="eyebrow">The studio</div><h2 class="title">One bay in<br><em class="it">Laging Handa.</em></h2>
<p class="lede">Auto RR Ceramic Coating &amp; Paint Protection Film at {ADDR}. Cars, SUVs, MPVs and vans — daily drivers beside premium rides, every slot carefully scheduled.</p>
<p style="margin-top:26px"><a class="xlink" href="about.html">About the shop →</a></p></div></div>
<div class="rows">
<a class="row rv" href="faq.html"><span class="d">Guide</span><div><h3>PPF vs ceramic vs tint — which one?</h3><p>Impact, maintenance, or privacy. The honest comparison before you spend.</p></div><span class="arr">→</span></a>
<a class="row rv" href="faq.html"><span class="d">Guide</span><div><h3>What the free paint inspection shows</h3><p>Swirls, chips and oxidation under the lights, with before &amp; after documentation.</p></div><span class="arr">→</span></a>
<a class="row rv" href="packages.html"><span class="d">Guide</span><div><h3>Seasonal sales, explained</h3><p>50% selected-service sales recur — what's actually included, and what to ask.</p></div><span class="arr">→</span></a>
</div></div></section>"""
index+=f"""<section style="background:var(--paper);border-top:1px solid var(--line)"><div class="wrap">
<div class="eyebrow rv">Book</div><h2 class="title rv">Message <em class="it">“QUOTE”</em> to start.</h2>
<div class="bookgrid"><div class="rv">
<div class="detail"><small>Call / message</small><b><a href="tel:{TEL}">{PHONE}</a></b></div>
<div class="detail"><small>Facebook</small><b><a href="{MSG}" target="_blank" rel="noopener">@AutoRRcarwash</a></b></div>
<div class="detail"><small>Shop</small><b>72 Scout De Guia, QC</b></div>
<div class="detail"><small>Hours</small><b>Mon–Sat — call to confirm</b></div>
<p class="note">Published hours differ between listings, so today's hours are confirmed by call or message before you drive over.</p></div>
<form id="bookForm" class="rv"><div class="radios">
<label><input type="radio" name="service" value="Free paint inspection" checked>Free inspection</label>
<label><input type="radio" name="service" value="PPF">PPF</label>
<label><input type="radio" name="service" value="Ceramic coating">Ceramic</label>
<label><input type="radio" name="service" value="Nano ceramic tint">Tint</label>
<label><input type="radio" name="service" value="Detailing">Detailing</label></div>
<div class="frow"><div class="field"><label>Your name</label><input name="name" autocomplete="name"></div>
<div class="field"><label>Phone</label><input name="phone" autocomplete="tel"></div></div>
<div class="frow"><div class="field"><label>Vehicle</label><input name="vehicle" placeholder="e.g. Toyota Land Cruiser"></div>
<div class="field"><label>Preferred date</label><input name="date" type="date"></div></div>
<div class="field"><label>What do you want done?</label><textarea name="notes"></textarea></div>
<button class="btn dark" type="submit">Prepare my booking →</button><div id="formOut" style="margin-top:22px"></div></form>
</div></div></section>
<section style="padding-bottom:70px"><div class="wrap"><div class="eyebrow rv">Find us</div><h2 class="title rv">72 Scout De Guia, <em class="it">Quezon City.</em></h2>
<div class="locgrid rv">{panel("","Laging Handa","The <i>bay.</i>")}<div class="loccopy">
<div class="detail"><small>Address</small><b>{ADDR}</b></div>
<div class="detail"><small>Hours</small><b>Mon–Sat · call to confirm today's hours</b></div>
<div class="detail"><small>Contact</small><b>{PHONE}</b></div>
<p style="margin:24px 0"><a class="btn dark" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps →</a></p>
<p class="note">Sunday opening is not confirmed in published listings — message first.</p></div></div></div></section>"""
ig="".join(f'<a class="igtile" href="{FB}" target="_blank" rel="noopener">{panel(["","olive","tan","light"][i%4],f"@AutoRRcarwash",w)}</a>' for i,w in enumerate(["Patrol","Lineup","PPF","Graphene","Bronco","Inspect","Avery","Gloss"]))
index+=f'<div class="igstrip"><div class="igtrack">{ig}{ig}</div></div>'+foot()
write("index.html",index)

# ---------- SERVICES ----------
s=head("Services","PPF, ceramic and graphene coating, nano ceramic tint, detailing, body repair and more at Auto RR Quezon City.")
s+=ihero("Services · Auto RR","Protect. Coat. <em class='it'>Shade.</em>","Twelve services, one rule: inspect the paint first, then recommend only what your car needs.","","01 / Services","Services")
s+=marquee(["Free paint inspection","8.5 mil PPF","Ceramic from <i>₱7,499</i>","Care Wash <i>₱200</i>"])
rows_s=[("Paint Protection Film","PPF · Avery Dennison® available","8.5 mil TPU self-healing film against rock chips and road debris, crystal-clear high-gloss finish, premium prep included. Warranty terms confirmed per package — published posts mention both 10-year and lifetime badges, so ask which applies to your package.",""),
("Ceramic & Graphene Coating","Ceramic from ₱7,499","Gloss, depth and easier maintenance. Ceramic, graphene and glass coating options after paint inspection and correction where needed.","olive"),
("Nano Ceramic Tint","Published 8-year warranty","Privacy and heat rejection in nano ceramic film. Shades quoted per vehicle — cars, SUV, MPV and van.","tan"),
("Detailing & Restoration","Interior · Exterior","Interior deep cleaning and cabin restoration, exterior detailing, paint correction and full restoration with before & after documentation.","light"),
("Body Repair & Painting","Refinishing","Body repair and painting works, finished properly before any coating or film goes over it.",""),
("Care & Upkeep","Care Wash ₱200","Premium carwash and care wash, undercoat and mags restoration — upkeep that protects the protection.","olive")]
s+='<section><div class="wrap"><div class="eyebrow rv">All services</div><h2 class="title rv">The full <em class="it">board.</em></h2>'
for i,(t,tag,b,c) in enumerate(rows_s):
    s+=f"""<div class="split rv" style="padding:44px 0;border-top:1px solid var(--line);{'direction:rtl' if i%2 else ''}">
<div style="direction:ltr">{panel(c,f"0{i+1} / Service",t.split(" &")[0],"aspect-ratio:16/10")}</div>
<div style="direction:ltr"><div class="eyebrow">{tag}</div><h2 class="title" style="font-size:clamp(34px,3.4vw,56px)">{t}</h2><p class="lede">{b}</p>
<p style="margin-top:22px"><a class="xlink" href="book.html">Book this →</a></p></div></div>"""
s+=f"""</div></section><div class="philo">{panel("","Compare","")}<div class="in"><div class="eyebrow rv" style="color:var(--tan);justify-content:center">Not sure?</div>
<h2 class="rv">Chips, washing, gloss, <em class="it">or privacy?</em></h2><p class="rv">Answer that one question at the free inspection and the service picks itself.</p>
<a class="btn rv" href="packages.html">Compare packages →</a></div></div>"""+foot()
write("services.html",s)

# ---------- PACKAGES ----------
p=head("Packages & Pricing","Ceramic coating from ₱7,499, Care Wash ₱200, PPF quoted per vehicle after free paint inspection at Auto RR Quezon City.")
p+=ihero("Packages · Prices in the open","Honest prices. <em class='it'>No invented menu.</em>","Only prices the shop has published are printed here. PPF and tint are quoted per vehicle after the free inspection.","olive","02 / Packages","Packages")
p+='<section><div class="wrap"><div class="cards3" style="margin-top:0">'
for c,t,pr,sub,tag,items,href,cta in pkgs:
    p+=f'<article class="card rv"><div class="cbody"><span class="tag">{tag}</span><h3>{t}</h3><div class="price">{pr} <small>{sub}</small></div><ul>'+"".join(f"<li>{i}<span>—</span></li>" for i in items)+f'</ul><a class="xlink" href="{href}">{cta} →</a></div></article>'
p+=f"""</div>
<table class="compare rv"><tr><th></th><th>PPF</th><th>Ceramic / Graphene</th><th>Nano Tint</th></tr>
<tr><td>Solves</td><td>Chips &amp; road debris impact</td><td>Gloss &amp; easier washing</td><td>Privacy &amp; cabin heat</td></tr>
<tr><td>Published</td><td>8.5 mil self-healing TPU; Avery Dennison® available</td><td>Ceramic from ₱7,499</td><td>8-year warranty in shop carousel</td></tr>
<tr><td>Warranty</td><td colspan="3">Published posts mention 10-year PPF warranty and a lifetime badge in different promos — confirm which applies to your exact package before booking.</td></tr>
<tr><td>Start</td><td colspan="3">Free paint inspection with before &amp; after documentation. Message your car model and what you want done for a quote. Seasonal 50% selected-service sales recur — ask what's currently on; payment notes in past promos: GCash and cash.</td></tr></table>
<p style="margin-top:40px" class="rv"><a class="btn dark" href="book.html">Book free inspection →</a></p></div></section>"""+foot()
write("packages.html",p)

# ---------- WORK ----------
w=head("Work","Real Auto RR shop vehicles: Nissan Patrol, Bronco, GT-R, Land Cruiser and the full Scout De Guia lineup.")
w+=f"""<div class="collage"><div class="crumb rv">Work · Real shop vehicles</div><h1 class="rv">The <em class="it">lineup.</em></h1>
<p class="lede rv" style="margin:24px auto 0">Actual customer vehicles from the shop's own posts. Tap any card to see the original post on Facebook.</p>
{panel("","Bay","Patrol",'position:absolute;left:3vw;top:150px;width:200px;aspect-ratio:4/3')}
{panel("olive","Bay","Bronco",'position:absolute;right:3vw;top:190px;width:200px;aspect-ratio:4/3')}
{panel("tan","Bay","GT-R",'position:absolute;left:6vw;bottom:10px;width:170px;aspect-ratio:4/3')}
{panel("light","Bay","Cruiser",'position:absolute;right:6vw;bottom:10px;width:170px;aspect-ratio:4/3')}</div>"""
works=[("Nissan Patrol","Interior restoration","Nov 2026","","https://www.facebook.com/AutoRRcarwash"),
("Full schedule lineup","Shop interior, hex lights","Nov 2026","olive","https://www.facebook.com/AutoRRcarwash/posts/pfbid0EnQcQt3jG6dvaubhAaQJg7wprreH1kbXaAQejtq8CYDNiegZHttsFBjraPFHb4Mcl"),
("PPF in the bay","Film work","Oct 2026","tan","https://www.facebook.com/AutoRRcarwash"),
("Full restoration + graphene","Paint correction to coating","Sep 2026","light","https://www.facebook.com/AutoRRcarwash"),
("Bronco · BMW · GT-R · Land Cruiser","Shop-vehicle carousel","Sep 2026","","https://www.facebook.com/AutoRRcarwash"),
("Free paint inspection","Before & after documented","Sep 2026","olive","https://www.facebook.com/AutoRRcarwash"),
("Avery Dennison® PPF","Gold-standard film offer","Jul 2026","tan","https://www.facebook.com/AutoRRcarwash")]
w+='<section style="padding-top:30px"><div class="wrap"><div class="workgrid">'
for t,sub,d,c,href in works:
    w+=f'<a class="wcard rv" data-view href="{href}" target="_blank" rel="noopener">{panel(c,d,t.split(" ·")[0])}<div class="meta"><h3>{t}</h3><span>{sub}</span></div></a>'
w+=f"""</div><div class="philo" style="margin-top:110px">{panel("","Your car","")}<div class="in">
<h2 class="rv">Your car could be <em class="it">next in line.</em></h2><p class="rv">Slots fill — the shop posts full-schedule weeks regularly. Message early.</p>
<a class="btn rv" href="book.html">Reserve a slot →</a></div></div></div></section>"""+foot()
write("work.html",w)

# ---------- ABOUT ----------
a=head("About the Shop","Auto RR Ceramic Coating & Paint Protection Film at 72 Scout De Guia, Brgy. Laging Handa, Quezon City.")
a+=ihero("About · Scout De Guia","Premium care, <em class='it'>inspected first.</em>","Auto RR Car Care Detailing Shop — ceramic coating & paint protection film specialists in Laging Handa, Quezon City.","tan","03 / About","The Shop")
a+=f"""<section><div class="wrap"><div class="split"><div class="rv"><div class="eyebrow">Manifesto</div>
<h2 class="title">Satisfaction is<br><em class="it">the top priority.</em></h2>
<p class="lede">“Premier Paint Protection in Quezon City — experts in PPF, ceramic coating, tint &amp; detailing.” The method is simple: free paint inspection under the lights, an honest recommendation, work done inside the shop, and before &amp; after photos so you can see the difference.</p></div>
<div class="rv">{panel("olive","Laging Handa","72 Scout <i>De Guia.</i>","aspect-ratio:4/3")}</div></div>
<div class="stats">
<div class="stat rv"><b data-count="16680">0</b><span>Facebook followers</span></div>
<div class="stat rv"><b data-count="12">0</b><span>Services</span></div>
<div class="stat rv"><b>₱<span data-count="200">0</span></b><span>Care Wash</span></div>
<div class="stat rv"><b>₱<span data-count="7499">0</span></b><span>Ceramic, from</span></div></div>
<div class="rows">
<div class="row rv"><span class="d">Value 01</span><div><h3>Inspect before selling</h3><p>Swirls, chips and oxidation shown under the lights. Walang pilitan — no pressure.</p></div><span class="arr">—</span></div>
<div class="row rv"><span class="d">Value 02</span><div><h3>Right service, first time</h3><p>Impact, maintenance, gloss or privacy — the need chooses PPF, coating, tint or detailing.</p></div><span class="arr">—</span></div>
<div class="row rv"><span class="d">Value 03</span><div><h3>Documented results</h3><p>Free before &amp; after photo documentation on inspection and restoration work.</p></div><span class="arr">—</span></div>
</div><p style="margin-top:44px" class="rv"><a class="btn dark" href="book.html">Visit the bay →</a></p></div></section>"""+foot()
write("about.html",a)

# ---------- FAQ ----------
faqs=[("Is the paint inspection really free?","Yes — the shop publishes a free paint inspection with free before & after photo documentation. They show swirls, chips and oxidation under the lights before you decide. No pressure."),
("PPF, ceramic, or tint — which do I need?","Chips and road debris: PPF. Gloss and easier washing: ceramic or graphene coating. Privacy and heat: nano ceramic tint. Many cars combine them; the inspection settles it."),
("How much is ceramic coating?","Published from ₱7,499. Care Wash is ₱200. PPF and tint are quoted per vehicle — message your car model and what you want done."),
("What warranty do I get?","Published posts mention a 10-year PPF warranty, an 8-year nano tint warranty, and a lifetime badge in seasonal promos. Because they differ by package and promo, confirm the exact warranty for your package when booking — we won't print one number for everything."),
("Are there promos?","Seasonal sales recur — 50% off selected services and up to 50% off Avery Dennison® PPF have been posted. Ask what's currently running; past promo payment notes mention GCash and cash."),
("How do I book?","Message the Facebook page (@AutoRRcarwash) with “QUOTE”, or call 0917 321 5962. Slots fill fast in full-schedule weeks."),
("What are your hours?","Listings differ (Mon–Sat mornings to early evening), so call or message to confirm today's hours before driving over. Sunday opening is not confirmed in published listings."),
("Where are you?","72 Sct. De Guia St., Brgy. Laging Handa, Quezon City 1103.")]
f=head("FAQ","Free inspection, PPF vs ceramic vs tint, prices, warranty and booking at Auto RR Quezon City.")
f+=ihero("FAQ · Before you book","Questions, <em class='it'>answered straight.</em>","Everything below comes from the shop's own published posts. Where posts conflict, we say so.","light","04 / FAQ","Questions")
f+='<section><div class="wrap"><div class="acc">'
for q,ans in faqs:
    f+=f'<div class="accitem rv"><button class="accbtn"><b>{q}</b><span class="pm">+</span></button><div class="accbody"><p>{ans}</p></div></div>'
f+=f"""</div><p style="margin-top:48px" class="rv"><a class="btn dark" href="book.html">Book free inspection →</a></p></div></section>"""+foot()
write("faq.html",f)

# ---------- BOOK ----------
b=head("Book a Slot","Book free paint inspection, PPF, ceramic coating, tint or detailing at Auto RR Quezon City. Call 0917 321 5962.")
b+=ihero("Book · Message or call","Reserve <em class='it'>your slot.</em>","Full-schedule weeks are normal here. Prepare your booking below, then send it in one tap — or just call.","olive","05 / Book","Book")
b+=f"""<section><div class="wrap"><div class="bookgrid"><div class="rv">
<div class="detail"><small>Call</small><b><a href="tel:{TEL}">{PHONE}</a></b></div>
<div class="detail"><small>Facebook Messenger</small><b><a href="{MSG}" target="_blank" rel="noopener">Message “QUOTE”</a></b></div>
<div class="detail"><small>Shop</small><b>{ADDR}</b></div>
<div class="detail"><small>Hours</small><b>Mon–Sat — call to confirm</b></div>
<p class="note">No online payment or slot system is published — booking is confirmed by the shop by message or call.</p></div>
<form id="bookForm" class="rv"><div class="radios">
<label><input type="radio" name="service" value="Free paint inspection" checked>Free inspection</label>
<label><input type="radio" name="service" value="PPF">PPF</label>
<label><input type="radio" name="service" value="Ceramic coating">Ceramic</label>
<label><input type="radio" name="service" value="Graphene coating">Graphene</label>
<label><input type="radio" name="service" value="Nano ceramic tint">Tint</label>
<label><input type="radio" name="service" value="Detailing">Detailing</label>
<label><input type="radio" name="service" value="Care Wash">Care Wash ₱200</label></div>
<div class="frow"><div class="field"><label>Your name</label><input name="name" autocomplete="name"></div>
<div class="field"><label>Phone</label><input name="phone" autocomplete="tel"></div></div>
<div class="frow"><div class="field"><label>Vehicle</label><input name="vehicle" placeholder="e.g. Nissan Patrol"></div>
<div class="field"><label>Preferred date</label><input name="date" type="date"></div></div>
<div class="field"><label>What do you want done?</label><textarea name="notes"></textarea></div>
<button class="btn dark" type="submit">Prepare my booking →</button><div id="formOut" style="margin-top:22px"></div></form>
</div></div></section>"""+foot()
write("book.html",b)

# ---------- CONTACT ----------
c=head("Contact & Location","Auto RR Car Care, 72 Sct. De Guia St., Brgy. Laging Handa, Quezon City. Call 0917 321 5962.")
c+=ihero("Contact · Laging Handa","Find <em class='it'>the bay.</em>","72 Scout De Guia, Brgy. Laging Handa, Quezon City — under the hexagonal lights.","tan","06 / Contact","Find Us")
c+=f"""<section><div class="wrap"><div class="locgrid rv">{panel("","Quezon City","Scout <i>De Guia.</i>")}
<div class="loccopy"><div class="detail"><small>Address</small><b>{ADDR}</b></div>
<div class="detail"><small>Phone</small><b><a href="tel:{TEL}">{PHONE}</a></b></div>
<div class="detail"><small>Hours</small><b>Mon–Sat · call to confirm today's hours</b></div>
<div class="detail"><small>Social</small><b><a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a></b></div>
<p style="margin:26px 0"><a class="btn dark" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps →</a></p>
<p class="note">Published hours conflict between listings and Sunday opening is unconfirmed — a quick call or message saves a wasted trip.</p></div></div>
<div class="rows">
<a class="row rv" href="faq.html"><span class="d">FAQ</span><div><h3>Before you drive over</h3><p>Prices, warranty, promos and booking — answered from the shop's own posts.</p></div><span class="arr">→</span></a>
<a class="row rv" href="book.html"><span class="d">Book</span><div><h3>Reserve a slot</h3><p>Message “QUOTE” with your car model, or prepare the booking here.</p></div><span class="arr">→</span></a>
</div></div></section>"""+foot()
write("contact.html",c)
print("done")
