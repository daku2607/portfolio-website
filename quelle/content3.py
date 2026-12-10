"""Inhalte Runde 3. Grundlage: Persönliches Bewerbungsprofil und Lebenslauf vom 09.12.2026, frühere Unterlagen."""
import sys
sys.path.insert(0, '/home/user/work')
from content2 import PROJECTS as P2, MAIL, NAME, RINGS, RING_SUB

META = ["25 Jahre", "M.Sc. Digitales Management &amp; Leadership"]
SEEK_LINE = "Ab sofort suche ich eine Festanstellung. Beim Ort bin ich offen."
INTRO = "Ich bin neugierig, will verstehen, wie Dinge funktionieren, und lerne jeden Tag dazu. Dafür suche ich ein Arbeitsumfeld, dem das genauso wichtig ist."

ABOUT_SHORT = ("Ich arbeite mich gern tief in Themen ein, besonders dort, wo Menschen, Technik, Prozesse und Geschäftsmodelle zusammenkommen. "
               "Dabei hinterfrage ich Annahmen und suche die Zusammenhänge. Am meisten interessiert mich, wie aus einer Überlegung etwas praktisch Nutzbares wird.")
ABOUT_LONG = [
  "Nach dem Bachelor in Wirtschaftswissenschaften in Mainz habe ich den Master Digitales Management &amp; Leadership an der Hochschule Fresenius mit 1,4 abgeschlossen. "
  "Im Studium hat mich immer mehr die Frage beschäftigt, wie Technologie das Handeln von Menschen und Unternehmen verändert.",
  "Dieser Frage bin ich von zwei Seiten nachgegangen. In der Masterarbeit (1,0) ging es um die Interaktion zwischen Mensch und KI-Assistent. "
  "Als wissenschaftlicher Mitarbeiter im Forschungsprojekt KI-Monitor habe ich gesehen, wie Unternehmen KI einführen.",
  "Eine ganz andere Perspektive gibt mir seit 2021 die Arbeit an einer Grundschule, erst in der Begleitung einzelner Schüler, dann als Vertretungslehrer, heute auch in der Ganztagsbetreuung. "
  "Dort lerne ich bis heute, Situationen aus mehreren Blickwinkeln zu sehen, meine Sprache an mein Gegenüber anzupassen und Verantwortung für andere zu übernehmen. "
  "Weil Kinder so unterschiedlich denken und reagieren, stellt mich diese Arbeit immer wieder vor die Frage, wie ich selbst handle.",
  "Daneben habe ich über fast drei Jahre hinweg projektbasiert für ein ungarisches Theatertechnik-Unternehmen Angebote mit Lieferanten abgestimmt, auf Deutsch und auf Englisch. "
  "Ungarisch spreche ich fließend. In meiner Freizeit spiele ich Fußball im Verein und mache viel Ausdauersport.",
]

SEEK_TITLE = "Was ich suche"
SEEK_INTRO = ("Ab sofort suche ich eine Festanstellung für den Berufseinstieg, in der ich meine bisherigen Erfahrungen zusammenführen kann. "
              "Ich möchte verstehen, wie Unternehmen funktionieren, wie Entscheidungen entstehen und wie aus Ideen tragfähige Produkte oder Prozesse werden, "
              "und dabei an der Umsetzung mitarbeiten.")
SEEK_FIELDS = [
  "Beratung, als Junior Consultant oder Associate",
  "Unternehmensentwicklung, Business Development, Strategy &amp; Operations",
  "Projekt- und Produktmanagement",
  "Gründernahe Rollen, zum Beispiel Founder’s Associate",
  "Einstiegsrollen rund um Digitalisierung, KI und Transformation",
]
SEEK_OUTRO = ("Wichtiger als der Titel ist mir das Umfeld. Ich möchte KI im Alltag nutzen und ihren Einsatz mitgestalten, von Menschen lernen, die für ihre Arbeit brennen, "
              "und an Aufgaben arbeiten, deren Sinn ich nachvollziehen kann.")

INFO_TITLE = "Wofür ist diese Seite?"
INFO = [
  "Die Seite zeigt, wer ich bin, wie ich arbeite und was ich suche.",
  "Wer nur die Unterlagen braucht, lädt das Portfolio oder den Lebenslauf als PDF.",
  "Die Punkte bei „Was macht mich aus“ zeigen per Klick, woher sie kommen.",
  "Der Werdegang folgt meinem Lebenslauf, ergänzt um meine eigenen Kundenprojekte.",
  "Projekte öffnen sich per Klick mit allen Details.",
]

# Ringe: Plätze stehen fest, jeder Punkt bleibt auf seinem Ring
SKILLS = [
  [  # Wie ich bin
    ("Neugierig", None, "Vom Wirtschaftsstudium über die Grundschule bis zur KI-Forschung wollte ich immer wissen, warum etwas so ist, wie es ist.", None),
    ("Verlässlich", None, "Zwei Schuljahre als Teilhabeassistent an der Seite eines Schülers, seit 2023 Vertretungslehrer an derselben Schule.", None),
    ("Ehrgeizig im Team", None, "Fußball im Verein und vier Jahre ehrenamtliche Leitung einer Fußball-AG.", None),
    ("Diszipliniert", None, "Auf einen Marathon bereitet man sich über Monate vor, meist allein.", None),
    ("Geduldig", None, "Seit 2021 arbeite ich an einer Grundschule. Kinder lernen in ihrem eigenen Tempo, und Erklären braucht manchmal den dritten Anlauf.", None),
  ],
  [  # Wie ich arbeite
    ("Empathisch", None, "An der Grundschule lerne ich, zu verstehen, wie jemand denkt und wo er hängen bleibt, und meine Sprache daran anzupassen.", None),
    ("Kommunikativ", None, "Bei R-FER TERV habe ich Angebote mit Lieferanten abgestimmt, auf Deutsch und Englisch. In Teamprojekten habe ich Aufgaben klar verteilt.", None),
    ("Anpassungsfähig", None, "Matchly nach dem Feldtest deutlich vereinfacht, statt am ersten Entwurf festzuhalten.", None),
    ("Eigenständig", None, "Die Idee zu Matchly kam von mir. Heute baue ich Websites für eigene Kunden.", None),
  ],
  [  # Was ich kann
    ("Nutzerforschung", "Nutzerforschung und Design Thinking", "Bei Matchly und PawShip haben wir Personas und eine Empathy Map erstellt und mit Nutzern gesprochen, bevor etwas gebaut wurde.", "Creative Tools &amp; Design Thinking, Human-Computer Interaction, Empirische Methoden"),
    ("Prototyping mit KI", None, "Matchly in Lovable gebaut und an einem Spieltag getestet, eine Landingpage mit Claude umgesetzt.", "Creative Tools &amp; Design Thinking: UX-Design und Prototyping"),
    ("Marktanalyse", "Markt- und Wettbewerbsanalyse", "Für NewCar habe ich den Markteintritt mit PESTEL, Porter und SWOT untersucht, für INITIUM den Markt im L’Oréal Brandstorm.", "Agiles Produkt- &amp; Innovationsmanagement, Digitales Marketing &amp; E-Commerce"),
    ("Projektplanung", "Projektplanung mit Roadmaps, RACI und Kennzahlen", "Für NewCar eine Roadmap über 13 Meilensteine mit RACI-Matrix und KPI-Dashboard, Kennzahlen auch in den Projekten zum Krankenhaus und zu Daimler Truck.", "Business Planning &amp; Finance, Web-Analytics"),
    ("KI und Sprachmodelle", None, "Meine Masterarbeit handelt von KI-Assistenten mit Gedächtnis, dazu kommt das Forschungsprojekt KI-Monitor. Im Alltag nutze ich Claude, ChatGPT und Gemini.", "Digitale Transformation, Case Study: Digitale Geschäftsmodelle"),
    ("Storylining", "Präsentation und Storylining", "Academic Consulting Bootcamp und jede Abschlusspräsentation im Master, vom Management Summary bis zum Angebot.", "Creative Tools &amp; Design Thinking: Storytelling"),
  ],
]
LANGS = [("Deutsch", "Muttersprache"), ("Ungarisch", "fließend"), ("Englisch", "gut")]

KI = [
  ("Erforscht", [
     "<b>Masterarbeit, Note 1,0:</b> wann KI-Assistenten mit Gedächtnis helfen und wann sie in die Irre führen. Dafür habe ich ein eigenes, prüfbares Modell entwickelt.",
     "<b>Forschungsprojekt KI-Monitor:</b> über 50 Unternehmen zur KI-Einführung angefragt, Interviewleitfaden und Fragebogen weiterentwickelt.",
  ]),
  ("Gebaut", [
     "<b>Matchly:</b> die App selbst in Lovable gebaut, an einem Spieltag getestet, danach vereinfacht und gestoppt, weil der Markt zu klein war.",
     "<b>Für Kunden:</b> eine Landingpage für ein Kosmetikstudio mit Claude umgesetzt, ein zweisprachiges Projekt-Cockpit in Lovable aufgebaut.",
  ]),
  ("Im Alltag", [
     "Täglich Claude, ChatGPT und Gemini. NotebookLM für Recherche, Make.com für automatisierte Abläufe.",
  ]),
]

JOBS = [
  ("seit 2026", "Eigene Kundenprojekte", "Selbstständig, neben der Schule", ["Eine Landingpage für ein Kosmetikstudio und eine Website mit Online-Buchung für eine Veranstaltung in Ungarn."], False),
  ("05/2026 – 08/2026", "Wissenschaftlicher Mitarbeiter", "Forschungsprojekt KI-Monitor, Hochschule Fresenius, Wiesbaden", ["Unternehmen und Ansprechpartner recherchiert und telefonisch oder schriftlich für Interviews zur KI-Einführung angefragt.", "Interviewleitfaden und Online-Fragebogen weiterentwickelt, erste Ergebnisse strukturiert und einen qualitativen Codierungsansatz erarbeitet."], True),
  ("04/2023 – 01/2026", "Projektassistenz Theatertechnik", "R-FER TERV Kft., Csomád, Ungarn (projektbasiert)", ["Internationale Angebotsprozesse eigenständig begleitet: technische Anforderungen, Spezifikationen und Preise mit Lieferanten auf Deutsch und Englisch geklärt und Angebote bis zur finalen Abstimmung koordiniert."], False),
  ("seit 11/2026", "Ganztagsbetreuung „Tigerhöhle“", "Johannes-de-Laspée-Schule, Johannisberg (Minijob)", [], False),
  ("seit 09/2023", "Vertretungslehrer", "Johannes-de-Laspée-Schule, Johannisberg", ["Vorbereitete Unterrichtseinheiten in allen Fächern der Klassen 1 bis 4 eigenständig durchgeführt."], False),
  ("11/2021 – 08/2023", "Teilhabeassistenz", "Johannes-de-Laspée-Schule, Johannisberg", ["Schüler von Klasse 2 bis 4 individuell begleitet: Konflikte gelöst, emotional stabilisiert und mit Lehrkräften und der zuständigen Behörde abgestimmt."], False),
  ("2017 – 2021", "Leitung einer Fußball-AG", "Ehrenamtlich", [], False),
]
EDU = [
  ("09/2024 – 08/2026", "M.Sc. Digitales Management &amp; Leadership", "Hochschule Fresenius, Wiesbaden", ["Abschlussnote 1,4, Masterarbeit 1,0. Strategisches Management und Unternehmensführung, digitale Geschäftsmodelle, Transformation, Marketing und E-Commerce, Unternehmensberatung.", "Masterarbeit: „Chancen und Risiken von LLM-basierten Assistenzsystemen“."], False),
  ("10/2019 – 10/2023", "B.Sc. Wirtschaftswissenschaften", "Johannes Gutenberg-Universität Mainz", [], False),
  ("seit 03/2025", "Ludwig Fresenius Talentnetzwerk", "Förderprogramm der Hochschule Fresenius", [], False),
  ("2025", "Weiterbildung", "Academic Consulting Bootcamp (Fresenius und PioneerLab), Projektmanagement-Workshop, Excel Intensiv", [], False),
]

YC = dict(id="yc", t="Landingpage für ein Kosmetikstudio", y="2026", ctx="Kundenprojekt, YC Cosmetics",
  line="Landingpage für ein ausgewähltes Angebot des Studios, ausgerichtet auf Vertrauen, offene Fragen und den Weg zur Buchung.",
  facts=[("Kunde", "YC Cosmetics, Johannisberg"), ("Angebot", "Laser-Haarentfernung"), ("Umsetzung", "mit Claude")],
  lead=("yc-d", "Der Einstieg der Landingpage von YC Cosmetics: Überschrift, Foto der Inhaberin und der Knopf für die kostenlose Beratung."),
  live="yc/index.html", extra=[],
  secs=[
    ("Die Aufgabe", ["Das Studio bietet viele Behandlungen an. Für eine davon, die Laser-Haarentfernung, sollte es eine eigene Seite geben, die Interessierte bis zur Buchung einer kostenlosen Beratung führt."]),
    ("Wie die Seite aufgebaut ist", ["__LIST__Ein klarer Einstieg mit der Inhaberin im Bild und einem Buchungsknopf", "Vertrauen durch Zertifizierung, Erfahrung und echte Bewertungen", "Ablauf und Kosten so erklärt, dass keine Frage offen bleibt", "Antworten auf häufige Fragen, danach noch einmal der Buchungsknopf"]),
    ("Mein Teil", ["Aufbau, Texte und Gestaltung zusammen mit der Inhaberin abgestimmt und mit Claude umgesetzt, auf schnelle Ladezeit und das Handy optimiert."]),
  ])

EVENT = dict(t="Website mit Online-Buchung für eine Veranstaltung in Ungarn", y="in Arbeit",
  text=("Eine Landingpage mit allen Infos zur Veranstaltung und eine Ticketbuchung über ein eigenes Buchungssystem. "
        "Damit alle Beteiligten den Überblick behalten, habe ich in Lovable ein Projekt-Cockpit auf Deutsch und Ungarisch gebaut, mit Aufgaben, Wochensprints und Meilensteinen."))

PROJECTS = [YC] + [p for p in P2]
for p in PROJECTS:
    if p['id'] == 'matchly':
        p['facts'] = [("Team", "zu dritt"), ("Mein Teil", "Idee, Steuerung, Bau in Lovable"), ("Note", "1,3")]

for p in PROJECTS:
    if p['id'] == 'klinik':
        p['secs'] = [(h, [x.replace('Ausgangspunkt war der Befund, dass mehr als 70 Prozent', 'Ausgangspunkt war ein oft zitierter Befund: Mehr als 70 Prozent') for x in ps]) for h, ps in p['secs']]
