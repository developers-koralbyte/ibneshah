#!/usr/bin/env python3
"""Build ibneali.com. Run from the repository root: python3 tools/build.py

Keeps the design of the original ibneali.com (purple and lavender, rounded
cards, photo circle hero, marquee, dark testimonial) and generates every page
from one header, footer, stylesheet and script.
Output: index.html, contact.html, landing pages, 404.html, sitemap.xml, robots.txt, css/site.css.
"""
import html, json, datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from landing_data import LANDING, KORAL_LENDING

SITE = 'https://www.ibneali.com'
TODAY = datetime.date.today().isoformat()
EMAIL = 'ca.ibneali88@yahoo.com'
PHONE = '+1 647 518 9514'
TEL = '+16475189514'
WA = 'https://wa.me/60178769786'
LINKEDIN = 'https://www.linkedin.com/in/ibneshah'
KORAL = 'https://www.koraladvisory.com/'
W3F_KEY = 'fadf68e3-fb60-47f9-8ebd-bc38d1a28099'
RECAPTCHA = '6LfNloMtAAAAAKIezo6axV1A6g5eq43qu-6PvlF-'
e = lambda s: html.escape(s, quote=True)
U = 'https://images.unsplash.com/photo-{}?auto=format&fit=crop&q=80&w={}'
img = lambda pid, w=1200: U.format(pid, w)

NAV = [('/#industries', 'Industries'), ('/#services', 'Services'), ('/#proof', 'Results'), ('/#about', 'About'), ('/#koral', 'Koral Advisory'), ('/#faq', 'FAQ')]
SERVICE_PAGES = [(p['path'], p['crumb']) for p in LANDING]

WA_ICON = '<svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3C9 3 3.3 8.7 3.3 15.7c0 2.5.7 4.9 2 7L3.2 29l6.5-2.1c2 1.1 4.2 1.7 6.4 1.7 7 0 12.7-5.7 12.7-12.7S23 3 16 3zm0 23.2c-2 0-4-.6-5.7-1.7l-.4-.2-3.9 1.2 1.3-3.8-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5.2 9.9 10 5.1 16 5.1s10.8 4.8 10.8 10.6S22 26.2 16 26.2zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.3-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.4 1.4 3.6c.2.2 2.4 3.7 5.9 5.2.8.4 1.5.6 2 .7.8.3 1.6.2 2.2.1.7-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def head(title, desc, path, schema, og_title=None, extra=''):
    url = SITE + path
    ld = ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(s, ensure_ascii=False) for s in schema)
    links = ''.join('<li><a href="%s">%s</a></li>' % (h, e(t)) for h, t in NAV)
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
<meta name="geo.region" content="CA-ON">
<meta name="geo.placename" content="Toronto">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Syed Ibn-e-Ali">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title or title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#4A4580">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
{extra}{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<nav aria-label="Main">
  <a href="/" class="nav-logo">Syed Ibn-e-Ali</a>
  <ul class="nav-links" id="nav-links">{links}</ul>
  <div class="nav-right">
    <a href="/contact" class="nav-cta">Book a discovery call</a>
    <button class="menu-btn" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</nav>
<main id="main">
'''


def foot():
    svc = ''.join('<a href="%s">%s</a>' % (h, e(t)) for h, t in SERVICE_PAGES)
    return f'''</main>
<footer>
  <div class="footer-about">
    <div class="footer-name">Syed <span>Ibn-e-Ali</span></div>
    <p>Fractional and interim CFO based in Toronto, Canada, working with DTC brands, lenders, SaaS and gaming companies across North America, Europe and Southeast Asia.</p>
  </div>
  <div class="footer-col"><h4>Services</h4>{svc}</div>
  <div class="footer-col"><h4>On this site</h4><a href="/#industries">Industries</a><a href="/#services">Services and pricing</a><a href="/#proof">Results</a><a href="/#about">About</a><a href="/#faq">FAQ</a><a href="{KORAL}" rel="noopener">Koral Advisory, my firm</a></div>
  <div class="footer-col"><h4>Contact</h4><a href="/contact">Book a discovery call</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{WA}" rel="noopener">WhatsApp</a><a href="{LINKEDIN}" rel="noopener me">LinkedIn</a></div>
  <div class="footer-bottom"><div class="footer-copy">&copy; 2026 Syed Ibn-e-Ali. All rights reserved.</div><div class="footer-copy">CA, CPA (UK), IPA Australia. Toronto, Canada.</div></div>
</footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="Message me on WhatsApp">{WA_ICON}</a>
<script src="/js/site.js" defer></script>
</body>
</html>
'''


ADDRESS = {'@type': 'PostalAddress', 'addressLocality': 'Toronto', 'addressRegion': 'ON', 'addressCountry': 'CA'}
PERSON = {
    '@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/#person', 'name': 'Syed Ibn-e-Ali', 'alternateName': 'Ibne Ali',
    'url': SITE + '/', 'image': SITE + '/assets/syed-photo.jpg', 'jobTitle': 'Fractional CFO', 'email': 'mailto:' + EMAIL, 'telephone': '+1-647-518-9514',
    'address': ADDRESS, 'sameAs': [LINKEDIN], 'worksFor': {'@type': 'Organization', 'name': 'Koral Advisory', 'url': KORAL},
    'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': n, 'credentialCategory': 'Professional Qualification'} for n in ['Chartered Accountant (CA)', 'CPA (UK)', 'IPA Australia']],
    'award': 'Controller of the Year 2022, Coxociety and Digital CFO',
    'knowsAbout': ['Fractional CFO services', 'Interim CFO', 'DTC and e-commerce finance', 'Lending and fintech finance', 'MFRS 9 expected credit loss', 'SR and ED claims', 'IFRS 15 and ASC 606', 'Multi-entity consolidation', 'Capital raising', 'Financial modelling', 'NetSuite implementation', 'Southeast Asia market entry'],
}
SERVICE = {
    '@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': SITE + '/#service', 'name': 'Syed Ibn-e-Ali, Fractional CFO', 'url': SITE + '/',
    'image': SITE + '/assets/og-image.png', 'telephone': '+1-647-518-9514', 'founder': {'@id': SITE + '/#person'}, 'priceRange': 'USD 2,500 to 9,000', 'address': ADDRESS,
    'areaServed': ['Canada', 'United States', 'United Kingdom', 'Finland', 'Malaysia', 'Singapore', 'Indonesia', 'Thailand', 'Vietnam', 'Philippines'],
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


def cta(title, accent, sub):
    return f'''<section class="cta-section" id="contact">
  <div class="cta-content reveal">
    <div class="cta-kicker">Start a conversation</div>
    <h2 class="cta-title">{e(title)}<br><span class="accent">{e(accent)}</span></h2>
    <p class="cta-sub">{e(sub)}</p>
    <div class="cta-actions">
      <a href="/contact" class="btn-white">Book a discovery call</a>
      <a href="{LINKEDIN}" rel="noopener" class="btn-outline-white">Connect on LinkedIn</a>
    </div>
    <p class="cta-contact">{EMAIL} &middot; {PHONE} &middot; Toronto, Canada</p>
  </div>
</section>
'''


def card(pid, alt, label, title, desc, chips, href=None, link=None, w=700):
    chips_html = ''.join('<span class="chip">%s</span>' % e(c) for c in chips)
    linkhtml = '<span class="card-link">%s <span>&rsaquo;</span></span>' % e(link) if link else ''
    tag, attr = ('a', ' href="%s"' % href) if href else ('div', '')
    return f'''<{tag} class="industry-card reveal"{attr}>
      <div class="industry-media"><img src="{img(pid, w)}" alt="{e(alt)}" loading="lazy" width="{w}" height="340"></div>
      <div class="industry-label">{e(label)}</div>
      <div class="industry-title">{e(title)}</div>
      <p class="industry-desc">{e(desc)}</p>
      <div class="brand-chips">{chips_html}</div>{linkhtml}
    </{tag}>'''


# ---------------- Homepage content ----------------
INDUSTRIES = [
    ('1587293852726-70cdb56c2866', 'Warehouse shelves stocked with orders for a DTC brand', 'DTC and consumer brands', 'Shopify, Amazon and retail',
     'Faster closes, true contribution margin by channel, inventory that matches the warehouse, NetSuite rollouts and capital raises for brands selling through DTC, Amazon, wholesale and retail.',
     ['Poo Pourri', 'Solawave', 'GKHair', 'Rocket Internet', 'Lazada', 'Foodpanda', 'Daraz'], '/fractional-cfo-dtc-ecommerce', 'Fractional CFO for DTC brands'),
    ('1508062878650-88b52897f298', 'Petronas Twin Towers in Kuala Lumpur, Malaysia', 'Lenders and fintech', 'Licensed lending in Malaysia',
     'I run finance for a licensed lender in Kuala Lumpur today. MFRS 9 provisioning, loan book reporting funders trust, covenant tracking and KPKT compliance.',
     ['MFRS 9', 'KPKT licensing', 'Loan book reporting', 'Funding lines'], '/lending-fintech-cfo-malaysia', 'CFO for lenders and fintech'),
    ('1542751371-adc38448a05e', 'Players competing at an esports event', 'Gaming and media', 'Studios, esports and creators',
     'Head of Finance at a AAA studio across the US and Malaysia, then CFO for Southeast Asia at Galaxy Racer. Production finance, milestone billing, IP across borders and global brand partnerships.',
     ['Street Fighter V and VI', 'Final Fantasy XV', 'Cyberpunk Phantom Liberty', 'Armored Core VI', 'Galaxy Racer', 'Netflix collab'], '/contact', 'Talk about your studio'),
    ('1551288049-bebda4e38f71', 'SaaS revenue dashboard on a laptop screen', 'SaaS and technology', 'US and Canada operations',
     'CFO across five SaaS and technology entities in the US and Canada, including an education business and a charitable trust in the same group. SR and ED claims, cross-border tax, and IFRS 15 and ASC 606 revenue.',
     ['FAHM Technology Partners', 'Uptown Montessori', 'Babul Hawaij Trust', 'SR and ED'], '/fractional-cfo-canada', 'Fractional CFO in Canada'),
    ('1679239108020-aca50acd5f00', 'Jakarta skyline, one of the markets groups expand into', 'Southeast Asia expansion', 'One set of numbers, six countries',
     'As Interim Group CFO at StyleDoubler I run finance across seven entities in six countries. Entity structure, intercompany, consolidation and local compliance, reported to a Yahoo Japan Group investor.',
     ['StyleDoubler', 'Yahoo Japan Group', 'Malaysia', 'Singapore', 'Indonesia', 'Vietnam'], '/southeast-asia-expansion-cfo', 'Finance for Southeast Asia expansion'),
    ('1556761175-5973dc0f32e7', 'Founder presenting numbers to investors', 'Founders raising capital', 'Equity and debt, seed to growth',
     'More than $29M raised in equity and debt. A model, data room and story that agree with each other and with what investors find in diligence.',
     ['Investor models', 'Data rooms', 'Due diligence', 'Debt facilities'], '/contact', 'Plan your raise'),
]

SERVICES = [
    ('Fractional CFO', '$7,500', 'a month', True, 'Senior financial leadership on a monthly retainer. I own your financial strategy, board and investor reporting, cash and capital structure, so you can focus on growth.',
     ['Board and investor reporting', 'Fundraising, lenders and investor relations', 'Cash flow and working capital', 'Finance team design and hiring', 'IFRS, US GAAP and multi-country compliance']),
    ('FP&amp;A as a service', '$4,500', 'a month', False, 'Planning and analysis without a full-time hire. Budgets, forecasts and the KPI pack leadership actually reads, refreshed every month.',
     ['Annual budget and rolling forecast', 'Rolling 13-week cash forecast', 'Variance analysis with commentary', 'KPI and unit economics pack']),
    ('Accounting and close', 'From $2,500', 'a month', False, 'A monthly close that finishes on time, in Xero, QuickBooks, Zoho or NetSuite. The base every other number depends on.',
     ['Monthly close and reconciliations', 'Management accounts', 'Close calendar and checklists', 'Chart of accounts and policies']),
    ('Financial model and raise', '$9,000', 'one time', False, 'A three-statement model built for investors and lenders, plus the data room and diligence support around it. Delivered in 6 to 10 weeks.',
     ['Three-statement model with scenarios', 'Investor deck financial narrative', 'Data room preparation', 'Diligence support through close']),
]

HOME_FAQ = [
    ('What does a fractional CFO do?', 'A fractional CFO leads your finance function part time. I own the numbers your board, investors and lenders rely on: reporting, forecasting, cash, fundraising and the finance team, without the cost of a full-time hire.'),
    ('How much does a fractional CFO cost?', 'My fractional CFO engagement is $7,500 a month. FP&A as a service is $4,500 a month, accounting and close starts at $2,500 a month, and a financial model build is $9,000 one time. Engagements run for a 90-day minimum, then on 30 days notice.'),
    ('Are you based in Canada?', 'Yes. I am based in Toronto, Ontario, and work with companies in Canada, the United States, Europe and Southeast Asia. Most of my clients operate in more than one country.'),
    ('Which industries do you know best?', 'DTC and beauty brands, lenders and fintech, gaming and media, SaaS and technology, and groups expanding into Southeast Asia.'),
    ('Can you help us raise money?', 'Yes. I have supported more than $29M in equity and debt raises, including building the financial model, preparing the data room and handling investor diligence.'),
    ('What is the difference between you and Koral Advisory?', 'I work as your CFO. Koral Advisory is the firm I founded for hands-on work such as company registration, bookkeeping, tax filings, payroll and work passes. Many clients use both, so the strategy and the day to day accounting follow the same standards.'),
    ('How quickly can you start?', 'Usually within two weeks of our first call. The first two weeks are a diagnostic, so you get a written view of what needs fixing before the monthly engagement begins.'),
]


def home():
    names = ['Poo Pourri', 'Solawave', 'GKHair', 'StyleDoubler', 'Galaxy Racer', 'Streamline Media Group', 'FAHM Technology Partners', 'Rocket Internet', 'KPMG', 'MDEC']
    row = '<span class="marquee-dot">&#9679;</span>'.join('<strong>%s</strong>' % e(n) for n in names)
    marquee = ('<div class="marquee-item">%s<span class="marquee-dot">&#9679;</span></div>' % row) * 2
    industries = ''.join(card(*c) for c in INDUSTRIES)
    services = ''
    for i, (t, price, per, featured, desc, items) in enumerate(SERVICES):
        services += f'''<div class="service-card{' featured' if featured else ''} reveal">
      {'<span class="service-badge">Most chosen</span>' if featured else ''}
      <div class="service-num">0{i + 1}</div>
      <h3 class="service-title">{t}</h3>
      <div class="service-price"><b>{price}</b><small>{per}</small></div>
      <p class="service-desc">{desc}</p>
      <ul class="service-list">{''.join('<li>%s</li>' % e(x) for x in items)}</ul>
      <a href="/contact" class="{'btn-primary' if featured else 'btn-secondary'}">Start with a discovery call</a>
    </div>'''
    h1 = [('The CFO who has built', False), ('finance functions for', False), ('DTC brands, lenders', True), ('and gaming studios', True), ('on three continents.', False)]
    h1_html = ''.join('<span class="line"><span style="--l:%d"%s>%s</span></span>' % (i, ' class="accent"' if a else '', e(t)) for i, (t, a) in enumerate(h1))

    return head('Fractional CFO in Toronto for DTC Brands, Lenders and Gaming | Syed Ibn-e-Ali',
                'Syed Ibn-e-Ali is a triple qualified fractional and interim CFO in Toronto for DTC brands, lenders, SaaS and gaming companies across North America, Europe and Southeast Asia. $29M+ raised.',
                '/', [PERSON, SERVICE, faq_schema(HOME_FAQ), {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Syed Ibn-e-Ali', 'url': SITE + '/'}],
                og_title='Syed Ibn-e-Ali, Fractional CFO in Toronto') + f'''
<!-- HERO -->
<section class="hero">
  <div class="hero-left">
    <div class="hero-kicker load" style="--d:0s">Fractional CFO based in Toronto, working worldwide</div>
    <h1 class="hero-headline">{h1_html}</h1>
    <p class="hero-sub load" style="--d:.75s">Triple qualified as CA, CPA (UK) and IPA Australia. I join your leadership team as fractional or interim CFO and build the reporting, cash control and investor confidence a company needs to grow across borders.</p>
    <div class="hero-actions load" style="--d:.9s">
      <a href="/contact" class="btn-primary">Book a discovery call</a>
      <a href="#industries" class="btn-secondary">See who I work with</a>
    </div>
    <div class="hero-stats load" style="--d:1.05s">
      <div><div class="stat-num" data-count="29" data-pre="$" data-post="M+">$29M+</div><div class="stat-label">Capital raised</div></div>
      <div><div class="stat-num" data-count="16" data-post=" yrs">16 yrs</div><div class="stat-label">Across three continents</div></div>
      <div><div class="stat-num" data-count="7">7</div><div class="stat-label">Entities run in 6 countries</div></div>
      <div><div class="stat-num">22 to 7</div><div class="stat-label">Days to close, Poo Pourri</div></div>
    </div>
  </div>

  <div class="hero-photo-wrap load" style="--d:.35s">
    <div class="float">
      <div class="photo-circle-outer">
        <div class="photo-circle-inner"><img src="/assets/syed-photo.jpg" alt="Syed Ibn-e-Ali, fractional CFO in Toronto" width="220" height="220" fetchpriority="high"></div>
      </div>
    </div>
    <div class="photo-name-card">
      <div class="photo-name">Syed Ibn-e-Ali</div>
      <div class="photo-creds">CA &middot; CPA (UK) &middot; IPA Australia</div>
    </div>
    <div class="hero-tags"><span class="chip">Toronto, Canada</span><span class="chip">Controller of the Year 2022</span></div>
    <div class="available-badge">Open to new engagements</div>
  </div>
</section>

<!-- MARQUEE -->
<div class="marquee-section" aria-label="Companies I have worked with">
  <div class="marquee-track">{marquee}</div>
</div>

<!-- INDUSTRIES -->
<section class="industries-section" id="industries">
  <div class="section-kicker reveal">Who I work with</div>
  <h2 class="section-title reveal">Six kinds of business.<br><span class="accent">One standard of numbers.</span></h2>
  <p class="section-sub reveal">Each industry needs a different finance setup. These are the ones I have built and run myself, inside real companies, not studied from the outside.</p>
  <div class="industry-grid">
    {industries}
  </div>
</section>

<!-- SERVICES -->
<section class="services-section" id="services">
  <div class="section-kicker reveal">Services and pricing</div>
  <h2 class="section-title reveal">Clear scope.<br><span class="accent">Clear prices in US dollars.</span></h2>
  <p class="section-sub reveal">Whether you need a CFO a few days a month or a finance function built from scratch, every engagement starts with a two-week diagnostic, so you know what needs fixing before you commit to a monthly fee.</p>
  <div class="services-grid">
    {services}
  </div>
  <p class="terms reveal">90-day minimum, then 30 days notice. Interim CFO cover, finance hiring and multi-country groups are quoted per project.</p>
</section>

<!-- LENDING -->
<section class="lending-section" id="lending">
  <div class="lending-grid">
    <div class="reveal">
      <div class="section-kicker" style="color:rgba(255,255,255,0.55)">Lending and fintech</div>
      <h2 class="section-title" style="color:#fff">Scaling a lender in Malaysia?<br><span class="accent" style="color:var(--purple-xl)">The finance works differently.</span></h2>
      <p class="section-sub" style="color:rgba(255,255,255,0.72);margin-bottom:0">I run finance for a licensed lender in Kuala Lumpur today, so provisioning, funders and the regulator are my normal week, not a slide in a pitch.</p>
      <ul class="lending-list">
        <li><strong>KPKT licensing.</strong> Records, returns and controls that keep a moneylending licence in good standing.</li>
        <li><strong>MFRS 9 provisioning.</strong> Expected credit loss models built for small-ticket, high-volume loan books.</li>
        <li><strong>Loan book reporting.</strong> Disbursements, collections, arrears and vintage curves that funders trust.</li>
        <li><strong>Funding and covenants.</strong> Lender packs and covenant headroom, tracked before it becomes urgent.</li>
      </ul>
      <div class="cta-actions" style="justify-content:flex-start">
        <a href="/lending-fintech-cfo-malaysia" class="btn-white">CFO for lenders and fintech</a>
        <a href="{KORAL_LENDING}" rel="noopener" class="btn-outline-white">Read my article</a>
      </div>
    </div>
    <div class="lending-photo reveal"><img src="{img('1590283603385-17ffb3a7f29f', 1000)}" alt="Financial charts used for loan book and credit reporting" loading="lazy" width="1000" height="700"></div>
  </div>
</section>

<!-- TESTIMONIAL -->
<section class="testimonial-section" id="testimonial" style="background:var(--ink)">
  <div class="section-kicker reveal" style="color:rgba(255,255,255,0.5); text-align:center;">What leaders say</div>
  <h2 class="section-title reveal" style="color:var(--white); text-align:center;">A word from the CEO<br><span class="accent" style="color:var(--purple-xl);">of StyleDoubler.</span></h2>
  <figure class="testimonial-card reveal">
    <span class="testimonial-mark" aria-hidden="true">&ldquo;</span>
    <blockquote>
      <p class="testimonial-text">It was a privilege to collaborate with Ibne, who served as our Group CFO and masterfully managed the financials for our portfolio of companies. He brought sharp strategic insight, an unwavering work ethic, natural leadership, and most importantly, uncompromising integrity that earned complete trust from the board, investors, and team alike.</p>
      <p class="testimonial-text">Ibne combines technical excellence with the rare ability to translate complex numbers into actionable business strategies, always prioritising ethical standards and transparency in every decision. He is a reliable, talented CFO of the highest integrity who delivers results. I would work with him again in a heartbeat and highly recommend him to any forward-thinking organisation.</p>
    </blockquote>
    <figcaption class="testimonial-author">
      <div class="author-avatar">ER</div>
      <div>
        <div class="author-name">Eetu Raudas</div>
        <div class="author-title">CEO, StyleDoubler &middot; Yahoo Japan Group-backed &middot; January 2026</div>
      </div>
    </figcaption>
  </figure>
</section>

<!-- PROOF -->
<section class="proof-section" id="proof">
  <div class="section-kicker reveal">Track record</div>
  <h2 class="section-title reveal">Results that<br><span class="accent">speak for themselves.</span></h2>
  <div class="proof-grid">
    <div class="proof-card reveal"><div class="proof-num">22 to 7</div><div class="proof-head">Days to close at Poo Pourri</div><p class="proof-text">Rebuilt the close in three months as Fractional Controller: accrual schedules, reconciliation workflows and deadlines across teams. The CFO announced the result publicly.</p><div class="proof-author">Poo Pourri &middot; Fractional Controller</div></div>
    <div class="proof-card reveal"><div class="proof-num" data-count="6" data-pre="$" data-post="M">$6M</div><div class="proof-head">Raise supported at Solawave</div><p class="proof-text">Rebuilt the financial model from scratch after the previous one failed, supported a $6M capital raise, led the NetSuite rollout and brought finance in-house for the first time.</p><div class="proof-author">Solawave &middot; Fractional Controller</div></div>
    <div class="proof-card reveal"><div class="proof-num" data-count="34" data-post="%">34%</div><div class="proof-head">Lower costs at a AAA studio</div><p class="proof-text">At Streamline Media Group, built the finance function across the US and Malaysia, cut operating costs by 34 percent and the close from 25 days to 9.</p><div class="proof-author">Streamline Media Group &middot; Head of Finance</div></div>
    <div class="proof-card reveal"><div class="proof-num">7 in 6</div><div class="proof-head">Entities and countries run today</div><p class="proof-text">Interim Group CFO at StyleDoubler, a Yahoo Japan Group-backed company. Board reporting, investor relations and consolidation across seven legal entities.</p><div class="proof-author">StyleDoubler &middot; Interim Group CFO</div></div>
    <div class="proof-card reveal"><div class="proof-num" data-count="16" data-pre="$" data-post="M">$16M</div><div class="proof-head">Unsecured financing secured</div><p class="proof-text">Raised $16M in unsecured financing for a consumer brand in Dallas, part of more than $29M in equity and debt supported across my career.</p><div class="proof-author">Consumer brand &middot; Dallas</div></div>
    <div class="proof-card reveal"><div class="proof-num">2022</div><div class="proof-head">Controller of the Year</div><p class="proof-text">Named Controller of the Year by Coxociety and Digital CFO, across six countries. Speaker at the CFO Malaysia Symposium the same year.</p><div class="proof-author">Coxociety and Digital CFO</div></div>
  </div>
</section>

<!-- PROCESS -->
<section class="section process-section" id="process">
  <div class="section-kicker reveal">How it works</div>
  <h2 class="section-title reveal">From first call to<br><span class="accent">full integration.</span></h2>
  <div class="process-rail">
    <div class="process-row reveal"><div class="process-num">01</div><div class="process-step-title">Discovery call</div><div class="process-step-desc">Thirty minutes on where you are, what is not working and what you need next. No commitment, and a straight answer on whether I am the right fit.</div></div>
    <div class="process-row reveal"><div class="process-num">02</div><div class="process-step-title">Two-week diagnostic</div><div class="process-step-desc">I go through your books, systems, team, cash and compliance, then write up what I find with prioritised recommendations.</div></div>
    <div class="process-row reveal"><div class="process-num">03</div><div class="process-step-title">Plan and price</div><div class="process-step-desc">We agree scope, cadence and outcomes, with a fixed monthly fee built around your stage and budget.</div></div>
    <div class="process-row reveal"><div class="process-num">04</div><div class="process-step-title">Embedded execution</div><div class="process-step-desc">I work as part of your leadership team, inside your tools and meetings, accountable to your board for the numbers.</div></div>
  </div>
</section>

<!-- ABOUT -->
<section class="about-section" id="about">
  <div class="section-kicker reveal">About</div>
  <h2 class="section-title reveal">Based in Toronto.<br><span class="accent">Tested on three continents.</span></h2>
  <div class="about-photos">
    <figure class="reveal"><img src="{img('1507992781348-310259076fe0', 900)}" alt="Toronto skyline with the CN Tower at sunset" loading="lazy" width="900" height="460"><figcaption>Toronto, my base</figcaption></figure>
    <figure class="reveal"><img src="{img('1566914447826-bf04e54bf1be', 900)}" alt="Kuala Lumpur skyline with the Petronas Twin Towers" loading="lazy" width="900" height="460"><figcaption>Kuala Lumpur, a decade of my career</figcaption></figure>
  </div>
  <div class="about-grid">
    <div class="about-text reveal">
      <p>I am Syed Ibn-e-Ali, a fractional and interim CFO based in Toronto. My career began at <strong>KPMG</strong>, where I led audit, tax advisory and financial consulting assignments for government bodies, listed companies, international nonprofits and major banks. That foundation shaped how I think about numbers: rigorous, no shortcuts, accountable at every level.</p>
      <p>As Fractional Controller at <strong>Poo Pourri</strong>, I cut the monthly close from 22 days to 7 in three months. At <strong>Solawave</strong>, I rebuilt the financial model from scratch, supported a <strong>$6M capital raise</strong> and led the NetSuite implementation as project lead.</p>
      <div class="highlight-box"><p>At GKHair I ran finance across 5 entities in 4 countries. At Streamline Media Group I reduced operating costs by 34 percent. At Galaxy Racer I held the CFO seat for Southeast Asia, with partnerships spanning Netflix, Tencent, LaLiga and Walt Disney. At StyleDoubler I run finance across 7 legal entities in 6 countries. I also run finance for a licensed lender in Kuala Lumpur.</p></div>
      <p>I am triple qualified as <strong>CA, CPA (UK) and IPA Australia</strong>, and I have supported more than <strong>$29M in equity and debt</strong>. I work with founders who want one set of numbers they can trust and a CFO who has already done the hard thing at companies they recognise.</p>
    </div>
    <div class="cred-list">
      <div class="cred-item reveal"><div class="cred-icon">CA</div><div><div class="cred-title">Chartered Accountant</div><div class="cred-sub">Institute of Chartered Accountants of Pakistan</div></div></div>
      <div class="cred-item reveal"><div class="cred-icon">CPA</div><div><div class="cred-title">Associate CPA (UK)</div><div class="cred-sub">Certified Public Accountants Association</div></div></div>
      <div class="cred-item reveal"><div class="cred-icon">IPA</div><div><div class="cred-title">Member IPA Australia</div><div class="cred-sub">Institute of Public Accountants</div></div></div>
      <div class="cred-item reveal"><div class="cred-icon">&#127942;</div><div><div class="cred-title">Controller of the Year 2022</div><div class="cred-sub">Coxociety and Digital CFO, across 6 countries</div></div></div>
      <div class="cred-item reveal"><div class="cred-icon">&#127908;</div><div><div class="cred-title">Speaker, CFO Malaysia Symposium 2022</div><div class="cred-sub">Convergence of the CFO and CIO roles</div></div></div>
      <div class="cred-item reveal"><div class="cred-icon">&#127474;&#127486;</div><div><div class="cred-title">MDEC Talent Expert Network</div><div class="cred-sub">Committee member and judge, Malaysia Digital Economy Corporation</div></div></div>
    </div>
  </div>
</section>

<!-- KPMG FOUNDATION -->
<section class="kpmg-section" id="foundation">
  <div class="section-kicker reveal">Where it started</div>
  <h2 class="section-title reveal">Big Four rigour.<br><span class="accent">Institutional-scale assignments.</span></h2>
  <p class="section-sub reveal">I spent over four years at KPMG across audit, tax advisory and financial consulting. The work included national government bodies, international humanitarian organisations, listed energy companies and major financial institutions.</p>
  <div class="kpmg-grid">
    <div class="kpmg-text reveal">
      <p>KPMG built the habits that have defined every role since: prepare thoroughly, document everything, never confuse a number you like with one you can defend, and always ask what the evidence actually says.</p>
      <p>The range was unusual. In the same period I audited UNOCHA and Mercy Corps, OGDCL and the Iran-Pakistan Gas Pipeline, and prepared internal audit frameworks for the Securities and Exchange Commission of Pakistan.</p>
      <p>I conducted investigation and special audits, advised listed and unlisted clients on tax, and led the Oracle Financials implementation for SECP. The Internal Audit Manual I prepared for the Sindh Revenue Board stayed in use for years after the engagement.</p>
    </div>
    <div class="kpmg-assignments">
      <div class="assignment-group reveal"><div class="assignment-label">International nonprofits</div><div class="assignment-items">UNOCHA &middot; UNHCR &middot; Mercy Corps &middot; Islamic Relief &middot; Oxfam &middot; Aga Khan Rural Support Programme</div></div>
      <div class="assignment-group reveal"><div class="assignment-label">Listed and energy companies</div><div class="assignment-items">OGDCL &middot; TransAsia Refinery &middot; Iran-Pakistan Gas Pipeline &middot; Askari Bank &middot; Marriott Hotel</div></div>
      <div class="assignment-group reveal"><div class="assignment-label">Government and regulators</div><div class="assignment-items">Securities and Exchange Commission of Pakistan: Oracle Financials and finance SOPs &middot; Sindh Revenue Board: Internal Audit Manual</div></div>
    </div>
  </div>
</section>

<!-- KORAL ADVISORY -->
<section class="koral-section" id="koral">
  <div class="koral-grid">
    <div class="reveal">
      <div class="section-kicker">Koral Advisory, my firm</div>
      <h2 class="section-title">Need the setup and<br><span class="accent">compliance done too?</span></h2>
      <p class="section-sub" style="margin-bottom:2rem">Koral Advisory is the firm I founded for the hands-on work: company registration, bookkeeping, tax filings, payroll, Malaysia Digital (MDEC) status and work passes, including Residence Pass Talent. It covers Malaysia, Indonesia, the UAE, the US and Canada, with a fixed quote within one business day.</p>
      <div class="hero-actions" style="margin-bottom:0">
        <a href="{KORAL}" rel="noopener" class="btn-primary">Visit Koral Advisory</a>
        <a href="https://www.koraladvisory.com/koral-advisory-readiness-check.html" rel="noopener" class="btn-secondary">Take the free Readiness Check</a>
      </div>
    </div>
    <div class="koral-tools">
      <a class="tool-card reveal" href="https://www.koraladvisory.com/koral-advisory-tool-indonesia-company-structure.html" rel="noopener"><span class="tool-flag" aria-hidden="true">&#127470;&#127465;</span><div><h3>Company Structure Finder</h3><p>Indonesia: PT PMA, local PT or representative office, answered in about two minutes.</p></div></a>
      <a class="tool-card reveal" href="https://www.koraladvisory.com/koral-advisory-tool-uae-setup-route.html" rel="noopener"><span class="tool-flag" aria-hidden="true">&#127462;&#127466;</span><div><h3>Setup Route Finder</h3><p>UAE: mainland, free zone or offshore, matched to how you plan to trade.</p></div></a>
      <a class="tool-card reveal" href="https://www.koraladvisory.com/koral-advisory-tool-malaysia-pass-finder.html" rel="noopener"><span class="tool-flag" aria-hidden="true">&#127474;&#127486;</span><div><h3>Pass Finder</h3><p>Malaysia: Employment Pass through MDEC, standard EP or Residence Pass Talent, checked against published criteria.</p></div></a>
    </div>
  </div>
</section>

<!-- MARKETS -->
<section class="markets-section" id="markets">
  <div class="section-kicker reveal">Where I work</div>
  <h2 class="section-title reveal">Based in Canada.<br><span class="accent">Working wherever you operate.</span></h2>
  <p class="section-sub reveal">I am based in Toronto and work with clients across North America, Europe and Southeast Asia. Where the work needs local knowledge, I have it firsthand rather than at arm's length.</p>
  <div class="markets-grid">
    <div class="market-tile reveal"><span class="market-flag">&#127464;&#127462;</span><div class="market-name">Canada</div><div class="market-type">Home base, Toronto</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127482;&#127480;</span><div class="market-name">United States</div><div class="market-type">DTC, SaaS and tax</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127467;&#127470;</span><div class="market-name">Finland</div><div class="market-type">EU operations</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127474;&#127486;</span><div class="market-name">Malaysia</div><div class="market-type">Lending and MDEC</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127480;&#127468;</span><div class="market-name">Singapore</div><div class="market-type">Holding structures</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127470;&#127465;</span><div class="market-name">Indonesia</div><div class="market-type">Operations</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127481;&#127469;</span><div class="market-name">Thailand</div><div class="market-type">Operations</div></div>
    <div class="market-tile reveal"><span class="market-flag">&#127477;&#127469;</span><div class="market-name">Philippines</div><div class="market-type">Operations</div></div>
  </div>
</section>

<!-- FAQ -->
<section class="faq-section center" id="faq">
  <div class="section-kicker reveal">FAQ</div>
  <h2 class="section-title reveal">Questions founders<br><span class="accent">ask me first.</span></h2>
  {faq_html(HOME_FAQ)}
</section>
''' + cta('Ready to get your finance function', 'working as hard as you do?', 'Whether you are pre-seed or Series B, scaling a DTC brand, running a lender or entering Southeast Asia, a 30 minute call is enough to see whether we are the right fit.') + foot()


# ---------------- Landing pages ----------------
def related(cur):
    out = []
    for q in LANDING:
        if q['path'] == cur:
            continue
        lead = q['lead'][:110].rsplit(' ', 1)[0] + '...'
        out.append(f'''<a class="industry-card reveal" href="{q['path']}"><div class="industry-media"><img src="{img(q['img'], 600)}" alt="{e(q['alt'])}" loading="lazy" width="600" height="280"></div><div class="industry-title">{e(q['crumb'])}</div><p class="industry-desc">{e(lead)}</p><span class="card-link">Read more <span>&rsaquo;</span></span></a>''')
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
        return '<div class="reveal"><h2>%s</h2>%s</div>' % (e(h), inner)
    body = ''.join(block(b) for b in p['body'])
    area = 'Malaysia' if 'malaysia' in p['path'] else ('Canada' if 'canada' in p['path'] else 'Worldwide')
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': p['crumb'], 'description': p['desc'], 'provider': {'@id': SITE + '/#person'}, 'areaServed': area, 'url': SITE + p['path']}
    a_h, a_p = p['aside']
    return head(p['title'], p['desc'], p['path'], [PERSON, svc, crumbs_schema(p['crumb'], p['path']), faq_schema(p['faqs'])]) + f'''
<section class="page-hero">
  <div class="page-hero-grid">
    <div>
      <nav class="crumbs load" aria-label="Breadcrumb"><a href="/">Home</a> &rsaquo; {e(p['crumb'])}</nav>
      <div class="hero-kicker load" style="--d:.1s">{e(p['kicker'])}</div>
      <h1 class="page-title load" style="--d:.2s">{e(p['h1'])}</h1>
      <p class="hero-sub load" style="--d:.35s">{e(p['lead'])}</p>
      <div class="hero-actions load" style="--d:.5s;margin-bottom:0"><a href="/contact" class="btn-primary">Book a discovery call</a><a href="/#services" class="btn-secondary">See pricing</a></div>
    </div>
    <figure class="page-photo load" style="--d:.2s"><img src="{img(p['img'], 1100)}" alt="{e(p['alt'])}" width="1100" height="760" fetchpriority="high"></figure>
  </div>
</section>
<section class="page-body">
  <div class="page-body-grid">
    <article class="prose">{body}</article>
    <aside class="aside-card reveal"><h3>{e(a_h)}</h3><p>{e(a_p)}</p><a href="/contact" class="btn-primary">Book a discovery call</a><a href="{WA}" rel="noopener" class="btn-secondary">WhatsApp me</a></aside>
  </div>
</section>
<section class="faq-section center">
  <div class="section-kicker reveal">FAQ</div>
  <h2 class="section-title reveal">Common questions</h2>
  {faq_html(p['faqs'])}
</section>
<section class="related-section">
  <div class="section-kicker reveal">Related services</div>
  <h2 class="section-title reveal">Other ways I help.</h2>
  <div class="related-grid">{related(p['path'])}</div>
</section>
''' + cta('Ready to talk it through?', 'A 30 minute call is enough.', 'You will leave with a clear view of what to fix first and whether I am the right fit, whether or not we work together.') + foot()


def contact():
    extra = '<script src="https://www.google.com/recaptcha/api.js" async defer></script>\n'
    return head('Contact Syed Ibn-e-Ali, Fractional CFO in Toronto | Book a Discovery Call',
                'Book a discovery call with Syed Ibn-e-Ali, fractional and interim CFO in Toronto. Send a few details and get a personal reply within one business day.',
                '/contact', [PERSON, crumbs_schema('Contact', '/contact')], extra=extra) + f'''
<section class="contact-wrap">
  <div class="contact-left">
    <div class="contact-kicker load">Start a conversation</div>
    <h1 class="contact-title load" style="--d:.1s">Find out if we are<br><span class="accent">the right fit.</span></h1>
    <p class="contact-sub load" style="--d:.2s">Whether you are pre-seed or Series B, scaling a DTC brand, running a lender or entering Southeast Asia for the first time, send a few details and I will reply personally within one business day.</p>
    <div class="load" style="--d:.3s">
      <div class="contact-detail"><div class="contact-icon">&#9993;</div><span>Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
      <div class="contact-detail"><div class="contact-icon">&#9742;</div><span>Call or text <a href="tel:{TEL}">{PHONE}</a></span></div>
      <div class="contact-detail"><div class="contact-icon">in</div><span>Connect on <a href="{LINKEDIN}" rel="noopener">LinkedIn</a> or <a href="{WA}" rel="noopener">WhatsApp</a></span></div>
      <div class="contact-detail"><div class="contact-icon">&#128205;</div><span>Based in Toronto, Canada. Working with clients worldwide.</span></div>
    </div>
    <div class="contact-photo load" style="--d:.4s"><img src="{img('1507992781348-310259076fe0', 900)}" alt="Toronto skyline with the CN Tower" width="900" height="400" loading="lazy"></div>
  </div>

  <div class="form-card load" style="--d:.25s">
    <div class="form-status" id="formStatus" role="status"></div>
    <form id="contactForm">
      <input type="hidden" name="access_key" value="{W3F_KEY}">
      <input type="hidden" name="subject" value="New enquiry from ibneali.com">
      <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
      <div class="form-grid-2">
        <div class="form-row"><label for="name">Full name</label><input type="text" id="name" name="name" autocomplete="name" required placeholder="Jane Doe"></div>
        <div class="form-row"><label for="email">Email</label><input type="email" id="email" name="email" autocomplete="email" required placeholder="jane@company.com"></div>
      </div>
      <div class="form-grid-2">
        <div class="form-row"><label for="company">Company</label><input type="text" id="company" name="company" autocomplete="organization" placeholder="Company name"></div>
        <div class="form-row"><label for="country">Country</label><input type="text" id="country" name="country" autocomplete="country-name" placeholder="Where you operate"></div>
      </div>
      <div class="form-grid-2">
        <div class="form-row"><label for="need">What do you need?</label><select id="need" name="need"><option>Fractional CFO</option><option>Interim CFO</option><option>FP&amp;A as a service</option><option>Accounting and close</option><option>Financial model or fundraising</option><option>Lending and fintech finance</option><option>Southeast Asia expansion</option><option>Something else</option></select></div>
        <div class="form-row"><label for="stage">Company stage</label><select id="stage" name="stage"><option value="">Select one</option><option>Pre-seed or idea</option><option>Seed</option><option>Series A</option><option>Series B or later</option><option>Established and profitable</option></select></div>
      </div>
      <div class="form-row"><label for="message">Message</label><textarea id="message" name="message" required placeholder="Tell me a little about your business and where the numbers feel stuck."></textarea></div>
      <div class="recaptcha-row"><div class="g-recaptcha" data-sitekey="{RECAPTCHA}"></div></div>
      <button type="submit" class="form-submit" id="submitBtn">Send message</button>
      <p class="form-note">Your message goes straight to my inbox. No spam and no newsletters.</p>
    </form>
    <div class="thank-you" id="thankYou">
      <div class="thank-you-icon">&#10003;</div>
      <div class="thank-you-title">Message sent</div>
      <p class="thank-you-text">Thank you for reaching out. I have received your message and will reply personally within one business day.</p>
      <button class="thank-you-reset" id="sendAnother">Send another message</button>
    </div>
  </div>
</section>
''' + foot()


def notfound():
    return head('Page not found | Syed Ibn-e-Ali', 'This page does not exist.', '/404', []).replace('index, follow, max-image-preview:large', 'noindex') + '''
<section class="page-hero" style="min-height:60vh"><div><div class="hero-kicker">Page not found</div><h1 class="page-title">That page is not here.</h1><p class="hero-sub">It may have moved. The homepage has everything else.</p><div class="hero-actions"><a class="btn-primary" href="/">Go to the homepage</a><a class="btn-secondary" href="/contact">Contact me</a></div></div></section>
''' + foot()


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(root)
    css = open('css/base.part.css').read() + open('css/ext.part.css').read()
    open('css/site.css', 'w').write(css)
    out = {'index.html': home(), 'contact.html': contact(), '404.html': notfound()}
    for p in LANDING:
        out[p['file']] = landing(p)
    for f, s in out.items():
        open(f, 'w', encoding='utf-8').write(s)
    urls = ['/', '/contact'] + [p['path'] for p in LANDING]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        '  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (SITE, u if u != '/' else '/', TODAY, '1.0' if u == '/' else '0.8') for u in urls) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)
    open('robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    print('built', len(out), 'pages')


if __name__ == '__main__':
    main()
