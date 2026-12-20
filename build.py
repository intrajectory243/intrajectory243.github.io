#!/usr/bin/env python3
"""Generate the static site. Run python3 build.py from the repository root."""
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent
BASE = 'https://intrajectory.ir'
SECTIONS = [
    ('engineering', 'Engineering', 'cpu', 'Professional work and expertise'),
    ('projects', 'Projects & Experiments', 'flask', 'Things built, tested and explored'),
    ('mathematics', 'Mathematics', 'sigma', 'A personal notebook of abstractions'),
    ('physics', 'Physics', 'atom', 'Models of the physical world'),
    ('astronomy', 'Astronomy', 'telescope', 'The sky, stars and their motion'),
    ('philosophy', 'Philosophy', 'book', 'Questions about existence and society'),
    ('interests', 'Interests', 'knight', 'Chess, stories, films and games'),
    ('about', 'About', 'person', 'Presence, profiles and contact'),
]
ICONS = {
    'home':'<path d="m3 10 9-7 9 7v10H3zM9 20v-6h6v6"/>',
    'cpu':'<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3m6-3v3M9 19v3m6-3v3M2 9h3m-3 6h3m14-6h3m-3 6h3"/>',
    'flask':'<path d="M9 3h6m-5 0v7L4 19a1.5 1.5 0 0 0 1.3 2h13.4a1.5 1.5 0 0 0 1.3-2l-6-9V3M7 15h10"/>',
    'sigma':'<path d="M19 4H5l8 8-8 8h14"/>',
    'atom':'<ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
    'telescope':'<path d="m3 11 14-8 4 7-14 8zM14 5l4 7M11 16v2m0 0-5 4m5-4 5 4"/>',
    'book':'<path d="M12 5c-3-2-7-2-10-1v15c3-1 7-1 10 1 3-2 7-2 10-1V4c-3-1-7-1-10 1zM12 5v15"/>',
    'knight':'<path d="m8 3 2 3 3-3v3c4 1 6 4 5 8l-1 3H7l1-3 4-4-5 2-3-2 4-5zM6 17h12l2 4H4z"/><circle cx="10" cy="8" r=".6" fill="currentColor"/>',
    'person':'<circle cx="12" cy="8" r="4"/><path d="M4 21v-2a8 8 0 0 1 16 0v2"/>',
    'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
    'arrow':'<path d="M5 12h14m-6-6 6 6-6 6"/>',
    'external':'<path d="M7 17 17 7M7 7h10v10"/>',
    'folder':'<path d="M3 5h7l2 3h9v12H3z"/>',
    'film':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16m10-16v16M3 9h4m-4 6h4m10-6h4m-4 6h4"/>',
    'game':'<path d="M7 7h10a4 4 0 0 1 4 3l1 5a3 3 0 0 1-5 3l-3-3h-4l-3 3a3 3 0 0 1-5-3l1-5a4 4 0 0 1 4-3zM7 10v5m-2.5-2.5h5m5.5-.5h.01m3 2h.01"/>',
    'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
}
def icon(name):
    return '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+ICONS[name]+'</svg>'

def nav(active):
    items = [('','Home','home','')]+SECTIONS
    links = []
    for slug, name, symbol, _ in items:
        href = '/' + (slug + '/' if slug else '')
        cls = 'side-link active' if slug == active else 'side-link'
        current = 'aria-current="page"' if slug == active else ''
        links.append(f'<a href="{href}" class="{cls}" {current} title="{e(name)}" aria-label="{e(name)}">{icon(symbol)}<span>{e(name)}</span></a>')
    return ''.join(links)

def shell(path,title,description,body,section=None,extra_scripts='',notfound=False):
    route = '/' + (path.strip('/')+'/' if path and not notfound else '404.html' if notfound else '')
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0D0D0D">
<title>{e(title)} — Intrajectory</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{BASE}{route}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)} — Intrajectory">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{BASE}{route}">
<meta property="og:image" content="{BASE}/avatar.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
</head>'''
    footer = '<footer class="footer"><a href="/">intrajectory.ir</a><a href="/about/">Contact &amp; profiles</a></footer>'
    if section is None:
        main = f'<body class="home"><a class="skip" href="#main">Skip to content</a><main id="main" class="home-main">{body}{footer}</main>'
    else:
        main = f'''<body class="internal"><a class="skip" href="#main">Skip to content</a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="sidebar" aria-label="Open navigation">{icon('menu')}<span>Menu</span></button>
<aside id="sidebar" class="sidebar"><button class="rail-toggle" type="button" aria-label="Expand navigation" aria-expanded="false" aria-controls="section-nav">{icon('menu')}<span>Navigation</span></button><nav id="section-nav" aria-label="Site navigation">{nav(section)}</nav></aside>
<button class="nav-scrim" aria-label="Close navigation" tabindex="-1" hidden></button>
<div class="page-frame"><main id="main" class="content">{body}{footer}</main></div>
<script src="/navigation.js" defer></script>'''
    return head+'\n'+main+'\n'+extra_scripts+'\n</body>\n</html>\n'

def header(title,desc='',crumb=None):
    return f'<header class="page-header">{f"<a class=back href={crumb[0]}>{e(crumb[1])}</a>" if crumb else ""}<h1>{e(title)}</h1>{f"<p class=lede>{e(desc)}</p>" if desc else ""}</header>'

def write(path,content):
    target=ROOT/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(content,encoding='utf-8')

def page(path,title,description,body,section=None):
    write(path+'/index.html' if path else 'index.html',shell(path,title,description,body,section))

home_nav=''.join(f'<a class="portal" href="/{slug}/">{icon(symbol)}<span><strong>{e(name)}</strong><small>{e(desc)}</small></span>{icon("arrow")}</a>' for slug,name,symbol,desc in SECTIONS)
home=f'''<section class="hero" aria-label="Introduction">
<div class="identity"><img class="avatar" src="/avatar.jpg" alt="Danial Keshavarzi" width="112" height="112">
<h1 id="handle" class="wordmark"><span class="pfx-in">in</span><span class="pfx-tra">tra</span>jectory</h1>
<p class="real-name">Danial Keshavarzi</p><p class="manifesto">Putting meaning into a meaningless world.</p>
<p class="intro">I build embedded systems, study mathematics and the physical universe, and enjoy exploring questions wherever they lead.</p></div>
<figure class="orbital-figure">
<button id="orbit" class="orbit" type="button" aria-pressed="false" aria-label="Switch orbital reference frame"><canvas id="orbit-canvas" width="400" height="400">Orbital simulation: a moving observer on a Keplerian orbit.</canvas><span class="frame-label" id="frame-label">Outside view</span></button>
<figcaption>Click or tap to change the reference frame.</figcaption>
</figure></section>
<nav class="portal-grid" aria-label="Explore the site">{home_nav}</nav>'''
write('index.html',shell('','Danial Keshavarzi','Personal website of Danial Keshavarzi: engineering, mathematics, physics, astronomy and other interests.',home,extra_scripts='<script src="/orbit.js" defer></script>'))

def block(title,html): return f'<section class="section"><h2>{e(title)}</h2>{html}</section>'
def chips(items): return '<ul class="chips">'+''.join(f'<li>{e(x)}</li>' for x in items)+'</ul>'
expertise = [
 ('Core languages & platforms',['C / C++','STM32 (F / G / H)','ESP32 / ESP-IDF','AVR','FreeRTOS','Bare metal','ARM Assembly']),
 ('Communications',['CAN / CANopen','CANopenNode','SPI','I²C','UART / RS-485','USB CDC','BLE','MQTT','Modbus']),
 ('Firmware engineering',['Bootloaders & OTA','DMA & interrupts','Watchdogs','Logging & tracing','Memory optimisation','Fault handling','Calibration & configuration']),
 ('Tools & additional languages',['GDB / OpenOCD','SWD / JTAG','Logic analyser','Oscilloscope','CMake / Make','Git','Python','JavaScript','Bash','PHP']),
]
experience=[
 ('2025 – present','Embedded systems developer · Lian Battery','Distributed battery management systems, CANopen communication, master firmware, bootloaders, firmware updates, logging, calibration and performance optimisation.'),
 ('2025 – 2026','Mentor · Fanap Campus','Mentoring in a 70-hour embedded systems bootcamp covering C/C++, ESP32, communication protocols, hardware and IoT; hands-on debugging and project guidance.'),
 ('2023 – 2024','Embedded developer · Diveline','Wireless audio-reactive WS2813 lighting, precise signal timing, BLE control and animation memory optimisation.'),
 ('2017 – 2020','Independent embedded development','Prototyping and practical embedded systems projects, including distributed sensor networks and industrial applications.'),
 ('2016 – 2019','Undergraduate studies · Shahrood University of Technology','Electronics engineering studies; programming and microcontroller teaching activities.'),
]
eng = header('Engineering','Embedded systems engineering, with a focus on reliable firmware and distributed communication.')
eng += '<p class="large-note">I write firmware for things that are not allowed to fail.</p><p>My work centres on real-time behaviour, hardware–software integration, and diagnosing systems under actual operating conditions.</p>'
eng += block('Technical expertise','<div class="expertise-grid">'+''.join(f'<div><h3>{e(n)}</h3>{chips(items)}</div>' for n,items in expertise)+'</div>')
eng += block('Experience','<ol class="timeline">'+''.join(f'<li><time>{e(d)}</time><div><h3>{e(t)}</h3><p>{e(desc)}</p></div></li>' for d,t,desc in experience)+'</ol>')
eng += block('Work & contributions','<p>Selected engineering work, including firmware for battery management systems, distributed sensor systems and lighting applications, is documented in <a href="/projects/">Projects &amp; Experiments</a>.</p><p><a href="https://github.com/intrajectory243">GitHub profile '+icon('external')+'</a></p>')
eng += block('Professional services','<ul class="plain-list"><li>Embedded firmware development and integration</li><li>Technical consultancy and troubleshooting</li><li>Technical mentoring</li></ul><p><a href="/about/">Contact me '+icon('arrow')+'</a></p><button class="action print-trigger" onclick="window.print()" type="button">Print / save professional profile</button>')
page('engineering','Engineering','Professional experience and expertise in embedded systems and firmware.',eng,'engineering')

PROJECTS=[
 ('bms-master-fw','BMS master firmware','Professional work','C · STM32 · CANopen','Master controller firmware for a multi-node battery management system: node discovery, logging, calibration and configuration.'),
 ('canopen-port','CANopen port & firmware updates','Professional work','C · STM32 · ESP32 · CANopenNode','CANopenNode adaptation for STM32 and ESP32, alongside bootloader and firmware update paths for master and slave units.'),
 ('audio-reactive-leds','Audio-reactive lighting','Archived work','C · WS2813 · BLE','Wireless audio-reactive LED lighting with precise timing, audio synchronisation and memory-conscious animation rendering.'),
 ('halves','Halves','Personal project','Web application','Shared-expense tracker for splitting costs between people.'),
 ('silo-chiller-alarm','Industrial chiller alarm','Prototype','ATmega32 · SIM800 · SMS','GSM-based industrial alarm prototype with SMS alerts and configurable recipients.'),
 ('photon','Photon','Collaborative prototype','AVR · nRF24L01+ · BLE','Wireless sports-sensor system with an ATmega32 master, ATmega8 nodes, custom wireless drivers, IR and piezo sensing and RGB feedback.'),
 ('intrasoil','IntraSoil','Prototype','C · Sensors · Automation','Soil temperature, pH, moisture and electrical conductivity monitoring with automatic spraying.'),
]
def project_row(p):
    slug,title,kind,tech,desc=p
    return f'<a class="index-row" href="/projects/{slug}/"><div><small class="category">{e(kind)}</small><h2>{e(title)}</h2><p>{e(desc)}</p><small>{e(tech)}</small></div>{icon("arrow")}</a>'
page('projects','Projects & Experiments','An index of technical creations, prototypes and investigations.',header('Projects & Experiments','A growing archive of things built and investigated.')+'<div class="index-list">'+''.join(project_row(p) for p in PROJECTS)+'</div>','projects')
for slug,title,kind,tech,desc in PROJECTS:
    body=header(title,desc,('/projects/','← Projects & Experiments'))+f'<dl class="facts"><dt>Type</dt><dd>{e(kind)}</dd><dt>Technologies</dt><dd>{e(tech)}</dd></dl>'
    if slug=='halves': body+='<p><a class="action" href="https://halves.ir">Visit Halves '+icon('external')+'</a></p>'
    if slug=='photon': body+='<p>A collaborative development project, not a solo creation.</p>'
    page('projects/'+slug,title,desc,body,'projects')

NOTEBOOKS={
 'mathematics':('Mathematics','Personal notebook for mathematical questions, derivations and explorations.', [('Analysis',['Sequences and series','Differential equations']),('Algebra',['Linear algebra','Abstract algebra']),('Geometry',['Euclidean geometry','Spherical geometry']),('Probability & statistics',[])]),
 'physics':('Physics','Personal notebook for physical models and phenomena.', [('Classical mechanics',['Kinematics','Dynamics']),('Electromagnetism',[]),('Thermodynamics',[]),('Quantum physics',[]),('Relativity',[])]),
 'astronomy':('Astronomy','Personal notebook for studying the sky and the physical universe.', [('Spherical astronomy',['Celestial coordinate systems','Astronomical geometry']),('Celestial mechanics',['Keplerian orbits','Reference frames']),('Astrophysics',['Stellar structure and evolution']),('Cosmology',[]),('Observational astronomy',[]),('Data analysis',[])])
}
def notebook_tree(branches):
    return '<div class="notebook-tree">'+''.join(f'<details class="topic"><summary>{icon("folder")}<span>{e(name)}</span></summary><div class="topic-body">'+(''.join(f'<details class="topic nested"><summary><span>{e(sub)}</span></summary><p class="empty-note">No published notes yet.</p></details>' for sub in subs) if subs else '<p class="empty-note">No published notes yet.</p>')+'</div></details>' for name,subs in branches)+'</div>'
# Subjects are directory scaffolding, not claims of published notes.
for slug,(title,desc,branches) in NOTEBOOKS.items():
    page(slug,title,desc,header(title,desc)+notebook_tree(branches),slug)
page('philosophy','Philosophy','A space for philosophical reflection.',header('Philosophy')+'<p class="empty-note">No entries published yet.</p>','philosophy')

INTERESTS=[
 ('chess','Chess','knight','Games, puzzles, openings and analysis.'),
 ('literature','Literature','book','Novels, plots and reading experiences.'),
 ('cinema','Cinema','film','Films and storytelling.'),
 ('gaming','Gaming','game','Games and fictional universes.'),
]
page('interests','Interests','Chess, literature, cinema and gaming.',header('Interests')+'<div class="interest-grid">'+''.join(f'<a class="interest-card" href="/interests/{slug}/">{icon(symbol)}<h2>{e(name)}</h2><p>{e(desc)}</p>{icon("arrow")}</a>' for slug,name,symbol,desc in INTERESTS)+'</div>','interests')
for slug,title,symbol,desc in INTERESTS:
    more='<p class="empty-note">No entries published yet.</p>'
    if slug=='gaming': more='<h2>Fictional worlds &amp; franchises</h2>'+chips(['Star Wars','Harry Potter','Halo','World of Warcraft'])
    page('interests/'+slug,title,desc,header(title,desc,('/interests/','← Interests'))+more,'interests')

about=header('About')+'''<div class="about-id"><img class="avatar" src="/avatar.jpg" width="112" height="112" alt="Danial Keshavarzi"><div><h2>Danial Keshavarzi</h2><p class="secondary">intrajectory</p></div></div>'''
about+=block('Current presence','<dl class="facts"><dt>Location</dt><dd>Tehran, Iran</dd><dt>Work</dt><dd>Embedded systems development and consultancy</dd></dl>')
about+=block('Contact','<a class="profile-link" href="mailto:danial.mathematics@gmail.com">'+icon('mail')+'<span>danial.mathematics@gmail.com</span></a>')
about+=block('Profiles',''.join(f'<a class="profile-link" href="{url}"><span>{e(label)}</span>{icon("external")}</a>' for label,url in [('GitHub','https://github.com/intrajectory243'),('LinkedIn','https://www.linkedin.com/in/intrajectory')]))
page('about','About','Contact and public profiles for Danial Keshavarzi.',about,'about')

write('404.html',shell('404','Page not found','This page could not be found.',header('Page not found')+'<p>The page may have moved. <a href="/">Return home.</a></p>','404',notfound=True))
routes=['/']+['/'+slug+'/' for slug,*_ in SECTIONS]+['/projects/'+p[0]+'/' for p in PROJECTS]+['/interests/'+p[0]+'/' for p in INTERESTS]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{r}</loc></url>\n' for r in routes)+'</urlset>\n')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
