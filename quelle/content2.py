"""Inhalte Runde 2. Grundlage: CV-Entwurf, Gesamtbild, Präsentationen, Masterarbeit. Texte sind Platzhalter fürs Copywriting."""
import sys
sys.path.insert(0, '/home/user/work')
from content import SKILLS, RINGS, RING_SUB, JOBS, EDU, MAIL, ROLE

NAME = "Daniel Kufs&#8209;Anschau"
META = ["25 Jahre", "M.Sc. Digitales Management &amp; Leadership"]
INTRO = "Ich lerne am liebsten von Menschen: im Klassenzimmer, im Team, im Gespräch mit Nutzern."

ABOUT_SHORT = "Wenn mich ein Thema packt, gehe ich in die Tiefe, bis ich es verstanden habe und etwas daraus bauen kann. Seit 2021 arbeite ich an einer Grundschule, im Master habe ich diesen Blick auf digitale Produkte übertragen."
ABOUT_LONG = [
  "Ich habe Wirtschaftswissenschaften in Mainz und Digitales Management &amp; Leadership an der Hochschule Fresenius studiert. Parallel arbeite ich seit 2021 an einer Grundschule, zuerst als Teilhabeassistent, heute als Vertretungslehrer. Dort habe ich gelernt, genau hinzusehen: Wo bleibt jemand hängen, und was hilft wirklich?",
  "Im Master habe ich diesen Blick auf digitale Produkte übertragen. Mit Matchly habe ich eine App für Trainer im Amateurfußball gebaut und am Spieltag getestet. In meiner Masterarbeit habe ich untersucht, wann KI-Assistenten mit Gedächtnis helfen und wann sie in die Irre führen.",
  "Fast drei Jahre lang habe ich für ein ungarisches Theatertechnik-Unternehmen Angebote mit internationalen Lieferanten abgestimmt, auf Deutsch und Englisch. Ungarisch spreche ich fließend. Außerhalb der Arbeit spiele ich Fußball im Verein und laufe Marathon.",
]

INFO = ("Diese Seite ist eine Übersicht für alle, die mich kennenlernen wollen. Wer nur die Unterlagen braucht, lädt über die Knöpfe das Portfolio "
        "(Kurzanschreiben, Lebenslauf, Zeugnisse) oder nur den Lebenslauf herunter. Wer mehr wissen will, scrollt: erst was mich ausmacht und wie ich mit KI arbeite, "
        "dann mein Werdegang, zuletzt Projekte, die sich per Klick groß öffnen.")

KI = [
  ("Erforscht", [
     "<b>Masterarbeit, Note 1,0:</b> wann KI-Assistenten mit Gedächtnis helfen und wann sie in die Irre führen. Mit eigenem, prüfbarem Modell.",
     "<b>Forschungsprojekt KI-Monitor:</b> über 50 Unternehmen zur KI-Einführung angefragt, Interviewleitfaden und Fragebogen weiterentwickelt.",
  ]),
  ("Gebaut", [
     "<b>Matchly:</b> die App selbst in Lovable gebaut, an einem Kreisliga-Spieltag getestet, danach vereinfacht und schließlich gestoppt, weil der Markt zu klein war.",
     "<b>Kundenprojekt:</b> ein zweisprachiges Projekt-Dashboard (Deutsch und Ungarisch) in Lovable aufgesetzt.",
  ]),
  ("Im Alltag", [
     "Täglich Claude Code, ChatGPT und Gemini; NotebookLM für Recherche, Make.com für automatisierte Abläufe.",
     "In der Masterarbeit offengelegt, wofür ich KI genutzt habe und wofür nicht.",
  ]),
]
KI_TOOLS = "Claude Code, ChatGPT, Gemini, NotebookLM, Lovable, Make.com"

SEEK_LINE = "Ab Februar 2027 suche ich eine Festanstellung in Produkt, Strategie oder Operations."
SEEK = [
  "Ab Februar 2027 suche ich eine Festanstellung in Produkt, Strategie oder Operations, am liebsten in einem jungen, wachsenden Unternehmen.",
  "Ich suche eine Aufgabe, die mich fordert und fördert: viel Verantwortung früh, Menschen, von denen ich lernen kann, und Produkte, die echte Nutzer haben. Beim Ort bin ich offen.",
]

# Projekte: Abschnitte statt vieler Bilder
PROJECTS = [
  dict(id="ma", t="Masterarbeit: KI-Assistenten mit Gedächtnis", y="2026", ctx="Masterarbeit, Hochschule Fresenius",
       line="Ein eigenes Modell dafür, wann ein KI-Assistent mit Gedächtnis hilft und wann er in die Irre führt.",
       facts=[("Titel", "Chancen und Risiken von LLM-basierten Assistenzsystemen"), ("Einzelarbeit, 91 Seiten", ""), ("Note", "1,0")],
       lead=("ma-modell", "Abbildung 1 der Masterarbeit, eigene Darstellung: Modell der bedingten und episodenübergreifenden Interaktionslogik. Drei Ebenen (soziale Deutung, Information und System, epistemische Nutzerebene), zwei Nutzungsepisoden und vier Prüfstellen Gate A bis D. Am Ende steht angemessenes, zu hohes oder zu geringes Vertrauen in die Antwort."),
       zoom=True, extra=[],
       secs=[
         ("Die Frage", ["Viele Menschen fragen KI-Assistenten inzwischen auch privat um Rat, und die Systeme merken sich Informationen über einzelne Gespräche hinaus. Ich wollte wissen, wie drei Dinge zusammenhängen, nämlich dass Nutzer dem System menschliche Eigenschaften zuschreiben, dass es sich an sie erinnert und dass Antworten zu gefällig oder zu überzeugend ausfallen, und welche Chancen und Risiken daraus folgen."]),
         ("Vorgehen", ["Eine theoretisch-konzeptionelle Literaturarbeit. Ich habe Befunde aus Psychologie, Mensch-Computer-Interaktion, Informationssystemforschung und aktueller LLM-Forschung gesammelt, nach ihrer Beweiskraft bewertet und zu einem eigenen Modell verbunden."]),
         ("Aufbau", ["__LIST__Einleitung und Methode", "Gegenstand: KI-Assistenten in privater, wiederholter Nutzung", "Drei Wirkmechanismen: soziale Zuschreibung, Gedächtnis, Fehlkalibrierung", "Das Modell: Übergänge, Belege, Grenzen", "Chancen und Risiken", "Fazit und Ausblick"]),
         ("Ergebnis", ["Die drei Mechanismen bilden keine automatische Kette. Sie liegen auf verschiedenen Ebenen und sind über eigene Übergänge verbunden, die auch ausbleiben oder korrigiert werden können. Das Gedächtnis verbindet Gespräche zeitlich, legt aber nicht fest, ob das hilft oder schadet.",
                       "Daraus folgen drei Spannungsfelder: Kontinuität oder veraltete Annahmen, passende Antworten oder überzeugend falsche, ergänzende Unterstützung oder der falsche Ratgeber. Das Modell sagt nichts pauschal voraus, sondern macht prüfbar, unter welchen Bedingungen was passiert."]),
       ]),
  dict(id="matchly", t="Matchly", y="2025 – 2026", ctx="Master, Mensch-Computer-Interaktion",
       line="Eine Tracking-App für Trainer im Amateurfußball, die ich gebaut, an einem Spieltag getestet und dann bewusst gestoppt habe.",
       facts=[("Team", "zu dritt"), ("Mein Teil", "Idee, Steuerung, Bau in Lovable"), ("Note", "1,3")],
       lead=("m-tablet", "Matchly auf dem Tablet während eines Spiels: das Spielfeld in 18 Zonen, darunter Knöpfe für Tor, Schuss, Foul, Einwurf und Ballbesitzwechsel."),
       extra=[("m-proto", "Folie aus der Abschlusspräsentation: der Prototyp.")],
       secs=[
         ("Worum es ging", ["Im Amateurfußball analysieren Trainer ihre Spiele meist aus dem Gedächtnis. Der Vereinsalltag ist oft noch analog, und Ehrenamtliche haben wenig Zeit. Eine alltagstaugliche digitale Lösung für diesen Bereich fehlte."]),
         ("Was wir gemacht haben", ["Wir haben mit Vorstand, Trainern und Spielern gesprochen, Personas und eine Empathy Map erstellt und bestehende Apps verglichen. Ein Satz aus den Gesprächen hat das Design geprägt: Während des Spiels hat ein Trainer anderes zu tun, als eine App zu bedienen.",
                                    "Daraus entstand ein Prototyp, den ich in Lovable gebaut habe: ein Spielfeld in Zonen, ein Tippen pro Ereignis und eine Auswertung live während des Spiels."]),
         ("Ergebnis", ["Im Test bei einem Kreisligaspiel lief die App fehlerfrei, verlangte aber zu viel Aufmerksamkeit. Wir haben den Aufbau deutlich vereinfacht. Gestoppt haben wir das Projekt, weil zu wenige Vereine dafür zahlen würden."]),
       ]),
  dict(id="newcar", t="NewCar", y="2026", ctx="Master, Business Consulting",
       line="Fallstudie: Markteintritt eines fiktiven Autoherstellers in Deutschland. Analyse, Empfehlung, Roadmap und Angebot.",
       facts=[("Team", "zu dritt"), ("Note", "1,0")],
       lead=("n-sum", "Management Summary: drei Kernaussagen zum Markteintritt."),
       extra=[("n-road", "Roadmap von der Entscheidung bis zur ersten Zulassung.")],
       secs=[
         ("Der Auftrag", ["Eine Fallstudie im Master: Ein fiktiver chinesischer Autohersteller will nach Deutschland. Als Beratungsteam sollten wir in einem Mandat von drei Monaten klären, ob und wie."]),
         ("Was wir gemacht haben", ["Vier Arbeitspakete, eine Empfehlung: Marktanalyse mit PESTEL, Porter’s Five Forces, SWOT und Szenarien, ein Abgleich des Portfolios, fünf strategische Optionen im Vergleich und eine Roadmap mit Verantwortlichkeiten."]),
         ("Empfehlung", ["Unsere Empfehlung war, einzusteigen, aber fokussiert, mit einem Hybrid-SUV in der oberen Mittelklasse, über Firmenflotten und Leasing und mit einem europäischen Partner statt mit eigenem E-Auto-Import. Gründe waren unter anderem EU-Strafzölle auf E-Autos aus China und der hohe Anteil gewerblicher Hybrid-Zulassungen.",
                         "Dazu eine Roadmap über 13 Meilensteine, ein KPI-Dashboard, eine RACI-Matrix und ein Beratungsangebot über 248.430 Euro netto."]),
       ]),
  dict(id="initium", t="INITIUM", y="Master", ctx="Master, Case Study Digitale Geschäftsmodelle",
       line="Eine neue Produktkategorie für den L’Oréal Brandstorm, als theoretische Ausarbeitung.",
       facts=[("Team", "zu dritt"), ("Mein Teil", "operative Umsetzung"), ("Art", "theoretische Ausarbeitung"), ("Note", "1,3")],
       lead=("i-cat", "Folie: die neue Kategorie Scent Reset."), extra=[],
       secs=[
         ("Die Idee", ["Viele wechseln mehrmals am Tag die Situation, aber nicht den Duft, weil der alte noch auf Haut und Kleidung liegt. Der Markt kennt das Auftragen, nicht das Wechseln. INITIUM ist ein Reset zwischen zwei Düften: ein Spray für die Haut und Streifen für die Kleidung."]),
         ("Was wir ausgearbeitet haben", ["Problem und Zielgruppe, die Funktionsweise beider Produkte, eine KI-gestützte Analyse von Duftmustern als technische Basis und ein Refill-Geschäftsmodell: einmal das Set kaufen, danach nur nachfüllen. Dazu KPIs wie Wiederkaufrate und Nutzungshäufigkeit."]),
         ("Einordnung", ["Eine theoretische Ausarbeitung für den Wettbewerb, kein entwickeltes Produkt. Mein Teil war die operative Umsetzung."]),
       ]),
  dict(id="daimler", t="Naturrisiken bei Daimler Truck", y="Master", ctx="Master, Digitales Nachhaltigkeitsmanagement",
       line="Naturbezogene Risiken an drei Standorten nach dem LEAP-Ansatz bewertet.",
       facts=[("Team", "zu dritt"), ("Note", "1,0")],
       lead=("d-key", "Folie: neun Kernaussagen der Analyse."), extra=[],
       secs=[
         ("Worum es ging", ["Wie abhängig ist ein Lkw-Konzern von der Natur, und wo gefährdet sie sein Geschäft? Wir haben Daimler Truck mit dem LEAP-Ansatz der TNFD untersucht: lokalisieren, bewerten, einschätzen, vorbereiten."]),
         ("Was wir gemacht haben", ["Zuerst das Geschäftsmodell und die Wertschöpfung modelliert, auf Basis des Geschäftsberichts 2024. Dann drei Standorte mit unterschiedlicher Rolle analysiert: die Zentrale in Stuttgart, die Ersatzteillogistik in Milton Keynes und das Werk in São Bernardo do Campo.",
                                    "Für jeden Standort haben wir Abhängigkeiten und Auswirkungen mit dem WWF Biodiversity und Water Risk Filter und ENCORE auf einer Skala von 1 bis 5 bewertet, etwa Hitzestress, Wasserstress und Überflutung."]),
         ("Ergebnis", ["Neun Kernaussagen und Handlungsempfehlungen je Standort, jeweils mit Kennzahlen: von Natur-Governance im Vorstand über Gebäudeanpassung bis zu Partnerstandards in der Lieferkette. Die wichtigste Empfehlung war, Naturkapital in Zielsystem, Governance und Reporting zu verankern."]),
       ]),
  dict(id="klinik", t="Digitalstrategie für ein Krankenhaus", y="Master", ctx="Master, Digitale Transformation",
       line="Reifegrad bestimmt, Use Cases abgeleitet, Roadmap gebaut.",
       facts=[("Team", "zu dritt"), ("Note", "1,0")],
       lead=("k-reif", "Folie: Reifegradmodell mit dem Ist-Zustand der Klinik."), extra=[],
       secs=[
         ("Ausgangslage", ["Ein fiktives, mittelgroßes Krankenhaus nach dem Vorbild eines realen Klinikums, mit zu wenig Personal, viel Verwaltung und Systemen, die nicht miteinander sprechen."]),
         ("Was wir gemacht haben", ["Den Reifegrad in mehreren Dimensionen bestimmt, eine SWOT-Analyse erstellt, ein Leitbild formuliert und vier Handlungsfelder abgeleitet. Daraus drei Use Cases mit Kennzahlen: eine Patientenplattform, automatisierte Rechnungsabwicklung und Telemedizin mit Fernüberwachung."]),
         ("Ergebnis", ["Eine schrittweise Roadmap, kurz-, mittel- und langfristig. Ausgangspunkt war der Befund, dass mehr als 70 Prozent aller Digitalisierungsprojekte scheitern."]),
       ]),
  dict(id="pawship", t="PawShip", y="Master", ctx="Master, Creative Tools & Design Thinking",
       line="Eine Matching-App, die Tierheimhunde und Menschen zusammenbringt.",
       facts=[("Team", "im Team"), ("Note", "1,3")],
       lead=("p-end", "Entwürfe der App-Screens von PawShip."), extra=[],
       secs=[
         ("Worum es ging", ["Eine Vermittlungsplattform für die Adoption von Tierheimhunden, die Menschen und Hunde nach Lebensumständen zusammenbringt."]),
         ("Was wir gemacht haben", ["Den Design-Thinking-Prozess einmal ganz durchlaufen: Personas, Customer Journey, Funktionen wie Profil, Swipe-Matching und Nachrichten, bis zu ersten Screens für ein MVP."]),
       ]),
]
