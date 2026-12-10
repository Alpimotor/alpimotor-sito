#!/usr/bin/env python3
# Genera le pagine statiche del sito Alpimotor con header e footer comuni.
import json, pathlib, sys
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

TEL = "0121 500152"
TEL_LINK = "+390121500152"
EMAIL = "alpimotor@alpimotor.it"
EMAIL_VEND = "andrea@alpimotor.it"
INDIRIZZO = "Via Val Pellice, 71"
CITTA = "10060 San Secondo di Pinerolo (TO)"
AUTOSCOUT = "https://www.autoscout24.it/concessionari/alpimotor-srl"
VW_PROMO = "https://www.volkswagen.it/it/area-clienti/promozioni-e-vantaggi.html"
MAPS = "https://www.google.com/maps/search/?api=1&query=Alpimotor+Via+Val+Pellice+71+San+Secondo+di+Pinerolo&query_place_id=ChIJpZH-EMkliEcRMubv3g2cGYc"
SITO = "https://alpimotor.it/"
TODO = lambda t: f'<mark class="todo">{t}</mark>'

# Dati societari obbligatori sul sito (art. 2250 c.c. e art. 35 DPR 633/72), mostrati nel footer.
# Quelli con TODO vanno presi dalla visura camerale e inseriti al posto del segnaposto.
PIVA = "05564840014"
SEDE_LEGALE = f"{INDIRIZZO}, {CITTA}"   # da confermare: sede legale = sede operativa?
CF_RI = TODO("C.F. / n. Registro Imprese")
REA = TODO("REA TO-…")
CAPITALE = TODO("Capitale sociale € … i.v.")
SOCIO_UNICO = ""                         # se la visura dice "socio unico" scrivere: " &middot; Società con socio unico"
PEC = TODO("PEC")
AGGIORNATA = "10 dicembre 2026"           # data dell'informativa privacy

MENU = [("index.html","Home"),("servizi.html","Servizi"),("promozioni.html","Promozioni"),
        ("usato.html","Usato"),("news.html","News"),("contatti.html","Contatti")]

ICONE = {
 "consulenza": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 14h32v22H24l-8 7v-7h-6z"/><path d="M42 24h12v20h-5v6l-7-6H28v-8"/><path d="M18 22h16M18 29h10"/></svg>',
 "chiave": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40 8a14 14 0 0 0-13 19L9 45a5 5 0 0 0 7 7l18-18a14 14 0 0 0 19-13l-8 4-6-6 4-8a14 14 0 0 0-3 0z"/></svg>',
 "spunta": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="8" width="40" height="50" rx="5"/><path d="M24 8v6h16V8"/><path d="M22 36l7 7 14-15"/></svg>',
 "auto": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 40v-8l6-12a5 5 0 0 1 4-3h28a5 5 0 0 1 4 3l6 12v8a3 3 0 0 1-3 3H11a3 3 0 0 1-3-3z"/><path d="M8 32h48"/><circle cx="19" cy="43" r="5"/><circle cx="45" cy="43" r="5"/></svg>',
 "gomma": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5"><circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="10"/><path d="M32 8v8M32 48v8M8 32h8M48 32h8M15 15l6 6M43 43l6 6M15 49l6-6M43 21l6-6"/></svg>',
 "scudo": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"><path d="M32 6l20 8v16c0 13-9 23-20 28C21 53 12 43 12 30V14z"/><path d="M23 32l6 6 12-13" stroke-linecap="round"/></svg>',
 "euro": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"><path d="M46 16a20 20 0 1 0 0 32"/><path d="M12 28h26M12 36h26"/></svg>',
 "flotta": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 44v-6l4-8a4 4 0 0 1 3-2h18a4 4 0 0 1 3 2l4 8v6z"/><path d="M28 28l3-6a4 4 0 0 1 3-2h18a4 4 0 0 1 3 2l4 8v6H40"/><circle cx="12" cy="45" r="4"/><circle cx="28" cy="45" r="4"/></svg>',
 "vernice": '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 12h36v14H10z"/><path d="M46 19h8v14H30v8"/><rect x="25" y="41" width="10" height="16" rx="2"/></svg>',
}

def head(titolo, descr, pagina, url=None, extra="", img="img/cover.webp"):
    # url: indirizzo canonico della pagina (di solito coincide con la voce di menu)
    # extra: righe aggiuntive nell'<head>, ad esempio i dati strutturati
    url = pagina if url is None else url
    canon = (SITO if url == "index.html" else SITO + url) if url else ""
    meta_seo = (f'<link rel="canonical" href="{canon}">\n<meta property="og:type" content="website">\n'
                f'<meta property="og:site_name" content="Alpimotor">\n<meta property="og:locale" content="it_IT">\n'
                f'<meta property="og:title" content="{titolo}">\n<meta property="og:description" content="{descr}">\n'
                f'<meta property="og:url" content="{canon}">\n<meta property="og:image" content="{SITO}{img}">\n'
                if canon else '<meta name="robots" content="noindex">\n')
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h==pagina else ""}>{t}</a></li>' for h,t in MENU)
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo}</title>
<meta name="description" content="{descr}">
{meta_seo}{extra}<link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
</head>
<body>
<div class="topbar"><div class="wrap">
  <div class="info">
    <span>Tel. <a href="tel:{TEL_LINK}">{TEL}</a></span>
    <span><a href="{MAPS}">{INDIRIZZO}, San Secondo di Pinerolo (TO)</a></span>
  </div>
  <span class="orario-oggi">Officina lun-ven 8-12 / 14-18</span>
</div></div>
<header class="site"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Alpimotor, torna alla Home">
    <img src="img/logo.png" alt="Alpimotor, passione e auto" width="96" height="56">
  </a>
  <button class="hamburger" aria-label="Apri il menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  <nav class="menu" id="menu"><ul>{nav}<li class="cta"><a href="contatti.html#prenota">Prenota</a></li></ul></nav>
</div></header>
<main>
'''

FOOT = f'''</main>
<footer class="site"><div class="wrap">
  <div>
    <img class="logo-footer" src="img/logo-bianco.png" alt="Alpimotor" width="100" height="56">
    <p>Centro ufficiale Volkswagen, Centro Revisioni e Concessionario Multimarca. Dal 1988.</p>
    <p>{INDIRIZZO}<br>{CITTA}<br><a href="{MAPS}">Apri in Google Maps</a></p>
  </div>
  <div>
    <h3>Contatti</h3>
    <ul>
      <li>Tel. <a href="tel:{TEL_LINK}">{TEL}</a></li>
      <li>Service: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>Vendite: <a href="mailto:{EMAIL_VEND}">{EMAIL_VEND}</a></li>
      <li><a href="contatti.html#prenota">Prenota un appuntamento</a></li>
    </ul>
  </div>
  <div>
    <h3>Orari</h3>
    <ul>
      <li>Officina: lun-ven 8:00-12:00 / 14:00-18:00</li>
      <li>Revisioni: lun-sab, su prenotazione</li>
      <li>Vendite: lun-sab</li>
      <li><a href="contatti.html#orari">Tutti gli orari</a></li>
    </ul>
  </div>
  <div>
    <h3>Pagine</h3>
    <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in MENU)}<li><a href="officina-volkswagen-pinerolo.html">Officina Volkswagen</a></li><li><a href="revisione-auto-pinerolo.html">Revisioni</a></li><li><a href="privacy.html">Privacy e cookie</a></li></ul>
  </div>
  <p class="legale">&copy; <span class="anno">2026</span> Alpimotor S.r.l. &middot; Sede legale {SEDE_LEGALE} &middot; P.IVA {PIVA} &middot; C.F. e iscrizione Registro Imprese di Torino {CF_RI} &middot; {REA} &middot; {CAPITALE}{SOCIO_UNICO} &middot; PEC {PEC}<br>
  Questo sito non usa cookie: <a href="privacy.html">privacy e cookie</a>. Volkswagen e i relativi marchi appartengono a Volkswagen AG.</p>
</div></footer>
<script src="js/main.js"></script>
</body>
</html>
'''

def testata(titolo, sotto):
    return f'<section class="testata"><div class="wrap"><h1>{titolo}</h1><p>{sotto}</p></div></section>\n'

def card(ico, titolo, testo, link=None, etichetta=None):
    l = f'<a class="link" href="{link}">{etichetta} &rarr;</a>' if link else ""
    return f'<article class="card"><div class="ico">{ICONE[ico]}</div><div class="corpo"><h3>{titolo}</h3>{testo}{l}</div></article>'

CTA = f'''<section class="band blu cta-band"><div class="wrap">
  <div><h2>Il tuo prossimo appuntamento parte da qui</h2><p>Tagliando, revisione, una nuova auto o una consulenza: scrivici o chiamaci, al resto pensiamo noi.</p></div>
  <div class="btns" style="margin:0"><a class="btn bianco" href="contatti.html#prenota">Prenota online</a><a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a></div>
</div></section>
'''

ORARI = '''<div class="orari">
  <div class="orario"><h3>Officina e Service</h3><table>
    <tr><td>Lunedì - Venerdì</td><td>8:00-12:00<br>14:00-18:00</td></tr>
    <tr><td>Sabato e domenica</td><td>Chiuso</td></tr></table></div>
  <div class="orario"><h3>Centro Revisioni</h3><table>
    <tr><td>Lunedì - Venerdì</td><td>9:00-12:00<br>14:30-18:00</td></tr>
    <tr><td>Sabato</td><td>9:00-12:00<br>15:00-18:00</td></tr>
    <tr><td>Domenica</td><td>Chiuso</td></tr></table>
    <p class="nota">Solo su prenotazione</p></div>
  <div class="orario"><h3>Vendite</h3><table>
    <tr><td>Lunedì - Venerdì</td><td>8:30-12:30<br>14:30-18:30</td></tr>
    <tr><td>Sabato</td><td>8:30-12:30<br>15:00-18:30</td></tr>
    <tr><td>Domenica</td><td>Chiuso</td></tr></table></div>
</div>'''

# Dati strutturati (schema.org): dicono a Google chi siamo, dove siamo e gli orari.
# Gli orari devono restare uguali a quelli della tabella ORARI e delle schede Google.
def _orari(giorni, *fasce):
    return [{"@type": "OpeningHoursSpecification", "dayOfWeek": giorni, "opens": a, "closes": c} for a, c in fasce]
FERIALI = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
INDIRIZZO_LD = {"@type": "PostalAddress", "streetAddress": INDIRIZZO, "postalCode": "10060",
                "addressLocality": "San Secondo di Pinerolo", "addressRegion": "TO", "addressCountry": "IT"}
ZONA = ["Pinerolo", "San Secondo di Pinerolo", "Bricherasio", "Osasco", "Prarostino", "Luserna San Giovanni",
        "Torre Pellice", "Porte", "Villar Perosa", "Cavour", "Val Pellice", "Val Chisone"]
DATI_STRUTTURATI = {
  "@context": "https://schema.org",
  "@type": "AutoDealer",
  "@id": SITO + "#alpimotor",
  "name": "Alpimotor",
  "legalName": "Alpimotor S.r.l.",
  "description": "Centro ufficiale Volkswagen, Centro Revisioni e concessionario multimarca di auto nuove e usate a San Secondo di Pinerolo (TO), dal 1988.",
  "url": SITO,
  "logo": SITO + "img/logo.png",
  "image": SITO + "img/cover.webp",
  "telephone": "+39 0121 500152",
  "email": EMAIL,
  "vatID": "IT05564840014",
  "foundingDate": "1988",
  "address": INDIRIZZO_LD,
  "hasMap": "https://maps.google.com/?cid=9734983652926809650",
  "areaServed": [{"@type": "City", "name": z} for z in ZONA],
  "brand": {"@type": "Brand", "name": "Volkswagen"},
  "openingHoursSpecification": _orari(FERIALI, ("08:30", "12:30"), ("14:30", "18:30")) + _orari(["Saturday"], ("08:30", "12:30"), ("15:00", "18:30")),
  "sameAs": ["https://www.facebook.com/260859524374349", "https://www.instagram.com/alpimotor_vw/", AUTOSCOUT,
             "https://maps.google.com/?cid=9734983652926809650"],
  "department": [{
    "@type": "AutoRepair",
    "@id": SITO + "#service",
    "name": "Alpimotor Volkswagen Service",
    "description": "Officina autorizzata Volkswagen e Centro Revisioni autorizzato per auto di tutte le marche.",
    "url": SITO + "officina-volkswagen-pinerolo.html",
    "telephone": "+39 0121 500152",
    "email": EMAIL,
    "address": INDIRIZZO_LD,
    "hasMap": "https://maps.google.com/?cid=5191970606547933665",
    "image": SITO + "img/cover.webp",
    "openingHoursSpecification": _orari(FERIALI, ("08:00", "12:00"), ("14:00", "18:00")),
    "sameAs": ["https://maps.google.com/?cid=5191970606547933665"]
  }]
}
LD = '<script type="application/ld+json">' + json.dumps(DATI_STRUTTURATI, ensure_ascii=False, separators=(",", ":")) + '</script>\n'

# scena alpina disegnata: fa da sfondo finché non c'è la foto, e resta sotto la foto
SCENA = '''<svg class="scena" viewBox="0 0 1600 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123562"/><stop offset="1" stop-color="#3f78b8"/></linearGradient>
<linearGradient id="neve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfdff0"/></linearGradient></defs>
<rect width="1600" height="700" fill="url(#cielo)"/>
<circle cx="1320" cy="150" r="60" fill="#ffb066" opacity=".9"/>
<path d="M0 470 L260 300 L420 400 L600 250 L760 380 L980 140 L1100 260 L1250 200 L1420 330 L1600 260 V700 H0Z" fill="#7fa3cf"/>
<path d="M980 140 L1040 205 L1010 200 L985 230 L955 195 L930 205Z" fill="url(#neve)"/>
<path d="M600 250 L650 300 L625 296 L600 320 L580 295 L560 300Z" fill="url(#neve)"/>
<path d="M0 540 L200 430 L380 500 L560 400 L760 480 L940 380 L1140 470 L1340 390 L1600 470 V700 H0Z" fill="#4f7fb5"/>
<path d="M0 610 Q400 520 800 580 T1600 560 V700 H0Z" fill="#2b5c93"/>
<g fill="#1C4E8B"><rect x="1080" y="520" width="40" height="50"/><path d="M1076 522 L1100 500 L1124 522Z"/><rect x="1130" y="505" width="18" height="70"/><path d="M1127 507 L1139 480 L1151 507Z"/><rect x="1155" y="530" width="50" height="40"/><path d="M1150 532 L1180 512 L1210 532Z"/><rect x="1215" y="540" width="34" height="30"/></g>
<path d="M0 640 Q400 600 800 640 T1600 630 V700 H0Z" fill="#163e6e"/>
<path d="M0 668 Q400 640 800 668 T1600 660" stroke="#ffb066" stroke-width="4" fill="none" stroke-dasharray="30 22"/>
</svg>'''

pagine = {}

pagine["index.html"] = head("Alpimotor | Service Volkswagen, Revisioni e Auto a San Secondo di Pinerolo (TO)",
  "Alpimotor a San Secondo di Pinerolo (TO): Centro ufficiale Volkswagen, Centro Revisioni e Concessionario Multimarca dal 1988. Consulenza flotte e automotive.", "index.html", extra=LD) + f'''
<section class="hero">
  {SCENA}
  <img class="foto" src="img/cover.webp" alt="" onerror="this.remove()">
  <video class="foto video-hero" muted loop playsinline preload="none" poster="img/cover.webp" data-src="video/hero-id4.mp4" aria-hidden="true" tabindex="-1"></video>
  <button class="video-pausa" type="button" hidden aria-label="Metti in pausa il video">Pausa</button>
  <div class="wrap">
    <p class="marchio-vw">Centro ufficiale Volkswagen &middot; Centro Revisioni &middot; Concessionario Multimarca</p>
    <h1>La tua storia su strada, dal 1988.</h1>
    <p>Ogni chilometro aggiunge un capitolo. Noi facciamo in modo che sia quello giusto: assistenza ufficiale, revisioni, vendita e consulenza, con l&rsquo;esperienza di chi fa questo mestiere da quasi quarant&rsquo;anni.</p>
    <div class="btns">
      <a class="btn bianco" href="contatti.html#prenota">Prenota tagliando o revisione</a>
      <a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="rapidi">
    <div><div class="et">Telefono</div><a class="val" href="tel:{TEL_LINK}">{TEL}</a></div>
    <div><div class="et">Dove siamo</div><a class="val" href="{MAPS}">{INDIRIZZO}</a></div>
    <div><div class="et">Officina</div><span class="val">Lun-ven 8-12 / 14-18</span></div>
    <div><div class="et">Revisioni</div><span class="val">Anche il sabato, su prenotazione</span></div>
  </div>
</div>

<section class="band"><div class="wrap">
  <div class="sezione-testa"><h2>Cosa facciamo</h2>
  <p class="lead">Un solo indirizzo per tutta la tua mobilità: assistenza, revisione, vendita e consulenza, con lo stesso standard di qualità.</p></div>
  <div class="grid quattro">
    {card("chiave","Centro ufficiale Volkswagen","<p>Tecnici formati dalla Casa, diagnosi ufficiale, ricambi originali e interventi in garanzia. La tua Volkswagen trattata come merita, e con la stessa cura anche le auto di altre marche.</p>","officina-volkswagen-pinerolo.html","Scopri il Service")}
    {card("spunta","Centro Revisioni","<p>Revisione ministeriale in sede, su prenotazione, anche il sabato. Auto di tutte le marche, tempi rapidi.</p>","revisione-auto-pinerolo.html","Come funziona")}
    {card("auto","Concessionario Multimarca","<p>Volkswagen nuove e usato multimarca selezionato e garantito, con valutazione della permuta e finanziamenti costruiti su di te.</p>","usato.html","Guarda l'usato")}
    {card("consulenza","Consulenza automotive","<p>Gestione flotte aziendali, ottimizzazione del parco auto e consulenza su acquisto, noleggio e costi di esercizio. Per aziende e privati.</p>","servizi.html#consulenza","Scopri la consulenza")}
  </div>
</div></section>

<section class="band grigio"><div class="wrap due">
  <div>
    <h2>Dal 1988, la differenza si sente su strada</h2>
    <p>Da quasi quarant'anni Alpimotor è il punto di riferimento del Pinerolese per chi cerca competenza e affidabilità. Una squadra di 12 professionisti tra tecnici, consulenti e specialisti, con competenza su ogni marca e sulle tecnologie più recenti, dall'ibrido all'elettrico.</p>
    <p>Il nostro metodo è semplice: diagnosi precisa, preventivo chiaro, tempi certi. Niente sorprese, solo un'auto che lavora per te ogni giorno.</p>
    <div class="btns"><a class="btn primario" href="contatti.html">Vieni a trovarci</a></div>
  </div>
  <div class="cifre">
    <div class="cifra"><b>1988</b><span>anno di fondazione</span></div>
    <div class="cifra"><b>12</b><span>persone in squadra</span></div>
    <div class="cifra"><b>4</b><span>aree: Service, Revisioni, Vendite, Consulenza</span></div>
    <div class="cifra"><b>1</b><span>solo posto per tutta la tua auto</span></div>
  </div>
</div></section>

<section class="band" id="orari"><div class="wrap">
  <h2>Orari</h2>
  {ORARI}
</div></section>
{CTA}''' + FOOT

pagine["servizi.html"] = head("Servizi: officina Volkswagen, revisioni e vendita auto a Pinerolo | Alpimotor", "Centro ufficiale Volkswagen, revisioni, carrozzeria, pneumatici, vendita, consulenza flotte e automotive ad Alpimotor, San Secondo di Pinerolo (TO).", "servizi.html") + testata("I nostri servizi","Assistenza ufficiale, revisioni, vendita e consulenza: tutto ciò che serve alla tua mobilità, qualunque auto guidi.") + f'''
<section class="band" id="service"><div class="wrap">
  <h2>Officina e Service</h2>
  <p>Siamo l'officina autorizzata Volkswagen di San Secondo di Pinerolo. <a href="officina-volkswagen-pinerolo.html">Scopri come lavoriamo sulla tua Volkswagen &rarr;</a></p>
  <div class="grid">
    {card("chiave","Service Volkswagen","<p>Centro ufficiale: tagliandi secondo il piano di manutenzione Volkswagen, aggiornamenti software, richiami e interventi in garanzia.</p><ul><li>Diagnosi con strumenti ufficiali</li><li>Ricambi e lubrificanti originali</li><li>Timbro e registrazione del tagliando</li></ul>")}
    {card("auto","Assistenza multimarca","<p>Facciamo manutenzione e riparazioni anche sulle auto di altre marche: tagliandi, freni, distribuzione, climatizzatore e diagnosi elettronica.</p>")}
    {card("gomma","Pneumatici","<p>Cambio stagionale, equilibratura, convergenza e vendita di pneumatici delle principali marche. Ti facciamo un preventivo prima di montare.</p>")}
    {card("vernice","Carrozzeria","<p>Ripristino di carrozzeria e verniciatura con ricambi originali, anche per sinistri.</p>")}
    {card("scudo","Ricambi e accessori originali","<p>Ricambi e accessori originali Volkswagen, ordinati e montati da noi: barre, ganci traino, tappetini, catene e molto altro.</p>")}
  </div>
</div></section>

<section class="band grigio" id="revisioni"><div class="wrap due">
  <div>
    <h2>Centro Revisioni</h2>
    <p>Facciamo la revisione ministeriale in sede, su prenotazione, anche il sabato mattina e pomeriggio.</p>
    <p>L'auto deve arrivare in ordine: nessuna spia accesa sul cruscotto, luci funzionanti, pneumatici in buono stato, tergicristalli efficienti. Se hai un dubbio, fai controllare l'auto qualche giorno prima.</p>
    <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota la revisione</a><a class="btn vuoto" href="revisione-auto-pinerolo.html">Prezzo, orari e cosa portare</a></div>
  </div>
  <div class="orario">
    <h3>Ogni quanto va fatta</h3>
    <table>
      <tr><td>Auto nuova</td><td>dopo 4 anni</td></tr>
      <tr><td>Poi</td><td>ogni 2 anni</td></tr>
      <tr><td>Scadenza</td><td>entro il mese</td></tr>
    </table>
    <p class="piccolo" style="margin-top:.6rem">Vale per le autovetture (Codice della Strada, art. 80). La revisione va fatta entro la fine del mese in cui scade.</p>
  </div>
</div></section>

<section class="band" id="vendite"><div class="wrap">
  <h2>Vendita e servizi finanziari</h2>
  <div class="grid">
    {card("auto","Auto nuove Volkswagen","<p>Ti aiutiamo a scegliere il modello e l'allestimento giusti e ti seguiamo fino alla consegna.</p>")}
    {card("spunta","Usato multimarca","<p>Auto usate controllate in officina prima della vendita, con garanzia.</p>","usato.html","Vedi l'usato")}
    {card("euro","Finanziamenti e permute","<p>Valutiamo la tua auto in permuta e prepariamo un finanziamento su misura, con rata e costi chiari prima di firmare.</p>")}
  </div>
</div></section>

<section class="band grigio" id="consulenza"><div class="wrap">
  <div class="sezione-testa"><h2>Consulenza automotive</h2>
  <p class="lead">L'esperienza di un centro ufficiale al servizio della tua azienda e delle tue scelte. Ti aiutiamo a spendere meglio e a guidare senza pensieri.</p></div>
  <div class="grid">
    {card("flotta","Gestione flotte aziendali","<p>Un referente unico per i veicoli della tua azienda: scelta dei mezzi, manutenzione programmata, scadenze, revisioni e sostituzioni, con meno fermi e costi sotto controllo.</p>")}
    {card("auto","Gestione del parco auto","<p>Analizziamo il tuo parco auto, chilometraggi e costi di esercizio per capire quali vetture tenere, rinnovare o sostituire, e quando conviene farlo.</p>")}
    {card("consulenza","Consulenza su misura","<p>Acquisto o noleggio, alimentazione più adatta, valore residuo, finanziamenti: ti consigliamo la soluzione giusta per le tue esigenze, da privato o da azienda.</p>")}
  </div>
  <div class="btns"><a class="btn primario" href="contatti.html#prenota">Richiedi una consulenza</a></div>
</div></section>
{CTA}''' + FOOT

pagine["promozioni.html"] = head("Promozioni Service | Alpimotor","Le promozioni Service Volkswagen in corso, valide anche presso Alpimotor a San Secondo di Pinerolo (TO).","promozioni.html") + testata("Promozioni Service","Le offerte Volkswagen su tagliandi, ricambi e manutenzione, valide anche nella nostra officina.") + f'''
<section class="band"><div class="wrap due">
  <div>
    <h2>Le promozioni Service Volkswagen</h2>
    <p>Come Service Partner Volkswagen applichiamo le promozioni ufficiali della Casa: pacchetti di manutenzione, tagliandi a prezzo dedicato per le vetture con qualche anno di vita, ricambi e accessori originali in offerta.</p>
    <p>L'elenco aggiornato, con condizioni e scadenze, è pubblicato sul sito Volkswagen Italia. Scegli la promozione che ti interessa e prenota da noi: pensiamo a tutto il resto.</p>
    <div class="btns">
      <a class="btn primario" href="{VW_PROMO}" target="_blank" rel="noopener">Vedi le promozioni su volkswagen.it</a>
      <a class="btn vuoto" href="contatti.html#prenota">Prenota con Alpimotor</a>
    </div>
  </div>
  <div class="grid">
    {card("chiave","Tagliandi e manutenzione","<p>Manutenzione secondo il piano Volkswagen, con ricambi e lubrificanti originali.</p>")}
    {card("scudo","Ricambi e accessori originali","<p>Le offerte del momento su ricambi, accessori e pneumatici.</p>")}
  </div>
</div></section>
{CTA}''' + FOOT

# Vetrina usato: le auto sono elencate in usato.json (si aggiorna a mano, vedi README).
# Niente lettura automatica di AutoScout24: le sue condizioni vietano la consultazione automatizzata.
from html import escape as _e
def _num(n): return f"{int(n):,}".replace(",", ".")
def vetrina_usato():
    try:
        dati = json.loads((pathlib.Path(__file__).parent / "usato.json").read_text(encoding="utf-8"))
        auto = dati.get("auto", [])
    except Exception as err:
        print("usato.json non leggibile, mostro solo il link ad AutoScout24:", err)
        auto = []
    if not auto:
        return ""
    schede = []
    for a in auto:
        nome = _e(f'{a.get("marca","")} {a.get("modello","")}'.strip())
        foto = (f'<img src="{_e(a["foto"])}" alt="{nome} usata in vendita da Alpimotor" loading="lazy" width="640" height="480">'
                if a.get("foto") else f'<div class="senza-foto">{ICONE["auto"]}<span>Foto su AutoScout24</span></div>')
        dati_auto = " · ".join(_e(x) for x in [a.get("immatricolazione",""), (_num(a["km"]) + " km") if a.get("km") not in (None, "") else "", a.get("alimentazione",""), a.get("cambio","")] if x)
        prezzo = f'€ {_num(a["prezzo"])}' if a.get("prezzo") else "Prezzo su richiesta"
        link = _e(a.get("annuncio") or AUTOSCOUT)
        schede.append(f'''<li class="auto"><a href="{link}" target="_blank" rel="noopener">
      <div class="foto">{foto}</div>
      <div class="info"><h3>{nome}</h3><p class="versione">{_e(a.get("versione",""))}</p><p class="dati">{dati_auto}</p>
      <p class="prezzo">{prezzo}</p><span class="vai">Vedi l'annuncio</span></div></a></li>''')
    schede.append(f'''<li class="auto tutte"><a href="{AUTOSCOUT}" target="_blank" rel="noopener"><div class="info"><h3>Tutte le nostre auto</h3><p>Foto, dotazioni e dettagli completi sulla nostra vetrina AutoScout24.</p><span class="vai">Apri la vetrina</span></div></a></li>''')
    return f'''
<section class="band grigio" id="disponibili"><div class="wrap">
  <div class="vetrina-testa">
    <div><h2>Le auto disponibili ora</h2><p>{len(auto)} vetture pronte in salone. Tocca una scheda per vedere l'annuncio completo.</p></div>
    <div class="frecce"><button type="button" class="freccia" data-dir="-1" aria-label="Auto precedenti">&#8249;</button><button type="button" class="freccia" data-dir="1" aria-label="Auto successive">&#8250;</button></div>
  </div>
  <ul class="carosello" aria-label="Auto usate disponibili">
    {"".join(schede)}
  </ul>
  <p class="nota-prezzi">Prezzi e disponibilità possono cambiare: chiamaci al <a href="tel:{TEL_LINK}" class="nowrap">{TEL}</a> per la conferma.</p>
</div></section>'''

pagine["usato.html"] = head("Auto usate garantite a Pinerolo | Alpimotor","Auto usate multimarca garantite e controllate in officina, ad Alpimotor a San Secondo di Pinerolo (TO), a pochi minuti da Pinerolo. Permuta e finanziamento.","usato.html") + testata("Auto usate garantite","Usato multimarca selezionato, verificato dai tecnici della nostra officina autorizzata Volkswagen.") + vetrina_usato() + f'''
<section class="band"><div class="wrap due" style="align-items:start">
  <div class="fisso">
    <h2>Ogni auto, controllata prima della consegna</h2>
    <p>Il nostro parco usato si rinnova ogni settimana. Tutte le vetture disponibili, con fotografie, caratteristiche e prezzo, sono pubblicate anche sulla nostra vetrina AutoScout24.</p>
    <div class="btns"><a class="btn primario" href="{AUTOSCOUT}" target="_blank" rel="noopener">Vedi tutte le auto su AutoScout24</a></div>
    <div class="btns"><a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a><a class="btn vuoto" href="contatti.html#prenota">Fissa un appuntamento</a></div>
  </div>
  <div class="grid">
    {card("spunta","Check-up tecnico completo","<p>Prima della consegna ogni vettura supera un controllo approfondito nella nostra officina autorizzata Volkswagen:</p><ul><li>diagnosi elettronica delle centraline</li><li>freni, sterzo e sospensioni</li><li>pneumatici, livelli e batteria</li><li>verifica di chilometraggio e storico manutenzioni</li></ul>")}
    {card("scudo","Garantita","<p>Tutte le nostre auto usate sono vendute con garanzia e con l'assistenza diretta della nostra officina, anche dopo l'acquisto.</p>")}
    {card("euro","Permuta e finanziamento","<p>Valutiamo la tua auto in permuta e ti proponiamo un finanziamento su misura, con rata e costi chiari prima della firma.</p>")}
  </div>
</div></section>
<section class="band blu" id="ricerca"><div class="wrap due">
  <div>
    <h2>Non trovi la tua auto? La cerchiamo noi, in tutta Europa.</h2>
    <p style="color:#c3cede">Grazie al nostro canale ufficiale esclusivo accediamo a una selezione di vetture usate garantite del Gruppo Volkswagen e delle principali marche, in Italia e in tutta Europa.</p>
    <p style="color:#c3cede">Dicci cosa cerchi: troviamo noi l'auto giusta per te, la verifichiamo e te la consegniamo pronta, garantita e con tutte le pratiche già sbrigate.</p>
    <div class="btns"><a class="btn bianco" href="contatti.html#prenota">Richiedi una ricerca personalizzata</a><a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a></div>
  </div>
  <ol class="passi">
    <li><b>Ci racconti cosa cerchi</b><span>Modello, budget, alimentazione, chilometri, allestimento: le tue esigenze, non le nostre giacenze.</span></li>
    <li><b>Cerchiamo per te</b><span>Selezioniamo le migliori proposte tra le vetture garantite disponibili in Italia e in Europa.</span></li>
    <li><b>Scegli con calma</b><span>Ti presentiamo le alternative con prezzo, storico e condizioni, senza impegno.</span></li>
    <li><b>Te la consegniamo pronta</b><span>Trasporto, controllo nella nostra officina, garanzia e immatricolazione: pensiamo a tutto noi.</span></li>
  </ol>
</div></section>
<section class="band"><div class="wrap"><div class="articolo">
  <h2>Usato garantito a San Secondo di Pinerolo</h2>
  <p>Siamo a San Secondo di Pinerolo, in Via Val Pellice 71, a pochi minuti dal centro di Pinerolo e all'ingresso della Val Pellice.</p>
  <p>Il vantaggio di comprare l'usato da un centro ufficiale Volkswagen del territorio è semplice: l'auto la controllano i tecnici della nostra officina prima della consegna, e dopo l'acquisto continui ad avere un'officina di riferimento a due passi da casa, per tagliandi, gomme e revisioni.</p>
  <p>Cerchi una Volkswagen usata, un'auto di un'altra marca o un'auto aziendale? Passa a trovarci in salone, oppure chiamaci al <a href="tel:{TEL_LINK}" class="nowrap">{TEL}</a> e ti diciamo subito cosa abbiamo disponibile.</p>
</div></div></section>
''' + FOOT

pagine["news.html"] = head("News e approfondimenti | Alpimotor","Consigli pratici su revisione, gomme invernali e manutenzione dalla squadra di Alpimotor.","news.html") + testata("News e approfondimenti","Consigli pratici per la tua auto, spiegati in modo semplice.") + f'''
<section class="band"><div class="wrap">
  <div class="grid">
    {card("gomma","Gomme nuove: davanti o dietro?","<p class='data'>Dicembre 2026 &middot; Parola d'officina #01</p><p>Se cambi solo due gomme, dove vanno quelle nuove? Quasi tutti rispondono davanti, ma la risposta giusta è un'altra.</p>","news-gomme-nuove-davanti-o-dietro.html","Leggi")}
    {card("gomma","Gomme d'inverno: la guida della nostra officina","<p class='data'>Dicembre 2026</p><p>Obbligo dal 15 novembre, battistrada, invernali o quattro stagioni, pressione e i trucchi dei nostri tecnici.</p>","news-gomme-invernali.html","Leggi")}
    {card("spunta","Revisione auto: scadenze e cosa si controlla","<p class='data'>Novembre 2026</p><p>Ogni quanto va fatta, cosa succede se la salti e come prepararti per passarla al primo colpo.</p>","news-revisione.html","Leggi")}
  </div>
</div></section>
''' + FOOT

# Rubrica "Parola d'officina": un articolo per ogni episodio pubblicato sui social.
LD_GOMME_DIETRO = '<script type="application/ld+json">' + json.dumps({
  "@context": "https://schema.org", "@type": "Article",
  "headline": "Gomme nuove: davanti o dietro?",
  "description": "Se cambi solo due gomme, quelle nuove vanno montate dietro, anche sulle auto a trazione anteriore. Ecco perché.",
  "image": SITO + "img/news/gomme-davanti-o-dietro-1.webp",
  "datePublished": "2026-12-04", "inLanguage": "it-IT",
  "mainEntityOfPage": SITO + "news-gomme-nuove-davanti-o-dietro.html",
  "author": {"@id": SITO + "#alpimotor"}, "publisher": {"@id": SITO + "#alpimotor"}
}, ensure_ascii=False, separators=(",", ":")) + '</script>\n'

pagine["news-gomme-nuove-davanti-o-dietro.html"] = head("Gomme nuove: davanti o dietro? | Alpimotor Pinerolo",
  "Cambi solo due gomme? Quelle nuove vanno montate dietro, anche sulle auto a trazione anteriore. La spiegazione della nostra officina di San Secondo di Pinerolo.",
  "news.html", url="news-gomme-nuove-davanti-o-dietro.html", extra=LD_GOMME_DIETRO, img="img/news/gomme-davanti-o-dietro-1.webp") + testata("Gomme nuove: davanti o dietro?","Parola d'officina #01: la risposta giusta in un minuto, direttamente dalla nostra officina.") + f'''
<section class="band"><div class="wrap"><div class="articolo">
  <p class="data">Dicembre 2026 &middot; Parola d'officina #01</p>
  <p>È una domanda che sentiamo spesso in accettazione: <strong>se cambio solo due gomme, quelle nuove le monto davanti o dietro?</strong></p>
  <p>Quasi tutti rispondono "davanti", perché lì si sterza, si frena e, sulla maggior parte delle auto, c'è anche la trazione. Sembra logico, ed è proprio per questo che le gomme davanti si consumano prima. Ma la risposta giusta è un'altra.</p>

  <h2>La risposta: le gomme migliori vanno sempre dietro</h2>
  <p>Le due gomme nuove, o comunque quelle con più battistrada, vanno montate <strong>sull'asse posteriore</strong>. Vale anche per le auto a trazione anteriore, cioè la maggior parte delle utilitarie e delle compatte, Volkswagen comprese. Lo raccomandano i principali produttori di pneumatici, come Michelin, Continental e Pirelli.</p>
  <figure class="fig-articolo"><img src="img/news/gomme-davanti-o-dietro-2.webp" alt="Illustrazione: auto vista dall'alto con le gomme nuove montate sull'asse posteriore" width="720" height="900" loading="lazy"><figcaption>Davanti decidi la direzione, dietro tieni l'auto in strada.</figcaption></figure>

  <h2>Il perché: in curva, sul bagnato</h2>
  <p>La differenza si vede quando l'asfalto è viscido, per esempio in una curva sotto la pioggia. Una gomma con poco battistrada smaltisce peggio l'acqua e perde aderenza prima di una nuova. Conta quindi <strong>quale asse perde aderenza per primo</strong>:</p>
  <ul>
    <li><strong>Se le gomme consumate sono davanti</strong>, l'auto tende ad allargare la curva (si chiama <em>sottosterzo</em>). Lo senti arrivare e, d'istinto, correggi rallentando: la situazione si riprende.</li>
    <li><strong>Se le gomme consumate sono dietro</strong>, il posteriore scappa e l'auto si gira (<em>sovrasterzo</em>). Succede di colpo ed è molto più difficile da controllare, anche per un guidatore esperto.</li>
  </ul>
  <figure class="fig-articolo"><img src="img/news/gomme-davanti-o-dietro-3.webp" alt="Illustrazione: confronto tra gomme consumate davanti (l'auto allarga la curva) e consumate dietro (l'auto si gira)" width="720" height="900" loading="lazy"></figure>
  <p>Con le gomme migliori dietro, l'auto resta stabile e prevedibile anche quando la strada è bagnata. Sulle nostre strade, tra Pinerolo, la Val Pellice e la Val Chisone, d'inverno capita spesso.</p>

  <h2>Due cose da sapere in più</h2>
  <ul>
    <li><strong>Il battistrada:</strong> il minimo di legge è 1,6 mm, ma sul bagnato l'aderenza cala molto prima. Per le gomme invernali consigliamo di non scendere sotto i 4 mm.</li>
    <li><strong>Trazione integrale (come le Volkswagen 4MOTION):</strong> qui conviene cambiare tutte e quattro le gomme insieme, perché gomme molto diverse tra i due assi possono affaticare la trasmissione. Se hai un dubbio, chiedici prima di comprarle.</li>
  </ul>

  <h2>Il consiglio dell'officina</h2>
  <p>Hai un dubbio sulle tue gomme? Passa da noi in Via Val Pellice 71 a San Secondo di Pinerolo, a pochi minuti da Pinerolo: <strong>controlliamo battistrada e pressione e ti diciamo come montarle</strong>. Se servono gomme nuove ti facciamo un preventivo prima di montare, e le gomme che smonti le possiamo tenere noi in deposito.</p>
  <p>Chiamaci al <a href="tel:{TEL_LINK}" class="nowrap">{TEL}</a> o scrivici su <a href="https://wa.me/393316361447">WhatsApp al 331 6361447</a>.</p>
  <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota il controllo gomme</a><a class="btn vuoto" href="officina-volkswagen-pinerolo.html">La nostra officina</a></div>
  <p class="data" style="margin-top:2em">Ogni mercoledì una nuova "Parola d'officina": la trovi anche su <a href="https://www.instagram.com/alpimotor_vw/">Instagram</a> e <a href="https://www.facebook.com/260859524374349">Facebook</a>.</p>
</div></div></section>
''' + FOOT

pagine["news-gomme-invernali.html"] = head("Gomme d'inverno: la guida della nostra officina | Alpimotor","Obbligo dal 15 novembre al 15 aprile, battistrada, invernali o quattro stagioni, pressione e i consigli dei tecnici Alpimotor di San Secondo di Pinerolo.","news.html", url="news-gomme-invernali.html") + testata("Gomme d'inverno: la guida della nostra officina","Regole, battistrada, pressione e qualche trucco del mestiere, spiegati come li spieghiamo al banco accettazione.") + f'''
<section class="band"><div class="wrap"><div class="articolo">
  <p class="data">Dicembre 2026 &middot; 5 minuti di lettura</p>
  <p>Ogni anno, tra fine ottobre e metà novembre, il telefono dell'officina suona più spesso del solito: &laquo;Quando devo montare le invernali?&raquo;, &laquo;Le mie gomme durano ancora un inverno?&raquo;, &laquo;Le quattro stagioni vanno bene?&raquo;. Abbiamo messo per iscritto le risposte che diamo tutti i giorni ai nostri clienti, così te le puoi leggere con calma.</p>

  <div class="riquadro">
    <h3>In breve</h3>
    <ul>
      <li>Obbligo di gomme invernali o catene a bordo dal <strong>15 novembre al 15 aprile</strong>, sulle strade indicate dai cartelli.</li>
      <li>Battistrada minimo per legge <strong>1,6 mm</strong>, ma sulla neve sotto i <strong>4 mm</strong> la gomma invernale lavora male.</li>
      <li>Controlla la <strong>pressione</strong> una volta al mese, a gomme fredde: con il freddo scende.</li>
      <li>Gomme con più di <strong>5-6 anni</strong>: anche se il battistrada c'è, la mescola si indurisce.</li>
    </ul>
  </div>

  <h2>Le regole: dal 15 novembre al 15 aprile</h2>
  <p>In Italia l'obbligo vale dal <strong>15 novembre al 15 aprile</strong> sulle strade dove l'ente proprietario (Comune, Città metropolitana, ANAS, società autostradali) lo ha deciso con un'ordinanza. Qui da noi riguarda buona parte delle strade provinciali e tutte quelle che salgono in valle, quindi il consiglio pratico è semplice: <strong>considera l'obbligo sempre attivo</strong> e guarda i cartelli lungo il percorso.</p>
  <p>Per essere in regola hai due strade: gomme invernali montate (o quattro stagioni omologate per l'inverno, con la sigla <strong>M+S</strong> sul fianco) oppure <strong>catene o calze da neve a bordo</strong>, adatte alla misura delle tue gomme.</p>
  <p>Chi viene fermato senza l'una o l'altra cosa rischia una multa che fuori dai centri abitati parte da 87 euro, e può essere obbligato a fermarsi finché l'auto non è in regola.</p>
  <h3>Il mese di tolleranza e il codice di velocità</h3>
  <p>Molte gomme invernali hanno un codice di velocità più basso di quello scritto sul libretto (per esempio una &laquo;T&raquo;, 190 km/h, al posto di una &laquo;V&raquo;). È permesso, purché il codice non sia sotto la &laquo;Q&raquo; (160 km/h), ma <strong>solo dal 15 ottobre al 15 maggio</strong>. Se a giugno giri ancora con quelle gomme la multa è molto più pesante, oltre 400 euro, con il ritiro del libretto. Se invece le tue invernali hanno lo stesso codice del libretto, puoi tenerle tutto l'anno: è consentito, anche se d'estate si consumano in fretta e frenano peggio.</p>

  <h2>Quanto battistrada serve davvero</h2>
  <p>Per il Codice della Strada il minimo è <strong>1,6 mm</strong>. Ma è un limite legale, non un limite di sicurezza: una gomma invernale funziona perché le lamelle del battistrada &laquo;mordono&raquo; la neve, e sotto i <strong>4 mm</strong> quelle lamelle sono quasi sparite. Noi in officina, quando misuriamo 4 mm o meno su una invernale, consigliamo di cambiarla prima dell'inverno.</p>
  <p>Per controllarla da solo cerca nei canali del battistrada i piccoli &laquo;dentini&raquo; in rilievo (gli indicatori di usura): quando il battistrada arriva alla loro altezza la gomma è a 1,6 mm ed è da cambiare subito. Molte invernali hanno anche un secondo indicatore, spesso a forma di fiocco di neve, che segnala i 4 mm.</p>
  <h3>Guarda anche l'età</h3>
  <p>Sul fianco c'è la sigla DOT con quattro cifre: sono settimana e anno di produzione. <strong>4721</strong> vuol dire 47ª settimana del 2021. Dopo 5-6 anni la gomma si indurisce, tiene meno sul freddo e sul bagnato, anche se a vederla sembra ancora buona.</p>

  <h2>Quando cambiarle</h2>
  <p>La regola che usano i gommisti è quella dei <strong>7 gradi</strong>: quando le temperature restano stabilmente sotto i 7 °C, soprattutto la mattina presto, la gomma estiva diventa rigida e perde aderenza, quella invernale invece lavora meglio. Da noi succede di solito tra fine ottobre e inizio novembre. In primavera vale il contrario: quando le minime restano sopra i 7 °C, si torna alle estive.</p>
  <p>Un consiglio da chi vede l'agenda dell'officina: <strong>non aspettare la prima nevicata</strong>. Quel giorno chiamano tutti insieme e i tempi di attesa si allungano. Chi prenota a fine ottobre trova posto subito.</p>

  <h2>Invernali, quattro stagioni o catene?</h2>
  <p>Non c'è una risposta uguale per tutti: dipende da dove guidi e da quanti chilometri fai. Il nostro modo di ragionare è questo.</p>
  <ul>
    <li><strong>Sali spesso in valle o in montagna</strong>, per lavoro o per sciare: scegli le <strong>invernali vere</strong>, con il simbolo della montagna a tre punte e il fiocco di neve. Su neve fresca e ghiaccio fanno la differenza, e la differenza si misura in metri di frenata.</li>
    <li><strong>Giri soprattutto in pianura</strong>, tra Pinerolo e Torino, e in montagna ci vai qualche volta: una buona <strong>quattro stagioni</strong> con il simbolo del fiocco di neve è un compromesso sensato. Risparmi i due cambi all'anno, ma accetti qualche prestazione in meno sia d'estate sia sulla neve vera.</li>
    <li><strong>Solo catene a bordo</strong>: sono in regola, ma servono per un tratto con neve, non per guidare tutto l'inverno. Sotto lo zero, sull'asfalto asciutto, una gomma estiva resta rigida e frena peggio.</li>
  </ul>
  <p>Una cosa che in tanti scoprono troppo tardi: <strong>non su tutte le auto si possono montare le catene</strong>. Su diversi modelli, soprattutto con cerchi grandi, il libretto di uso e manutenzione lo vieta o ammette solo certe misure. Controlla, oppure chiedi a noi, e prova a montarle una volta nel cortile di casa, non al buio sul ciglio della strada.</p>

  <h2>Pressione: il controllo che quasi nessuno fa</h2>
  <p>Con il freddo l'aria nelle gomme si contrae: in pratica la pressione scende di circa <strong>0,1 bar ogni 10 gradi</strong> in meno. Una gomma gonfiata a settembre, a dicembre è quasi sempre bassa. Gomme sgonfie vogliono dire più consumo di carburante, usura sui bordi e una macchina che risponde peggio nelle curve.</p>
  <ul>
    <li>Controllala <strong>una volta al mese</strong> e prima di un viaggio, a gomme fredde (cioè prima di aver fatto chilometri).</li>
    <li>I valori giusti per la tua auto sono su un'etichetta nello sportellino del carburante o sul montante della porta del guidatore, non sul fianco della gomma.</li>
    <li>Se la tua auto ha la spia della pressione, dopo aver corretto i valori o cambiato le gomme va fatta la <strong>taratura dal menu</strong> dell'auto. Al cambio gomme la facciamo noi.</li>
  </ul>

  <h2>I consigli dei nostri tecnici</h2>
  <ul>
    <li><strong>Il dado antifurto.</strong> Se i cerchi hanno un bullone antifurto, tieni la sua chiave in macchina, nel vano della ruota di scorta o nel portaoggetti. Senza quella chiave nessuno, nemmeno noi, smonta la ruota in pochi minuti.</li>
    <li><strong>Ricontrolla il serraggio</strong> dei bulloni dopo i primi 50-100 km dal cambio gomme: è una buona abitudine, soprattutto con cerchi in lega.</li>
    <li><strong>Buche e marciapiedi.</strong> Dopo una botta forte, se il volante non è più dritto o senti vibrazioni, serve un controllo di convergenza ed equilibratura: una gomma che lavora storta si mangia in pochi mesi.</li>
    <li><strong>Consumo storto.</strong> Se un lato della gomma è più consumato dell'altro, non è la gomma: è l'assetto. Meglio scoprirlo prima di comprarne di nuove.</li>
    <li><strong>Deposito gomme.</strong> Le gomme che smonti le possiamo tenere noi fino alla prossima stagione, pulite e conservate nel modo giusto. Niente più gomme in cantina o sul balcone.</li>
  </ul>

  <h2>Cosa facciamo quando porti l'auto per il cambio gomme</h2>
  <p>Non ci limitiamo a svitare e riavvitare. Misuriamo il battistrada e controlliamo la data di produzione, equilibriamo le ruote, regoliamo la pressione, ripristiniamo il sistema di controllo pressione e, se vediamo un consumo strano, te lo diciamo prima di fare qualsiasi altra cosa. Se le gomme sono da cambiare, ti facciamo il <strong>preventivo prima di montare</strong>, senza sorprese.</p>

  <div class="riquadro">
    <h3>Prenota il cambio gomme</h3>
    <p>Chiamaci allo <a href="tel:+390121500152">0121 500152</a>, scrivi a <a href="mailto:alpimotor@alpimotor.it?subject=Prenotazione%20cambio%20gomme">alpimotor@alpimotor.it</a> oppure usa il modulo online. Ti aspettiamo in Via Val Pellice 71 a San Secondo di Pinerolo.</p>
    <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota online</a><a class="btn vuoto" href="tel:+390121500152">Chiama l'officina</a></div>
  </div>
  <p class="nota-fonti">Le regole riportate valgono per l'Italia e sono aggiornate a dicembre 2026. Date e strade con obbligo possono cambiare con le ordinanze locali: fai sempre fede ai cartelli.</p>
</div></div></section>
''' + FOOT

pagine["news-revisione.html"] = head("Revisione auto: scadenze e controlli | Alpimotor","Ogni quanto si fa la revisione dell'auto, cosa si controlla e come prepararsi.","news.html", url="news-revisione.html") + testata("Revisione auto: scadenze e cosa si controlla","Tutto quello che serve sapere prima di prenotare.") + f'''
<section class="band"><div class="wrap"><div class="articolo">
  <p class="data">Novembre 2026</p>
  <h2>Ogni quanto va fatta</h2>
  <p>Per le autovetture la prima revisione si fa <strong>4 anni dopo l'immatricolazione</strong>, poi <strong>ogni 2 anni</strong>. La scadenza cade nel mese dell'immatricolazione o dell'ultima revisione, e c'è tempo fino all'ultimo giorno di quel mese.</p>
  <h2>Se la salti</h2>
  <p>Circolare con la revisione scaduta comporta una multa e la sospensione dell'auto dalla circolazione finché non viene revisionata. In caso di incidente può anche complicare il rapporto con l'assicurazione.</p>
  <h2>Cosa si controlla</h2>
  <ul>
    <li>Freni, sterzo e sospensioni</li>
    <li>Luci, specchi, tergicristalli e clacson</li>
    <li>Pneumatici e cerchi</li>
    <li>Emissioni allo scarico</li>
    <li>Telaio, carrozzeria e dati del libretto</li>
  </ul>
  <h2>Come arrivare preparati</h2>
  <p>Porta il libretto di circolazione e controlla che tutte le lampadine funzionino: è il motivo più comune di esito "ripetere". Assicurati anche che sul cruscotto non ci siano spie accese: l'auto deve presentarsi alla revisione senza problemi.</p>
  <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota la revisione</a><a class="btn vuoto" href="revisione-auto-pinerolo.html">Il nostro Centro Revisioni</a></div>
</div></div></section>
''' + FOOT

pagine["contatti.html"] = head("Contatti e prenotazioni | Alpimotor","Telefono, email, orari e indirizzo di Alpimotor a San Secondo di Pinerolo (TO). Prenota tagliando e revisione.","contatti.html", extra=LD) + testata("Contatti","Siamo in Via Val Pellice 71, a San Secondo di Pinerolo (TO), a pochi minuti da Pinerolo. Chiamaci, scrivici o passa a trovarci.") + f'''
<section class="band"><div class="wrap">
  <div class="rapidi" style="margin-top:0">
    <div><div class="et">Telefono</div><a class="val" href="tel:{TEL_LINK}">{TEL}</a></div>
    <div><div class="et">Service e officina</div><a class="val" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><div class="et">Vendite (interno 3)</div><a class="val" href="mailto:{EMAIL_VEND}">{EMAIL_VEND}</a></div>
    <div><div class="et">Indirizzo</div><a class="val" href="{MAPS}">{INDIRIZZO}, {CITTA}</a></div>
  </div>
</div></section>

<section class="band grigio" id="prenota"><div class="wrap due" style="align-items:start">
  <div>
    <h2>Prenota un appuntamento</h2>
    <p>Tagliando, revisione, cambio gomme o un incontro con le vendite per un'auto nuova, un usato o la valutazione della tua permuta.</p>
    <p>Compila il modulo: si apre una email già pronta indirizzata a <a href="mailto:{EMAIL}">{EMAIL}</a>. La ricevi tu in copia nella posta inviata e noi ti richiamiamo per confermare giorno e ora.</p>
    <p>Preferisci telefonare? Chiama il <a href="tel:{TEL_LINK}" class="nowrap">{TEL}</a>.</p>
  </div>
  <form class="prenota" data-email="{EMAIL}">
    <label for="servizio">Cosa ti serve
      <select id="servizio" name="servizio">
        <optgroup label="Officina e revisioni"><option>Tagliando</option><option>Revisione</option><option>Cambio gomme</option><option>Riparazione o diagnosi</option></optgroup><optgroup label="Vendite"><option>Appuntamento vendite - auto nuova</option><option>Appuntamento vendite - auto usata</option><option>Ricerca auto personalizzata</option><option>Valutazione permuta</option><option>Preventivo finanziamento</option></optgroup><optgroup label="Consulenza"><option>Consulenza flotte e parco auto</option><option>Consulenza automotive</option></optgroup><option>Altro</option>
      </select></label>
    <div class="riga">
      <label for="nome">Nome e cognome<input id="nome" name="nome" required autocomplete="name"></label>
      <label for="telefono">Telefono<input id="telefono" name="telefono" type="tel" required autocomplete="tel"></label>
    </div>
    <div class="riga">
      <label for="auto">Auto e targa (se ne hai una)<input id="auto" name="auto" placeholder="Es. Golf, AB123CD"></label>
      <label for="giorno">Giorno preferito<input id="giorno" name="giorno" type="date"></label>
    </div>
    <label for="note">Note<textarea id="note" name="note" rows="3"></textarea></label>
    <p class="piccolo">I dati servono solo a ricontattarti per l'appuntamento. <a href="privacy.html">Informativa privacy</a></p>
    <button class="btn primario" type="submit">Prepara la richiesta</button>
    <p class="esito piccolo" hidden>Si è aperto il tuo programma di posta: controlla e premi Invia. Se non si apre, chiamaci al {TEL}.</p>
  </form>
</div></section>

<section class="band" id="orari"><div class="wrap">
  <h2>Orari</h2>
  {ORARI}
</div></section>
''' + FOOT

pagine["privacy.html"] = head("Privacy e cookie | Alpimotor","Informativa privacy e cookie del sito Alpimotor: quali dati trattiamo, perché e quali sono i tuoi diritti.","", url="privacy.html") + testata("Privacy e cookie","Quali dati trattiamo quando visiti il sito o ci contatti, e perché.") + f'''
<section class="band"><div class="wrap"><div class="articolo">
  <p class="piccolo">Informativa ai sensi dell'art. 13 del Regolamento UE 2016/679 (GDPR). Aggiornata al {AGGIORNATA}.</p>

  <h2>Chi tratta i dati</h2>
  <p>Il titolare del trattamento è <strong>Alpimotor S.r.l.</strong>, {SEDE_LEGALE}, P.IVA {PIVA}. Per qualsiasi domanda sulla privacy puoi scrivere a <a href="mailto:{EMAIL}">{EMAIL}</a> o chiamare il <a href="tel:{TEL_LINK}">{TEL}</a>.</p>

  <h2>Cookie: questo sito non ne usa</h2>
  <p>Il sito <strong>non installa cookie</strong> sul tuo dispositivo: né di profilazione, né di statistica, né tecnici. Non usiamo Google Analytics, pixel di Facebook o altri strumenti di tracciamento. Per questo non trovi il banner dei cookie: secondo le <a href="https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876" rel="noopener">Linee guida del Garante del 10 giugno 2021</a> il banner serve solo quando si usano cookie o strumenti che richiedono il consenso.</p>
  <p>Caratteri, immagini e video sono caricati dal sito stesso, senza collegamenti a servizi esterni (niente Google Fonts, video YouTube o mappe incorporate).</p>

  <h2>Dati di navigazione</h2>
  <p>Il sito è ospitato da <strong>GitHub, Inc.</strong> (88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA) con il servizio GitHub Pages. Come ogni server web, quando apri una pagina GitHub registra l'<strong>indirizzo IP</strong> del tuo dispositivo per ragioni di sicurezza e per proteggere il servizio da abusi. Noi non riceviamo questi dati e non li usiamo per identificarti.</p>
  <p>Base giuridica: il legittimo interesse a tenere online un sito sicuro (art. 6.1.f GDPR). GitHub tratta questi dati negli Stati Uniti e aderisce all'EU-U.S. Data Privacy Framework, riconosciuto dalla Commissione europea come garanzia adeguata (art. 45 GDPR). Dettagli nell'<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">informativa di GitHub</a>.</p>

  <h2>Richieste di appuntamento, email, telefono e WhatsApp</h2>
  <p>Il modulo di prenotazione non salva nulla sul sito: prepara una email che invii tu dal tuo programma di posta. Quando ci scrivi, ci chiami o ci contatti su WhatsApp, usiamo i dati che ci dai (nome, telefono, email, auto e targa, messaggio) per:</p>
  <ul>
    <li>rispondere alla richiesta e fissare l'appuntamento;</li>
    <li>preparare il preventivo e svolgere il servizio richiesto (officina, revisione, vendita).</li>
  </ul>
  <p>Base giuridica: misure precontrattuali ed esecuzione del contratto richiesti da te (art. 6.1.b GDPR). Darci i dati è facoltativo, ma senza non possiamo risponderti. Non li usiamo per pubblicità o newsletter senza il tuo consenso e non li cediamo a nessuno.</p>
  <p><strong>Per quanto tempo:</strong> le richieste che non diventano un lavoro le cancelliamo entro 12 mesi. Se diventano un servizio, i dati restano nella pratica cliente e i documenti fiscali li conserviamo per 10 anni, come prevede la legge (art. 2220 c.c.).</p>
  <p><strong>Chi li vede:</strong> il personale Alpimotor che segue la richiesta e i fornitori che ci aiutano a gestirla come responsabili del trattamento, per esempio il servizio di posta elettronica (Aruba S.p.A.). Se ci scrivi su WhatsApp vale anche l'informativa di WhatsApp. Per garanzie e campagne di richiamo i dati necessari possono essere comunicati al costruttore (Volkswagen Group Italia S.p.A.); per la revisione i dati del veicolo sono trasmessi alla Motorizzazione, come prevede la legge.</p>

  <h2>Link ad altri siti</h2>
  <p>Nel sito ci sono semplici link a Google Maps, Facebook, Instagram, WhatsApp, AutoScout24 e Volkswagen. Nessuno di questi servizi viene caricato finché non clicchi il link: da quel momento vale l'informativa del sito che apri.</p>

  <h2>I tuoi diritti</h2>
  <p>In ogni momento puoi chiederci di vedere i tuoi dati, correggerli, cancellarli, limitarne l'uso, riceverli in un formato leggibile (portabilità) o opporti al trattamento basato sul legittimo interesse (artt. 15-22 GDPR). Basta scrivere a <a href="mailto:{EMAIL}">{EMAIL}</a>: rispondiamo entro un mese. Non prendiamo decisioni automatizzate sulle persone.</p>
  <p>Se pensi che i tuoi dati siano trattati in modo scorretto puoi presentare reclamo al <a href="https://www.garanteprivacy.it" rel="noopener">Garante per la protezione dei dati personali</a>.</p>
</div></div></section>
''' + FOOT

ZONE_TESTO = "Pinerolo, San Secondo, Bricherasio, Osasco, Prarostino, Luserna San Giovanni, Torre Pellice, Cavour, Villar Perosa e tutta la Val Chisone e la Val Pellice"

pagine["revisione-auto-pinerolo.html"] = head("Revisione auto a Pinerolo, anche il sabato | Centro Revisioni Alpimotor",
  "Centro Revisioni autorizzato a San Secondo di Pinerolo, a pochi minuti da Pinerolo: revisione auto di tutte le marche, anche il sabato, su prenotazione. Auto di tutte le marche.",
  "servizi.html", url="revisione-auto-pinerolo.html", extra=LD) + testata("Revisione auto a San Secondo di Pinerolo",
  "Centro Revisioni autorizzato a pochi minuti da Pinerolo. Auto di tutte le marche, anche il sabato, su prenotazione.") + f'''
<section class="band"><div class="wrap due" style="align-items:start">
  <div>
    <h2>Revisione in sede, senza perdere tempo</h2>
    <p>Dal 2010 siamo Centro Revisioni autorizzato. Facciamo la revisione periodica sulle auto di tutte le marche, non solo Volkswagen, qui in Via Val Pellice 71 a San Secondo di Pinerolo.</p>
    <p>L'auto deve presentarsi alla revisione in ordine: <strong>nessuna spia accesa</strong> sul cruscotto, luci e frecce funzionanti, pneumatici in buono stato, tergicristalli e clacson efficienti. Se hai un dubbio, fai controllare l'auto qualche giorno prima della prenotazione.</p>
    <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota la revisione</a><a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a></div>
  </div>
  <div class="orario">
    <h3>Orari Centro Revisioni</h3>
    <table>
      <tr><td>Lunedì - Venerdì</td><td>9:00-12:00<br>14:30-18:00</td></tr>
      <tr><td>Sabato</td><td>9:00-12:00<br>15:00-18:00</td></tr>
      <tr><td>Domenica</td><td>Chiuso</td></tr>
    </table>
    <p class="nota">Solo su prenotazione</p>
  </div>
</div></section>

<section class="band grigio"><div class="wrap">
  <div class="grid">
    {card("euro","Quanto costa","<p>Da noi la revisione costa <strong>78,30 euro</strong>, tutto compreso. Nessun costo nascosto e nessuna sorpresa alla cassa.</p>")}
    {card("spunta","Cosa portare","<p>Basta la <strong>carta di circolazione</strong> (il libretto). Non serve che venga l'intestatario: l'auto la può portare chiunque.</p>")}
    {card("chiave","Ogni quanto va fatta","<p>La prima dopo <strong>4 anni</strong> dall'immatricolazione, poi <strong>ogni 2 anni</strong>, entro la fine del mese di scadenza.</p>","news-revisione.html","Scadenze e controlli")}
  </div>
</div></section>

<section class="band"><div class="wrap"><div class="articolo">
  <h2>Domande frequenti</h2>
  <h3>Quanto dura la revisione?</h3>
  <p>La prova in sé è rapida e, con la prenotazione, non si fa coda. Se vuoi, puoi aspettare da noi.</p>
  <h3>Cosa succede se l'auto non passa?</h3>
  <p>Se l'esito è "ripetere", hai un mese per sistemare il problema e ripresentare l'auto. Per evitarlo, controlla prima che non ci siano spie accese e che luci, gomme e tergicristalli siano a posto.</p>
  <h3>Fate la revisione anche alle auto non Volkswagen?</h3>
  <p>Sì: il Centro Revisioni lavora su auto di tutte le marche. Per veicoli diversi dalle autovetture chiamaci al <a href="tel:{TEL_LINK}" class="nowrap">{TEL}</a> e ti diciamo se possiamo farla noi.</p>
  <h3>Da dove arrivano i nostri clienti?</h3>
  <p>Siamo all'ingresso della Val Pellice, a pochi minuti dal centro di Pinerolo. Vengono da noi per la revisione da {ZONE_TESTO}.</p>
</div></div></section>
{CTA}''' + FOOT

pagine["officina-volkswagen-pinerolo.html"] = head("Officina Volkswagen a Pinerolo: tagliandi e assistenza ufficiale | Alpimotor",
  "Alpimotor è l'officina autorizzata Volkswagen di San Secondo di Pinerolo: tagliandi, garanzia, richiami, diagnosi, gomme e carrozzeria con ricambi originali. Dal 1988.",
  "servizi.html", url="officina-volkswagen-pinerolo.html", extra=LD) + testata("Officina Volkswagen a San Secondo di Pinerolo",
  "Assistenza ufficiale Volkswagen a pochi minuti da Pinerolo: tecnici formati dalla Casa, ricambi originali, tempi certi.") + f'''
<section class="band"><div class="wrap due" style="align-items:start">
  <div>
    <h2>La tua Volkswagen, in mani esperte</h2>
    <p>Dal 1988 siamo il punto di riferimento Volkswagen del Pinerolese. Come officina autorizzata seguiamo il piano di manutenzione della Casa, usiamo strumenti di diagnosi ufficiali e ricambi e lubrificanti originali.</p>
    <p>Il tagliando fatto da noi viene registrato nello storico ufficiale della vettura: è importante per la garanzia e per il valore dell'auto quando la rivendi.</p>
    <p>Il nostro metodo è semplice: diagnosi precisa, preventivo chiaro prima di iniziare, tempi certi.</p>
    <div class="btns"><a class="btn primario" href="contatti.html#prenota">Prenota il tagliando</a><a class="btn vuoto" href="tel:{TEL_LINK}">Chiama {TEL}</a></div>
  </div>
  <div class="orario">
    <h3>Orari officina</h3>
    <table>
      <tr><td>Lunedì - Venerdì</td><td>8:00-12:00<br>14:00-18:00</td></tr>
      <tr><td>Sabato e domenica</td><td>Chiuso</td></tr>
    </table>
    <p class="nota">Meglio su appuntamento</p>
  </div>
</div></section>

<section class="band grigio"><div class="wrap">
  <h2>Cosa facciamo in officina</h2>
  <div class="grid">
    {card("chiave","Tagliandi e manutenzione","<p>Manutenzione programmata secondo il piano Volkswagen, con timbro e registrazione del tagliando.</p>")}
    {card("scudo","Garanzia e richiami","<p>Interventi in garanzia, campagne di richiamo e aggiornamenti software ufficiali.</p>")}
    {card("spunta","Diagnosi e riparazioni","<p>Diagnosi elettronica, freni, sospensioni, distribuzione, climatizzatore, impianto elettrico. Anche su auto ibride ed elettriche.</p>")}
    {card("gomma","Pneumatici","<p>Cambio stagionale, deposito gomme, equilibratura e convergenza, con preventivo prima di montare.</p>")}
    {card("vernice","Carrozzeria","<p>Ripristino di carrozzeria e verniciatura con ricambi originali, anche per sinistri.</p>")}
    {card("auto","Anche altre marche","<p>Facciamo manutenzione e riparazioni anche sulle auto di altre marche, con la stessa cura.</p>")}
  </div>
</div></section>

<section class="band"><div class="wrap"><div class="articolo">
  <h2>Un'officina Volkswagen vicino a casa</h2>
  <p>Siamo in Via Val Pellice 71 a San Secondo di Pinerolo, a pochi minuti dal centro di Pinerolo. Ci scelgono automobilisti e aziende di {ZONE_TESTO}.</p>
  <p>Nella stessa sede trovi anche il nostro <a href="revisione-auto-pinerolo.html">Centro Revisioni</a>, la vendita di <a href="usato.html">auto usate garantite</a> e di Volkswagen nuove: un solo indirizzo per tutta la tua auto.</p>
</div></div></section>
{CTA}''' + FOOT

pagine["404.html"] = head("Pagina non trovata | Alpimotor","","", url="") + testata("Pagina non trovata","La pagina che cerchi non esiste più o è stata spostata.") + '''
<section class="band"><div class="wrap"><div class="btns"><a class="btn primario" href="index.html">Torna alla Home</a><a class="btn vuoto" href="contatti.html">Contatti</a></div></div></section>
''' + FOOT

for nome, html in pagine.items():
    (OUT / nome).write_text(html, encoding="utf-8")

# robots.txt e sitemap.xml: aiutano Google a trovare tutte le pagine
URL_SITEMAP = ["index.html", "servizi.html", "officina-volkswagen-pinerolo.html", "revisione-auto-pinerolo.html",
               "usato.html", "promozioni.html", "contatti.html", "news.html", "news-gomme-nuove-davanti-o-dietro.html", "news-revisione.html",
               "news-gomme-invernali.html", "privacy.html"]
righe = "".join(f"  <url><loc>{SITO if u == 'index.html' else SITO + u}</loc></url>\n" for u in URL_SITEMAP)
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + righe + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITO}sitemap.xml\n", encoding="utf-8")
print("scritte", len(pagine), "pagine")
