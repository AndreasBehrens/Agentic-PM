# Agentic PM Playbooks — Prozesse, Rollen & Verantwortlichkeiten

**Wie Produktvalidierung nach dem Lean Product Process abläuft — klassisch (ohne Agentic PM) vs. automatisiert (mit Agentic PM)**

---

## Wozu diese Playbooks?

Diese Playbook-Serie beschreibt den kompletten Produktvalidierungs-Prozess so, wie ihn ein **Startup-Team ohne Agentic PM** manuell durchführen müsste — inklusive Rollen, Verantwortlichkeiten, Schritten, Tools, Artefakten und Zeitaufwand. Jedes Playbook stellt am Ende gegenüber, **was Agentic PM in dieser Phase automatisiert** und welcher Aufwand dadurch entfällt.

Die Playbooks dienen zwei Zwecken:

1. **Erklärung** — Sie machen transparent, welche Arbeit hinter jeder Phase steckt und wer sie normalerweise verantwortet.
2. **Vergleich / Business Case** — Sie zeigen konkret, wie viel manueller Aufwand, Koordination und Spezialwissen Agentic PM ersetzt.

> **Referenzszenario:** Ein kleines Startup-Team (2–5 Personen), in dem Rollen häufig in Personalunion besetzt sind. Zeitangaben sind Richtwerte pro Durchlauf/Zyklus für ein solches Team.

---

## Die generischen Produktrollen (Referenzmodell)

In einem Startup übernehmen wenige Personen viele Hüte. Wir verwenden durchgängig diese generischen Rollen:

| Kürzel | Rolle | Typische Verantwortung im Startup |
|---|---|---|
| **PM** | Product Manager (oft = Gründer:in) | Priorisierung, Hypothesen, Entscheidungen, Backlog |
| **RES** | User Researcher / Discovery | Marktforschung, Interviews, qualitative Insights |
| **GRO** | Growth / Marketing | Kanäle, Akquise, Kampagnen, Copywriting |
| **DES** | Designer | Landing Pages, Prototypen, visuelle Assets |
| **ENG** | Engineer / Developer | Technische Umsetzung, Tracking, Delivery |
| **DATA** | Data / Analyst (oft Teilzeit/PM) | Metriken, Auswertung, Validierungslogik |
| **OPS** | Founder / Ops / Lead | Koordination, Reporting, Gesamtsteuerung |

> In der Praxis vereint z. B. eine Gründerin oft **PM + RES + DATA + OPS** in einer Person — genau hier entsteht der Engpass, den Agentic PM adressiert.

---

## Die 13 Prozessphasen (mit zugeordneten Agenten)

**Phasen 1–7** decken den Weg von der Idee bis zur validierten, umsetzungsreifen Spezifikation ab (produktiv im Einsatz). **Phasen 8–12** beschreiben die „letzte Meile" — vom fertigen Konzept über Bau & Release bis zur gemessenen Wirkung und zurück in den nächsten Zyklus. **Phase 13** ist eine übergreifende Aktivierungs-Ebene, die validierte Experiment-Ergebnisse in bezahlte Vermarktung & Vertrieb überführt. Die Agenten der Phasen 8–13 sind als **geplante Erweiterung** des Systems konzipiert.

| # | Prozessphase | Playbook | Agentic-PM-Agent(en) |
|---|---|---|---|
| 1 | **Marktforschung & Discovery** | [`01`](01_Marktforschung_und_Discovery.md) | Market Intelligence |
| 2 | **Hypothesen & Experiment-Design** | [`02`](02_Hypothesen_und_Experiment_Design.md) | Experimentation & Hypothesis |
| 3 | **Prototyping, Assets & Content** | [`03`](03_Prototyping_Assets_und_Content.md) | Prototype & Asset, Landing Page, Content Deployment |
| 4 | **Go-to-Market & Nutzerakquise** | [`04`](04_GoToMarket_und_Nutzerakquise.md) | Growth & Acquisition |
| 5 | **Validierung & qualitative Insights** | [`05`](05_Validierung_und_Insights.md) | Validation & Testing, Interview & Insight |
| 6 | **Product Delivery** | [`06`](06_Product_Delivery.md) | Product Delivery |
| 7 | **Orchestrierung & Fortschrittssteuerung** | [`07`](07_Orchestrierung_und_Fortschritt.md) | Orchestrator, Progression |
| 8 | **Backlog- & Sprint-Planung** | [`08`](08_Backlog_und_Sprint_Planung.md) | Delivery Planning Agent *(geplant)* |
| 9 | **Implementierung & QA** | [`09`](09_Implementierung_und_QA.md) | Development & QA Agent *(geplant)* |
| 10 | **Release & Rollout** | [`10`](10_Release_und_Rollout.md) | Release Agent *(geplant)* |
| 11 | **Post-Launch-Messung** | [`11`](11_Post_Launch_Messung.md) | Outcome & Analytics Agent *(geplant)* |
| 12 | **Iteration & Skalierung** | [`12`](12_Iteration_und_Skalierung.md) | Iteration & Scaling Agent *(geplant)* |
| 13 | **Marketing- & Sales-Enablement** | [`13`](13_Marketing_und_Sales_Enablement.md) | Marketing Activation Agent *(geplant)* |

> **Phasen 8–12 = geplante Erweiterung.** Sie schließen die Lücke zwischen „validiert & spezifiziert" und „gebaut, live & gemessen" — und führen den Kreis zurück zu Phase 1/2.
>
> **Phase 13 = übergreifende Aktivierung.** Sie nutzt die Ergebnisse aus Phase 4/5 (Kanal-Performance, Validierungs-Score, Zahlungsbereitschaft), um daraus belegbare Werbung & Sales-Argumente zu machen — „validiert statt geglaubt".

---

## Der Gesamtprozess auf einen Blick

```
  Phase 1            Phase 2              Phase 3               Phase 4
 ┌─────────┐       ┌──────────┐        ┌────────────┐        ┌────────────┐
 │ Markt-   │  →   │ Hypothese │   →   │ Prototyp &  │   →   │ Go-to-      │
 │ forschung│       │ & Experi- │        │ Assets/     │        │ Market &    │
 │          │       │ ment      │        │ Content     │        │ Akquise     │
 └─────────┘       └──────────┘        └────────────┘        └─────┬──────┘
                                                                    │
        ┌───────────────────────────────────────────────────────┘
        ▼
   Phase 5              Phase 6
 ┌────────────┐       ┌────────────┐
 │ Validierung │   →   │ Product     │
 │ & Insights  │       │ Delivery    │
 └────────────┘       └─────┬──────┘
                            │
    ┌───────────────────────┘   ── letzte Meile (Phasen 8–12, geplant) ──
    ▼
   Phase 8            Phase 9             Phase 10
 ┌────────────┐     ┌────────────┐      ┌────────────┐
 │ Backlog &   │ →   │ Implemen-   │  →   │ Release &   │
 │ Sprint-Plan │     │ tierung &QA │      │ Rollout     │
 └────────────┘     └────────────┘      └─────┬──────┘
                                              │
        ┌─────────────────────────────────────┘
        ▼
   Phase 11            Phase 12
 ┌────────────┐     ┌────────────┐
 │ Post-Launch │ →   │ Iteration & │ ─┐
 │ -Messung    │     │ Skalierung  │  │
 └────────────┘     └────────────┘  │
        ▲                            │
        └──── Loop: Lernings zurück ──┘  →  zurück zu Phase 1/2 (neuer Zyklus)

   Phase 7 (kontinuierlich, übergreifend über ALLE Phasen 1–13):
   ┌──────────────────────────────────────────────┐
   │ Orchestrierung & Fortschrittssteuerung        │
   │ (Priorisierung · Status-Fortschritt · Report) │
   └──────────────────────────────────────────────┘

   Phase 13 (übergreifende Aktivierung — speist sich aus Phase 4/5):
   ┌──────────────────────────────────────────────┐
   │ Marketing- & Sales-Enablement                 │
   │ (Gewinner-Copy → Ads · Budget je Kanal ·      │
   │  Proof Points → Sales · Lead-Pipeline)        │
   └──────────────────────────────────────────────┘
```

---

## Aufbau jedes Playbooks

Jedes Phasen-Playbook folgt demselben Schema:

1. **Ziel der Phase** — was am Ende herauskommen soll
2. **Rollen & Verantwortlichkeiten** — wer (ohne Agentic PM) was macht
3. **Prozessablauf ohne Agentic PM** — Schritt für Schritt, manuell
4. **Tools & Inputs** — was das Team braucht
5. **Outputs / Artefakte** — was entsteht
6. **Frequenz & Zeitaufwand** — Richtwerte für ein Startup-Team
7. **Stolpersteine & Risiken** — was typischerweise schiefgeht
8. **Handoffs** — Übergaben an andere Phasen
9. **Vergleich: Ohne vs. Mit Agentic PM** — der Business Case der Phase

---

*Stand: Juli 2026 · InsightArcs · Agentic Product Management*