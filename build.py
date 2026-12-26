from pathlib import Path
from html import escape
import json
import re
D=Path(__file__).resolve().parent

def portable_links(html, folder):
    base='../'*len(folder.relative_to(D).parts) or './'
    return re.sub(r'(\b(?:href|src)=")/([^"]*)"', lambda m: m.group(1)+base+m.group(2)+'"', html)
pages={
'home':('','en/'),
'history':('historie/','en/history/'),
'careers':('kariera/','en/careers/'),
'contact':('kontakt/','en/contact/'),
'legal':('pravni-informace/','en/legal-notice/'),
'privacy':('ochrana-osobnich-udaju/','en/privacy-policy/'),
}
T={
'cs':{
'home':'Úvod','history':'Historie','careers':'Kariéra','contact':'Kontakt','legal':'Právní informace','privacy':'Ochrana osobních údajů','cookies':'Nastavení cookies','skip':'Přeskočit na obsah','menu':'Otevřít navigaci','pause':'Pozastavit pohyb','play':'Spustit pohyb','tag':'Dlouhodobá hodnota. Stabilita. Budoucnost.','tag1':'Dlouhodobá hodnota.','tag2':'Stabilita. Budoucnost.','hero':'Investice do oblastí podnikání (zejména nemovitostí), které známe, rozumíme jim a dokážeme s nimi dlouhodobě pracovat.',
'phil':'Myslet napříč generacemi s péčí, nezávislostí a trpělivostí.',
'philtext':'Jako investiční holding spojujeme podnikatelské zkušenosti s konzervativní, široce diverzifikovanou investiční filozofií. Investujeme do aktiv, jejichž trhům rozumíme a u nichž dokážeme důkladně posoudit příležitosti i rizika. Naším cílem je dlouhodobě zachovávat a zvyšovat hodnotu majetku.',
'areas':'Obchodní oblasti','allocation':'Alokace více aktiv',
'cards':[('Nemovitosti','Správa portfolia rezidenčních nemovitostí, kancelářských a provozních objektů v ekonomicky nejsilnějších českých a slovenských městech.'),('Likvidní aktiva','Interně spravovaná portfolia s více aktivy sestávající z akcií, nástrojů s pevným výnosem a likvidních alternativ.'),('Soukromý kapitál','Soukromý kapitál je hlavním pilířem našich investic, dokážeme však efektivně využívat i vnější zdroje.')],
'values':[('Dlouhodobá hodnota','Zachování hodnoty majetku prostřednictvím dlouhodobé alokace aktiv.'),('Stabilita','Diverzifikace napříč třídami aktiv, měnami a partnerskými bankami.'),('Budoucnost','Odpovědnost za majetek napříč generacemi.')],
'events':[('1991','Základní kámen','Členové rodiny začínají podnikat.'),('1998–2025','Přirozený vývoj','V průběhu let se podnikatelské aktivity přirozeně rozvíjely. Postupným zhodnocováním majetku, reinvestováním výnosů a rozšiřováním investic vznikalo diverzifikované portfolio.'),('2025 až současnost','Tvrdě pracujeme','Na udržení vybudovaného portfolia a jeho rozšíření. VICTORION HOLDING SA tvoří 12 společností napříč Evropou, které jsou ovládány a spravovány členy rodiny.')],
'careerheading':'Rozvoj začíná u lidí.','careerbody':'Dlouhodobé budování a správa našeho portfolia vyžadují odpovědnost, odbornost a důvěru. Ke každému rozšíření týmu přistupujeme uvážlivě a s ohledem na dlouhodobé směřování skupiny.','careerstatus':'Aktuálně nemáme žádné otevřené pracovní pozice.',
'registered':'Sídlo','office':'Kancelář','reg':'IČ','vat':'DIČ','court':'Zapsána u Městského soudu v Praze, oddíl C, vložka 420095.',
'show':'Zobrazit kontaktní údaje','hide':'Skrýt kontaktní údaje','email':'E-mail','phone':'Telefon','officealt':'Kancelářská budova',
'cooktitle':'Používání souborů cookies','cookbanner':'Tento web využívá pouze nezbytné technické úložiště pro zapamatování nastavení. Nepoužíváme analytické ani marketingové cookies.','ack':'Rozumím','settings':'Nastavení','close':'Zavřít','necessary':'Nezbytné technické úložiště','necessarydetail':'Zapamatuje potvrzení informační lišty v prohlížeči. Potvrzení má platnost jeden rok. Nepoužívá se k identifikaci návštěvníka ani k analýze jeho chování.','none':'Analytické a marketingové cookies','nonevalue':'Nepoužíváme','enabled':'Používá se','reset':'Vymazat uložené nastavení','save':'Potvrdit nastavení','storageinfo':'Po vymazání uloženého nastavení se může informační lišta zobrazit znovu. Volbu lze také odstranit v nastavení prohlížeče.',
},
'en':{
'home':'Home','history':'History','careers':'Careers','contact':'Contact','legal':'Legal Notice','privacy':'Privacy Policy','cookies':'Cookie Settings','skip':'Skip to content','menu':'Open navigation','pause':'Pause motion','play':'Resume motion','tag':'Enduring Value. Stability. Future.','tag1':'Enduring Value.','tag2':'Stability. Future.','hero':'Investments in business sectors (particularly real estate) that we know, understand and can work with over the long term.',
'phil':'Thinking across generations with care, independence and patience.',
'philtext':'As an investment holding company, we combine entrepreneurial experience with a conservative, broadly diversified investment philosophy. We invest in assets whose markets we understand and whose opportunities and risks we can thoroughly assess. Our objective is to preserve and enhance the value of our assets over the long term.',
'areas':'Business Areas','allocation':'Multi-Asset Allocation',
'cards':[('Real Estate','Management of a portfolio of residential properties, office premises and operational buildings in the economically strongest Czech and Slovak cities.'),('Liquid Assets','Internally managed multi-asset portfolios comprising equities, fixed-income instruments and liquid alternatives.'),('Private Capital','Private capital is the main pillar of our investments, while we are also able to make effective use of external funding.')],
'values':[('Enduring Value','Preserving the value of assets through long-term asset allocation.'),('Stability','Diversification across asset classes, currencies and partner banks.'),('Future','Responsibility for assets across generations.')],
'events':[('1991','The Foundation','Family members begin their business activities.'),('1998–2025','Natural Evolution','Over the years, the family’s business activities evolved naturally. Gradual asset appreciation, reinvestment of returns and the expansion of investments led to the development of a diversified portfolio.'),('2025 to present','We Work Hard','To maintain and expand the portfolio we have built. VICTORION HOLDING SA comprises 12 companies across Europe, controlled and managed by members of the family.')],
'careerheading':'Growth begins with people.','careerbody':'Building and managing our portfolio over the long term requires responsibility, expertise and trust. We approach every expansion of our team thoughtfully, in line with the group’s long-term direction.','careerstatus':'We currently have no open positions.',
'registered':'Registered office','office':'Office','reg':'Company ID','vat':'VAT ID','court':'Registered with the Municipal Court in Prague, Section C, File No. 420095.',
'show':'Show contact details','hide':'Hide contact details','email':'Email','phone':'Telephone','officealt':'Office building',
'cooktitle':'Use of cookies','cookbanner':'This website uses only essential technical storage to remember your preferences. We do not use analytics or marketing cookies.','ack':'Understood','settings':'Settings','close':'Close','necessary':'Essential technical storage','necessarydetail':'Remembers acknowledgement of this notice in your browser. The acknowledgement is valid for one year. It is not used to identify visitors or analyse their behaviour.','none':'Analytics and marketing cookies','nonevalue':'Not used','enabled':'In use','reset':'Clear saved settings','save':'Confirm settings','storageinfo':'After clearing your saved settings, the notice may appear again. You can also remove the preference in your browser settings.',
}}
def route(key,lang): return '/'+pages[key][lang=='en']
def link(key,lang,text=None,cls=''):
    return f'<a class="{cls}" href="{route(key,lang)}">{escape(text or T[lang][key])}</a>'
def header(lang,page):
    x=T[lang]
    def langlink(l,txt): return f'<a href="{route(page,l)}" lang="{l}" hreflang="{l}"'+(' aria-current="true"' if l==lang else '')+f'>{txt}</a>'
    return f'''<a href="#main" class="skip">{x['skip']}</a><header id="site-header"><div class="header-inner"><a href="{route('home',lang)}" class="brand" aria-label="VICTORION HOLDING – {x['home']}"><img src="/assets/logo-dark.webp" alt="VICTORION HOLDING" width="1250" height="320"></a><button type="button" class="menu-toggle" aria-label="{x['menu']}" aria-expanded="false" aria-controls="site-nav"><span></span><span></span></button><nav id="site-nav" aria-label="{x['menu']}">{''.join(f'<a href="{route(k,lang)}"'+(' aria-current="page"' if k==page else '')+f'>{x[k]}</a>' for k in ['history','careers'])}<div class="languages">{langlink('cs','CZ')}<span>/</span>{langlink('en','EN')}</div></nav></div></header>'''
def hero(lang,page):
    x=T[lang]
    ishome=page=='home'
    content=f'''<img class="hero-logo" src="/assets/logo-dark.webp" width="1250" height="320" alt="VICTORION HOLDING"><h1>{x['tag1']}<br>{x['tag2']}</h1><p>{x['hero']}</p><a class="scroll-cue" href="#content" aria-label="{'Přejít na obsah' if lang=='cs' else 'Explore the page'}"><span></span></a>''' if ishome else f'<h1>{x[page]}</h1>'
    return f'''<section class="hero {'hero-home' if ishome else 'hero-sub'}" aria-labelledby="hero-topic"><div class="hero-image" aria-hidden="true"></div><div class="hero-shade"></div><div class="hero-content" id="hero-topic">{content}</div><button class="motion-button" aria-pressed="false" data-pause="{x['pause']}" data-play="{x['play']}" aria-label="{x['pause']}" title="{x['pause']}"><span class="pause-icon" aria-hidden="true"></span></button></section>'''
def footer(lang):
    x=T[lang]
    vals=''.join(f'<div class="value"><h3>{title}</h3><p>{body}</p></div>' for title,body in x['values'])
    return f'''<footer class="footer"><div class="container"><div class="value-grid">{vals}</div><div class="footer-main"><div class="footer-brand"><a href="{route('home',lang)}"><img src="/assets/logo-dark.webp" alt="VICTORION HOLDING" width="1250" height="320"></a><p>{x['tag']}</p></div><div class="footer-contact"><h2>{x['contact']}</h2><a href="{route('contact',lang)}">VICTORION Holding s.r.o.</a><a href="{route('contact',lang)}">VICTORION HOLDING SA</a>{link('careers',lang)}</div></div><div class="footer-bottom"><span>© 2026 VICTORION HOLDING</span><div>{link('legal',lang)}{link('privacy',lang)}<button type="button" data-open-cookies>{x['cookies']}</button></div></div></div></footer>'''
def cookies(lang):
    x=T[lang]
    return f'''<aside id="cookie-notice" class="cookie-notice" aria-label="{x['cooktitle']}" hidden><div><h2>{x['cooktitle']}</h2><p>{x['cookbanner']}</p></div><div class="cookie-actions"><button class="button subtle" type="button" data-open-cookies>{x['settings']}</button><button class="button primary" type="button" data-ack>{x['ack']}</button></div></aside>
<dialog id="cookie-dialog" class="cookie-dialog" aria-labelledby="cookie-title"><div class="dialog-inner"><div class="dialog-heading"><h2 id="cookie-title">{x['cookies']}</h2><button class="close-x" type="button" data-close-cookies aria-label="{x['close']}">×</button></div><p>{x['cookbanner']}</p><div class="cookie-category"><div><h3>{x['necessary']}</h3><p>{x['necessarydetail']}</p></div><span class="cookie-state">{x['enabled']}</span></div><div class="cookie-category"><h3>{x['none']}</h3><span class="cookie-state muted">{x['nonevalue']}</span></div><p class="storage-info">{x['storageinfo']} {link('privacy',lang)}</p><div class="dialog-actions"><button type="button" class="button subtle" data-reset-cookies>{x['reset']}</button><button class="button primary" type="button" data-ack>{x['save']}</button></div></div></dialog>'''
def home(lang):
    x=T[lang]
    cards=''.join(f'''<article class="area-card area-{i}" tabindex="0"><div class="area-image" role="img" aria-label="{escape(title)}"></div><div class="area-overlay"></div><div class="area-copy"><h3>{title}</h3><p>{body}</p></div></article>''' for i,(title,body) in enumerate(x['cards'],1))
    return f'''<section class="philosophy container" id="content"><div class="philosophy-heading"><div class="accent-line"></div><h2>{x['phil']}</h2></div><p>{x['philtext']}</p></section><section class="business" aria-labelledby="areas-heading"><div class="container"><div class="section-head"><h2 id="areas-heading">{x['areas']}</h2><span>{x['allocation']}</span></div><div class="area-grid">{cards}</div></div></section>'''
def history(lang):
    x=T[lang]
    return f'''<section id="content" class="history container"><div class="timeline">{''.join(f'<article class="milestone"><div class="year">{year}</div><div class="timeline-marker" aria-hidden="true"></div><div class="milestone-copy"><h2>{title}</h2><p>{body}</p></div></article>' for year,title,body in x['events'])}</div></section>'''
def careers(lang):
    x=T[lang]
    return f'''<section class="container career" id="content"><div class="accent-line"></div><h2>{x['careerheading']}</h2><p>{x['careerbody']}</p><div class="career-status"><span aria-hidden="true"></span><p>{x['careerstatus']}</p></div></section>'''
def contact(lang):
    x=T[lang]
    return f'''<section class="container contact-layout" id="content"><div class="contact-copy"><div class="accent-line"></div><h2>VICTORION Holding s.r.o.</h2><dl class="contact-list"><div><dt>{x['registered']}</dt><dd>Primátorská 296/38<br>Libeň, 180 00 Praha</dd></div><div><dt>{x['office']}</dt><dd>Voctářova 18, Praha 8</dd></div><div><dt>{x['reg']}</dt><dd>23064820</dd></div><div><dt>{x['vat']}</dt><dd>CZ23064820</dd></div></dl><div class="contact-company"><h2>VICTORION HOLDING SA</h2></div><button class="button contact-button" type="button" id="reveal-contact" aria-expanded="false" aria-controls="contact-details" data-show="{x['show']}" data-hide="{x['hide']}" data-email="{x['email']}" data-phone="{x['phone']}">{x['show']}<span aria-hidden="true">+</span></button><div id="contact-details" hidden></div></div><figure class="contact-image"><img src="/assets/office.webp" alt="{x['officealt']}" width="1200" height="1200" loading="lazy"></figure></section>'''
legalcontent={
'cs':[
('Provozovatel webu','Web prezentuje skupinu VICTORION HOLDING a její investiční zaměření. Provozovatelem této prezentace je VICTORION Holding s.r.o., IČ 23064820, DIČ CZ23064820, se sídlem Primátorská 296/38, Libeň, 180 00 Praha, zapsaná u Městského soudu v Praze, oddíl C, vložka 420095. Kontaktní údaje jsou k dispozici na <a href="/kontakt/">kontaktní stránce</a>.'),
('Účel a obsah webu','Informace na tomto webu slouží k obecné prezentaci skupiny a jejího vlastního majetkového portfolia. Nepředstavují veřejnou nabídku investic, nabídku cenných papírů ani individuální investiční, právní či daňové poradenství. Údaje mohou být průběžně aktualizovány.'),
('Autorská práva','Obsah, značka a vizuální materiály na webu podléhají příslušným právům. Jejich užití se řídí právními předpisy a případným souhlasem příslušného nositele práv. Ilustrační záběry nemusí zobrazovat majetek skupiny.'),
('Ochrana soukromí','Informace o zpracování osobních údajů a používání technického úložiště naleznete v <a href="/ochrana-osobnich-udaju/">zásadách ochrany osobních údajů</a>.') ],
'en':[
('Website operator','This website presents the VICTORION HOLDING group and its investment activities. The operator of this presentation is VICTORION Holding s.r.o., Company ID 23064820, VAT ID CZ23064820, registered office at Primátorská 296/38, Libeň, 180 00 Prague, registered with the Municipal Court in Prague, Section C, File No. 420095. Contact information is available on the <a href="/en/contact/">contact page</a>.'),
('Purpose and content','The information on this website provides a general presentation of the group and its own asset portfolio. It is not a public investment offering, an offer of securities or individual investment, legal or tax advice. Information may be updated from time to time.'),
('Intellectual property','The website content, brand and visual materials are subject to applicable rights. Their use is governed by applicable law and any required permission from the relevant rights holder. Illustrative images do not necessarily depict assets owned by the group.'),
('Privacy','Information about the processing of personal data and technical storage can be found in the <a href="/en/privacy-policy/">Privacy Policy</a>.') ]}
privacycontent={
'cs':[
('Správce osobních údajů','Správcem osobních údajů v souvislosti s touto webovou prezentací a komunikací s jejím provozovatelem je VICTORION Holding s.r.o., IČ 23064820, Primátorská 296/38, Libeň, 180 00 Praha. Kontaktovat nás můžete prostřednictvím údajů na <a href="/kontakt/">kontaktní stránce</a>.'),
('Provoz webu','Web neobsahuje analytické služby, reklamní nástroje ani formuláře pro sběr osobních údajů. Při načtení stránek může poskytovatel hostingu zpracovávat technické údaje, zejména IP adresu, čas požadavku, požadovanou stránku a informace o prohlížeči. Účelem je doručení obsahu, zabezpečení a zajištění funkčnosti webu. Právním základem je oprávněný zájem na bezpečném provozu dle čl. 6 odst. 1 písm. f) GDPR.'),
('Kontakt a komunikace','Pokud se na nás obrátíte e-mailem nebo telefonicky, zpracováváme údaje, které nám poskytnete, v rozsahu potřebném k vyřízení komunikace. Právním základem je oprávněný zájem na vyřízení požadavku, případně provedení kroků před uzavřením smlouvy na vaši žádost či splnění právní povinnosti.'),
('Příjemci a doba uchování','Údaje mohou být zpřístupněny poskytovatelům technického hostingu, komunikačních a IT služeb v nezbytném rozsahu, případně orgánům veřejné moci, pokud to vyžaduje zákon. Uchováváme je pouze po dobu nezbytnou pro daný účel, případné právní nároky a plnění zákonných povinností. Konkrétní doba uchování technických záznamů se řídí podmínkami použitého hostingu.'),
('Vaše práva','Za podmínek GDPR máte právo na přístup k údajům, opravu, výmaz, omezení zpracování, přenositelnost a vznesení námitky. Máte také právo podat stížnost u příslušného dozorového úřadu, například u <a href="https://uoou.gov.cz/" rel="noopener noreferrer">Úřadu pro ochranu osobních údajů</a>.'),
('Cookies a technické úložiště','Web ukládá do místního úložiště prohlížeče pouze potvrzení informační lišty, jehož platnost je jeden rok. Nevyužíváme analytické ani marketingové cookies. Poskytnutí souhlasu s nepovinnými cookies není požadováno. Nastavení si můžete prohlédnout nebo vymazat pomocí <button type="button" class="text-button" data-open-cookies>nastavení cookies</button>.') ],
'en':[
('Data controller','The controller of personal data in connection with this website and communications with its operator is VICTORION Holding s.r.o., Company ID 23064820, Primátorská 296/38, Libeň, 180 00 Prague. Contact us using the information on the <a href="/en/contact/">contact page</a>.'),
('Website operation','This website does not include analytics services, advertising tools or personal data collection forms. When pages are loaded, the hosting provider may process technical information, such as IP addresses, request times, requested pages and browser details. The purpose is to deliver the content and maintain the security and functionality of the website. The legal basis is our legitimate interest in secure operation under Article 6(1)(f) of the GDPR.'),
('Contact and correspondence','If you contact us by email or telephone, we process the information you provide to the extent necessary to respond. The legal basis is our legitimate interest in dealing with your request, or, where applicable, taking steps at your request prior to entering into a contract or complying with a legal obligation.'),
('Recipients and retention','Data may be made available to providers of hosting, communication and IT services as necessary, or to public authorities if required by law. We retain data only for as long as necessary for the relevant purpose, potential legal claims and compliance with legal obligations. The specific retention period for technical logs depends on the hosting provider’s terms.'),
('Your rights','Subject to the conditions of the GDPR, you have rights of access, rectification, erasure, restriction, portability and objection. You may also lodge a complaint with a competent supervisory authority, such as the Czech <a href="https://uoou.gov.cz/" rel="noopener noreferrer">Office for Personal Data Protection</a>.'),
('Cookies and technical storage','The website uses browser local storage only to remember acknowledgement of the notice. This acknowledgement is valid for one year. We do not use analytics or marketing cookies. Consent to optional cookies is not requested. You can review or clear your preference in <button type="button" class="text-button" data-open-cookies>cookie settings</button>.') ]}
def legal(lang,page):
    blocks=(legalcontent if page=='legal' else privacycontent)[lang]
    return '<section id="content" class="container legal-content">'+''.join(f'<article><h2>{title}</h2><p>{body}</p></article>' for title,body in blocks)+'</section>'
def make(lang,page):
    x=T[lang]
    body={'home':home,'history':history,'careers':careers,'contact':contact}.get(page)
    body=body(lang) if body else legal(lang,page)
    title='VICTORION HOLDING' if page=='home' else f'{x[page]} | VICTORION HOLDING'
    desc=x['hero'] if page=='home' else f'{x[page]} | VICTORION HOLDING'
    robots='<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">' if page=='contact' else '<meta name="robots" content="index, follow">'
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#0b1828">{robots}<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/style.css"><link rel="preload" as="font" href="/assets/montserrat.ttf" type="font/ttf" crossorigin><link rel="preload" as="font" href="/assets/dm-sans.ttf" type="font/ttf" crossorigin><script defer src="/assets/main.js"></script></head><body data-page="{page}">{header(lang,page)}<main id="main">{hero(lang,page)}{body}</main>{footer(lang)}{cookies(lang)}</body></html>'''
for page in pages:
    for lang in T:
        folder=D/pages[page][lang=='en'];folder.mkdir(parents=True,exist_ok=True)
        (folder/'index.html').write_text(portable_links(make(lang,page),folder),encoding='utf-8')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\n')
