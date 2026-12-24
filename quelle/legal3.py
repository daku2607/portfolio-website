"""Impressum und Datenschutz als schlichte Unterseiten."""
MAIL = "daniel.kufs@outlook.de"
TEL = "+49 171 5384944"
ADDR = "Am Sonnenhang 18<br>65366 Geisenheim"
ADDR1 = "Am Sonnenhang 18, 65366 Geisenheim"
LI = "https://www.linkedin.com/in/daniel-kufs-anschau/"

IMP = f"""<h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>Daniel Kufs-Anschau<br>{ADDR}<br>Deutschland</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Telefon: {TEL}</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Daniel Kufs-Anschau, Anschrift wie oben.</p>
<h2>Haftung für Links</h2>
<p>Diese Seite enthält Links zu Websites Dritter, etwa zu meinem LinkedIn-Profil, auf deren Inhalte ich keinen Einfluss habe. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Wenn mir Rechtsverstöße bekannt werden, entferne ich die betreffenden Links umgehend.</p>
<h2>Bildrechte</h2>
<p>Das Marathonfoto stammt von Sportograf, das Nutzungsrecht habe ich erworben. Die Fotos in der Vorschau der Landingpage gehören YC Cosmetics und werden mit Einwilligung der Inhaberin gezeigt. Projektabbildungen sind eigene Arbeiten aus dem Studium.</p>"""

DS = f"""<h1>Datenschutzerklärung</h1>
<p class="lead">Kurz gesagt: Diese Seite setzt keine Cookies, nutzt kein Tracking und keine Analyse-Werkzeuge. Daten fallen nur an, weil ein Server die Seite ausliefern muss, und wenn Sie mir eine E-Mail schreiben.</p>
<h2>1. Verantwortlicher</h2>
<p>Daniel Kufs-Anschau, {ADDR1}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>2. Hosting bei Cloudflare</h2>
<p>Die Seite wird über Cloudflare Workers ausgeliefert, einen Dienst der Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA. Beim Aufruf verarbeitet Cloudflare technisch notwendige Daten, um die Seite schnell und sicher auszuliefern, insbesondere die IP-Adresse, Datum und Uhrzeit des Abrufs, die aufgerufene Datei und Angaben zum verwendeten Browser. Diese Daten werden nur kurzzeitig in Server-Protokollen gespeichert, nicht mit anderen Daten zusammengeführt und nicht für Profile genutzt.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Mein berechtigtes Interesse liegt in einer sicheren und stabilen Bereitstellung der Seite. Mit Cloudflare besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO.</p>
<p>Cloudflare betreibt ein weltweites Netz von Rechenzentren. Dabei können Daten auch in die USA übermittelt werden. Cloudflare ist unter dem EU-US Data Privacy Framework zertifiziert; die Übermittlung stützt sich auf den Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Weitere Informationen: <a href="https://www.cloudflare.com/de-de/privacypolicy/" rel="noopener">Datenschutzerklärung von Cloudflare</a>.</p>
<h2>3. Keine Cookies, kein Tracking</h2>
<p>Diese Seite setzt keine Cookies und verwendet keine Analyse- oder Marketingdienste. Schriften, Bilder und Dokumente liegen auf diesem Server. Es werden keine Inhalte von Drittanbietern nachgeladen, auch keine Schriften von Google.</p>
<h2>4. Vorschau einer Kundenseite</h2>
<p>Im Bereich Projekte zeigt eine verkleinerte Vorschau eine Landingpage, die ich für eine Kundin gebaut habe. Diese Vorschau ist eine Kopie, die ebenfalls von diesem Server geladen wird. Sie enthält Links zur echten Website und zum Buchungssystem des Studios. Eine Verbindung zu diesen Anbietern entsteht erst, wenn Sie einen solchen Link anklicken.</p>
<h2>5. Links zu anderen Websites</h2>
<p>Links, etwa zu LinkedIn, führen auf Seiten anderer Anbieter. Erst wenn Sie einen Link anklicken, werden dort Daten verarbeitet, nach den Datenschutzbestimmungen des jeweiligen Anbieters.</p>
<h2>6. Kontakt per E-Mail</h2>
<p>Wenn Sie mir eine E-Mail schreiben, verarbeite ich Ihre Angaben, um Ihre Anfrage zu beantworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, soweit es um eine mögliche Zusammenarbeit oder Bewerbung geht, sonst Art. 6 Abs. 1 lit. f DSGVO. Ich lösche die Nachricht, wenn sie erledigt ist und keine Aufbewahrungspflichten bestehen.</p>
<h2>7. Downloads</h2>
<p>Lebenslauf und Portfolio liegen als PDF auf dieser Seite. Beim Herunterladen werden keine zusätzlichen Daten erhoben.</p>
<h2>8. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit (Art. 15 bis 20 DSGVO). Wenden Sie sich dafür einfach per E-Mail an mich.</p>
<p><b>Widerspruchsrecht:</b> Soweit ich Daten auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO verarbeite, können Sie dem aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit widersprechen (Art. 21 DSGVO).</p>
<p>Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), zum Beispiel beim Hessischen Beauftragten für Datenschutz und Informationsfreiheit.</p>
<p class="stand">Stand: Dezember 2026</p>"""

def page(title, body, v, pre="", home="index.html"):
    return f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{pre}fonts-{v['n']}.css">
<link rel="stylesheet" href="{pre}base.css"><style>{v['css']}
.legal{{max-width:680px;margin:0 auto;padding:40px var(--pad) 96px}}
.legal .back{{display:inline-flex;align-items:center;min-height:44px;font:500 15px/1.2 var(--sans);color:var(--ink);border-bottom:1px solid var(--line)}}
.legal h1{{font:500 40px/1.1 var(--serif);margin-top:32px}}
.legal h2{{font:600 16px/1.4 var(--sans);color:var(--ink);margin-top:32px}}
.legal p{{margin-top:10px;font:400 16px/1.6 var(--sans)}}
.legal .lead{{font-size:18px;color:var(--ink);margin-top:16px}}
.legal a{{color:var(--ink);border-bottom:1px solid var(--line)}}
.legal .stand{{color:var(--mute);margin-top:40px}}
.legal mark{{background:#fff1b8;color:#3a2f00;padding:0 4px}}
</style></head>
<body class="v{v['n']} {v.get('body','')}"><main class="legal"><a class="back" href="{home}">Zurück zur Startseite</a>{body}</main></body></html>"""

if __name__ == '__main__':
    import sys; sys.path.insert(0, '/home/user/work')
    from variants3 import VARIANTS
    for v in VARIANTS:
        import os
        # A liegt im Hauptordner (wird beim Go-live zur Startseite), B als Vorschau im Unterordner
        if v['n'] == 'A':
            d, pre, home = '/home/user/work/site3', '', 'index.html'
        else:
            d, pre, home = '/home/user/work/site3/' + v['n'], '../', '../version-b-brief.html'
        os.makedirs(d, exist_ok=True)
        open(d + '/impressum.html', 'w').write(page('Impressum', IMP, v, pre, home))
        open(d + '/datenschutz.html', 'w').write(page('Datenschutz', DS, v, pre, home))
    print('ok')
