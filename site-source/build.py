#!/usr/bin/env python3
"""Builds the JaxApps website. Edit the text here, then run: python3 site-source/build.py
Every page is written to the site folder as plain HTML, so there is nothing to install.
The look is in site/style.css, the tile carousel in site/app.js and the drawings in site-source/art.py."""
import html, pathlib
from art import tile, shot
HERE = pathlib.Path(__file__).parent.parent / "site"
EMAIL = 'jaxtraxhouston@gmail.com'
SERVIT = 'https://servit-app.netlify.app'

# status: what is true today. Keep it honest: Live, Beta, In testing, Prototype.
APPS = [
 dict(id='servit', name='ServIt', group='Production', status='Live', a='#ffdc66', b='#eba40a', ink='#1c1405', img='servit-home.jpg', alt='ServIt home screen with the next service and open volunteer spots',
  line='Plan the service, fill the volunteer spots, sell the tickets and check people in.',
  short='One place for everything a church or ministry does before the doors open.',
  cta=('Open ServIt', SERVIT),
  feats=[('Services', 'Build the order of service with songs, slides and timings, then present the slides from the same screen.'),
         ('Volunteers', 'Teams, open spots and sign-ups. People see where they are needed and take a spot themselves.'),
         ('Events and tickets', 'Free or paid tickets with QR codes. Card payments go through Stripe to the organization’s own account.'),
         ('Check-in', 'Turn any phone into a check-in station by code or by name.'),
         ('Calls, chat and notes', 'Group voice calls, team chat, direct messages and meeting notes with action items.'),
         ('Private by design', 'Phone numbers, emails and requests are encrypted on the device before they are saved.')],
  shots=[('servit-plan.jpg', 'Order of service'), ('servit-ticket.jpg', 'A ticket on a phone')],
  extra=f'''<h2>Texts, only with permission</h2><p>Organizations can text people who tick a box when they register or volunteer. The box starts empty, and anyone can stop at any time.</p>
<p><a href="{SERVIT}/how-we-text.html">How people sign up for texts</a></p>
<h2>Who uses it</h2><p>I use ServIt to run the Kingdom Creatives conference and its worship nights in Houston. Other churches and ministries can create their own organization.</p>
<p><a href="{SERVIT}/terms.html">Terms of Service</a> · <a href="{SERVIT}/privacy.html">Privacy Policy</a></p>'''),
 dict(id='lumicue', name='LumiCue', group='Production', status='Beta', a='#1f7fd0', b='#06182f', ink='#ffffff', img='lumicue-lights.jpg', alt='LumiCue lighting view with a stage plan and lights on two trusses',
  line='Run slides, lights and cameras from one screen.',
  short='When a slide goes live, its lighting look goes with it.',
  cta=('Ask to join the beta', f'mailto:{EMAIL}?subject=LumiCue%20beta'),
  feats=[('Slides', 'Songs, sermon points and a stage display, with presenter notes, timers and transitions.'),
         ('Lights', 'Control up to 512 DMX channels. Lay out your stage, save looks and tie each one to a slide.'),
         ('MIDI', 'Trigger slides and cues from a MIDI controller or a keyboard.'),
         ('Remotes', 'Change slides, cameras and lights from an iPad, with an Android phone app in the beta.'),
         ('Question slides', 'Put a question on screen and let people answer from their phones.'),
         ('Easy to start', 'A short tour walks new volunteers through it the first time it opens.')],
  shots=[('lumicue-slides.jpg', 'Each slide can fire its own lighting look')],
  extra='<h2>Where it stands</h2><p>LumiCue 0.16 is in beta. Test it with your own lights before you count on it for a service.</p>'),
 dict(id='bandcamz', name='BandCamz', group='Creativity', status='Beta', a='#dd2e86', b='#8a0a4e', ink='#ffffff', img='bandcamz-camera.jpg', alt='BandCamz recording a band, with the wide and vertical frames marked and a sound meter',
  line='Film the band from every phone at once.',
  short='Each phone records wide and vertical together, and everyone in the band gets every angle.',
  cta=('Open BandCamz', 'https://bandcamz.netlify.app'),
  feats=[('Wide and vertical together', 'One take gives you a 16:9 video and a 9:16 video, so you don’t have to choose while you play.'),
         ('Everyone starts together', 'When one person presses record, every phone in the band starts.'),
         ('The hub', 'See every camera on one screen, start and stop them all, and get a warning if one drops out.'),
         ('Sound that holds up', 'A clip meter, a limiter, a five-band EQ and loudness set for social media.'),
         ('One sound for every angle', 'Put one person’s sound on another phone’s video, lined up for you.'),
         ('Uploads while you record', 'Takes go to the cloud as you film, and everyone in the band can download them.')],
  shots=[('bandcamz-hub.jpg', 'The hub, with every camera recording')], extra='<h2>Where it stands</h2><p>BandCamz is in beta. It runs in the browser: open it on a phone, then add it to the Home Screen.</p>'),
 dict(id='prompt-mixer', name='Prompt mixer', group='Creativity', status='Prototype', a='#ff9a80', b='#ff5140', ink='#240b07', img='mixer.jpg', alt='Prompt mixer after typing the piano sounds muddy, with the EQ change listed',
  line='Say what sounds wrong. The EQ makes the change and tells you what it did.',
  short='Type “the piano sounds muddy” and see the fix, with undo.',
  cta=('Ask about Prompt mixer', f'mailto:{EMAIL}?subject=Prompt%20mixer'),
  feats=[('Plain words', 'Describe the problem the way you would say it out loud.'),
         ('You see every change', 'Each move is listed with the frequency and amount, and can be undone.'),
         ('Real mixer controls', 'Faders, mute, solo, meters and an EQ curve you can drag yourself.'),
         ('Your own tracks', 'Try it on the demo band or load your own recordings.')],
  shots=[], extra='<h2>Where it stands</h2><p>This is a working prototype, not a finished product. It runs in the browser and does not control a live sound console.</p>'),
 dict(id='slideact', name='SlideAct', group='Creativity', status='In testing', a='#6d5cff', b='#3426c4', ink='#ffffff', img='slideact.jpg', alt='SlideAct screen where students type a class code to join', tall=True,
  line='Turn a slide deck into a lesson students answer.',
  short='Students join with a code. The teacher sees who got it before the bell.',
  cta=('Ask about SlideAct', f'mailto:{EMAIL}?subject=SlideAct'),
  feats=[('Works with your slides', 'Bring in a Google Slides deck and teach from it.'),
         ('Quizzes and exit tickets', 'Attach questions to the slide where they belong.'),
         ('Teacher view', 'Follow answers as they come in, with your class roster.'),
         ('Student dashboard', 'Grades, mastery level and assigned work in one place.')],
  shots=[], extra='<h2>Where it stands</h2><p>SlideAct is being tested in the classroom and is not open for sign-ups yet.</p>'),
]
TOOLS = [('wheel.jpg', 'Student picker wheel', 'Spins to choose who answers next, and can skip students who already went.'),
         ('timer.jpg', 'Class period timer', 'Counts down each activity and the whole period, with a minute more or less when you need it.')]

TOOLBOX = dict(id='tools', name='Classroom tools', group='Creativity', a='#5ff0b5', b='#12b08a', ink='#04231c', img='wheel.jpg', alt='Student picker wheel with a class roster beside it')
ICON = "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M18 4H50Q62 4 60 17L56 49Q54 60 43 60H16Q4 60 4 48V18Q4 4 18 4Z' fill='%23131316'/%3E%3Cpath d='M40 16v21a11 11 0 0 1-22 0' fill='none' stroke='%23ffc93d' stroke-width='9' stroke-linecap='round'/%3E%3C/svg%3E\">"
LOGO = '<a class="logo" href="index.html"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M18 4H50Q62 4 60 17L56 49Q54 60 43 60H16Q4 60 4 48V18Q4 4 18 4Z" fill="#131316"/><path d="M40 16v21a11 11 0 0 1-22 0" fill="none" stroke="#ffc93d" stroke-width="9" stroke-linecap="round"/></svg>JaxApps</a>'

def nav(here=''): return f'<nav aria-label="Main">{LOGO}<div class="links">' + ''.join(f'<a href="{a["id"]}.html"{" aria-current=page" if a["id"] == here else ""}>{a["name"]}</a>' for a in APPS) + '</div><a class="contact" href="index.html#contact">Contact</a></nav>'
FOOT = f'<footer><p>© 2026 JaxApps. Made in Houston, Texas.</p><p><a href="privacy.html">Privacy</a><a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>'
def page(title, desc, body, script='', a=APPS[0]): return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
{ICON}
<link rel="preload" href="fonts/redhat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"></head><body style="--tint:color-mix(in oklab,{a["a"]} 50%,white)">
{body}
{FOOT}{script}
</body></html>
"""
def tint(a): return f'--a:{a["a"]};--b:{a["b"]};--i:{a["ink"]}'
def mark(a): return f'<span class="mark {a["id"]}">{a["name"]}</span>'

# The console at the top of the home page: the tiles, and the details of the one in the middle.
START = 0
# Six tiles, five on show. Creativity runs backwards so that BandCamz sits right beside ServIt.
CONSOLE = [a for a in APPS if a['group'] == 'Production'] + [TOOLBOX] + [a for a in APPS if a['group'] == 'Creativity'][::-1]
def card(k, a):
    off = (k - START + 2) % len(CONSOLE) - 2
    href = '#tools' if a is TOOLBOX else a['id'] + '.html'
    return f'<a class="card" href="{href}" data-id="{a["id"]}" data-group="{a["group"]}" data-off="{off}" style="{tint(a)}"{" aria-current=true" if off == 0 else ""}>{tile(a["id"], a["a"], a["b"])}<span class="on">{mark(a)}<span class="chip">{a.get("status", "Two tools")}</span></span></a>'
def info(k, a):
    if a is TOOLBOX:
        text, go = ' and a '.join(n.lower() for _, n, _ in TOOLS), '<a class="b" href="#tools">See the tools</a>'
        head, body, small = a['name'], f'A {text}.', 'Small things for the classroom screen.'
    else:
        head, body, small = a['name'], a['line'], a['short']
        go = f'<a class="b" href="{a["id"]}.html">See {a["name"]}</a>' + (f'<a class="l" href="{a["cta"][1]}">{a["cta"][0]}</a>' if a['cta'][1].startswith('http') else '')
    st = f'<span class="chip">{a["status"]}</span>' if 'status' in a else ''
    return f'<div class="info{" show" if k == START else ""}"><div><h2>{head}{st}</h2><p>{body}</p><p class="s">{small}</p><div class="go">{go}</div></div>{shot(a["id"], "img/" + a["img"], a["alt"])}</div>'

def panel(a): return f"""<section class="panel{' tall' if a.get('tall') else ''}" id="{a['id']}" style="{tint(a)}"><div><span class="chip">{a['status']}</span><h3>{mark(a)}</h3><p>{a['line']}</p><p class="s">{a['short']}</p><a class="b" href="{a['id']}.html">See {a['name']}</a></div><img src="img/{a['img']}" alt="{a['alt']}" loading="lazy"></section>"""

production, creativity = [a for a in APPS if a['group'] == 'Production'], [a for a in APPS if a['group'] == 'Creativity']
index = f"""<header class="console">{nav()}
<div class="head"><h1>Apps for production and creativity</h1><div class="tabs"><button type="button" data-group="Production" data-go="servit" aria-pressed="true">Production</button><button type="button" data-group="Creativity" data-go="bandcamz" aria-pressed="false">Creativity</button></div></div>
<div class="stage" role="group" aria-label="Choose an app">{''.join(card(k, a) for k, a in enumerate(CONSOLE))}
<button type="button" class="arrow prev" aria-label="Previous app"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="arrow next" aria-label="Next app"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
<div class="infos" aria-live="polite">{''.join(info(k, a) for k, a in enumerate(CONSOLE))}</div></header>
<main><p class="lead">JaxApps makes software for the people running the service, the band and the classroom.</p>
<div class="day" id="production"><h2>Production</h2><p>Planning, slides and lights for churches and ministries.</p></div>
<div class="grid">{''.join(map(panel, production))}</div>
<div class="day" id="creativity"><h2>Creativity</h2><p>Band videos, sound mixing, lessons and small classroom tools, built by a teacher who uses them.</p></div>
<div class="grid">{''.join(map(panel, creativity))}</div>
<section id="tools" style="{tint(TOOLBOX)}"><h2>Small classroom tools</h2><ul>{''.join(f'<li><img src="img/{i}" alt="{n}" loading="lazy"><h3>{n}</h3><p>{t}</p></li>' for i, n, t in TOOLS)}</ul></section>
<section class="who" id="contact"><div><h2>Who makes these</h2><p>I’m Jamaal Walker. I teach science in Houston and help run services at church, and I kept needing tools that didn’t exist or cost too much. So I started building them.</p><p>Everything here is marked with where it really stands: live, in beta, in testing or a prototype.</p></div>
<div><h2>Get in touch</h2><p>Questions, bugs, ideas, or a church or classroom that wants to try something:</p><p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div></section></main>"""
out = {'index.html': page('JaxApps', 'Software for churches, bands and classrooms: ServIt, LumiCue, BandCamz, Prompt mixer and SlideAct, made in Houston.', index, '<script src="app.js"></script>')}
for a in APPS:
    shots = ''.join(f'<figure{" class=ph" if "ticket" in i else ""}><img src="img/{i}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for i, c in a['shots'])
    out[a['id'] + '.html'] = page(f"{a['name']} | JaxApps", a['line'], f"""<header class="console app" style="{tint(a)}">{nav(a['id'])}<div class="hero"><div class="card" data-off="0">{tile(a['id'], a['a'], a['b'])}</div><div><span class="chip">{a['status']}</span><h1>{mark(a)}</h1><p>{a['line']}</p><p class="s">{a['short']}</p><a class="b" href="{a['cta'][1]}">{a['cta'][0]}</a></div></div></header>
<main style="{tint(a)}"><div class="screen{' tall' if a.get('tall') else ''}"><img src="img/{a['img']}" alt="{a['alt']}"></div>
<section class="f"><h2>What it does</h2><dl>{''.join(f'<div><dt>{h}</dt><dd>{t}</dd></div>' for h, t in a['feats'])}</dl></section>
{f'<div class="sh">{shots}</div>' if shots else ''}
<section class="x">{a['extra']}<h2>Help and questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></section></main>""", a=a)
out['privacy.html'] = page('Privacy | JaxApps', 'What this website collects, and where to find each app’s privacy policy.', f'''<header class="console">{nav()}</header><main class="doc"><h1>Privacy</h1><p style="margin-top:12px">Effective December 22, 2026</p>
<h2>This website</h2><p>This site has no accounts, forms, ads or tracking cookies. It is hosted by Netlify, which keeps basic visit records such as IP addresses to run and protect the site. If you email us, we use your message and address to reply.</p>
<h2>The apps</h2><p>ServIt has its own <a href="{SERVIT}/privacy.html">Privacy Policy</a> and <a href="{SERVIT}/terms.html">Terms of Service</a>. Apps still in beta, testing or prototype will have their own policy here before they open to everyone.</p>
<h2>Questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></main>''')
for n, t in out.items(): (HERE / n).write_text(t)
print('built', ', '.join(out))
