# Playbook 10 — Release & Rollout

**Prozessphase:** Getestete Features kontrolliert an Nutzer ausliefern
**Agentic-PM-Agent:** Release Agent *(Konzept / geplante Erweiterung)*

---

## 1. Ziel der Phase

Den release-fähigen Build aus Phase 9 **kontrolliert und risikoarm** an die Nutzer bringen: Release vorbereiten, ausrollen (ggf. schrittweise über Feature-Flags/Staging), überwachen und kommunizieren (Release Notes) — mit klarem Rollback-Plan.

**Ergebnis am Ende der Phase:** Feature ist live (für definierte Nutzergruppe), stabil, kommuniziert und überwacht.

---

## 2. Rollen & Verantwortlichkeiten (ohne Agentic PM)

| Rolle | Verantwortung in dieser Phase |
|---|---|
| **ENG** | Deployment, Feature-Flags, Monitoring, Rollback-Bereitschaft |
| **PM** | Release-Entscheidung, Rollout-Umfang, Go/No-Go |
| **GRO** | Kommunikation nach außen (Announcement, falls relevant) |
| **OPS** | Release-Koordination, Stakeholder-Info |

---

## 3. Prozessablauf ohne Agentic PM

1. **Release vorbereiten** (ENG): Build, Migrationsschritte, Konfiguration prüfen.
2. **Rollout-Strategie wählen** (PM/ENG): Big-Bang vs. schrittweise (Canary/Feature-Flag).
3. **Go/No-Go** (PM): Finale Freigabe-Entscheidung.
4. **Deployen** (ENG): Ausrollen in Produktion, ggf. für Teilgruppe.
5. **Überwachen** (ENG): Fehlerrate, Performance, Logs direkt nach Release.
6. **Release Notes** (PM/GRO): Änderungen dokumentieren & kommunizieren.
7. **Stabilisieren / Rollback** (ENG): Bei Problemen zurückrollen oder nachbessern.

---

## 4. Tools & Inputs

- **Inputs:** Release-fähiger Build & Tests (Phase 9), Rollout-Entscheidung
- **Tools:** CI/CD-Pipeline, Feature-Flag-System, Monitoring/Alerting, Statuskommunikation

---

## 5. Outputs / Artefakte

- **Live-Release** (in Produktion, definierter Rollout-Umfang)
- **Release Notes / Changelog**
- **Monitoring-Dashboard & Alerts** für den neuen Stand
- **Rollback-Plan** (dokumentiert)

---

## 6. Frequenz & typischer Zeitaufwand (Startup)

| Aktivität | Aufwand |
|---|---|
| Release-Vorbereitung | 0,25–1 Tag |
| Deployment & Überwachung | 1–4 Std. je Release |
| Release Notes | 0,25–0,5 Tag |
| **Realistische Frequenz** | pro Feature/Sprint bis mehrmals pro Woche |

---

## 7. Stolpersteine & Risiken

- **Big-Bang-Risiko:** alles auf einmal live → Fehler treffen alle Nutzer.
- **Kein Rollback-Plan:** Probleme lassen sich nicht schnell zurückdrehen.
- **Blindflug:** kein Monitoring → Fehler werden erst durch Nutzer gemeldet.
- **Stille Releases:** Nutzer & Team wissen nicht, was sich geändert hat.

---

## 8. Handoffs

- **← Phase 9:** liefert getesteten, release-fähigen Build.
- **→ Phase 11:** Live-Feature + Monitoring gehen in die Post-Launch-Messung.
- **→ Phase 7:** Release-Status fließt in die Orchestrierung.

---

## 9. Vergleich: Ohne vs. Mit Agentic PM

| Dimension | Ohne Agentic PM | Mit Agentic PM (Release Agent, geplant) |
|---|---|---|
| **Release-Vorbereitung** | manuelle Checkliste | **automatisierter Release-Plan** inkl. Schritten & Checks |
| **Rollout-Steuerung** | manuell konfiguriert | vorgeschlagene Feature-Flag-/Canary-Strategie |
| **Release Notes** | manuell geschrieben | **automatisch generiert** aus umgesetzten Tickets |
| **Überwachung** | manuelles Log-Beobachten | Agent überwacht Metriken & schlägt bei Anomalien Alarm |
| **Rollback** | ad hoc | vordefinierter, dokumentierter Rollback-Vorschlag |

> **Kernnutzen (Zielbild):** Der Release Agent macht das Ausrollen **planbar, dokumentiert und überwacht** — statt manueller Deploy-Rituale gibt es einen strukturierten, wiederholbaren Release-Prozess. *(Dieser Agent ist eine geplante Erweiterung des Agentic-PM-Systems.)*

---

*Playbook 10/13 · Agentic PM · InsightArcs*
