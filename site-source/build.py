#!/usr/bin/env python3
"""Builds the JaxApps website. Edit the text here, then run: python3 site-source/build.py
Every page is written to the site folder as plain HTML, so there is nothing to install.
The look is in site/style.css and the sliding panels in site/app.js. The 3D objects (site/img/3d-*.webp)
are rendered from site-source/objects."""
import html, pathlib
HERE = pathlib.Path(__file__).parent.parent / "site"
EMAIL = 'jaxtraxhouston@gmail.com'
SERVIT = 'https://servit-app.netlify.app'

# status: what is true today. Keep it honest: Live, Beta, In testing, Prototype.
APPS = [
 dict(id='servit', name='ServIt', group='Production', status='Live', bg='#17150f', acc='#ffc42e', img='servit-home.jpg', alt='ServIt home screen with the next service and open volunteer spots',
  line='Plan the service, fill the volunteer spots, sell the tickets and check people in.',
  short='One place for everything a church or ministry does before the doors open.',
  cta=('Open ServIt', SERVIT),
  icons=['list', 'people', 'ticket'],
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
 dict(id='lumicue', name='LumiCue', group='Production', status='Beta', bg='#1667c4', acc='#7fe0ff', img='lumicue-lights.jpg', alt='LumiCue lighting view with a stage plan and lights on two trusses',
  line='Run slides, lights and cameras from one screen.',
  short='When a slide goes live, its lighting look goes with it.',
  cta=('Ask to join the beta', f'mailto:{EMAIL}?subject=LumiCue%20beta'),
  icons=['slides', 'light', 'keys'],
  feats=[('Slides', 'Songs, sermon points and a stage display, with presenter notes, timers and transitions.'),
         ('Lights', 'Control up to 512 DMX channels. Lay out your stage, save looks and tie each one to a slide.'),
         ('MIDI', 'Trigger slides and cues from a MIDI controller or a keyboard.'),
         ('Remotes', 'Change slides, cameras and lights from an iPad, with an Android phone app in the beta.'),
         ('Question slides', 'Put a question on screen and let people answer from their phones.'),
         ('Easy to start', 'A short tour walks new volunteers through it the first time it opens.')],
  shots=[('lumicue-slides.jpg', 'Each slide can fire its own lighting look')],
  extra='<h2>Where it stands</h2><p>LumiCue 0.16 is in beta. Test it with your own lights before you count on it for a service.</p>'),
 dict(id='bandcamz', name='BandCamz', group='Creativity', status='Beta', bg='#c9246f', acc='#ffb03a', img='bandcamz-camera.jpg', alt='BandCamz recording a band, with the wide and vertical frames marked and a sound meter',
  line='Film the band from every phone at once.',
  short='Each phone records wide and vertical together, and everyone in the band gets every angle.',
  cta=('Open BandCamz', 'https://bandcamz.netlify.app'),
  icons=['frames', 'together', 'grid'],
  feats=[('Wide and vertical together', 'One take gives you a 16:9 video and a 9:16 video, so you don’t have to choose while you play.'),
         ('Everyone starts together', 'When one person presses record, every phone in the band starts.'),
         ('The hub', 'See every camera on one screen, start and stop them all, and get a warning if one drops out.'),
         ('Sound that holds up', 'A clip meter, a limiter, a five-band EQ and loudness set for social media.'),
         ('One sound for every angle', 'Put one person’s sound on another phone’s video, lined up for you.'),
         ('Uploads while you record', 'Takes go to the cloud as you film, and everyone in the band can download them.')],
  shots=[('bandcamz-hub.jpg', 'The hub, with every camera recording')], extra='<h2>Where it stands</h2><p>BandCamz is in beta. It runs in the browser: open it on a phone, then add it to the Home Screen.</p>'),
 dict(id='prompt-mixer', name='Prompt mixer', group='Creativity', status='Prototype', bg='#cf343f', acc='#ffffff', img='mixer.jpg', alt='Prompt mixer after typing the piano sounds muddy, with the EQ change listed',
  line='Say what sounds wrong. The EQ makes the change and tells you what it did.',
  short='Type “the piano sounds muddy” and see the fix, with undo.',
  cta=('Ask about Prompt mixer', f'mailto:{EMAIL}?subject=Prompt%20mixer'),
  icons=['chat', 'list', 'sliders'],
  feats=[('Plain words', 'Describe the problem the way you would say it out loud.'),
         ('You see every change', 'Each move is listed with the frequency and amount, and can be undone.'),
         ('Real mixer controls', 'Faders, mute, solo, meters and an EQ curve you can drag yourself.'),
         ('Your own tracks', 'Try it on the demo band or load your own recordings.')],
  shots=[], extra='<h2>Where it stands</h2><p>This is a working prototype, not a finished product. It runs in the browser and does not control a live sound console.</p>'),
 dict(id='slideact', name='SlideAct', group='Creativity', status='In testing', bg='#5a4be8', acc='#4df0b4', img='slideact.jpg', alt='SlideAct screen where students type a class code to join', tall=True,
  line='Turn a slide deck into a lesson students answer.',
  short='Students join with a code. The teacher sees who got it before the bell.',
  cta=('Ask about SlideAct', f'mailto:{EMAIL}?subject=SlideAct'),
  icons=['slides', 'check', 'people'],
  feats=[('Works with your slides', 'Bring in a Google Slides deck and teach from it.'),
         ('Quizzes and exit tickets', 'Attach questions to the slide where they belong.'),
         ('Teacher view', 'Follow answers as they come in, with your class roster.'),
         ('Student dashboard', 'Grades, mastery level and assigned work in one place.')],
  shots=[], extra='<h2>Where it stands</h2><p>SlideAct is being tested in the classroom and is not open for sign-ups yet.</p>'),
]
TOOLS = [('wheel.jpg', 'Student picker wheel', 'Spins to choose who answers next, and can skip students who already went.'),
         ('timer.jpg', 'Class period timer', 'Counts down each activity and the whole period, with a minute more or less when you need it.')]

TOOLBOX = dict(id='tools', line='A student picker wheel and a class period timer.', short='Small things for the classroom screen.', icons=['wheel', 'clock'], feats=[(n, '') for _, n, _ in TOOLS], name='Classroom tools', group='Creativity', bg='#087a65', acc='#ffd23f', img='wheel.jpg', alt='Student picker wheel with a class roster beside it')
ICON = "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2317150f'/%3E%3Cpath d='M40 14v24a11 11 0 0 1-22 0' fill='none' stroke='%23ffc42e' stroke-width='8'/%3E%3C/svg%3E\">"
MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M42 8v32a14 14 0 0 1-28 0" fill="none" stroke="currentColor" stroke-width="9"/><circle cx="54" cy="50" r="5" fill="currentColor"/></svg>'
LINES = dict(
 list='M4 6h16M4 12h16M4 18h10', people='M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM2.5 20c0-4 3-6 6.5-6s6.5 2 6.5 6M16 4.5a3.5 3.5 0 0 1 0 6.5M18 14.5c2.5.8 3.5 2.8 3.5 5.5',
 ticket='M3 7h18v3.5a1.5 1.5 0 0 0 0 3V17H3v-3.5a1.5 1.5 0 0 0 0-3ZM14 7v10', slides='M3 5h18v11H3ZM12 16v4M8 20h8', light='M8 4h8l2 8H6ZM9 15l-2 5M12 15v5M15 15l2 5', keys='M3 5h18v14H3ZM9 5v14M15 5v14M7.5 5v7h3V5M13.5 5v7h3V5',
 frames='M2.5 7h19v10h-19ZM9 3.5h6v17H9Z', together='M7 5v14l10-7Z', grid='M4 4h7v7H4ZM13 4h7v7h-7ZM4 13h7v7H4ZM13 13h7v7h-7Z', chat='M4 5h16v11h-9l-4 4v-4H4Z', sliders='M6 4v16M12 4v16M18 4v16M4 9h4M10 15h4M16 7h4', check='M4 13l5 5L20 6',
 wheel='M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4', clock='M12 5a8 8 0 1 0 0 16 8 8 0 0 0 0-16ZM12 9v4l3 2M10 2h4', go='M5 12h14M13 6l6 6-6 6')
def line(n): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="{LINES[n]}"/></svg>'

LOGO = f'<a class="logo" href="index.html">{MARK}JaxApps</a>'
FOOT = f'<footer><p>© 2026 JaxApps. Made in Houston, Texas.</p><p><a href="privacy.html">Privacy</a><a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>'
def bar(here=''): return f'<header class="bar">{LOGO}<nav aria-label="Main">' + ''.join(f'<a href="{a["id"]}.html"{" aria-current=page" if a["id"] == here else ""}>{a["name"]}</a>' for a in APPS) + '<a href="index.html#contact">Contact</a></nav></header>'
def page(title, desc, body, script='', a=APPS[0]): return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
{ICON}
<link rel="preload" href="fonts/bodoni.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"></head><body style="--bg:{a['bg']};--acc:{a['acc']}">
{body}
{FOOT}{script}
</body></html>
"""
def tone(a): return f'data-bg="{a["bg"]}" style="--bg:{a["bg"]};--acc:{a["acc"]}"'
def words(name): return ''.join(f'<span>{w}</span>' for w in name.split())
def obj(a, eager=False): return f'<div class="obj" aria-hidden="true"><img class="swirl" src="img/swirl.svg" alt=""><i></i><img class="thing" src="img/3d-{a["id"]}.webp" alt=""></div>'
def link(a): return '#tools' if a is TOOLBOX else a['id'] + '.html'

# The sliding panels at the top of the home page. One is open; the rest show their object and open when picked.
CONSOLE = [a for g in ('Production', 'Creativity') for a in APPS if a['group'] == g] + [TOOLBOX]
def pane(k, a):
    row = ''.join(f'<li>{line(i)}{h}</li>' for i, (h, _) in zip(a['icons'], a['feats']))
    return f"""<article class="pane{' on' if k == 0 else ''}" id="pane-{a['id']}" data-group="{a['group']}" {tone(a)}>{obj(a)}
<p class="mono" aria-hidden="true">{a['name'][0]}<small>{a['group']}</small></p>
<a class="open" href="{link(a)}" aria-label="{a['name']}"><span>{a['name']}</span></a>
<div class="in"><h2>{words(a['name'])}</h2><p>{a['line']}</p><div class="go"><a class="play" href="{link(a)}" aria-label="See {a['name']}">{line('go')}</a><a href="{link(a)}" tabindex="-1" aria-hidden="true">See {'the tools' if a is TOOLBOX else a['name']}</a>{f'<span class="chip">{a["status"]}</span>' if 'status' in a else ''}</div><ul>{row}</ul></div></article>"""

def spread(a): return f"""<section class="spread{' tall' if a.get('tall') else ''}" id="{a['id']}" {tone(a)}><div><p class="chip">{a['status']}</p><h3>{words(a['name'])}</h3><p>{a['line']}</p><p class="s">{a['short']}</p><div class="go"><a class="play" href="{a['id']}.html" aria-label="See {a['name']}">{line('go')}</a><a href="{a['id']}.html" tabindex="-1" aria-hidden="true">See {a['name']}</a></div></div><figure><img class="swirl" src="img/swirl.svg" alt="" loading="lazy"><img class="screen" src="img/{a['img']}" alt="{a['alt']}" loading="lazy"></figure></section>"""

production, creativity = [a for a in APPS if a['group'] == 'Production'], [a for a in APPS if a['group'] == 'Creativity']
index = f"""<div class="first"><header class="bar">{LOGO}<h1>Apps for production and creativity</h1><nav aria-label="Main"><button type="button" data-go="servit" data-group="Production" aria-pressed="true">Production</button><button type="button" data-go="bandcamz" data-group="Creativity" aria-pressed="false">Creativity</button><a href="#contact">Contact</a></nav></header>
<div class="panes">{''.join(pane(k, a) for k, a in enumerate(CONSOLE))}</div></div>
<main><p class="lead">JaxApps makes software for the people running the service, the band and the classroom.</p>
<div class="group" id="production"><h2>Production</h2><p>Planning, slides and lights for churches and ministries.</p></div>
{''.join(map(spread, production))}
<div class="group" id="creativity"><h2>Creativity</h2><p>Band videos, sound mixing, lessons and small classroom tools, built by a teacher who uses them.</p></div>
{''.join(map(spread, creativity))}
<section id="tools" {tone(TOOLBOX)}><h2>Small classroom tools</h2><ul>{''.join(f'<li><img src="img/{i}" alt="{n}" loading="lazy"><h3>{n}</h3><p>{t}</p></li>' for i, n, t in TOOLS)}</ul></section>
<section class="who" id="contact" data-bg="#17150f" style="--bg:#17150f;--acc:#ffc42e"><div><h2>Who makes these</h2><p>I’m Jamaal Walker. I teach science in Houston and help run services at church, and I kept needing tools that didn’t exist or cost too much. So I started building them.</p><p>Everything here is marked with where it really stands: live, in beta, in testing or a prototype.</p></div>
<div><h2>Get in touch</h2><p>Questions, bugs, ideas, or a church or classroom that wants to try something:</p><p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div></section></main>"""
out = {'index.html': page('JaxApps', 'Software for churches, bands and classrooms: ServIt, LumiCue, BandCamz, Prompt mixer and SlideAct, made in Houston.', index, '<script src="app.js"></script>')}
for a in APPS:
    shots = ''.join(f'<figure{" class=ph" if "ticket" in i else ""}><img src="img/{i}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for i, c in a['shots'])
    out[a['id'] + '.html'] = page(f"{a['name']} | JaxApps", a['line'], f"""<div class="hero">{bar(a['id'])}{obj(a)}<div class="in"><p class="chip">{a['status']}</p><h1>{words(a['name'])}</h1><p>{a['line']}</p><p class="s">{a['short']}</p><div class="go"><a class="b" href="{a['cta'][1]}">{a['cta'][0]}</a></div></div></div>
<main><div class="shot{' tall' if a.get('tall') else ''}"><img src="img/{a['img']}" alt="{a['alt']}"></div>
<section class="f"><h2>What it does</h2><dl>{''.join(f'<div><dt>{h}</dt><dd>{t}</dd></div>' for h, t in a['feats'])}</dl></section>
{f'<div class="sh">{shots}</div>' if shots else ''}
<section class="x">{a['extra']}<h2>Help and questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></section></main>""", a=a)
out['privacy.html'] = page('Privacy | JaxApps', 'What this website collects, and where to find each app’s privacy policy.', f'''{bar()}<main class="doc"><h1>Privacy</h1><p style="margin-top:12px">Effective December 22, 2026</p>
<h2>This website</h2><p>This site has no accounts, forms, ads or tracking cookies. It is hosted by Netlify, which keeps basic visit records such as IP addresses to run and protect the site. If you email us, we use your message and address to reply.</p>
<h2>The apps</h2><p>ServIt has its own <a href="{SERVIT}/privacy.html">Privacy Policy</a> and <a href="{SERVIT}/terms.html">Terms of Service</a>. Apps still in beta, testing or prototype will have their own policy here before they open to everyone.</p>
<h2>Questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></main>''')
for n, t in out.items(): (HERE / n).write_text(t)
print('built', ', '.join(out))
