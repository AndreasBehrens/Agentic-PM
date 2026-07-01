# Vom Playbook zum System: Wie und warum AgenticPM entstanden ist

---

## 1. Der Ausgangspunkt: Ein Playbook mit einer Vision

Alles begann mit einem Dokument: dem **"Playbook für Agentic Product Management"** (v2). Dieses Playbook formulierte eine klare These:

> *In der modernen Produktentwicklung (Stand 2026) verschiebt sich die Rolle des Produktmanagers vom operativen "Macher" hin zum strategischen "Regisseur". Durch den Einsatz von spezialisierten KI-Agenten können zeitintensive Aufgaben wie Marktanalysen, Content-Erstellung und die erste Validierung von Nutzer-Feedback automatisiert werden.*

Das Playbook beschrieb fünf spezialisierte KI-Agenten, die den **Lean Product Process nach Dan Olsen** automatisieren sollten – von der Problemerkennung bis zur Pivot-/Keep-Entscheidung. Jeder Agent hatte:

- Einen präzisen **System-Prompt** (Persönlichkeit, Aufgabe, Output-Format)
- Einen **Human-in-the-Loop (HITL) Trigger** – einen klar definierten Punkt, an dem die KI stoppt und der Mensch entscheidet

### Die fünf ursprünglichen Playbook-Agenten

| # | Agent | Rolle | HITL-Trigger |
|---|---|---|---|
| 1 | **Discovery-Agent** | Analysiert Online-Quellen nach JTBD-Framework, identifiziert unbefriedigte Nutzerbedürfnisse | *"Strategische Problem-Auswahl"* – KI präsentiert Top-3-Probleme, Mensch wählt aus |
| 2 | **PM-Agent** | Erstellt Value Proposition Canvas, priorisiert Features nach RICE, scoped das MVP | *"Scope- und Priorisierungs-Freigabe"* – Mensch validiert den minimalen Funktionsumfang |
| 3 | **Growth-Agent** | Erstellt Landing-Page-Texte und Outreach-Vorlagen für Early-Adopter-Rekrutierung | *"Brand-Safety & Budgetfreigabe"* – Mensch prüft Tonalität und gibt Kanäle frei |
| 4 | **Execution-Agent** | Wizard-of-Oz-Backend – verarbeitet Nutzereingaben und liefert Premium-Ergebnisse | *"Edge Case / System-Fehler"* – bei Anomalien wird der Mensch benachrichtigt |
| 5 | **Interview- & Data-Agent** | Sentiment-Analyse, PMF-Metrik, wöchentlicher Keep-or-Pivot-Bericht | *"Strategisches Review & Richtungsentscheidung"* – Mensch trifft finale Pivot/Keep-Entscheidung |

Das Playbook empfahl als Technologie-Stack Plattformen wie n8n, Make.com oder CrewAI zur Orchestrierung.

---

## 2. Das Problem: Vom Konzept zur Praxis

Das Playbook war eine exzellente theoretische Grundlage – aber es hatte drei Lücken:

### Lücke 1: Keine zentrale Datenhaltung
Die Agenten sollten ihre Ergebnisse in "Vektorspeichern" oder als "persistenten Systemkontext" weitergeben. Aber es fehlte ein konkretes Datenmodell, das die Beziehungen zwischen Problemen, Hypothesen, Experimenten und Validierungsergebnissen abbildet.

### Lücke 2: Kein operatives Dashboard
Das Playbook beschrieb Input und Output der Agenten – aber nicht, wie ein Produktmanager den Gesamtprozess überwacht, Hypothesen verwaltet oder Ergebnisse über die Zeit verfolgt.

### Lücke 3: Von 5 sequenziellen Agenten zum parallelen Betrieb
Das Playbook ging von einem linearen Ablauf aus (Agent 1 → 2 → 3 → 4 → 5). In der Praxis müssen aber mehrere Hypothesen gleichzeitig in verschiedenen Phasen laufen – manche werden noch erforscht, während andere bereits validiert werden.

---

## 3. Die Lösung: AgenticPM als operatives System

Um diese Lücken zu schließen, wurde das Playbook in ein konkretes, laufendes System überführt – das **Agentic Product Management System (AgenticPM)**.

### 3.1 Von 5 auf 8 Agenten

Die fünf Playbook-Agenten wurden erweitert und reorganisiert, um parallelen Betrieb zu ermöglichen:

| Playbook-Agent | → | AgenticPM-Agenten |
|---|---|---|
| Discovery-Agent | → | **Market Intelligence Agent** (breitere, tägliche Marktrecherche) |
| PM-Agent | → | **Hypothesen-Agent** (automatische Verfeinerung manueller Entwürfe) |
| Growth-Agent | → | **Growth & Akquise Agent** + **Prototype & Assets Agent** (Trennung von Strategie und Content-Produktion) |
| Execution-Agent | → | **Product Delivery Agent** (Produktspezifikationen statt Wizard-of-Oz) |
| Interview- & Data-Agent | → | **Interview & Insights Agent** + **Validation & Testing Agent** (Trennung von qualitativer Analyse und quantitativer Bewertung) |
| *(neu)* | → | **Orchestrator Agent** (System-Health-Check, Priorisierung, Executive Summary) |

**Warum die Erweiterung?**

- **Prototype & Assets** wurde vom Growth-Agent abgespalten, weil Content-Generierung (Werbetexte, Landing Pages, E-Mails) eine eigenständige, umfangreiche Aufgabe ist, die nicht mit strategischer Kanalplanung vermischt werden sollte.
- **Validation & Testing** wurde vom Interview-Agent getrennt, weil quantitative Metriken-Bewertung (Score-Berechnung, Experiment-Status-Updates) eine andere Logik erfordert als qualitative Musteranalyse.
- **Der Orchestrator** wurde hinzugefügt, weil bei 7 parallel arbeitenden Agenten ein koordinierendes Element fehlt – jemand, der Engpässe erkennt, den Backlog priorisiert und eine tägliche Zusammenfassung erstellt.

### 3.2 Vom linearen Ablauf zum Tagesrhythmus

Statt der sequenziellen Kette des Playbooks (Agent 1 → 5) arbeiten die Agenten in einem **24-Stunden-Zyklus**, wobei jeder Agent zu einer festen Uhrzeit läuft:

```
04:00 UTC  Market Intelligence    → Frische Marktdaten
06:00 UTC  Hypothesen-Verfeinerung → Entwürfe anreichern
08:00 UTC  Prototype & Assets     → Content generieren
10:00 UTC  Growth & Akquise       → Wachstumsstrategien
12:00 UTC  Interview & Insights   → Qualitative Muster
14:00 UTC  Product Delivery       → Spezifikationen
20:00 UTC  Validation & Testing   → Metriken bewerten
22:00 UTC  Orchestrator           → System-Zusammenfassung
```

Dieses Design ermöglicht, dass mehrere Hypothesen gleichzeitig in verschiedenen Phasen bearbeitet werden – eine Hypothese kann am selben Tag neue Assets erhalten, während eine andere validiert und eine dritte verworfen wird.

### 3.3 Das fehlende Datenmodell

Das Playbook sprach von "Kontext-Übertragung" zwischen Agenten, ohne ein konkretes Schema zu definieren. AgenticPM führt fünf relationale Entitäten ein:

```
Hypothesis (1) ──→ (n) Experiment (1) ──→ (n) ValidationResult
                                         
MarketInsight (unabhängig, als Input-Pool)
                                         
AgentLog (chronologisches Protokoll aller Agenten-Aktivitäten)
```

- **Hypothesis** bildet die zentrale Einheit – jede Produktidee wird als Hypothese modelliert, mit Zielgruppe, Erfolgskriterien und einem Status-Lifecycle (`ENTWURF → AKTIV → VALIDIERT/VERWORFEN`).
- **Experiment** verknüpft konkrete Tests (Landing Page, Smoke Test, A/B Test, Survey) mit einer Hypothese.
- **ValidationResult** dokumentiert quantitative Ergebnisse pro Experiment.
- **MarketInsight** liefert kontextuelle Informationen, die von mehreren Agenten genutzt werden.
- **AgentLog** ermöglicht Transparenz und Deduplizierung.

### 3.4 Das Human-in-the-Loop-Konzept: Weiterentwickelt

Das Playbook definierte HITL als harte Stops ("Stoppe und warte auf den Menschen"). AgenticPM implementiert HITL subtiler:

| Playbook-Ansatz | AgenticPM-Ansatz |
|---|---|
| Agent stoppt komplett und wartet | Agenten laufen täglich weiter, aber **Statusübergänge erfordern manuelles Handeln** |
| Mensch gibt jeden Schritt frei | Mensch gibt die **Richtung** vor (Hypothesen in ENTWURF schreiben), Agenten erledigen die Arbeit |
| Notfall-Benachrichtigung bei Edge Cases | **Tägliche E-Mail-Zusammenfassung** + Orchestrator-Empfehlungen |

Konkret:
- **Neue Hypothesen** werden manuell als `ENTWURF` eingetragen – das ist der HITL-Moment. Der Mensch entscheidet, *was* untersucht wird.
- Der **Hypothesen-Agent** reichert den Entwurf autonom an (Experimente hinzufügen, Beschreibung schärfen) – aber er erzeugt *keine* neuen Hypothesen von sich aus.
- Der **Statuswechsel** von `ENTWURF` zu `AKTIV` erfolgt manuell – erst dann beginnt die autonome Verarbeitung durch alle Agenten.
- Die **tägliche E-Mail-Zusammenfassung** (23:30 Berlin) ersetzt die HITL-Stops des Playbooks: Der Mensch bekommt alle relevanten Informationen gebündelt und kann eingreifen, wo nötig.

---

## 4. Warum wir AgenticPM gebaut haben

### 4.1 Das Kernproblem: Lean Product Management skaliert nicht

Der Lean Product Process nach Dan Olsen ist methodisch exzellent – aber die operativen Aufgaben fressen Zeit:

- Marktrecherche: 4-8 Stunden pro Woche
- Experiment-Design: 2-4 Stunden pro Hypothese
- Content-Erstellung (Landing Pages, E-Mails, Social Media): 3-5 Stunden pro Experiment
- Ergebnis-Analyse und Dokumentation: 2-3 Stunden pro Experiment
- Koordination zwischen all diesen Schritten: fortlaufend

**Bei 3+ parallelen Hypothesen mit je 3+ Experimenten wird der Aufwand für ein kleines Team unüberschaubar.** Die Folge: Entweder werden Experimente halbherzig durchgeführt, oder – schlimmer – Hypothesen werden ohne Validierung weiterentwickelt.

### 4.2 Die Lösung: KI für die Fleißarbeit, Mensch für die Richtung

AgenticPM automatisiert die zeitintensiven, sich wiederholenden Aufgaben:

| Was der Mensch tut | Was die KI tut |
|---|---|
| Produktideen formulieren | Marktdaten recherchieren |
| Strategische Richtung vorgeben | Experimente entwerfen |
| Status-Entscheidungen treffen (AKTIV setzen) | Landing Pages, Werbetexte, E-Mails generieren |
| Ergebnisse interpretieren und handeln | Metriken berechnen und Scores vergeben |
| Pivot/Keep-Entscheidungen treffen | Tägliche Zusammenfassungen erstellen |

### 4.3 Das Ergebnis

Mit AgenticPM kann ein kleines Team (oder sogar eine Einzelperson) mehrere Produkthypothesen gleichzeitig durch den gesamten Lean-Product-Prozess führen – bei einem Bruchteil des manuellen Aufwands. Die KI-Agenten arbeiten 24/7, der Mensch prüft einmal täglich die Zusammenfassung und trifft die strategischen Entscheidungen.

---

## 5. Zusammenfassung: Playbook → System

```
┌─────────────────────────────────────────────────────┐
│                  PLAYBOOK (v2)                       │
│                                                      │
│  • 5 spezialisierte Agenten-Prompts                 │
│  • Linearer Ablauf (Agent 1 → 5)                    │
│  • HITL als harte Stops                             │
│  • Empfehlung: n8n/Make.com/CrewAI                  │
│  • Kein Datenmodell                                  │
│  • Kein Dashboard                                    │
└──────────────────────┬──────────────────────────────┘
                       │
                       │  Weiterentwicklung
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│              AgenticPM (System)                      │
│                                                      │
│  • 8 Agenten im 24h-Tagesrhythmus                   │
│  • Parallelbetrieb (mehrere Hypothesen gleichzeitig) │
│  • HITL als Status-Steuerung + tägliche Summary     │
│  • Implementierung auf Abacus.AI Platform           │
│  • Relationales Datenmodell (5 Entitäten)           │
│  • Web-Dashboard mit KPIs, Charts, Logs             │
│  • REST API für Agenten-Integration                 │
│  • Tägliche E-Mail-Zusammenfassung                  │
│  • Market Intelligence Reports (MD/DOCX/PDF)        │
└─────────────────────────────────────────────────────┘
```

---

*Stand: 25. Juni 2026 · InsightArcs*
