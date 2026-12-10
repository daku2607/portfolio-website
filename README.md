# Website Daniel Kufs-Anschau

Persönliche Portfolio-Website (One-Pager). Statisch, kein Framework nötig.

## Design-Skills in `.claude/skills/`

Auswahl nach skills.sh-Trending (Woche bis 04.12.2026), Sicherheitsprüfungen und Eignung für eine persönliche Seite.

| Skill | Quelle | Lizenz | Wofür |
| --- | --- | --- | --- |
| frontend-design | anthropics/skills | Apache 2.0 | Designrichtung, weg von KI-Standards |
| impeccable | pbakaus/impeccable | Apache 2.0 | Gestalten, Kritik, Feinschliff; erkennt KI-Muster |
| emil-design-eng | emilkowalski/skill | MIT | Details, Übergänge, Interaktionen |
| web-design-guidelines | vercel-labs/agent-skills | MIT | Prüfung gegen Vercels Interface-Richtlinien |
| fixing-accessibility | ibelick/skills | MIT | Barrierefreiheit prüfen |
| fixing-metadata | ibelick/skills | MIT | Titel, Beschreibung, LinkedIn-Vorschaukarte |

Bewusst nicht enthalten: taste-skill (Sicherheitsprüfung "Fail" bei Gen Agent Trust Hub), ui-ux-pro-max (eher Durchschnitt), Stil-Pakete mit fertigen Looks.

Hinweis impeccable: lädt beim ersten Aufruf ein Hilfsprogramm von den offiziellen GitHub-Releases (per Prüfsumme abgesichert). Ohne das Programm läuft der Skill im eingeschränkten Modus weiter.

## Aufbau

- `site/` ist die fertige Website. Genau dieser Ordner wird veröffentlicht. Die Startseite ist `index.html`, dazu kommen Impressum, Datenschutz, Bilder, lokale Schriften, die beiden PDFs und die Vorschau der Kundenseite (`yc/`).
- `quelle/` enthält die Python-Skripte, mit denen die Seite erzeugt wird. Cloudflare liest diesen Ordner nicht.

## Veröffentlichung über Cloudflare

Der Cloudflare-Worker `daniel-kufs-anschau` ist mit diesem Repo verbunden (Workers Builds). Jeder Push auf `main` geht automatisch live. Die Einstellungen stehen in `wrangler.jsonc`: Der Worker hat kein eigenes Skript und liefert nur die Dateien aus `site/` aus.
