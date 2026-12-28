#!/usr/bin/env python3
"""Build ibneali.com. Run from the repository root: python3 tools/build.py

Every page shares one header, footer, stylesheet and script, so edits here
keep the whole site consistent. Output: index.html, contact.html, the landing
pages, 404.html, sitemap.xml and robots.txt.
"""
import html, json, datetime

SITE = 'https://www.ibneali.com'
TODAY = datetime.date.today().isoformat()
EMAIL = 'ca.ibneali88@yahoo.com'
WA = 'https://wa.me/60178769786'
LINKEDIN = 'https://www.linkedin.com/in/ibneshah'
W3F_KEY = 'fadf68e3-fb60-47f9-8ebd-bc38d1a28099'
KORAL_LENDING = 'https://www.koraladvisory.com/koral-advisory-news-malaysia-lending-fintech-compliance.html'
e = lambda s: html.escape(s, quote=True)
U = 'https://images.unsplash.com/photo-{}?auto=format&fit=crop&q=80&w={}'
img = lambda pid, w=1200: U.format(pid, w)

NAV = [('/#who', 'Who I help'), ('/fractional-cfo-canada', 'Fractional CFO Canada'), ('/lending-fintech-cfo-malaysia', 'Lending and fintech'), ('/#pricing', 'Pricing'), ('/#faq', 'FAQ')]
PAGES_FOOT = [('/fractional-cfo-canada', 'Fractional CFO in Toronto and Canada'), ('/fractional-cfo-malaysia', 'Fractional CFO in Malaysia'), ('/fractional-cfo-dtc-ecommerce', 'CFO for DTC and e-commerce brands'), ('/lending-fintech-cfo-malaysia', 'CFO for lenders and fintech'), ('/southeast-asia-expansion-cfo', 'Finance for Southeast Asia expansion')]

WA_ICON = '<svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3C9 3 3.3 8.7 3.3 15.7c0 2.5.7 4.9 2 7L3.2 29l6.5-2.1c2 1.1 4.2 1.7 6.4 1.7 7 0 12.7-5.7 12.7-12.7S23 3 16 3zm0 23.2c-2 0-4-.6-5.7-1.7l-.4-.2-3.9 1.2 1.3-3.8-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5.2 9.9 10 5.1 16 5.1s10.8 4.8 10.8 10.6S22 26.2 16 26.2zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.3-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.4 1.4 3.6c.2.2 2.4 3.7 5.9 5.2.8.4 1.5.6 2 .7.8.3 1.6.2 2.2.1.7-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'

def head(title, desc, path, schema, og_title=None):
    url = SITE + path
    ld = ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(s, ensure_ascii=False) for s in schema)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Syed Ibn-e-Ali">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Syed Ibn-e-Ali">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title or title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#4A4580">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap nav">
<a class="brand" href="/" aria-label="Syed Ibn-e-Ali, home">Ibn-e-<span>Ali</span></a>
<nav aria-label="Main"><ul class="nav-links" id="nav-links">{''.join('<li><a href="%s">%s</a></li>' % (h, e(t)) for h, t in NAV)}</ul></nav>
<a class="btn btn-solid" href="/contact">Book a 30 minute call</a>
<button class="menu-btn" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>
</div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="site-footer">
<div class="wrap">
<div class="foot-grid">
<div><a class="brand" href="/">Ibn-e-<span>Ali</span></a><p style="margin-top:12px;max-width:340px">Fractional and interim CFO for consumer brands, lenders and gaming companies working across borders. Based in Toronto, Canada, working with teams in North America, Europe and Southeast Asia.</p></div>
<div><h4>Services</h4>{''.join('<a href="%s">%s</a>' % (h, e(t)) for h, t in PAGES_FOOT)}</div>
<div><h4>On this site</h4><a href="/#who">Who I help</a><a href="/#results">Results</a><a href="/#pricing">Pricing</a><a href="/#faq">FAQ</a><a href="https://www.koraladvisory.com/" rel="noopener">Koral Advisory, my firm</a></div>
<div><h4>Contact</h4><a href="/contact">Book a call</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+16475189514">+1 647 518 9514</a><a href="{WA}" rel="noopener">WhatsApp</a><a href="{LINKEDIN}" rel="noopener me">LinkedIn</a></div>
</div>
<div class="foot-bottom"><span>&copy; 2026 Syed Ibn-e-Ali. All rights reserved.</span><span>CA, CPA (UK), IPA Australia</span></div>
</div>
</footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="Message me on WhatsApp">{WA_ICON}</a>
<script src="/js/site.js" defer></script>
</body>
</html>
'''

PERSON = {
    '@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/#person', 'telephone': '+1-647-518-9514', 'name': 'Syed Ibn-e-Ali', 'alternateName': 'Ibne Ali',
    'url': SITE + '/', 'image': SITE + '/assets/syed-photo.jpg', 'jobTitle': 'Fractional CFO', 'email': 'mailto:' + EMAIL,
    'sameAs': [LINKEDIN], 'worksFor': {'@type': 'Organization', 'name': 'Koral Advisory', 'url': 'https://www.koraladvisory.com/'}, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Toronto', 'addressRegion': 'ON', 'addressCountry': 'CA'},
    'hasCredential': ['Chartered Accountant (CA)', 'CPA (UK)', 'IPA Australia'],
    'award': 'Controller of the Year 2022, Coxociety and Digital CFO',
    'knowsAbout': ['Fractional CFO services', 'DTC and e-commerce finance', 'Lending and fintech finance', 'MFRS 9 expected credit loss', 'Multi-entity consolidation', 'Capital raising', 'Financial modelling', 'NetSuite implementation', 'Southeast Asia market entry'],
}
SERVICE = {
    '@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': SITE + '/#service', 'name': 'Syed Ibn-e-Ali, Fractional CFO', 'url': SITE + '/',
    'image': SITE + '/assets/og-image.png', 'founder': {'@id': SITE + '/#person'}, 'priceRange': 'USD 2,500 to 9,000',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Toronto', 'addressRegion': 'ON', 'addressCountry': 'CA'},
    'areaServed': ['Malaysia', 'Singapore', 'Indonesia', 'Thailand', 'Vietnam', 'Philippines', 'United States', 'Canada', 'United Kingdom'],
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Finance services', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Fractional CFO'}, 'price': '7500', 'priceCurrency': 'USD'},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'FP&A as a service'}, 'price': '4500', 'priceCurrency': 'USD'},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Accounting and monthly close'}, 'price': '2500', 'priceCurrency': 'USD'},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Financial model build'}, 'price': '9000', 'priceCurrency': 'USD'}]},
}

def faq_schema(faqs):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}

def crumbs_schema(name, path):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + path}]}

def faq_html(faqs):
    return '<div class="faq">' + ''.join('<details class="reveal"><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in faqs) + '</div>'

def cta_block(h, p):
    return f'''<section class="bg-dark cta"><div class="wrap reveal"><h2>{e(h)}</h2><p class="lead">{e(p)}</p><div class="hero-ctas"><a class="btn btn-light" href="/contact">Book a 30 minute call</a><a class="btn btn-ghost-light" href="mailto:{EMAIL}">Email me</a></div></div></section>'''

# ---------------- Homepage ----------------
WHO = [
    ('dtc', '1587293852726-70cdb56c2866', 'Warehouse shelves stocked with e-commerce orders', 'DTC and beauty brands', 'Shopify, Amazon, retail and wholesale', 'Clean books and real margins for consumer brands',
     'I have run finance for consumer brands selling through Shopify, Amazon and retail at the same time. The work is usually the same: close faster, see true contribution margin by channel, and get inventory right before it eats the cash.',
     ['Cut the close at Poo Pourri from 22 days to 7 in three months', 'Rebuilt the Solawave model that supported a $6M raise', 'Led a NetSuite rollout and brought finance in-house'], '/fractional-cfo-dtc-ecommerce', 'CFO for DTC brands'),
    ('lending', '1590283603385-17ffb3a7f29f', 'Financial charts on a screen used in loan book reporting', 'Lenders and fintech', 'Moneylenders and digital lending in Malaysia', 'Finance for licensed lenders scaling in Malaysia',
     'I run finance for a licensed lender in Kuala Lumpur today. Lending finance is its own discipline: provisioning under MFRS 9, loan book reporting funders actually trust, and covenants you never want to discover you breached.',
     ['MFRS 9 expected credit loss models for small-ticket loans', 'Loan book, collections and vintage reporting', 'Funding lines, covenants and regulator-ready records'], '/lending-fintech-cfo-malaysia', 'CFO for lenders'),
    ('gaming', '1542751371-adc38448a05e', 'Gamers playing in an esports arena', 'Gaming and creator companies', 'Studios, esports and media', 'Finance that understands how games and creators earn',
     'I was Head of Finance at a games studio with credits on Street Fighter, Final Fantasy and Cyberpunk, and CFO for Southeast Asia at Galaxy Racer. Milestone billing, IP across borders and brand partnerships are familiar ground.',
     ['Cut costs 34 percent and the close from 25 days to 9 at a AAA studio', 'Ran the regional CFO seat at Galaxy Racer', 'Partner reporting for global brands and platforms'], '/contact', 'Talk about your studio'),
    ('saas', '1551288049-bebda4e38f71', 'SaaS revenue dashboard on a laptop', 'SaaS and services', 'Subscription and implementation revenue', 'Metrics that tell the truth about a SaaS business',
     'I have been CFO across SaaS and technology entities in the US and Canada. Revenue recognition under IFRS 15 and ASC 606, blended subscription and services models, and SR and ED claims.',
     ['Revenue recognition that survives an audit', 'Unit economics and cohort reporting', 'Multi-entity operations across the US and Canada'], '/contact', 'Talk about your business'),
    ('sea', '1566914447826-bf04e54bf1be', 'Kuala Lumpur skyline at dusk', 'Groups entering Southeast Asia', 'Malaysia, Singapore, Indonesia and beyond', 'One set of numbers across every entity',
     'As Interim Group CFO at StyleDoubler I run finance across seven entities in six countries. Entity structure, intercompany, consolidation and local compliance, without five different versions of the truth.',
     ['Entity structuring across six Southeast Asian markets', 'Group consolidation and intercompany', 'Malaysia Digital (MDEC) status and Residence Pass Talent'], '/southeast-asia-expansion-cfo', 'Expanding into the region'),
    ('raise', '1556761175-5973dc0f32e7', 'Founder presenting to investors', 'Founders preparing to raise', 'Equity and debt, seed to growth', 'Numbers that hold up in a data room',
     'I have supported more than $29M in equity and debt raises. The model, the data room and the story behind the numbers need to agree with each other, and with what the investor finds in diligence.',
     ['Financial model build and stress testing', 'Data room and diligence support', 'Debt and unsecured financing, including a $16M facility'], '/contact', 'Plan your raise'),
]
TIERS = [
    ('Accounting and close', 'From $2,500', '/mo', ['Monthly close in Xero, QuickBooks, Zoho or NetSuite', 'Reconciliations and management accounts', 'Close calendar and checklists'], False),
    ('FP&A as a service', '$4,500', '/mo', ['Budget, forecast and variance reporting', 'Rolling 13-week cash forecast', 'KPI pack for leadership'], False),
    ('Fractional CFO', '$7,500', '/mo', ['Board and investor reporting', 'Fundraising and lender relationships', 'Finance team, systems and controls'], True),
    ('Financial model build', '$9,000', 'one time', ['Three-statement model with scenarios', 'Built for investors and lenders', 'Delivered in 6 to 10 weeks'], False),
]
HOME_FAQ = [
    ('What does a fractional CFO do?', 'A fractional CFO leads your finance function part time. I own the numbers your board, investors and lenders rely on: reporting, forecasting, cash, fundraising and the finance team, without the cost of a full-time hire.'),
    ('How much does a fractional CFO cost?', 'My fractional CFO engagement is $7,500 a month. FP&A as a service is $4,500 a month, accounting and close starts at $2,500 a month, and a financial model build is $9,000 one time. Engagements run for a 90-day minimum, then on 30 days notice.'),
    ('Do you work with companies outside Canada?', 'Yes. I am based in Toronto and have worked with companies in the United States, Canada, Europe and six Southeast Asian countries. Most of my clients are in a different country from me.'),
    ('Which industries do you know best?', 'DTC and beauty brands, lending and fintech, gaming and creator companies, SaaS and services businesses, and groups expanding into Southeast Asia.'),
    ('Can you help us raise money?', 'Yes. I have supported more than $29M in equity and debt raises, including building the financial model, preparing the data room and handling investor diligence.'),
    ('How quickly can you start?', 'Usually within two weeks of our first call. The first two weeks are a diagnostic, so you get a written view of what needs fixing before the monthly engagement begins.'),
]

def home():
    tabs = ''.join(f'<button class="pick" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><span><strong>{e(l)}</strong><small>{e(s)}</small></span><i aria-hidden="true">&rsaquo;</i></button>' for i, (k, _pid, _alt, l, s, *_r) in enumerate(WHO))
    panels = ''.join(f'<div class="panel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}><img class="panel-img" src="{img(pid, 900)}" alt="{e(alt)}" loading="lazy" width="900" height="300"><h3>{e(h)}</h3><p>{e(p)}</p><ul>{"".join("<li>%s</li>" % e(b) for b in bl)}</ul><a class="btn btn-light" href="{u}">{e(c)}</a></div>' for i, (k, pid, alt, l, s, h, p, bl, u, c) in enumerate(WHO))
    tiers = ''.join(f'<div class="card tier reveal{" featured" if f else ""}">{"<span class=badge>Most chosen</span>" if f else ""}<h3>{e(n)}</h3><p class="price">{e(p)} <small>{e(per)}</small></p><ul>{"".join("<li>%s</li>" % e(x) for x in items)}</ul><a class="btn{" btn-solid" if f else ""}" href="/contact">Start with a call</a></div>' for n, p, per, items, f in TIERS)
    names = ['Poo Pourri', 'Solawave', 'GKHair', 'StyleDoubler', 'Galaxy Racer', 'Streamline Media Group', 'FAHM Technology Partners', 'Rocket Internet', 'KPMG']
    track = ''.join('<span>%s</span>' % e(n) for n in names * 2)
    return head('Fractional CFO in Toronto for Consumer Brands, Lenders and Gaming | Syed Ibn-e-Ali',
                'Syed Ibn-e-Ali is a triple qualified fractional and interim CFO in Toronto for DTC brands, lenders and gaming companies across North America, Europe and Southeast Asia. $29M+ raised.',
                '/', [PERSON, SERVICE, faq_schema(HOME_FAQ), {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Syed Ibn-e-Ali', 'url': SITE + '/'}],
                og_title='Syed Ibn-e-Ali, Fractional CFO') + f'''
<section class="hero">
<div class="wrap">
<div class="hero-grid">
<div>
<p class="kicker rise">Fractional and interim CFO, based in Toronto</p>
<h1 class="rise d1">One set of numbers you can trust, in <em>every country</em> you operate.</h1>
<p class="lead rise d2">I am Syed Ibn-e-Ali. I build and run finance for consumer brands, lenders and gaming companies that work across borders, from the first clean close to the next raise.</p>
<div class="hero-ctas rise d3"><a class="btn btn-solid" href="/contact">Book a 30 minute call</a><a class="btn" href="#who">See who I help</a></div>
<p class="hero-note rise d3">Triple qualified: CA, CPA (UK) and IPA Australia. Began at KPMG. Controller of the Year 2022.</p>
</div>
<div class="portrait rise d2">
<div class="ring"><img src="/assets/syed-photo.jpg" alt="Syed Ibn-e-Ali, fractional CFO" width="220" height="220" fetchpriority="high"></div>
<strong>Syed Ibn-e-Ali</strong><small>CA, CPA (UK), IPA Australia</small>
<div class="chips" aria-label="Currencies I have closed books in"><span class="chip">USD</span><span class="chip">CAD</span><span class="chip">EUR</span><span class="chip">MYR</span><span class="chip">SGD</span><span class="chip">IDR</span><span class="chip">THB</span><span class="chip">VND</span><span class="chip">PHP</span></div>
</div>
</div>
<div class="stats">
<div class="stat reveal"><b data-count="29" data-pre="$" data-post="M+">$29M+</b><span>Equity and debt raised</span></div>
<div class="stat reveal"><b data-count="16" data-post=" years">16 years</b><span>North America, Europe and Southeast Asia</span></div>
<div class="stat reveal"><b data-count="7" data-post=" entities">7 entities</b><span>Across 6 countries, run today</span></div>
<div class="stat reveal"><b>22 to 7</b><span>Days to close, cut at Poo Pourri</span></div>
</div>
</div>
</section>

<div class="marquee" aria-label="Companies I have worked with"><div class="wrap marquee-row"><span class="marquee-label">Companies I have worked with</span><div class="marquee-viewport"><div class="track">{track}</div></div></div></div>

<section id="who">
<div class="wrap">
<p class="kicker reveal">Who I help</p>
<h2 class="reveal">Pick the one that sounds like you.</h2>
<div class="picker reveal"><div class="picks" role="tablist" aria-label="Who I help" aria-orientation="vertical">{tabs}</div><div>{panels}</div></div>
</div>
</section>

<section class="bg-dark" id="lending">
<div class="wrap">
<p class="kicker reveal">Lending and fintech</p>
<h2 class="reveal">Scaling a lender into Malaysia? The finance is different.</h2>
<p class="lead reveal" style="margin-top:16px">I run finance for a licensed lender in Kuala Lumpur today, so the regulator, the provisioning and the funders are my week, not a slide.</p>
<div class="grid-4 mt">
<div class="cell reveal"><h3>KPKT licensing</h3><p>Records, returns and controls that keep a moneylending licence in good standing.</p></div>
<div class="cell reveal"><h3>MFRS 9 provisioning</h3><p>Expected credit loss models built for small-ticket, high-volume loan books.</p></div>
<div class="cell reveal"><h3>Loan book reporting</h3><p>Disbursement, collections, arrears and vintage reporting funders trust.</p></div>
<div class="cell reveal"><h3>Funding and covenants</h3><p>Lender packs, covenant tracking and headroom before it becomes a problem.</p></div>
</div>
<div class="hero-ctas reveal"><a class="btn btn-light" href="/lending-fintech-cfo-malaysia">CFO for lenders and fintech</a></div>
</div>
</section>

<section id="results" class="bg-paper">
<div class="wrap">
<p class="kicker reveal">Results</p>
<h2 class="reveal">What changed after I joined.</h2>
<div class="grid-4 mt">
<div class="card result reveal"><b>22 to 7</b><h3>Days to close at Poo Pourri</h3><p>Rebuilt the close in three months as Fractional Controller.</p></div>
<div class="card result reveal"><b>$6M</b><h3>Raise at Solawave</h3><p>Rebuilt the financial model that supported the round, then led the NetSuite rollout.</p></div>
<div class="card result reveal"><b>34%</b><h3>Lower costs at a AAA studio</h3><p>At Streamline Media Group, with the close cut from 25 days to 9.</p></div>
<div class="card result reveal"><b>7 in 6</b><h3>Entities and countries</h3><p>Run today as Interim Group CFO at StyleDoubler, reporting to a Yahoo Japan Group investor.</p></div>
</div>
</div>
</section>

<section id="pricing">
<div class="wrap">
<p class="kicker reveal">Services and pricing</p>
<h2 class="reveal">Clear prices, in US dollars.</h2>
<p class="lead reveal" style="margin-top:14px">Every engagement starts with a two-week diagnostic, so you know what needs fixing before you commit to a monthly fee.</p>
<div class="grid-4 mt">{tiers}</div>
<p class="terms reveal">90-day minimum, then 30 days notice. Larger or multi-country groups are quoted per project.</p>
</div>
</section>

<section class="bg-paper">
<div class="wrap quote reveal">
<blockquote>&ldquo;Ibne combines technical excellence with the rare ability to translate complex numbers into actionable business strategies. He is a reliable, talented CFO of the highest integrity who delivers results. I would work with him again in a heartbeat.&rdquo;</blockquote>
<cite>Eetu Raudas<span>CEO, StyleDoubler, a Yahoo Japan Group-backed company</span></cite>
</div>
</section>

<section>
<div class="wrap">
<p class="kicker reveal">How we start</p>
<h2 class="reveal">From first call to a finance function you can rely on.</h2>
<div class="grid-4 mt">
<div class="step reveal"><em>Step 1</em><h3>A 30 minute call</h3><p>Where you are, what is not working and what you need next.</p></div>
<div class="step reveal"><em>Step 2</em><h3>Two-week diagnostic</h3><p>I go through your books, systems, team and cash, and write up what I find.</p></div>
<div class="step reveal"><em>Step 3</em><h3>Plan and price</h3><p>A short plan with priorities, owners and a fixed monthly fee.</p></div>
<div class="step reveal"><em>Step 4</em><h3>I join the team</h3><p>In your tools, your meetings and your board pack, accountable for the numbers.</p></div>
</div>
</div>
</section>

<section id="about">
<div class="wrap">
<div class="about-grid">
<div class="about-photos reveal"><figure><img src="{img('1507992781348-310259076fe0', 900)}" alt="Toronto skyline with the CN Tower at sunset" loading="lazy" width="900" height="600"><figcaption>Toronto, my base</figcaption></figure><figure><img src="{img('1566914447826-bf04e54bf1be', 900)}" alt="Kuala Lumpur skyline with the Petronas Twin Towers" loading="lazy" width="900" height="600"><figcaption>Kuala Lumpur, about a decade of my career</figcaption></figure></div>
<div class="prose reveal">
<p class="kicker">About</p>
<h2>A fractional CFO in Toronto with a career on three continents.</h2>
<p>I am Syed Ibn-e-Ali, a triple qualified Chartered Accountant (CA, CPA UK and IPA Australia) and a fractional and interim CFO based in Toronto. I began at KPMG, working on audit, tax and advisory for listed companies, banks, regulators and international nonprofits.</p>
<p>Since then I have led finance for consumer brands in the United States, technology and SaaS entities in the US and Canada, a AAA games studio, an esports group across Southeast Asia, and today a seven-entity group in six countries as Interim Group CFO at StyleDoubler. I also run finance for a licensed lender in Kuala Lumpur.</p>
<p>I work with founders and boards who want one set of numbers they can trust, a finance team that closes on time and a CFO who has already done the hard thing at companies like theirs.</p>
</div>
</div>
</div>
</section>

<section class="bg-paper">
<div class="wrap">
<p class="kicker reveal">Credentials</p>
<h2 class="reveal">Qualified on three continents.</h2>
<div class="grid-3 mt">
<div class="card cred reveal"><span class="mark">CA</span><div><h3>Chartered Accountant</h3><p>Institute of Chartered Accountants of Pakistan</p></div></div>
<div class="card cred reveal"><span class="mark">CPA</span><div><h3>CPA (UK)</h3><p>Certified Public Accountants Association</p></div></div>
<div class="card cred reveal"><span class="mark">IPA</span><div><h3>IPA Australia</h3><p>Institute of Public Accountants</p></div></div>
<div class="card cred reveal"><span class="mark">2022</span><div><h3>Controller of the Year</h3><p>Coxociety and Digital CFO, across 6 countries</p></div></div>
<div class="card cred reveal"><span class="mark">MDEC</span><div><h3>Talent Expert Network</h3><p>Committee member and judge, Malaysia Digital Economy Corporation</p></div></div>
<div class="card cred reveal"><span class="mark">KPMG</span><div><h3>Began at KPMG</h3><p>Audit, tax and advisory for listed companies, banks, regulators and international nonprofits</p></div></div>
</div>
</div>
</section>

<section class="bg-paper" id="koral">
<div class="wrap koral-grid">
<div class="reveal">
<p class="kicker">Koral Advisory</p>
<h2>Need company setup, accounting or compliance as well?</h2>
<p class="lead" style="margin-top:16px">Koral Advisory is the firm I founded for the hands-on work: company registration, bookkeeping, tax filings, payroll and visas in Malaysia, Indonesia, the UAE, the US and Canada. Same standards, one team, and a fixed quote within one business day.</p>
<div class="hero-ctas"><a class="btn btn-solid" href="https://www.koraladvisory.com/" rel="noopener">Visit Koral Advisory</a><a class="btn" href="https://www.koraladvisory.com/koral-advisory-readiness-check.html" rel="noopener">Take the free Readiness Check</a></div>
</div>
<div class="koral-tools reveal">
<a class="card" href="https://www.koraladvisory.com/koral-advisory-tool-indonesia-company-structure.html" rel="noopener"><span class="tag">Indonesia</span><h3>Company Structure Finder</h3><p>PT PMA, local PT or representative office, in about 2 minutes.</p></a>
<a class="card" href="https://www.koraladvisory.com/koral-advisory-tool-uae-setup-route.html" rel="noopener"><span class="tag">UAE</span><h3>Setup Route Finder</h3><p>Mainland, free zone or offshore, matched to how you trade.</p></a>
<a class="card" href="https://www.koraladvisory.com/koral-advisory-tool-malaysia-pass-finder.html" rel="noopener"><span class="tag">Malaysia</span><h3>Pass Finder</h3><p>Employment Pass via MDEC, standard EP or RP-Talent, checked against published criteria.</p></a>
</div>
</div>
</section>

<section id="faq">
<div class="wrap">
<p class="kicker reveal" style="text-align:center">FAQ</p>
<h2 class="reveal" style="text-align:center">Questions founders ask me.</h2>
{faq_html(HOME_FAQ)}
</div>
</section>
''' + cta_block('Tell me where the numbers are stuck.', 'A 30 minute call, no deck needed. You will leave with a clear view of what to fix first, whether or not we work together.') + foot()

# ---------------- Landing pages ----------------
LANDING = [
    {
        'path': '/fractional-cfo-canada', 'img': '1507992781348-310259076fe0', 'alt': 'Toronto skyline with the CN Tower, home base of a fractional CFO', 'file': 'fractional-cfo-canada.html', 'crumb': 'Fractional CFO in Toronto and Canada',
        'title': 'Fractional CFO in Toronto and Canada | Syed Ibn-e-Ali',
        'desc': 'Fractional and interim CFO in Toronto for Canadian and US companies. Board reporting, cash forecasting, fundraising, SR and ED claims and multi-entity finance. From $7,500 a month.',
        'kicker': 'Fractional CFO, Toronto', 'h1': 'Fractional CFO in Toronto, for Canadian companies growing faster than their finance team.',
        'lead': 'Senior finance leadership for Canadian and US companies, part time, at a fixed monthly fee, from a CFO who has run entities on both sides of the border.',
        'body': [
            ('What I take off your plate', ['Most growing companies in Canada reach a point where the bookkeeper or outside accountant keeps the ledger current, but nobody owns the numbers the board, the bank and investors rely on. Month-end runs late, the cash forecast is a guess and every investor conversation starts with a scramble.',
                'As your fractional CFO I own that. I run the monthly reporting pack, the rolling cash forecast and board and investor reporting, and I make sure the finance team and systems are ready for the next stage.']),
            ('Experience on both sides of the border', ['I have been CFO across five SaaS and technology entities in the US and Canada at FAHM Technology Partners, covering SR and ED claims, US and Canadian tax compliance, and revenue recognition under IFRS 15 and ASC 606. I have also run finance for consumer brands in the US, including cutting the close at Poo Pourri from 22 days to 7 and supporting a $6M raise at Solawave.']),
            ('When it makes sense to hire one', ['You are raising equity or taking on debt and need numbers that survive diligence.', 'You operate entities in Canada and the US and consolidation takes weeks.', 'Your close takes more than ten working days.', 'You are about to hire your first controller and want the function set up properly.'], 'ul'),
            ('Fractional CFO, controller or full-time CFO?', ['A controller makes sure the books are right. A CFO decides what the business does with them: how much cash to hold, when to raise, which customers and products actually make money, and what the board needs to see. Many Canadian companies between $5M and $50M in revenue need that judgement before they can justify a full-time CFO salary.', 'A fractional CFO fills that gap. You get the same senior thinking for a few days a month, and the engagement grows or shrinks with you. When you are ready for a full-time hire, I help you find and onboard them.']),
            ('Industries I know well', ['SaaS and technology companies with subscription and services revenue.', 'Consumer and DTC brands selling through Shopify, Amazon and retail. See my page on <a href="/fractional-cfo-dtc-ecommerce">fractional CFO support for DTC and e-commerce brands</a>.', 'Lenders and fintech companies, including the lending business I run finance for today.', 'Gaming studios and creator businesses.'], 'ulraw'),
            ('What it costs', ['A fractional CFO engagement is $7,500 a month after a two-week diagnostic. Accounting and close starts at $2,500 a month and FP&A as a service is $4,500 a month. Engagements run for a 90-day minimum, then continue on 30 days notice.']),
        ],
        'faqs': [
            ('How much does a fractional CFO cost in Canada?', 'My fractional CFO engagement is $7,500 a month. Accounting and close starts at $2,500 a month and FP&A as a service is $4,500 a month, a fraction of a full-time CFO salary in Toronto.'),
            ('Do you help with SR and ED claims?', 'Yes. I have managed SR and ED claims for Canadian technology entities, working with the company and its tax advisers on the eligible spend and supporting records.'),
            ('Do you work with US companies too?', 'Yes. I have run US entities alongside Canadian ones and work comfortably across both time zones, currencies and tax systems.'),
        ],
        'aside': ('Fractional CFO, from $7,500 a month', 'Starts with a two-week diagnostic. 90-day minimum, then 30 days notice.'),
    },
    {
        'path': '/fractional-cfo-malaysia', 'img': '1566914447826-bf04e54bf1be', 'alt': 'Kuala Lumpur skyline with the Petronas Twin Towers', 'file': 'fractional-cfo-malaysia.html', 'crumb': 'Fractional CFO in Malaysia',
        'title': 'Fractional CFO in Malaysia | Syed Ibn-e-Ali',
        'desc': 'Fractional CFO for growing Malaysian and international companies. Board reporting, cash forecasting, fundraising and finance teams. From $7,500 a month.',
        'kicker': 'Fractional CFO for Malaysia', 'h1': 'Fractional CFO in Malaysia, for companies that have outgrown their bookkeeper.',
        'lead': 'Senior finance leadership for Malaysian companies and the international groups operating here, part time, at a fixed monthly fee.',
        'body': [
            ('What a fractional CFO does for a Malaysian company', ['Most growing companies in Malaysia reach the same point. The bookkeeper or outsourced firm keeps the ledger up to date, but nobody owns the numbers the board, the bank and investors rely on. Cash surprises keep happening, the forecast lives in one person\'s head, and every fundraising conversation starts with a scramble.',
                'As your fractional CFO I take ownership of that. I run the monthly reporting pack, build and maintain the cash forecast, sit in board and investor meetings, and make sure the finance team and systems can handle the next stage. You get the judgement of a CFO with 16 years across three continents for a fraction of a full-time salary.']),
            ('When it makes sense to hire one', ['You are preparing to raise equity or take on debt and need numbers that will survive diligence.', 'You run more than one entity, in Malaysia or across the region, and the consolidation takes weeks.', 'Your close takes longer than ten working days, or management accounts arrive too late to be useful.', 'You are hiring your first finance manager and want someone senior to set up the function properly.'], 'ul'),
            ('Local knowledge that matters here', ['I have lived and worked in Kuala Lumpur for about a decade. I know how SST, LHDN e-invoicing and MFRS reporting affect the monthly close, how local banks assess a credit application, and what MDEC looks for in a Malaysia Digital status application. I sit on the MDEC Talent Expert Network as a committee member and judge, and I hold the Residence Pass Talent myself.']),
            ('Fractional CFO versus outsourced accounting in Malaysia', ['Many Malaysian companies already pay an accounting firm for bookkeeping, SST returns and the statutory audit. That work matters, but it looks backwards. A fractional CFO looks forward: cash runway, pricing, funding, and what the board and investors need to make decisions.', 'I usually work alongside your existing firm. They keep the statutory books, and I own the management reporting, forecasts and financial strategy that sit on top.']),
            ('If you also need the groundwork done', ['For company registration, bookkeeping, SST and tax filings, payroll and work passes, my firm <a href="https://www.koraladvisory.com/koralbyte-advisory-malaysia.html" rel="noopener">Koral Advisory handles Malaysia setup and compliance</a>, so the CFO work and the day to day accounting follow the same standards.'], 'raw'),
            ('Who I work with in Malaysia', ['I work with Malaysian founders preparing to raise, foreign groups using Kuala Lumpur as a regional base, and lenders and fintech companies. If you are in lending, see my page on <a href="/lending-fintech-cfo-malaysia">CFO support for moneylenders and fintech in Malaysia</a>. If you are expanding across the region, see <a href="/southeast-asia-expansion-cfo">finance for Southeast Asia expansion</a>.'], 'raw'),
            ('What it costs', ['A fractional CFO engagement is $7,500 a month after a two-week diagnostic. If you mainly need the books closed properly, accounting and close starts at $2,500 a month, and FP&A as a service is $4,500 a month. Engagements run for a 90-day minimum, then continue on 30 days notice.']),
        ],
        'faqs': [
            ('How much does a fractional CFO cost in Malaysia?', 'My fractional CFO engagement is $7,500 a month. Accounting and close starts at $2,500 a month and FP&A as a service is $4,500 a month. A full-time senior CFO in Kuala Lumpur usually costs several times that once salary, bonus and statutory contributions are included.'),
            ('Is a fractional CFO the same as an outsourced accountant?', 'No. An accountant keeps the books and files returns. A fractional CFO owns the financial strategy: reporting to the board, cash planning, fundraising, lender relationships and building the finance team. Many of my clients keep their accounting firm and add me on top.'),
            ('Do you need to be in Kuala Lumpur to work with us?', 'No. I am based in Toronto after about a decade in Kuala Lumpur. The weekly work happens inside your systems and meetings online, and I can be in Kuala Lumpur for board meetings, audits and key planning sessions when they matter.'),
            ('Can you help with Malaysia Digital status or RP-T?', 'Yes. I advise on Malaysia Digital (MDEC) status applications and Residence Pass Talent applications, drawing on my MDEC committee role and my own RP-T.'),
        ],
        'aside': ('Fractional CFO, from $7,500 a month', 'Starts with a two-week diagnostic. 90-day minimum, then 30 days notice.'),
    },
    {
        'path': '/fractional-cfo-dtc-ecommerce', 'img': '1587293852726-70cdb56c2866', 'alt': 'Warehouse shelves stocked with DTC brand inventory', 'file': 'fractional-cfo-dtc-ecommerce.html', 'crumb': 'CFO for DTC and e-commerce brands',
        'title': 'Fractional CFO for DTC and E-commerce Brands | Syed Ibn-e-Ali',
        'desc': 'Fractional CFO for DTC, beauty and e-commerce brands selling on Shopify, Amazon and retail. Faster close, true contribution margin, inventory control and capital raises.',
        'kicker': 'DTC and e-commerce', 'h1': 'A fractional CFO for DTC brands that need real margins, not just revenue.',
        'lead': 'I have run finance for consumer brands in the United States and Canada, selling through Shopify, Amazon, wholesale and retail at the same time.',
        'body': [
            ('The problems I usually walk into', ['Revenue looks healthy but nobody can say which channel makes money once returns, fees, freight and ad spend are counted.', 'Inventory in the ledger does not match the warehouse, the 3PL or Amazon.', 'The month-end close takes three weeks, so decisions are made on numbers that are already out of date.', 'A raise or a lender conversation is coming and the model does not hold together.'], 'ul'),
            ('What I have done for brands like yours', ['As Fractional Controller at Poo Pourri I cut the monthly close from 22 days to 7 in three months, by rebuilding accrual schedules, reconciliation workflows and cross-team deadlines. At Solawave I rebuilt the financial model from scratch, supported a $6M capital raise, led the NetSuite implementation and brought finance in-house for the first time. At GKHair I ran finance across five entities in four countries.']),
            ('The numbers I put in front of DTC founders', ['Contribution margin by channel and by SKU, after returns, fees, freight and ad spend.', 'Customer acquisition cost and payback period by channel.', 'Inventory turns, aged stock and the cash tied up in it.', 'Cash conversion cycle across suppliers, 3PLs and marketplaces.', 'A rolling 13-week cash forecast that the team actually uses.'], 'ul'),
            ('How the engagement works', ['After a two-week diagnostic I join your team as fractional CFO. I own the monthly pack, contribution margin by channel and SKU, the 13-week cash forecast, inventory controls and your relationships with investors and lenders. I keep regular overlap with US and Canadian hours.']),
            ('Pricing', ['Fractional CFO is $7,500 a month. If the immediate need is the close, accounting and close starts at $2,500 a month. A standalone financial model for a raise is $9,000 one time, delivered in 6 to 10 weeks.']),
        ],
        'faqs': [
            ('Do you work with Shopify and Amazon sellers?', 'Yes. I reconcile Shopify, Amazon Seller Central, payment processors and 3PL data into one set of books, so margin by channel is something you can trust.'),
            ('Which ERP and accounting systems do you use?', 'NetSuite, QuickBooks, Xero and Zoho. I have led a NetSuite implementation as project lead and set up charts of accounts and policies for product businesses.'),
            ('Can you help us raise or refinance?', 'Yes. I have supported more than $29M in equity and debt, including a $6M raise for a beauty brand in Los Angeles and $16M in unsecured financing for a consumer brand in Dallas.'),
        ],
        'aside': ('Talk about your brand', 'Tell me your channels and where the numbers feel off. I will tell you what I would fix first.'),
    },
    {
        'path': '/lending-fintech-cfo-malaysia', 'img': '1590283603385-17ffb3a7f29f', 'alt': 'Financial charts used for loan book and credit reporting', 'file': 'lending-fintech-cfo-malaysia.html', 'crumb': 'CFO for lenders and fintech',
        'title': 'CFO for Moneylenders and Fintech in Malaysia | Syed Ibn-e-Ali',
        'desc': 'Interim and fractional CFO for licensed moneylenders and digital lenders in Malaysia. KPKT compliance, MFRS 9 expected credit loss, loan book reporting and funding covenants.',
        'kicker': 'Lending and fintech, Malaysia', 'h1': 'A CFO for lenders and fintech companies scaling in Malaysia.',
        'lead': 'I run finance for a licensed lender in Kuala Lumpur today. If you are building or scaling a lending business here, I already know where the hard parts are.',
        'body': [
            ('Why lending finance is different', ['In most companies, revenue and cash are the story. In a lender, the balance sheet is the business. How you provision for losses, how you report the loan book and how you manage your funding lines decide whether you can keep growing.', 'Small-ticket, high-volume lending makes this harder. Thousands of loans, short tenors and fast-moving arrears mean spreadsheets break quickly and auditors ask hard questions.']),
            ('What I take on', ['Moneylending licence compliance with KPKT: records, returns and the controls behind them.', 'MFRS 9 expected credit loss models that reflect how your loans actually perform, not a generic percentage.', 'Loan book reporting: disbursements, collections, arrears buckets and vintage curves.', 'Funding: lender packs, covenant tracking and the headroom conversation before it becomes urgent.', 'Readiness for the Consumer Credit Act 2025 as it is phased in.'], 'ul'),
            ('Further reading', ['I wrote about licensing, the consumer credit regime, MFRS 9 for small-ticket loan books and funder covenants in a longer article for Koral Advisory. <a href="%s" rel="noopener">Read the article on lending and fintech scaling into Malaysia</a>.' % KORAL_LENDING], 'raw'),
            ('What funders and auditors expect to see', ['Funders of Malaysian lending businesses usually ask for the same core pack every month: portfolio size and growth, collections against schedule, arrears by bucket, write-offs and recoveries, provisioning coverage and covenant headroom. Auditors want to see that the MFRS 9 model is grounded in your own data and that its assumptions are reviewed.', 'I build that pack once, automate as much of it as your lending platform allows, and make sure the same numbers flow into the management accounts, the funder report and the audit file.']),
            ('Engagement and pricing', ['Interim or fractional CFO engagements start at $7,500 a month after a two-week diagnostic of your loan book, provisioning and reporting. A provisioning model or funder-ready financial model can also be scoped as a one-time project.']),
        ],
        'faqs': [
            ('Who licenses moneylenders in Malaysia?', 'Moneylenders in Peninsular Malaysia are licensed under the Moneylenders Act 1951 by KPKT, the Ministry of Local Government Development. Licensees have ongoing record keeping and reporting obligations.'),
            ('What is MFRS 9 expected credit loss?', 'MFRS 9 requires lenders to provide for expected credit losses over the life of their loans, not only for losses that have already happened. For a small-ticket loan book that usually means a model built on payment behaviour, staging and recovery data.'),
            ('Do you work with digital lenders and BNPL companies?', 'Yes. The same disciplines apply: provisioning, loan book reporting, funding covenants and regulator-ready records, with more emphasis on data from the lending platform.'),
        ],
        'aside': ('Scaling a lender?', 'Tell me about your book size, funding and where reporting hurts. A 30 minute call is enough to see what to fix first.'),
    },
    {
        'path': '/southeast-asia-expansion-cfo', 'img': '1679239108020-aca50acd5f00', 'alt': 'Jakarta skyline, one of the Southeast Asian markets groups expand into', 'file': 'southeast-asia-expansion-cfo.html', 'crumb': 'Finance for Southeast Asia expansion',
        'title': 'CFO for Companies Expanding into Southeast Asia | Syed Ibn-e-Ali',
        'desc': 'Group CFO support for companies entering Malaysia, Singapore, Indonesia, Thailand, Vietnam and the Philippines. Entity structure, consolidation, intercompany and local compliance.',
        'kicker': 'Southeast Asia expansion', 'h1': 'Expanding into Southeast Asia without losing control of the numbers.',
        'lead': 'As Interim Group CFO at StyleDoubler I run finance across seven entities in six countries. I help groups set up and run the region properly from day one.',
        'body': [
            ('What goes wrong when groups expand', ['Each new country brings a new entity, a new bank, a new tax regime and often a new local accountant. Within a year there are five versions of the truth, intercompany balances that never agree and a consolidation that takes a month.']),
            ('What I set up', ['Entity structures that are investor-ready and tax-efficient across Malaysia, Singapore, Indonesia, Thailand, Vietnam and the Philippines.', 'One chart of accounts and close calendar across every entity.', 'Intercompany agreements, transfer pricing basics and monthly settlement.', 'Group consolidation and reporting in one currency for the board.', 'Local compliance owners in each country, managed against one calendar.'], 'ul'),
            ('Malaysia as a regional base', ['Many groups choose Kuala Lumpur as their regional base. I advise on Malaysia Digital (MDEC) status, Residence Pass Talent for key hires and setting up a Malaysian entity that can serve the region.']),
            ('Choosing where to set up', ['Singapore is often the holding company location for investor reasons, Malaysia is a strong operating base with lower costs and Malaysia Digital incentives, and Indonesia, Vietnam, Thailand and the Philippines are usually entered for customers or talent. The right answer depends on your investors, customers and team, and on the running cost of each entity, which founders often underestimate.', 'If Malaysia is part of the plan, see my page on <a href="/fractional-cfo-malaysia">fractional CFO support in Malaysia</a>. For the registrations, accounting and visas in each country, my firm <a href="https://www.koraladvisory.com/" rel="noopener">Koral Advisory</a> covers Malaysia, Indonesia, the UAE, the US and Canada.'], 'raw'),
            ('Engagement and pricing', ['Group CFO support starts at $7,500 a month after a two-week diagnostic. Multi-country groups with several entities are quoted per project.']),
        ],
        'faqs': [
            ('Which countries do you cover?', 'Malaysia, Singapore, Indonesia, Thailand, Vietnam and the Philippines, plus group reporting to owners and investors in North America, Europe and Japan.'),
            ('Do you replace our local accountants?', 'Usually not. Local firms keep the statutory books and filings. I set the standards they work to, review their output and own the group numbers.'),
            ('Can you help us choose where to set up?', 'Yes. Entity location depends on your customers, investors, team and tax position. I walk through the options and the running costs of each before you commit.'),
        ],
        'aside': ('Planning your next country?', 'Tell me where you are today and where you are going next. I will map the finance setup it needs.'),
    },
]

def related(cur):
    out = []
    for q in LANDING:
        if q['path'] == cur: continue
        out.append('<a class="card related reveal" href="%s"><img src="%s" alt="%s" loading="lazy" width="600" height="360"><h3>%s</h3><p>%s</p></a>' % (q['path'], img(q['img'], 600), e(q['alt']), e(q['crumb']), e(q['lead'][:120].rsplit(' ', 1)[0] + '...')))
    return ''.join(out)

def landing(p):
    def block(item):
        h, paras, *kind = item
        kind = kind[0] if kind else 'p'
        if kind == 'ul':
            inner = '<ul>' + ''.join('<li>%s</li>' % e(x) for x in paras) + '</ul>'
        elif kind == 'ulraw':
            inner = '<ul>' + ''.join('<li>%s</li>' % x for x in paras) + '</ul>'
        elif kind == 'raw':
            inner = ''.join('<p>%s</p>' % x for x in paras)
        else:
            inner = ''.join('<p>%s</p>' % e(x) for x in paras)
        return '<h2 class="reveal">%s</h2>%s' % (e(h), inner)
    body = ''.join(block(b) for b in p['body'])
    article = {'@context': 'https://schema.org', '@type': 'Service', 'name': p['crumb'], 'description': p['desc'], 'provider': {'@id': SITE + '/#person'}, 'areaServed': 'Malaysia' if 'malaysia' in p['path'] else ('Canada' if 'canada' in p['path'] else 'Worldwide'), 'url': SITE + p['path']}
    a_h, a_p = p['aside']
    return head(p['title'], p['desc'], p['path'], [PERSON, article, crumbs_schema(p['crumb'], p['path']), faq_schema(p['faqs'])]) + f'''
<section class="page-hero">
<div class="wrap page-hero-grid">
<div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / {e(p['crumb'])}</nav>
<p class="kicker rise">{e(p['kicker'])}</p>
<h1 class="rise d1">{e(p['h1'])}</h1>
<p class="lead rise d2" style="margin-top:20px">{e(p['lead'])}</p>
<div class="hero-ctas rise d3"><a class="btn btn-solid" href="/contact">Book a 30 minute call</a><a class="btn" href="/#pricing">See pricing</a></div>
</div>
<figure class="hero-photo rise d2"><img src="{img(p['img'], 1100)}" alt="{e(p['alt'])}" width="1100" height="800" fetchpriority="high"></figure>
</div>
</section>
<section style="padding-top:40px">
<div class="wrap split">
<article class="prose">{body}</article>
<aside class="aside-card reveal"><h3>{e(a_h)}</h3><p>{e(a_p)}</p><a class="btn btn-solid" href="/contact">Book a 30 minute call</a><a class="btn" href="{WA}" rel="noopener" style="margin-top:10px">WhatsApp me</a></aside>
</div>
</section>
<section class="bg-paper">
<div class="wrap">
<h2 class="reveal" style="text-align:center">Common questions</h2>
{faq_html(p['faqs'])}
</div>
</section>
<section>
<div class="wrap">
<h2 class="reveal">Related services</h2>
<div class="grid-4 mt">{related(p['path'])}</div>
</div>
</section>
''' + cta_block('Ready to talk it through?', 'A 30 minute call is enough to see what needs fixing first and whether I am the right fit.') + foot()

def contact():
    return head('Contact Syed Ibn-e-Ali, Fractional CFO | Book a 30 Minute Call', 'Book a 30 minute call with Syed Ibn-e-Ali, fractional and interim CFO in Toronto. Reply within one business day.', '/contact', [PERSON, crumbs_schema('Contact', '/contact')]) + f'''
<section class="page-hero">
<div class="wrap split">
<div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Contact</nav>
<h1 class="rise">Tell me where the numbers are stuck.</h1>
<p class="lead rise d1" style="margin-top:18px">Share a little about your company and what you need. I reply within one business day, usually with two or three times for a 30 minute call.</p>
<form id="contact-form" class="form card rise d2" style="margin-top:32px" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{W3F_KEY}">
<input type="hidden" name="subject" value="New enquiry from ibneali.com">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<label>Full name<input type="text" name="name" autocomplete="name" required></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Company<input type="text" name="company" autocomplete="organization"></label>
<label>Country<input type="text" name="country" autocomplete="country-name"></label>
<label class="full">What do you need?<select name="need"><option>Fractional CFO</option><option>Interim CFO</option><option>FP&amp;A as a service</option><option>Accounting and close</option><option>Financial model or fundraising</option><option>Lending and fintech finance</option><option>Southeast Asia expansion</option><option>Something else</option></select></label>
<label class="full">Tell me a little more<textarea name="message" rows="5" required></textarea></label>
<div class="full"><button class="btn btn-solid" type="submit">Send message</button><p id="form-status" class="form-status" role="status"></p></div>
</form>
</div>
<aside class="aside-card rise d3"><h3>Prefer to reach me directly?</h3><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Based in Toronto, working with teams across North America, Europe and Southeast Asia.</p><p>Call <a href="tel:+16475189514">+1 647 518 9514</a></p><a class="btn btn-solid" href="{WA}" rel="noopener">WhatsApp me</a><a class="btn" href="{LINKEDIN}" rel="noopener me" style="margin-top:10px">LinkedIn</a></aside>
</div>
</section>
''' + foot()

def notfound():
    return head('Page not found | Syed Ibn-e-Ali', 'This page does not exist.', '/404', []).replace('index, follow', 'noindex') + '''
<section class="page-hero" style="min-height:50vh"><div class="wrap"><h1>That page is not here.</h1><p class="lead" style="margin-top:16px">It may have moved. The homepage has everything else.</p><div class="hero-ctas"><a class="btn btn-solid" href="/">Go to the homepage</a><a class="btn" href="/contact">Contact me</a></div></div></section>
''' + foot()

def main():
    out = {'index.html': home(), 'contact.html': contact(), '404.html': notfound()}
    for p in LANDING: out[p['file']] = landing(p)
    for f, s in out.items():
        open(f, 'w', encoding='utf-8').write(s)
    urls = ['/', '/contact'] + [p['path'] for p in LANDING]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (SITE, u, TODAY, '1.0' if u == '/' else '0.8') for u in urls) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)
    open('robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    print('built', len(out), 'pages')

if __name__ == '__main__':
    main()
