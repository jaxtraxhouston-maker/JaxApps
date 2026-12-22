#!/usr/bin/env python3
"""Builds the JaxApps website. Edit the text here, then run: python3 site-source/build.py
Every page is written to the site folder as plain HTML, so there is nothing to install."""
import html, pathlib
HERE = pathlib.Path(__file__).parent.parent / "site"
EMAIL = 'jaxtraxhouston@gmail.com'
SERVIT = 'https://servit-app.netlify.app'

# status: what is true today. Keep it honest: Live, Beta, In testing, Prototype.
APPS = [
 dict(id='servit', name='ServIt', day='Sunday', status='Live', bg='#0b0a08', ink='#f5f0e4', acc='#d4af37', img='servit-home.jpg', alt='ServIt home screen with the next service and open volunteer spots',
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
 dict(id='lumicue', name='LumiCue', day='Sunday', status='Beta', bg='#0a2540', ink='#f2f7fc', acc='#8fd3ff', img='lumicue-lights.jpg', alt='LumiCue lighting view with a stage plan and lights on two trusses',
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
 dict(id='prompt-mixer', name='Prompt mixer', day='Sunday', status='Prototype', bg='#ff6b5e', ink='#1a0d0b', acc='#1a0d0b', img='mixer.jpg', alt='Prompt mixer after typing the piano sounds muddy, with the EQ change listed',
  line='Say what sounds wrong. The EQ makes the change and tells you what it did.',
  short='Type “the piano sounds muddy” and see the fix, with undo.',
  cta=('Ask about Prompt mixer', f'mailto:{EMAIL}?subject=Prompt%20mixer'),
  feats=[('Plain words', 'Describe the problem the way you would say it out loud.'),
         ('You see every change', 'Each move is listed with the frequency and amount, and can be undone.'),
         ('Real mixer controls', 'Faders, mute, solo, meters and an EQ curve you can drag yourself.'),
         ('Your own tracks', 'Try it on the demo band or load your own recordings.')],
  shots=[], extra='<h2>Where it stands</h2><p>This is a working prototype, not a finished product. It runs in the browser and does not control a live sound console.</p>'),
 dict(id='slideact', name='SlideAct', day='Monday', status='In testing', bg='#4f46e5', ink='#ffffff', acc='#ffffff', img='slideact.jpg', alt='SlideAct screen where students type a class code to join', tall=True,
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

CSS = '''
@font-face{font-family:Anton;src:url(fonts/anton.woff2) format('woff2');font-display:swap}
@font-face{font-family:'Hanken Grotesk';src:url(fonts/hanken.woff2) format('woff2');font-weight:100 900;font-display:swap}
:root{color-scheme:light;--sky:#7cc8f2;--ink:#16212b;--brick:#b4472e;--red:#d6261b;--paper:#fffdf6}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 "Hanken Grotesk",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{line-height:1.08;margin:0;text-wrap:balance}h1{font-size:clamp(36px,6vw,58px);font-weight:800;letter-spacing:-.02em}h2{font-size:clamp(25px,3vw,34px);font-weight:800;letter-spacing:-.01em}h3{font-size:19px;font-weight:700}
p{margin:0;max-width:62ch;text-wrap:pretty}img{max-width:100%;height:auto;display:block}a{color:inherit;text-underline-offset:3px}
a:focus-visible{outline:3px solid var(--red);outline-offset:3px}
.w{width:min(1180px,100% - 40px);margin-inline:auto}
nav{position:relative;z-index:2;display:flex;flex-wrap:wrap;gap:4px 22px;align-items:center;padding:16px 0;font-weight:600}nav a{text-decoration:none;padding:8px 0}nav a:hover{text-decoration:underline}nav .logo{margin-right:auto;font-size:23px;font-weight:800;letter-spacing:-.02em}
.b{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:8px;font-weight:700;text-decoration:none;background:var(--ink);color:#fff}.b:hover{filter:brightness(1.2)}
.pill{display:inline-block;border:1.5px solid currentColor;border-radius:99px;padding:2px 12px;font-size:14px;font-weight:700}
footer{background:var(--ink);color:#fff;padding:44px 0}footer .w{display:flex;flex-wrap:wrap;gap:14px 40px;justify-content:space-between}footer a{color:#fff}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}html{scroll-behavior:auto}}
'''
HOME = '''
.sky{background:linear-gradient(#5db8ec,#a9dcf5 78%);position:relative;overflow:hidden}
.sun{position:absolute;right:7%;top:70px;width:120px;height:120px;border-radius:50%;background:#ffd94a}
.sign{position:relative;margin:clamp(14px,3vw,34px) auto 0;width:min(900px,100%)}
.box{background:#fbfaf3;border:12px solid #23303b;border-radius:10px;box-shadow:0 14px 0 -4px #16212b33;padding:clamp(10px,2vw,20px) clamp(12px,3vw,34px)}
.box h1{font:400 clamp(30px,8.3vw,80px)/1 Anton,Impact,sans-serif;letter-spacing:.035em;text-transform:uppercase;text-align:center;font-weight:400}
.box h1 span{display:block;padding:.13em 0 .1em;border-bottom:3px solid #c9c7ba}.box h1 span:last-child{border:0}.box .r{color:var(--red)}
.posts{display:flex;justify-content:space-between;padding:0 11%}.posts i{width:clamp(26px,5vw,52px);height:clamp(40px,6vw,74px);background:#8b98a2;border-inline:4px solid #6b7780}
.brick{height:clamp(56px,8vw,92px);width:min(980px,100%);margin:0 auto;border-radius:6px 6px 0 0;background:repeating-linear-gradient(0deg,#0000 0 19px,#e6cdb9 19px 22px),repeating-linear-gradient(90deg,var(--brick) 0 57px,#e6cdb9 57px 60px);background-color:var(--brick);position:relative}
.grass{position:relative;height:44px;margin-top:-14px;background:#4f9b3f;border-top:6px solid #69b553}
.intro{background:#4f9b3f;color:#fff;padding:14px 0 clamp(34px,5vw,56px)}.intro .w{display:flex;flex-wrap:wrap;gap:22px 48px;align-items:center;justify-content:space-between}.intro p{font-size:clamp(19px,2.2vw,23px);line-height:1.45;font-weight:500;max-width:44ch}.intro .b{background:#fff;color:var(--ink)}
.day{padding:clamp(44px,6vw,80px) 0 clamp(18px,2vw,26px)}.day p{margin-top:10px;font-size:19px}
.app{padding:clamp(34px,5vw,68px) 0;overflow:hidden}.app .w{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,4vw,60px);align-items:center}
.app h3{font-size:clamp(34px,4.6vw,52px);font-weight:800;letter-spacing:-.02em;margin:14px 0 12px}.app p{font-size:19px;line-height:1.5}.app .s{opacity:.82;font-size:17px;margin-top:10px}.app .go{display:flex;flex-wrap:wrap;gap:12px 22px;align-items:center;margin-top:24px}.app .go a:last-child{font-weight:700}
.app img{border-radius:12px;box-shadow:0 18px 44px #0006;width:100%}.app.tall img{width:min(380px,100%);margin:0 auto}
@media(max-width:820px){.app .w{grid-template-columns:minmax(0,1fr)}.sun{width:84px;height:84px;top:auto;bottom:96px;right:3%}}
.tools{padding:clamp(34px,5vw,68px) 0}.tools ul{list-style:none;margin:26px 0 0;padding:0;display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}.tools img{border-radius:10px;aspect-ratio:1054/554;object-fit:cover;width:100%;margin-bottom:14px}.tools .pill{margin:10px 0 0}
.who{background:var(--sky);padding:clamp(44px,6vw,80px) 0}.who .w{display:grid;gap:20px 60px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}.who p+p{margin-top:14px}.who .mail{font-size:clamp(19px,2.4vw,26px);font-weight:800;overflow-wrap:anywhere}
'''
PAGE = '''
.top{padding-bottom:clamp(40px,6vw,76px)}.top .in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,4vw,60px);align-items:center;margin-top:clamp(20px,4vw,48px)}.top h1{margin:16px 0 14px}.top p{font-size:clamp(19px,2.2vw,23px);line-height:1.45}.top .b{margin-top:26px}
.top img{border-radius:12px;box-shadow:0 18px 44px #0006;width:100%}.tall img{width:min(380px,100%)!important;margin:0 auto}
@media(max-width:820px){.top .in{grid-template-columns:minmax(0,1fr)}}
.f{padding:clamp(40px,6vw,76px) 0}.f dl{margin:28px 0 0;display:grid;gap:28px 48px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}.f dt{font-weight:800;font-size:20px}.f dd{margin:4px 0 0}
.sh{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-end;padding-bottom:clamp(40px,6vw,72px)}.sh figure{margin:0;flex:1 1 420px}.sh figure.ph{flex:0 1 250px}.sh img{border-radius:12px;box-shadow:0 10px 30px #0003;width:100%}.sh figcaption{margin-top:10px;font-weight:600}
.x{background:var(--sky);padding:clamp(40px,6vw,72px) 0}.x h2:not(:first-child){margin-top:38px}.x p{margin-top:12px}
.doc{padding:20px 0 80px}.doc h2{margin:38px 0 10px;font-size:24px}.doc p+p{margin-top:12px}.doc li{margin:6px 0}
'''
FONT = ''
ICON = "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%2316212b'/%3E%3Crect x='6' y='10' width='52' height='34' rx='4' fill='%23fbfaf3'/%3E%3Cpath d='M36 15v17a7 7 0 0 1-14 0' fill='none' stroke='%23d6261b' stroke-width='7'/%3E%3Cpath d='M14 44v14M50 44v14' stroke='%238b98a2' stroke-width='6'/%3E%3C/svg%3E\">"

def nav(): return '<nav class="w"><a class="logo" href="index.html">JaxApps</a>' + ''.join(f'<a href="{a["id"]}.html">{a["name"]}</a>' for a in APPS) + '<a href="index.html#contact">Contact</a></nav>'
FOOT = f'<footer><div class="w"><p>© 2026 JaxApps. Made in Houston, Texas.</p><p><a href="privacy.html">Privacy</a> &nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></footer>'
def page(title, desc, css, body): return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
{ICON}{FONT}
<style>{CSS}{css}</style></head><body>
{body}
{FOOT}
</body></html>
'''
def row(a): return f'''<section class="app{' tall' if a.get('tall') else ''}" id="{a['id']}" style="background:{a['bg']};color:{a['ink']}"><div class="w"><div><span class="pill">{a['status']}</span><h3>{a['name']}</h3><p>{a['line']}</p><p class="s">{a['short']}</p>
<div class="go"><a class="b" style="background:{a['acc']};color:{a['bg']}" href="{a['id']}.html">See {a['name']}</a></div></div><img src="img/{a['img']}" alt="{a['alt']}" loading="lazy"></div></section>'''

sun, mon = [a for a in APPS if a['day'] == 'Sunday'], [a for a in APPS if a['day'] == 'Monday']
index = f'''<div class="sky"><div class="sun"></div>{nav()}
<div class="w"><div class="sign"><div class="box"><h1><span>Apps for <b class="r" style="font-weight:400">Sunday</b></span><span>morning and</span><span><b class="r" style="font-weight:400">Monday</b> morning</span></h1></div><div class="posts"><i></i><i></i></div></div><div class="brick"></div></div>
<div class="grass"></div></div>
<div class="intro"><div class="w"><p>JaxApps makes software for the people running the service and the people running the classroom.</p><a class="b" href="#sunday">See the apps</a></div></div>
<main><div class="day w" id="sunday"><h2>For Sunday morning</h2><p>Planning, slides, lights and sound for churches and ministries.</p></div>
{''.join(map(row, sun))}
<div class="day w" id="monday"><h2>For Monday morning</h2><p>Lessons and small tools, built by a teacher who uses them.</p></div>
{''.join(map(row, mon))}
<section class="tools"><div class="w"><h2>Small classroom tools</h2><ul>{''.join(f'<li><img src="img/{i}" alt="{n}" loading="lazy"><h3>{n}</h3><p>{t}</p></li>' for i, n, t in TOOLS)}</ul></div></section>
<section class="who" id="contact"><div class="w"><div><h2>Who makes these</h2><p style="margin-top:14px">I’m Jamaal Walker. I teach science in Houston and help run services at church, and I kept needing tools that didn’t exist or cost too much. So I started building them.</p><p>Everything here is marked with where it really stands: live, in beta, in testing or a prototype.</p></div>
<div><h2>Get in touch</h2><p style="margin-top:14px">Questions, bugs, ideas, or a church or classroom that wants to try something:</p><p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div></div></section></main>'''
out = {'index.html': page('JaxApps', 'Software for churches and classrooms: ServIt, LumiCue, Prompt mixer and SlideAct, made in Houston.', HOME, index)}
for a in APPS:
    shots = ''.join(f'<figure{" class=ph" if "ticket" in i else ""}><img src="img/{i}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for i, c in a['shots'])
    out[a['id'] + '.html'] = page(f"{a['name']} | JaxApps", a['line'], PAGE, f'''<div class="top{' tall' if a.get('tall') else ''}" style="background:{a['bg']};color:{a['ink']}">{nav()}<div class="w in"><div><span class="pill">{a['status']}</span><h1>{a['name']}</h1><p>{a['line']}</p><a class="b" style="background:{a['acc']};color:{a['bg']}" href="{a['cta'][1]}">{a['cta'][0]}</a></div><img src="img/{a['img']}" alt="{a['alt']}"></div></div>
<main><section class="f"><div class="w"><h2>What it does</h2><dl>{''.join(f'<div><dt>{h}</dt><dd>{t}</dd></div>' for h, t in a['feats'])}</dl></div></section>
{f'<div class="w sh">{shots}</div>' if shots else ''}
<section class="x"><div class="w">{a['extra']}<h2>Help and questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section></main>''')
out['privacy.html'] = page('Privacy | JaxApps', 'What this website collects, and where to find each app’s privacy policy.', PAGE, f'''{nav()}<main class="w doc"><h1>Privacy</h1><p style="margin-top:12px">Effective December 22, 2026</p>
<h2>This website</h2><p>This site has no accounts, forms, ads or tracking cookies. It is hosted by Netlify, which keeps basic visit records such as IP addresses to run and protect the site. If you email us, we use your message and address to reply.</p>
<h2>The apps</h2><p>ServIt has its own <a href="{SERVIT}/privacy.html">Privacy Policy</a> and <a href="{SERVIT}/terms.html">Terms of Service</a>. Apps still in beta, testing or prototype will have their own policy here before they open to everyone.</p>
<h2>Questions</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></main>''')
for n, t in out.items(): (HERE / n).write_text(t)
print('built', ', '.join(out))
