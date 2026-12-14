#!/usr/bin/env python3
"""Builds the Vision PMC website into /home/claude/site (flat folder, ready to upload)."""
import os, datetime

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
YEAR = datetime.date.today().year

PHONE = "+971 50 442 2035"
PHONE_LINK = "+971504422035"
WA = "https://wa.me/971504422035"
EMAIL = "eng.motaz@visionpmcservices.com"
ADDRESS = "Meydan Grandstand, 6th Floor, Meydan Road, Nad Al Sheba, Dubai, UAE"
LEGAL = "Vision Projects Management Consultancy Services L.L.C-FZ"
LICENSE = "Meydan Free Zone Licence No. 2655207.01"
DOMAIN = "https://visionpmcservices.com"


def img(pid, w=1600):
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=75"

# Free Unsplash-licence photos (hotlinked)
P = {
    "skyline": "1512453979798-5ea266f8880c",      # Burj Khalifa & interchange
    "cranes": "1429497419816-9ca5cfb4571a",       # cranes on top of building
    "crane": "1535732759880-bbd5c7265e3f",        # tower crane low angle
    "team": "1541888946425-d81bb19240f5",         # construction team on site
    "rebar": "1768677903496-becc4be07258",        # worker inspecting rebar
    "aerial": "1459787915554-b34915863013",       # aerial city
    "frame": "1508450859948-4e04fabaa4ea",        # concrete building under construction
    "towers": "1565008447742-97f6f38c985c",       # tall buildings, cloudy sky
    "marina": "1580674684081-7617fbf3d745",       # high rises near water
    "measure": "1694521787193-9293daeddbaa",      # workers measuring block wall
    "review": "1608303588026-884930af2559",       # people reviewing blueprints on a desk (chosen by Moutaz)
    "blueprint": "1721244654394-36a7bc2da288",    # architectural blueprint
    "dusk": "1551711974-faf378be34b2",            # crane at sunset
    "highrise": "1531431057391-da7a1aabd412",     # aerial white high-rise
}

ICON = {
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 0 1 2.2 12C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9a9.7 9.7 0 0 1 2.9 6.9c0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2A11.8 11.8 0 0 0 12 0C5.5 0 .2 5.3.2 11.9c0 2.1.5 4.1 1.6 5.9L.1 24l6.3-1.7c1.7.9 3.7 1.4 5.6 1.4 6.5 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.5-8.4z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/></svg>',
    "stamp": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 21h18M5 17h14v4H5zM9 17V12a3 3 0 1 1 6 0v5"/><circle cx="12" cy="6" r="3"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="m8 12 3 3 5-6"/></svg>',
}

NAV = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("contact.html", "Contact")]


def head(title, desc, page):
    canon = DOMAIN + ("/" if page == "index.html" else "/" + page)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/og-image.jpg">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Vision Projects Management, home">
      <img src="mark.png" alt="" width="52" height="54">
      <span><b>VISION</b><small>PROJECTS MANAGEMENT CONSULTANCY</small></span>
    </a>
    <button class="menu" aria-label="Open menu" aria-expanded="false">{ICON['menu']}</button>
    <nav class="nav">
      {''.join(f'<a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{n}</a>' for h, n in NAV[:-1])}
      <a class="btn" href="contact.html"{' aria-current="page"' if page == 'contact.html' else ''}>Contact us</a>
    </nav>
  </div>
</header>
<main>
"""


def footer():
    return f"""</main>
<footer>
  <div class="wrap grid">
    <div>
      <img src="logo-white.png" alt="Vision Projects Management Services" width="129" height="128">
      <p>Independent project management and quality consultancy for developers and property owners across the UAE.</p>
    </div>
    <div>
      <h4>Company</h4>
      <a href="index.html">Home</a><a href="about.html">About</a><a href="services.html">Services</a><a href="contact.html">Contact</a>
    </div>
    <div>
      <h4>Services</h4>
      <a href="services.html#development">Project Development</a>
      <a href="services.html#pmc">Project Management (PMC)</a>
      <a href="services.html#quality">Quality Assurance &amp; Control</a>
    </div>
    <div>
      <h4>Contact</h4>
      <a href="tel:{PHONE_LINK}">{PHONE}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <p style="margin-top:8px">Meydan Grandstand, 6th Floor<br>Nad Al Sheba, Dubai, UAE</p>
    </div>
  </div>
  <div class="wrap legal">
    <span>© {YEAR} {LEGAL}. {LICENSE}.</span>
    <span>Photography: Unsplash</span>
  </div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICON['wa']}</a>
<script>
{{
  const b=document.querySelector('.menu'),n=document.querySelector('.nav');
  b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
  const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
}}
</script>
</body>
</html>
"""


def band():
    return f"""
<div class="band">
  <div class="bg" style="background-image:url('{img(P['dusk'],1800)}')"></div>
  <div class="wrap">
    <div>
      <h2>Planning a development or already on site?</h2>
      <p>Tell us where your project stands. We'll come back with a clear view of how we can help.</p>
    </div>
    <a class="btn" href="contact.html">Start the conversation {ICON['arrow']}</a>
  </div>
</div>
"""

STEPS = [
    ("Initiation &amp; feasibility", "Project brief, execution plan, master schedule, budget and risk register."),
    ("Design &amp; approvals", "Design reviews, value engineering and authority NOCs through to IFC."),
    ("Procurement &amp; tendering", "Procurement strategy, prequalification, FIDIC tenders and award."),
    ("Construction management", "Programme, cost, quality and HSE control on site."),
    ("Testing &amp; handover", "Commissioning, completion certificates, snagging and handover."),
    ("DLP &amp; close-out", "Defects management, final account and project close-out."),
]

def steps():
    return '<div class="steps">' + ''.join(f'<div class="step"><h4>{t}</h4><p>{d}</p></div>' for t, d in STEPS) + '</div>'


# ---------------------------------------------------------------- HOME
def home():
    pillars = [
        ("development", P["aerial"], "Project Development Consultancy",
         "Feasibility studies, development strategy and business cases that test a project before capital is committed."),
        ("pmc", P["crane"], "Project Management Consultancy",
         "Owner's representation from brief to handover: design, approvals, procurement, construction and close-out."),
        ("quality", P["rebar"], "Quality Assurance &amp; Quality Control",
         "ISO 9001-based quality governance, inspections, factory audits and zero-defect handover."),
    ]
    why = [
        ("shield", "On the client's side", "We represent the owner, not the contractor. Our advice is about protecting your budget, programme and quality."),
        ("user", "Principal-led", "Every engagement is led directly by our Projects Director, with more than three decades of UAE delivery."),
        ("stamp", "Authority know-how", "Hands-on experience with Dubai Municipality, Civil Defence, DEWA, ADDC, Trakhees and master developers."),
        ("check", "Quality built in", "Quality assurance runs alongside project management, from mock-ups and ITPs through to final snagging."),
    ]
    return head("Vision Projects Management | Project Management & Quality Consultancy in Dubai",
                "Vision Projects Management Consultancy is a Dubai-based PMC firm offering project development, project management and QA/QC consultancy for building projects across the UAE.",
                "index.html") + f"""
<section class="hero" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['skyline'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">Project management consultancy · Dubai</p>
    <h1>Your project, delivered with vision.</h1>
    <p class="lead">We act as the developer's representative, from feasibility and design through construction, quality control and handover. Behind every decision are 30+ years of building in the UAE.</p>
    <div class="cta">
      <a class="btn" href="contact.html">Discuss your project {ICON['arrow']}</a>
      <a class="btn ghost" href="services.html">Our services</a>
    </div>
  </div>
</section>

<div class="stats">
  <div class="wrap">
    <div class="stat"><b>30+</b><span>years delivering projects in the UAE</span></div>
    <div class="stat"><b>AED 3B+</b><span>in developments led</span></div>
    <div class="stat"><b>106</b><span>floors, tallest residential tower delivered</span></div>
    <div class="stat"><b>970</b><span>villas supervised in a single community</span></div>
  </div>
</div>
<div class="wrap"><p class="note" style="margin:14px 0 0">Figures reflect our Projects Director's experience in previous roles with UAE developers and consultants.</p></div>

<section>
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Who we are</p>
      <h2>A single point of accountability for your development.</h2>
      <p class="lead">Vision Projects Management Consultancy is a Dubai-based firm, licensed in Meydan Free Zone, that manages building projects on behalf of developers, investors and property owners.</p>
      <p>We set up the governance, coordinate the designers, consultants and contractors, and keep cost, time and quality under control at every stage. You get one team that answers for the whole picture.</p>
      <ul class="ticks">
        <li>FIDIC-based tendering and contract administration</li>
        <li>Authority approvals across Dubai and Abu Dhabi</li>
        <li>ISO 9001:2015 quality governance</li>
        <li>Primavera P6 programme and cost control</li>
      </ul>
      <p style="margin-top:30px"><a class="btn dark" href="about.html">About Vision {ICON['arrow']}</a></p>
    </div>
    <div class="img" style="background-image:url('{img(P['team'],1200)}')" role="img" aria-label="Construction team on site"></div>
  </div>
</section>

<section class="paper">
  <div class="wrap">
    <div class="head">
      <div><p class="kicker">What we do</p><h2>Three services. One standard.</h2></div>
      <p>From the first feasibility study to the end of the defects liability period, our services can be appointed together or on their own.</p>
    </div>
    <div class="pillars">
      {''.join(f'''<a class="pillar reveal" href="services.html#{a}"><div class="ph" style="background-image:url('{img(p,900)}')"></div><div class="tx"><h3>{t}</h3><p>{d}</p><span class="more">Learn more</span></div></a>''' for a, p, t, d in pillars)}
    </div>
  </div>
</section>

<section class="navy">
  <div class="wrap">
    <div class="head">
      <div><p class="kicker">How we work</p><h2>Across the full project lifecycle.</h2></div>
      <p style="color:rgba(255,255,255,.7)">A structured, stage-by-stage approach aligned with FIDIC, RICS and PMI practice and UAE regulations.</p>
    </div>
    <div style="padding-top:24px">{steps()}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <div><p class="kicker">Why Vision</p><h2>Experience you can put on site tomorrow.</h2></div>
      <p>We are a new firm with a long track record. Our principal has delivered towers, hotels and villa communities for leading UAE developers.</p>
    </div>
    <div class="why reveal">
      {''.join(f'<div>{ICON[i]}<h4>{t}</h4><p>{d}</p></div>' for i, t, d in why)}
    </div>
  </div>
</section>

<section class="paper">
  <div class="wrap split rev">
    <div class="reveal">
      <p class="kicker">Projects we take on</p>
      <h2>Built for the projects that shape the UAE.</h2>
      <p class="lead">Our experience covers the building types that make up most UAE development, at every scale.</p>
      <ul class="ticks">
        <li>High-rise residential and mixed-use towers</li>
        <li>Villa and townhouse communities</li>
        <li>Hotels and hospitality buildings</li>
        <li>Commercial and office buildings</li>
        <li>Luxury residences and private villas</li>
      </ul>
    </div>
    <div class="img wide" style="background-image:url('{img(P['towers'],1200)}')" role="img" aria-label="High-rise buildings"></div>
  </div>
</section>
""" + band() + footer()


# ---------------------------------------------------------------- SERVICES
SERVICES = [
    {
        "id": "development", "code": "Licensed activity 7020.83", "photo": P["aerial"],
        "title": "Project Development Consultancy",
        "lead": "Before a project is built, it has to make sense. We help developers, investors and landowners test the idea, shape the strategy and build the business case, so capital goes into projects that work.",
        "items": [
            ("Feasibility studies", "Market, technical and financial feasibility, site constraints and utility availability."),
            ("Highest and best use", "Market research to define the right product, mix and positioning for the plot."),
            ("Financial modelling", "Development pro-forma, cash flow and return analysis (IRR) to support decisions."),
            ("Development strategy", "Phasing, procurement route and structuring options, including JV and escrow considerations."),
            ("Land &amp; title due diligence", "Review of plot, title, planning parameters and master developer requirements."),
            ("Off-plan &amp; registration support", "Coordination of DLD/RERA project registration and jointly owned property requirements."),
        ],
    },
    {
        "id": "pmc", "code": "Licensed activity 7020.13", "photo": P["frame"],
        "title": "Project Management Consultancy",
        "lead": "As your dedicated representative, we take a building project from brief to handover. We coordinate designers, consultants and contractors and enforce firm control of cost, time, quality and safety.",
        "items": [
            ("Project execution plan", "Governance, RACI, reporting and approval workflows from day one."),
            ("Design management", "Stage-gate design reviews, value engineering and buildability checks."),
            ("Authority approvals", "Tracking permits and NOCs with Municipality, Civil Defence, DEWA/ADDC and master developers."),
            ("Procurement &amp; tendering", "Prequalification, FIDIC tender packages, bid evaluation and contract award."),
            ("Construction management", "Programme, variations, payment certificates, claims and HSE oversight."),
            ("Handover &amp; close-out", "Testing and commissioning, completion certificates, DLP and final account."),
        ],
    },
    {
        "id": "quality", "code": "Licensed activity 7020.72", "photo": P["rebar"],
        "title": "Quality Assurance &amp; Quality Control",
        "lead": "Quality problems cost the most when they're found late. Our QA/QC team adds an independent layer of assurance over the contractor and supervision consultant, to prevent rework and protect the asset.",
        "items": [
            ("Quality management system", "Client project quality plan and contractor PQP approvals to ISO 9001:2015."),
            ("Inspection &amp; test plans", "Trade-by-trade ITPs with clear hold, witness and surveillance points."),
            ("Mock-ups &amp; benchmarks", "Sign-off of physical mock-ups as the binding standard for finishes and systems."),
            ("Site inspections", "Surveillance of critical work inspections, testing and material approvals."),
            ("Factory &amp; vendor audits", "Off-site audits of precast, facade, steel, MEP plant and joinery."),
            ("Snagging &amp; handover", "NCR and corrective-action tracking, digital snagging and zero-defect handover."),
        ],
    },
]

FAQ = [
    ("What does a project management consultant (PMC) do?",
     "A PMC acts as the client's representative across the whole project. We manage the designers, consultants and contractors, keep the programme and budget under control and make sure decisions are made on time. The supervision consultant inspects the works on site; we oversee the project as a whole on your behalf."),
    ("When should we appoint a PMC?",
     "As early as possible, ideally at feasibility or concept stage. Early decisions on design, procurement route and budget have the biggest effect on cost and programme. We can also step in on a project that is already under construction."),
    ("Do you work on villas as well as towers?",
     "Yes. Our experience covers high-rise towers, villa communities, hotels and commercial buildings. We also support individual owners building or renovating private villas."),
    ("Which emirates do you cover?",
     "We are based in Dubai and work across the UAE, including Abu Dhabi and the Northern Emirates."),
    ("How are your fees structured?",
     "It depends on the scope and stage of the project. After an initial meeting we prepare a clear proposal, usually as a percentage of construction value or a fixed monthly fee."),
]

def services():
    blocks = []
    for i, s in enumerate(SERVICES):
        cols = ''.join(f'<div><h4>{t}</h4><p>{d}</p></div>' for t, d in s["items"])
        blocks.append(f"""
<div class="svc" id="{s['id']}">
  <div class="wrap split{' rev' if i % 2 else ''}" style="align-items:start">
    <div class="reveal">
      <p class="code">{s['code']}</p>
      <h2>{s['title']}</h2>
      <p class="lead">{s['lead']}</p>
      <div class="cols">{cols}</div>
      <p style="margin-top:34px"><a class="btn dark" href="contact.html">Discuss this service {ICON['arrow']}</a></p>
    </div>
    <div class="img wide" style="background-image:url('{img(s['photo'],1200)}');position:sticky;top:120px" role="img" aria-label=""></div>
  </div>
</div>""")
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return head("Services | Vision Projects Management, Dubai",
                "Project development consultancy, project management consultancy (PMC) and QA/QC services for building projects in Dubai and across the UAE.",
                "services.html") + f"""
<section class="hero page" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['cranes'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">Our services</p>
    <h1>Project development, management and quality consultancy.</h1>
    <p class="lead">Three licensed services that cover the whole life of a building project. Appoint them together or one at a time.</p>
    <div class="cta">
      <a class="btn ghost" href="#development">Development</a>
      <a class="btn ghost" href="#pmc">Project management</a>
      <a class="btn ghost" href="#quality">QA/QC</a>
    </div>
  </div>
</section>
{''.join(blocks)}
<section class="navy">
  <div class="wrap">
    <div class="head">
      <div><p class="kicker">The lifecycle</p><h2>Six stages, one team.</h2></div>
      <p style="color:rgba(255,255,255,.7)">Each stage has defined deliverables and a clear sign-off, so you always know where the project stands.</p>
    </div>
    <div style="padding-top:24px">{steps()}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <p class="kicker">Questions</p>
    <h2>Frequently asked questions</h2>
    <div class="faq" style="margin-top:30px">{faq}</div>
  </div>
</section>
""" + band() + footer()


# ---------------------------------------------------------------- ABOUT
CAREER = [
    ("Senior Projects Director", "HRE Development, Dubai", "2024 – 2026", "Post-contract delivery of six residential towers, including Sky Hills and Astra Towers."),
    ("Projects Director", "ALTA Development, Dubai", "2022 – 2024", "Mr. C Downtown tower (70 floors) and Jumeirah Garden Home hospitality building."),
    ("Projects Director (Head of Section)", "ACE International Consulting Engineers, Dubai", "2018 – 2022", "Supervision of 970 precast and cast-in-situ villas at DAMAC Hills 2."),
    ("Head of Projects", "AZIZI Development, Dubai", "2017 – 2018", "Al Furjan residential buildings and Healthcare City buildings."),
    ("Projects Director", "GGICO Development, Dubai", "2015 – 2017", "Marina 106 tower and the Time Royal Hotel building."),
    ("Projects Director", "National Engineering Bureau, Dubai", "2009 – 2015", "Al Bateen JBR 54-storey residential tower and 25-storey Hilton hotel building."),
    ("Senior Projects Manager", "Dar Consult, Dubai", "2003 – 2008", "Three high-rise towers in JLT (34 to 39 floors) and Al Naser Palace residential complex."),
    ("Projects Manager", "Helal &amp; Partners, Abu Dhabi", "1994 – 2003", "Residential, institutional and villa projects in Abu Dhabi."),
]

TRACK = [
    ("Marina 106", "106-storey residential tower, Dubai Marina"),
    ("Mr. C Downtown", "Luxury residential tower, 70+ floors, Downtown Dubai"),
    ("DAMAC Hills 2", "970 precast and cast-in-situ villas"),
    ("Sky Hills Towers", "High-rise residential towers, Dubai"),
    ("JLT Towers", "Three high-rise towers of 34 to 39 floors"),
    ("Al Bateen, JBR", "54-storey mixed-use tower and Hilton hotel apartments"),
    ("Hayat Place Hotel", "4-star hotel building, 110 keys"),
    ("Al Massoud Tower", "Office building, Abu Dhabi"),
    ("Private villa compound", "10 compounded villas, Abu Dhabi"),
]

def about():
    career = ''.join(f'<div><em>{y}</em><b>{r} · {c}</b><p>{d}</p></div>' for r, c, y, d in CAREER)
    track = ''.join(f'<div class="reveal"><b>{t}</b><span>{d}</span></div>' for t, d in TRACK)
    return head("About | Vision Projects Management, Dubai",
                "Vision Projects Management Consultancy is a Dubai-based PMC firm founded by Eng. Moutaz Darra, a projects director with over 30 years of UAE construction experience.",
                "about.html") + f"""
<section class="hero page" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['marina'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">About Vision</p>
    <h1>A new firm built on decades of UAE delivery.</h1>
    <p class="lead">Vision Projects Management Consultancy was founded in Dubai in 2026 to give developers and owners senior, independent project leadership.</p>
  </div>
</section>

<section>
  <div class="wrap split">
    <div class="reveal">
      <p class="kicker">Our approach</p>
      <h2>Senior attention on every project.</h2>
      <p class="lead">Large consultancies often win the work with senior people and then hand it to junior teams. We do it differently: the principal who meets you leads your project.</p>
      <p>We start every engagement by understanding the client's objectives, budget and risk appetite, and build the project's governance around them. From there, we hold designers, consultants and contractors to what was agreed, and report to you plainly and regularly.</p>
      <ul class="ticks">
        <li>Independent, client-side advice</li>
        <li>Clear monthly reporting on programme, cost, risk and quality</li>
        <li>Aligned with FIDIC, RICS, PMI and ISO 9001:2015</li>
        <li>Licensed by Meydan Free Zone, Dubai</li>
      </ul>
    </div>
    <div class="img" style="background-image:url('{img(P['review'],1200)}')" role="img" aria-label="Team reviewing architectural drawings"></div>
  </div>
</section>

<section class="paper">
  <div class="wrap split" style="align-items:start">
    <div class="reveal">
      <p class="kicker">Leadership</p>
      <h2>Eng. Moutaz Darra</h2>
      <p style="font:600 17px Montserrat,sans-serif;color:var(--gold);margin-top:-6px">Founder &amp; Projects Director</p>
      <p class="lead">A civil engineer and project director with more than 30 years of experience delivering high-rise, hospitality, residential and mixed-use developments across Dubai and Abu Dhabi.</p>
      <p>Moutaz has led projects for some of the UAE's best-known developers and consultants, with expertise in FIDIC contract administration, design coordination, value engineering, authority approvals and leading multidisciplinary teams through the full project lifecycle.</p>
      <ul class="ticks">
        <li>MSc Civil Engineering &amp; Construction, Moscow State University of Civil Engineering</li>
        <li>Project Management Professional (PMP)</li>
        <li>Member of the Society of Engineers UAE since 1995</li>
        <li>Primavera P6 and Microsoft Project</li>
        <li>English and Arabic</li>
      </ul>
    </div>
    <div class="reveal">
      <h3 style="margin-bottom:26px">Career</h3>
      <div class="career">{career}</div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <div><p class="kicker">Track record</p><h2>Selected project experience</h2></div>
      <p>Projects delivered by our Projects Director while working with UAE developers and consultants, before founding Vision.</p>
    </div>
    <div class="track">{track}</div>
  </div>
</section>
""" + band() + footer()


# ---------------------------------------------------------------- CONTACT
def contact():
    return head("Contact | Vision Projects Management, Dubai",
                "Get in touch with Vision Projects Management Consultancy in Meydan, Dubai. Call, WhatsApp or email us to discuss your project.",
                "contact.html") + f"""
<section class="hero page" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['highrise'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Let's talk about your project.</h1>
    <p class="lead">Every enquiry goes directly to our Projects Director. We usually reply within one working day.</p>
  </div>
</section>

<section>
  <div class="wrap contact">
    <div class="cinfo">
      <h2>Get in touch</h2>
      <div>{ICON['phone']}<span><b>Phone</b><a href="tel:{PHONE_LINK}">{PHONE}</a></span></div>
      <div>{ICON['wa']}<span><b>WhatsApp</b><a href="{WA}" target="_blank" rel="noopener">Message us on WhatsApp</a></span></div>
      <div>{ICON['mail']}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
      <div>{ICON['pin']}<span><b>Office</b>{ADDRESS}</span></div>
      <iframe class="map" title="Map of Meydan Grandstand, Dubai" loading="lazy" src="https://maps.google.com/maps?q=Meydan%20Grandstand%2C%20Dubai&z=14&output=embed"></iframe>
    </div>
    <form name="contact" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="company-website">
      <input type="hidden" name="form-name" value="contact">
      <p class="hidden"><label>Leave this empty <input name="company-website"></label></p>
      <h3>Send us a message</h3>
      <div class="row">
        <label>Full name<input name="name" required autocomplete="name"></label>
        <label>Company<input name="company" autocomplete="organization"></label>
      </div>
      <div class="row">
        <label>Email<input type="email" name="email" required autocomplete="email"></label>
        <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
      </div>
      <label>Service of interest
        <select name="service">
          <option>Project Management Consultancy (PMC)</option>
          <option>Project Development Consultancy</option>
          <option>Quality Assurance &amp; Quality Control</option>
          <option>Not sure yet</option>
        </select>
      </label>
      <label>Tell us about your project<textarea name="message" required placeholder="Project type, location, stage and anything else we should know"></textarea></label>
      <button class="btn" type="submit">Send message {ICON['arrow']}</button>
    </form>
  </div>
</section>
""" + footer()


def thanks():
    return head("Thank you | Vision Projects Management", "Thank you for contacting Vision Projects Management.", "thank-you.html") + f"""
<section class="hero page" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['skyline'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">Message received</p>
    <h1>Thank you. We'll be in touch shortly.</h1>
    <p class="lead">Your message has reached our Projects Director. For anything urgent, call or WhatsApp us on {PHONE}.</p>
    <div class="cta"><a class="btn" href="index.html">Back to home</a></div>
  </div>
</section>
""" + footer()


def notfound():
    return head("Page not found | Vision Projects Management", "Page not found.", "404.html") + f"""
<section class="hero page" style="padding:0">
  <div class="bg" style="background-image:url('{img(P['crane'],2000)}')"></div>
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>This page is still under construction.</h1>
    <p class="lead">The page you were looking for doesn't exist. Head back to the home page or get in touch.</p>
    <div class="cta"><a class="btn" href="index.html">Back to home</a><a class="btn ghost" href="contact.html">Contact us</a></div>
  </div>
</section>
""" + footer()


PAGES = {"index.html": home, "services.html": services, "about.html": about,
         "contact.html": contact, "thank-you.html": thanks, "404.html": notfound}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        urls = ''.join(f"<url><loc>{DOMAIN}/{'' if p=='index.html' else p}</loc></url>" for p in ["index.html", "services.html", "about.html", "contact.html"])
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    print("built", sorted(os.listdir(OUT)))
