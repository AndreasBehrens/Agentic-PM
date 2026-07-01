# Playbook 9 — Implementierung & QA

**Prozessphase:** Aus geplanten Tickets lauffähige, getestete Software bauen
**Agentic-PM-Agent:** Development & QA Agent *(Konzept / geplante Erweiterung — Zielbild: übernimmt Entwicklungs- und Testaufgaben soweit möglich)*

---

## 1. Ziel der Phase

Die geplanten Backlog-Items in **funktionierenden, getesteten Code** überführen: Implementierung der Features, automatisierte Tests, Code-Review und Qualitätssicherung — bis ein release-fähiger Stand erreicht ist.

**Ergebnis am Ende der Phase:** Implementierte, getestete und reviewte Features, die die Akzeptanzkriterien erfüllen und bereit für das Release sind.

---

## 2. Rollen & Verantwortlichkeiten (ohne Agentic PM)

| Rolle | Verantwortung in dieser Phase |
|---|---|
| **ENG** | Implementierung, Unit-/Integrationstests, Bugfixing |
| **ENG (Review)** | Code-Review, Qualitäts- & Sicherheits-Checks |
| **DES** | Design-QA, visuelle Abnahme gegen Prototyp |
| **PM** | Akzeptanz-Check gegen Kriterien, Freigabe „done" |
| **DATA** | Instrumentierung/Tracking für spätere Messung einbauen |

---

## 3. Prozessablauf ohne Agentic PM

1. **Ticket ziehen** (ENG): Nächstes priorisiertes Item aus dem Sprint.
2. **Implementieren** (ENG): Feature bauen gemäß Spec & Akzeptanzkriterien.
3. **Tests schreiben** (ENG): Unit-/Integrationstests, Edge Cases abdecken.
4. **Tracking einbauen** (ENG/DATA): Events für Phase-11-Messung instrumentieren.
5. **Code-Review** (ENG): Peer-Review, Anpassungen einarbeiten.
6. **QA / Test** (ENG/DES): Funktionaler & visueller Test, Bugs fixen.
7. **Akzeptanz** (PM): Gegen Akzeptanzkriterien prüfen, „done" freigeben.

---

## 4. Tools & Inputs

- **Inputs:** Priorisiertes Backlog & Sprint-Ziel (Phase 8), Spec & Akzeptanzkriterien
- **Tools:** Code-Repository & CI/CD, Test-Frameworks, Code-Review-Tools, Bug-Tracker, KI-Coding-Assistenten

---

## 5. Outputs / Artefakte

- **Implementierte Features** (gemergter, lauffähiger Code)
- **Automatisierte Tests** (Unit/Integration) + Testberichte
- **Eingebautes Tracking/Instrumentierung** für die Post-Launch-Messung
- **Release-fähiger Build**

---

## 6. Frequenz & typischer Zeitaufwand (Startup)

| Aktivität | Aufwand |
|---|---|
| Implementierung je Feature | 1–5 Tage |
| Tests schreiben | 0,25–1 Tag je Feature |
| Code-Review & QA | 0,25–0,5 Tag je Feature |
| **Realistische Frequenz** | kontinuierlich innerhalb jedes Sprints |

---

## 7. Stolpersteine & Risiken

- **Testschulden:** Tests werden „später" geschrieben — und nie.
- **Review-Engpass:** Nur eine Person kann reviewen → Blockade.
- **Fehlendes Tracking:** Feature geht live, ist aber nicht messbar (bricht Phase 11).
- **Scope-Abweichung:** Umsetzung weicht unbemerkt von Spec/Akzeptanzkriterien ab.
- **Kontextverlust:** Wissen steckt im Kopf einzelner Entwickler.

---

## 8. Handoffs

- **← Phase 8:** liefert priorisiertes Backlog & Sprint-Ziel.
- **→ Phase 10:** release-fähiger, getesteter Build geht in Release & Rollout.
- **→ Phase 11:** eingebautes Tracking ermöglicht die spätere Messung.
- **→ Phase 7:** Umsetzungsfortschritt fließt in die Orchestrierung.

---

## 9. Vergleich: Ohne vs. Mit Agentic PM

| Dimension | Ohne Agentic PM | Mit Agentic PM (Development & QA Agent, Zielbild) |
|---|---|---|
| **Implementierung** | vollständig manuell durch ENG | **Agent übernimmt Coding-Aufgaben so weit wie möglich** — generiert Feature-Code aus Ticket & Akzeptanzkriterien; ENG kuratiert & merged |
| **Tests** | manuell geschrieben, oft unvollständig | **Agent generiert & führt Tests aus** (Unit/Integration) inkl. Edge Cases |
| **Tracking** | leicht vergessen | Instrumentierung wird automatisch mit vorgeschlagen |
| **Code-Review** | hängt an Personen | Agent liefert Vor-Review (Qualität, offensichtliche Fehler); Mensch gibt final frei |
| **Durchsatz** | limitiert durch ENG-Kapazität | deutlich höher — Agent arbeitet Tickets parallel/kontinuierlich ab |
| **Konsistenz** | schwankt je Entwickler | einheitliche Muster, Test- & Commit-Struktur |

> **Kernnutzen (Zielbild):** Der Development & QA Agent soll **Entwicklungs- und Testaufgaben so weit wie möglich selbst übernehmen** — vom Code-Entwurf über automatisierte Tests bis zum Vor-Review. Der Mensch verschiebt sich von „alles selbst tippen" hin zu **Kuratieren, Reviewen und Freigeben**. So wird der klassische Engineering-Flaschenhals massiv entlastet. *(Dieser Agent ist eine geplante Erweiterung; menschliche Kontrolle über Merge & Freigabe bleibt vorgesehen.)*

---

*Playbook 9/13 · Agentic PM · InsightArcs*
