import sys, json
sys.path.insert(0, '/home/user/work')
from content2 import *
from content3 import *
import html as H
U=lambda s: H.unescape(s) if s else s
from html import escape as e
from PIL import Image

IMG = '/home/user/work/site2/img/'
def dims(k):
    return Image.open(IMG + k + '.webp').size
def img(k, alt='', extra='', lazy=True, cls=''):
    w, h = dims(k)
    return f'<img src="img/{k}.webp" width="{w}" height="{h}" alt="{e(alt)}"{" loading=\"lazy\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""} {extra}>'

TABS = [("ueber", "Über mich"), ("ausmacht", "Was mich ausmacht"), ("ki", "KI"), ("werdegang", "Werdegang"), ("projekte", "Projekte")]

def cta(cls='cta', contact=False):
    return (f'<div class="{cls}"><a class="dl pri" href="downloads/Portfolio_Daniel_Kufs-Anschau.pdf" download>Portfolio herunterladen<small>Kurzanschreiben, Lebenslauf, Zeugnisse</small></a>'
            '<a class="dl" href="downloads/Lebenslauf_Daniel_Kufs-Anschau.pdf" download>Lebenslauf herunterladen<small>PDF, 1 Seite</small></a>'
            + ('<a class="dl ctb" href="#kontakt">Kontakt aufnehmen<small>E-Mail und LinkedIn</small></a>' if contact else '') + '</div>')

def infobtn(label='Wofür ist diese Seite?', cls='ibtn'):
    return f'<button type="button" class="{cls}" data-info aria-expanded="false" aria-controls="infopop"><span class="ic" aria-hidden="true">i</span><span class="il">{label}</span></button>'

def contacts():
    return (f'<ul class="ct"><li><a href="mailto:{MAIL}"><span>E-Mail</span>{MAIL}</a></li>'
            f'<li><a href="https://www.linkedin.com/in/daniel-kufs-anschau/" rel="noopener" target="_blank"><span>LinkedIn</span>Daniel Kufs-Anschau</a></li></ul>')

def hero():
    meta = f'<li class="nm">{NAME}</li>' + ''.join(f'<li>{m}</li>' for m in META)
    return (f'<header class="hero" id="top"><div class="hin">'
            f'<figure class="hslot slot"><img src="img/portrait.webp" width="760" height="760" alt="Porträt von Daniel Kufs-Anschau" fetchpriority="high"></figure>'
            f'<div class="htx"><h1>{INTRO}</h1><div class="hid"><ul class="meta">{meta}</ul><p class="seekl">{SEEK_LINE}</p></div></div>'
            f'</div><div class="hact">{cta("cta hcta", contact=True)}</div>{infobtn("Wofür ist diese Seite?", "ibtn corner")}<a class="cue" href="#ueber">Weiter nach unten</a></header>')

SHARE_IC = '<svg class="shic" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 12.5V3.2M6.6 6.4 10 3l3.4 3.4M6.5 9H5.2c-.7 0-1.2.5-1.2 1.2v5.6c0 .7.5 1.2 1.2 1.2h9.6c.7 0 1.2-.5 1.2-1.2v-5.6c0-.7-.5-1.2-1.2-1.2h-1.3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def sharebtn(cls='shbtn', label='Website teilen'):
    return (f'<div class="share"><button type="button" class="{cls}" data-share aria-expanded="false" aria-haspopup="true">{SHARE_IC}<span class="sl">{label}</span></button>'
            '<div class="shmenu" role="menu" hidden><button type="button" role="menuitem" data-copy>Link kopieren</button>'
            '<a role="menuitem" data-wa href="https://wa.me/?text=https%3A%2F%2Fkufs-anschau.de" target="_blank" rel="noopener">Per WhatsApp teilen</a>'
            '<a role="menuitem" href="mailto:?subject=Daniel%20Kufs-Anschau&amp;body=https%3A%2F%2Fkufs-anschau.de">Per E-Mail teilen</a></div></div>')

def side():
    return (f'<aside class="side" aria-label="Person, Navigation und Downloads"><div class="sin">'
            f'<figure class="sslot slot" aria-hidden="true"><img src="img/portrait.webp" width="760" height="760" alt=""></figure>'
            f'<p class="snm">{NAME}</p><p class="srl">{META[1]}</p>'
            f'<nav class="tabs" aria-label="Abschnitte"><ul>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in TABS) + '</ul></nav>'
            f'<div class="sbot">{contacts()}{cta()}<div class="srow">{sharebtn()}{infobtn("Über diese Seite", "ibtn small")}</div></div></div></aside>')

def mtabs():
    return ('<nav class="mtabs" aria-label="Abschnitte"><span class="mslot slot" aria-hidden="true"><img src="img/portrait.webp" width="760" height="760" alt=""></span>'
            + ''.join(f'<a href="#{i}">{t}</a>' for i, t in TABS) + '<span class="tcta"><a class="dl pri" href="downloads/Portfolio_Daniel_Kufs-Anschau.pdf" download>Portfolio</a><a class="dl" href="downloads/Lebenslauf_Daniel_Kufs-Anschau.pdf" download>Lebenslauf</a></span></nav>')

def about():
    long = ''.join(f'<p>{p}</p>' for p in ABOUT_LONG)
    return (f'<section id="ueber" class="about"><h2 class="h2">Über mich</h2><p class="lede">{ABOUT_SHORT}</p>'
            f'<div class="more" id="more-about"><div class="mi">{long}</div></div>'
            f'<button type="button" class="readmore" aria-expanded="false" aria-controls="more-about"><span>Mehr lesen</span></button>'
            f'<div class="seek" id="suche"><h3 class="h3">{SEEK_TITLE}</h3><p class="sk1">{SEEK_INTRO}</p>'
            f'<ul class="fields">' + ''.join(f'<li>{x}</li>' for x in SEEK_FIELDS) + f'</ul><p>{SEEK_OUTRO}</p></div></section>')

def skills(v):
    bubs = []
    for r, ring in enumerate(SKILLS):
        for i, (short, full, b, m) in enumerate(ring):
            short, full, b, m = U(short), U(full), U(b), U(m)
            attrs = f'data-ring="{r}" data-i="{i}" data-n="{len(ring)}" data-b="{e(b)}"'
            if full: attrs += f' data-t="{e(full)}"'
            if m: attrs += f' data-m="{e(m)}"'
            bubs.append(f'<button type="button" class="bub" {attrs} aria-expanded="false" style="--d:{i*70}ms">{e(short)}</button>')
    legend = ''.join(f'<button type="button" aria-pressed="false">{RINGS[i]}<span class="vh"> ({RING_SUB[i]})</span></button>' for i in range(3))
    lst = ''.join(f'<h3>{RINGS[r]}</h3><ul>' + ''.join(f'<li><b>{e(U(full or short))}:</b> {e(U(b))}{(" Im Studium: " + e(U(m)) + ".") if m else ""}</li>' for short, full, b, m in ring) + '</ul>' for r, ring in enumerate(SKILLS))
    return (f'<section class="skills" id="ausmacht"><div class="pin"><div class="stage">'
            f'<div class="shead"><h2 class="h2">Was macht mich aus:</h2>'
            f'<div class="legend" aria-label="Ringe, von innen nach außen">{legend}</div></div>'
            f'<div class="orbit"><svg aria-hidden="true"></svg>{"".join(bubs)}</div>'
            f'<p class="hint">Beim Scrollen öffnen sich die Ringe. Jeder Punkt zeigt beim Antippen, woher er kommt.</p>'
            f'<div class="detail" role="region" aria-live="polite" aria-hidden="true" aria-label="Herkunft"><p class="dk"></p><p class="dt"></p><p class="db"></p><p class="dm"></p>'
            f'<button type="button" class="x" aria-label="Schließen">×</button></div>'
            f'</div></div>'
            f'<details class="aslist"><summary>Alle Punkte als Liste</summary>{lst}</details>'
            f'<dl class="langs">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in LANGS) + '</dl></section>')

def ki():
    cols = ''.join(f'<div class="kc"><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for h, items in KI)
    return (f'<section id="ki" class="ki"><h2 class="h2">KI in meiner Arbeit</h2>'
            f'<p class="lede">Ich beschäftige mich mit KI von zwei Seiten. Ich nutze sie täglich zum Bauen und Arbeiten, und ich habe untersucht, wo sie Menschen in die Irre führen kann.</p>'
            f'<div class="kgrid">{cols}</div></section>')

def way(title, items, extra=None):
    li = []
    for d, h, org, ps, bullets in items:
        body = ''
        if ps:
            body = ('<ul>' + ''.join(f'<li>{p}</li>' for p in ps) + '</ul>') if bullets else ''.join(f'<p>{p}</p>' for p in ps)
        if extra and h in extra:
            body += extra[h]
        li.append(f'<li data-in><time>{d}</time><div><h4>{h}</h4><p class="org">{org}</p>{body}</div></li>')
    return f'<div class="way"><h3>{title}</h3><ol>{"".join(li)}</ol></div>'

GRAD = {EDU[0][1]: (f'<figure class="grad">{img("absolvent3", "Daniel Kufs-Anschau bei der Zeugnisübergabe der Hochschule Fresenius, mit Talar, Hut und Urkunde, neben ihm eine Person, deren Gesicht unkenntlich gemacht ist")}'
                    '<figcaption class="cap">Zeugnisübergabe 2026</figcaption></figure>')}

def werdegang():
    return (f'<section id="werdegang"><h2 class="h2">Werdegang</h2>'
            f'<div class="ways">{way("Karriereweg", JOBS)}{way("Bildungsweg", EDU, GRAD)}</div>'
            f'</section>\n')

def facts(p):
    return ''.join(f'<li>{k}{(": <b>" + v + "</b>") if v else ""}</li>' for k, v in p['facts'])

def secs(p):
    out = []
    for h, ps in p['secs']:
        if ps and ps[0].startswith('__LIST__'):
            items = [ps[0][8:]] + ps[1:]
            body = '<ol class="toc">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ol>'
        else:
            body = ''.join(f'<p>{e(x)}</p>' for x in ps)
        out.append(f'<div class="sec"><h4>{h}</h4><div>{body}</div></div>')
    return ''.join(out)

def templates():
    out = []
    for p in PROJECTS:
        k0, a0 = p['lead']
        zoom = ''
        if p.get('live'):
            zoom = (f'<div class="live" data-live="{p["live"]}"><div class="lv lv-d"><iframe title="Landingpage, Ansicht am Computer" loading="lazy" tabindex="-1"></iframe></div>'
                    f'<div class="lv lv-m"><iframe title="Landingpage, Ansicht auf dem Handy" loading="lazy" tabindex="-1"></iframe></div></div>'
                    f'<p class="livecap">Die echte Seite, verkleinert. Zum Durchsehen in der Vorschau scrollen.</p>')
        if p.get('zoom'):
            zoom = '<button type="button" class="zoom" data-zoom="img/ma-modell-hd.webp">Modell in voller Größe ansehen</button>'
        more = ''.join(f'<figure>{img(k, a)}<figcaption class="cap">{e(a)}</figcaption></figure>' for k, a in p['extra'])
        out.append(f'<template id="t-{p["id"]}">{"" if p.get("live") else f'<figure class="lead">{img(k0, a0, extra="data-pi", lazy=False)}</figure>'}{zoom}'
                   f'<div class="body"><p class="ctx">{e(p["ctx"])}</p><h3 tabindex="-1">{e(p["t"])}</h3><ul class="facts">{facts(p)}</ul>'
                   f'<div class="txt">{secs(p)}</div>{f"<div class=more>{more}</div>" if more else ""}</div></template>')
    return ''.join(out)

def projects():
    items = []
    for p in PROJECTS:
        k0, _ = p['lead']
        items.append(f'<li><button type="button" class="row" data-p="{p["id"]}" aria-haspopup="dialog"><span class="th">{img(k0, "", extra="data-ti")}</span>'
                     f'<span class="tx"><span class="y">{e(p["ctx"])}</span><b>{e(p["t"])}</b><span class="ln">{e(p["line"])}</span></span><span class="go" aria-hidden="true">Öffnen</span></button></li>')
    return (f'<section id="projekte"><h2 class="h2">Projekte</h2><p class="lede">Aus Studium und Praxis. Ein Klick öffnet das Projekt mit allen Details.</p>'
            f'<ul class="work">{"".join(items)}<li class="mini"><p class="y">{EVENT["y"]}</p><p class="mt">{EVENT["t"]}</p><p class="ln">{EVENT["text"]}</p></li></ul></section>')

LEGAL = lambda v: "" if v["n"] == "A" else v["n"] + "/"

def contact(v):
    return (f'<section class="contact" id="kontakt"><div class="cgrid"><div><h2 class="h2">Kontakt</h2>'
            f'<p>Ich freue mich über eine Nachricht, auch wenn gerade keine Stelle ausgeschrieben ist.</p>'
            f'<a class="mail" href="mailto:{MAIL}">{MAIL}</a><p class="li"><a href="https://www.linkedin.com/in/daniel-kufs-anschau/" rel="noopener" target="_blank">LinkedIn: Daniel Kufs-Anschau</a></p>'
            f'<p class="free"><b>Außerhalb der Arbeit:</b> Ich spiele Fußball im Verein und mache viel Ausdauersport. Zudem habe ich vier Jahre ehrenamtlich eine Fußball-AG geleitet.</p></div>'
            f'<div class="runs"><figure class="run">{img("marathon", "Daniel beim Marathon in Wien, zwischen vielen anderen Läuferinnen und Läufern")}<figcaption class="cap">Marathon in Wien, Foto: Sportograf</figcaption></figure>'
            f'<figure class="run climb">{img("klettern", "Daniel in Klettergurt mit Helm in der Hand auf einem Berggrat, dahinter Gebirge")}<figcaption class="cap">Beim Klettern</figcaption></figure></div></div>'
            f'<footer><a href="{LEGAL(v)}impressum.html">Impressum</a><a href="{LEGAL(v)}datenschutz.html">Datenschutz</a><span>Keine Cookies, kein Tracking</span></footer></section>')

def mbar():
    return ('<nav class="mbar" aria-label="Unterlagen herunterladen"><a class="dl pri" href="downloads/Portfolio_Daniel_Kufs-Anschau.pdf" download>Portfolio</a>'
            '<a class="dl" href="downloads/Lebenslauf_Daniel_Kufs-Anschau.pdf" download>Lebenslauf</a>'
            + sharebtn('shbtn mi', 'Teilen') +
            '<button type="button" class="ibtn mi" data-info aria-expanded="false" aria-controls="infopop" aria-label="Wofür ist diese Seite?"><span class="ic" aria-hidden="true">i</span></button></nav>')

def page(v):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Daniel Kufs-Anschau</title>
<meta name="description" content="Daniel Kufs-Anschau, M.Sc. Digitales Management &amp; Leadership. Wer ich bin, wie ich arbeite, was ich suche, mit Lebenslauf und Portfolio als PDF.">
<link rel="canonical" href="https://kufs-anschau.de/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://kufs-anschau.de/">
<meta property="og:title" content="Daniel Kufs-Anschau">
<meta property="og:description" content="M.Sc. Digitales Management &amp; Leadership. Wer ich bin, wie ich arbeite und was ich suche.">
<meta property="og:image" content="https://kufs-anschau.de/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="de_DE">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="fonts-{v["n"]}.css">
<link rel="stylesheet" href="base.css">
<style>
{v["css"]}
</style>
</head>
<body class="v{v["n"]} {v.get("body","")}">
<a class="skip" href="#ueber">Zum Inhalt springen</a>
{hero()}
<div class="page">
{side()}
<main>
{mtabs()}
{about()}
{skills(v)}
{ki()}
{werdegang()}
{projects()}
{contact(v)}
</main>
</div>
{mbar()}
<img class="fly" src="img/portrait.webp" alt="" aria-hidden="true">
<div class="infopop" id="infopop" role="dialog" aria-labelledby="ip-t" hidden><p class="ik" id="ip-t">{INFO_TITLE}</p><ul>{"".join(f"<li>{x}</li>" for x in INFO)}</ul><button type="button" class="x" aria-label="Schließen">×</button></div>
<dialog class="pop" id="pop"><button class="close" type="button" aria-label="Projekt schließen">×</button><div id="popc"></div></dialog>
<dialog class="zoomv" id="zoomv" aria-label="Großansicht"><button class="close" type="button" aria-label="Schließen">×</button><div class="zs"><img alt="Großansicht" width="2896" height="2172"></div></dialog>
<div class="toast" role="status" aria-live="polite"></div>
{templates()}
<script>window.CFG={json.dumps(v.get("cfg", {}), ensure_ascii=False)};</script>
<script src="core.js"></script>
</body>
</html>'''

if __name__ == '__main__':
    from variants3 import VARIANTS
    for v in VARIANTS:
        h = page(v)
        if v.get('dark'):
            h = h.replace('<header class="hero"', '<header class="hero dark"').replace('<aside class="side"', '<aside class="side dark"')
        open(f'/home/user/work/site3/{v["file"]}', 'w').write(h)
        print('ok', v['file'])
