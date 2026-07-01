# Agentic Product Management (APM)

**Ein KI-gestütztes System zur autonomen Produktvalidierung nach dem Lean Product Process**

---

## Was ist Agentic PM?

Agentic PM ist ein System, das den **Lean Product Process** (nach Dan Olsen) mit autonomen KI-Agenten automatisiert. Anstatt dass Produktteams manuell Marktforschung betreiben, Hypothesen formulieren, Experimente entwerfen und Ergebnisse auswerten, übernimmt eine Flotte von **8 spezialisierten KI-Agenten** diese Arbeit – strukturiert, datengetrieben und rund um die Uhr.

Das Ziel: Von der Produktidee zur validierten (oder verworfenen) Entscheidung – mit minimalem manuellem Aufwand.

---

## Architektur-Überblick

```
┌─────────────────────────────────────────────────────────┐
│                    Web-Dashboard                         │
│              agenticpm.insightarcs.com                    │
│  ┌──────────┬──────────┬───────────┬──────────────────┐  │
│  │ Hypothe- │ Experi-  │  Market   │   Validierung    │  │
│  │   sen    │  mente   │  Intel    │   & Metriken     │  │
│  └──────────┴──────────┴───────────┴──────────────────┘  │
└──────────────────────┬───────────────────────────────────┘
                       │ REST API
                       ▼
┌──────────────────────────────────────────────────────────┐
│                  PostgreSQL-Datenbank                     │
│  Hypothesis │ Experiment │ MarketInsight │ ValidationResult│
└──────────────────────┬───────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
   ┌─────────┐   ┌─────────┐   ┌─────────┐
   │ Agent 1 │   │ Agent 2 │   │ Agent N │   ← Scheduled Tasks
   │ (04:00) │   │ (06:00) │   │ (22:00) │      (Abacus.AI)
   └─────────┘   └─────────┘   └─────────┘
```

---

## Die 8 Agenten im Tagesrhythmus

Jeder Agent läuft als Scheduled Task auf der Abacus.AI-Plattform und hat eine klar definierte Rolle im Produktentwicklungszyklus:

| Zeit (UTC) | Agent | Aufgabe |
|---|---|---|
| **04:00** | **Market Intelligence** | Recherchiert Markttrends, Wettbewerber und Zielgruppen-Insights. Schreibt strukturierte Erkenntnisse in die Datenbank. |
| **06:00** | **Hypothesen-Verfeinerung** | Nimmt manuell eingetragene Produktideen und reichert sie mit passenden Experimenten an (Landing Page Tests, Smoke Tests, Surveys etc.). |
| **08:00** | **Prototype & Assets** | Erstellt Landing-Page-Konzepte, Werbetexte, E-Mail-Vorlagen und Marketing-Material für aktive Experimente. |
| **10:00** | **Growth & Akquise** | Entwickelt Wachstumsstrategien, Kanal-Empfehlungen und Akquisitionspläne für validierte Hypothesen. |
| **12:00** | **Interview & Insights** | Führt qualitative Musteranalysen über alle Validierungsdaten hinweg durch. Erkennt Trends und Widersprüche. |
| **14:00** | **Product Delivery** | Generiert Produktspezifikationen, Feature-Roadmaps und Preismodelle für validierte Ideen. |
| **20:00** | **Validation & Testing** | Analysiert Experiment-Metriken, bewertet Ergebnisse und aktualisiert Hypothesen-Status (VALIDIERT / VERWORFEN). |
| **22:00** | **Orchestrator** | Führt System-Health-Checks durch, priorisiert den Backlog und erstellt eine tägliche Executive Summary. |

---

## Datenmodell

Das System arbeitet mit fünf Kern-Entitäten:

- **Hypothesis** – Eine Produktannahme mit Zielgruppe, Erfolgskriterien und Priorität.  
  Status-Lifecycle: `ENTWURF` → `AKTIV` → `VALIDIERT` / `VERWORFEN`

- **Experiment** – Ein konkreter Test zur Überprüfung einer Hypothese (z.B. Landing Page Test, A/B Test, Survey).  
  Status-Lifecycle: `GEPLANT` → `LAUFEND` → `ABGESCHLOSSEN`

- **MarketInsight** – Strukturierte Markterkenntnisse (Trends, Wettbewerber, Zielgruppen-Analysen).

- **ValidationResult** – Quantitative Ergebnisse eines Experiments mit Score, Metriken und Fazit.

- **AgentLog** – Chronologisches Protokoll aller Agenten-Aktivitäten.

---

## Workflow: Von der Idee zur Entscheidung

```
  ┌──────────────┐
  │  Produktidee  │  ← Manuell vom Nutzer eingegeben
  │  (Hypothese)  │
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  Verfeinerung │  ← Agent: Zielgruppe schärfen,
  │  + Experimente│     2-3 Tests entwerfen
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  Prototyping  │  ← Agent: Landing Pages, Werbetexte,
  │  & Assets     │     Marketing-Material erstellen
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  Validierung  │  ← Agent: Metriken analysieren,
  │  & Testing    │     Conversion, Engagement bewerten
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  Entscheidung │  → VALIDIERT: Weiter zu Delivery
  │               │  → VERWORFEN: Lernings dokumentiert
  └──────────────┘
```

Parallel dazu läuft kontinuierlich:
- **Market Intelligence** liefert frische Erkenntnisse
- **Growth** plant Akquise-Strategien für validierte Ideen
- **Interview & Insights** erkennt qualitative Muster
- **Orchestrator** hält das Gesamtsystem synchron

---

## Dashboard

Das Web-Dashboard unter [agenticpm.insightarcs.com](https://agenticpm.insightarcs.com) bietet:

- **Übersicht** – KPI-Cards, Agenten-Status, Charts zur Hypothesen-Verteilung
- **Hypothesen** – Erstellen, filtern, Status verwalten, Experimente einsehen
- **Experimente** – Laufende Tests mit Zeiträumen und verknüpften Hypothesen
- **Market Intelligence** – Durchsuchbare Sammlung aller Markt-Insights
- **Validierung** – Metriken-Dashboard mit Score-Verteilung und Radar-Charts
- **Agenten-Log** – Chronologisches Aktivitätsprotokoll aller Agenten

---

## Technologie-Stack

| Komponente | Technologie |
|---|---|
| Frontend | Next.js 14 (App Router), React, Tailwind CSS, recharts |
| Backend | Next.js API Routes, Prisma ORM |
| Datenbank | PostgreSQL |
| Auth | NextAuth.js v4 (Credentials + Google SSO) |
| KI-Agenten | Abacus.AI Scheduled Tasks mit LLM-Integration |
| Hosting | Abacus.AI Platform |
| Tracking | Google Analytics 4 |
| Reporting | Tägliche E-Mail-Zusammenfassung + MD/DOCX/PDF-Berichte |

---

## API-Endpunkte

Das System bietet eine REST API, über die Agenten und externe Systeme mit der Datenbank interagieren:

| Methode | Endpunkt | Beschreibung |
|---|---|---|
| GET/POST | `/api/hypotheses` | Hypothesen auflisten / erstellen |
| GET/PUT/DELETE | `/api/hypotheses/[id]` | Einzelne Hypothese verwalten |
| GET/POST | `/api/experiments` | Experimente auflisten / erstellen |
| GET/PUT/DELETE | `/api/experiments/[id]` | Einzelnes Experiment verwalten |
| GET/POST | `/api/market-insights` | Market Insights auflisten / erstellen |
| GET/POST | `/api/validation-results` | Validierungsergebnisse verwalten |
| GET | `/api/agent-logs` | Agenten-Aktivitätslog abrufen |
| GET | `/api/stats` | Dashboard-KPIs abrufen |

---

## Kontakt

Bei Fragen zur Architektur oder Integration:  
**andreas.behrens@insightarcs.com**

---

*Stand: Juni 2026 · InsightArcs*
