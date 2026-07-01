# Agentic Product Management (APM)

Ein KI-gestütztes System, das den Lean-Product-Prozess automatisiert: spezialisierte
Agenten erzeugen und pflegen Hypothesen, Experimente, Marktanalysen, Prototypen-Assets,
Landing Pages und Validierungsergebnisse. Ein Web-Dashboard macht den gesamten
Fortschritt sichtbar und steuerbar.

> **Live-Betrieb:** Die produktive Instanz wird auf der Abacus.AI-Plattform gehostet und
> deployt. Dieses Repository ist eine **versionierte Sicherung / Spiegelung** des
> Projektstands (Quelltext, Agenten, Dokumentation) und dient der Nachvollziehbarkeit
> sowie der lokalen Entwicklung.

---

## Repository-Struktur

```
.
├── nextjs_space/        # Die Web-Anwendung (Dashboard + öffentliche Landing Pages)
│   ├── app/             # Seiten & API-Routen
│   ├── components/      # UI-Komponenten
│   ├── lib/             # Hilfsfunktionen, DB-Client, Auth
│   ├── prisma/          # Datenbank-Schema
│   ├── scripts/         # Seed-Skript
│   ├── public/          # Statische Assets & System-Dokumentation
│   └── .env.example     # Vorlage für Umgebungsvariablen
├── agents/              # Python-Agenten (geplante Hintergrund-Jobs)
└── docs/
    ├── playbooks/       # 14 Playbooks (Markdown)
    └── reports/         # Generierte Agenten-Reports (Markdown)
```

---

## Technologie-Stack

- **Web-App:** Next.js 14 (App Router), React, TypeScript, Tailwind CSS
- **Datenbank:** PostgreSQL via Prisma ORM
- **Authentifizierung:** NextAuth (E-Mail/Passwort + optional Google SSO)
- **Agenten:** Python (psycopg2 für DB-Zugriff, requests für Plattform-APIs)

---

## Lokales Setup (Web-App)

Voraussetzungen: Node.js 18+, Yarn, eine erreichbare PostgreSQL-Datenbank.

```bash
cd nextjs_space

# 1. Abhängigkeiten installieren
yarn install

# 2. Umgebungsvariablen anlegen
cp .env.example .env
#   -> anschließend .env mit echten Werten füllen (DATABASE_URL, NEXTAUTH_SECRET, ...)

# 3. Prisma-Client generieren & Schema in die DB bringen
yarn prisma generate
yarn prisma db push

# 4. (Optional) Beispieldaten einspielen
yarn prisma db seed

# 5. Entwicklungsserver starten
yarn dev
```

Danach ist die App unter http://localhost:3000 erreichbar.

---

## Agenten (Python)

Die Skripte im Ordner `agents/` laufen im Live-Betrieb als geplante Aufgaben und
aktualisieren die Datenbank (z. B. Hypothesen aktivieren, Experimente starten,
Landing Pages erzeugen, Reports & E-Mail-Zusammenfassungen versenden).

Sie benötigen dieselbe `DATABASE_URL` sowie ggf. `ABACUSAI_API_KEY` / `WEB_APP_ID`
wie die Web-App. Beispiel:

```bash
cd agents
pip install psycopg2-binary requests
DATABASE_URL="postgresql://..." python progression_agent.py
```

> Hinweis: Im Live-Betrieb werden diese Agenten von der Plattform orchestriert.
> Lokal dienen sie vor allem dem Verständnis und Test einzelner Schritte.

---

## Playbooks

Die fachliche Grundlage des Systems liegt in `docs/playbooks/`:

| Nr. | Playbook |
|-----|----------|
| 00 | Playbook-Index |
| 01 | Marktforschung und Discovery |
| 02 | Hypothesen und Experiment-Design |
| 03 | Prototyping, Assets und Content |
| 04 | Go-to-Market und Nutzerakquise |
| 05 | Validierung und Insights |
| 06 | Product Delivery |
| 07 | Orchestrierung und Fortschritt |
| 08 | Backlog und Sprint-Planung |
| 09 | Implementierung und QA |
| 10 | Release und Rollout |
| 11 | Post-Launch-Messung |
| 12 | Iteration und Skalierung |
| 13 | Marketing und Sales-Enablement |

Unter `docs/reports/` liegen die von den Agenten generierten Tages- und
Management-Reports als Markdown.

---

## Sicherheit

Es gehören **keine** echten Zugangsdaten ins Repository. Die Datei `.env` ist über
`.gitignore` ausgeschlossen; als Vorlage dient `nextjs_space/.env.example`.

---

_© InsightArcs — Agentic Product Management._
