# Playbook 11 — Post-Launch-Messung

**Prozessphase:** Wirkung des Live-Features gegen die ursprüngliche Hypothese messen
**Agentic-PM-Agent:** Outcome & Analytics Agent *(Konzept / geplante Erweiterung)*

---

## 1. Ziel der Phase

Nach dem Release **objektiv messen, ob das Feature den erwarteten Effekt erzielt** — gemessen an den Erfolgskriterien, die in der Hypothese (Phase 2) definiert wurden: Adoption, Aktivierung, Retention, Conversion, Umsatz. Aus Rohdaten wird eine belastbare Aussage: Hat es gewirkt?

**Ergebnis am Ende der Phase:** Belastbare Wirkungsmessung des Features inkl. Vergleich Ist-Effekt vs. Hypothese-Zielwert.

---

## 2. Rollen & Verantwortlichkeiten (ohne Agentic PM)

| Rolle | Verantwortung in dieser Phase |
|---|---|
| **DATA** | Metriken aufbereiten, Kohorten/Funnel auswerten, Signifikanz prüfen |
| **PM** | Ergebnis gegen Hypothese-Erfolgskriterien bewerten |
| **GRO** | Akquise-/Conversion-Metriken einordnen |
| **DES** | Nutzungsverhalten & UX-Auffälligkeiten interpretieren |

---

## 3. Prozessablauf ohne Agentic PM

1. **Messfenster definieren** (DATA/PM): Zeitraum & relevante Nutzergruppe.
2. **Daten sammeln** (DATA): Events, Funnel, Kohorten aus dem Tracking (Phase 9).
3. **Kennzahlen berechnen** (DATA): Adoption, Aktivierung, Retention, Conversion, Umsatz.
4. **Gegen Hypothese prüfen** (PM/DATA): Ist-Wert vs. definierter Zielwert.
5. **Signifikanz/Robustheit prüfen** (DATA): Ist der Effekt belastbar?
6. **Interpretieren** (PM): Warum wirkt/wirkt es nicht? Nebenwirkungen?
7. **Ergebnis festhalten** (PM/DATA): klare Aussage + Empfehlung.

---

## 4. Tools & Inputs

- **Inputs:** Live-Feature & eingebautes Tracking (Phase 9/10), Hypothese-Erfolgskriterien (Phase 2)
- **Tools:** Analytics/Produkt-Analytics, Dashboards, A/B-Test-Auswertung, SQL/Notebooks

---

## 5. Outputs / Artefakte

- **Wirkungs-/Outcome-Report** (Ist-Effekt vs. Hypothese-Zielwert)
- **Kennzahlen-Dashboard** (Adoption, Retention, Conversion, Umsatz)
- **Klare Bewertung:** Ziel erreicht / verfehlt / unklar + Empfehlung

---

## 6. Frequenz & typischer Zeitaufwand (Startup)

| Aktivität | Aufwand |
|---|---|
| Datenaufbereitung | 0,5–1 Tag je Feature |
| Auswertung & Bewertung | 0,5–1 Tag |
| Reporting | 0,25–0,5 Tag |
| **Realistische Frequenz** | je Release + laufendes Monitoring |

---

## 7. Stolpersteine & Risiken

- **Kein sauberes Baseline:** ohne Vorher-Wert kein echter Effektnachweis.
- **Vanity Metrics:** viel gemessen, aber nicht die Hypothese-Kriterien.
- **Zu früh bewertet:** Messfenster zu kurz für Retention-Aussagen.
- **Korrelation ≠ Kausalität:** Effekt anderen Ursachen zugeschrieben.
- **Ergebnis versickert:** Messung führt zu keiner Entscheidung (→ Phase 12 bricht).

---

## 8. Handoffs

- **← Phase 10:** liefert Live-Feature & Monitoring.
- **← Phase 2:** liefert die ursprünglichen Erfolgskriterien als Messlatte.
- **→ Phase 12:** Wirkungsergebnis ist Grundlage der Iterations-/Skalierungsentscheidung.
- **→ Phase 7:** Ergebnisse fließen in Fortschritt & Reporting.

---

## 9. Vergleich: Ohne vs. Mit Agentic PM

| Dimension | Ohne Agentic PM | Mit Agentic PM (Outcome & Analytics Agent, geplant) |
|---|---|---|
| **Datenaufbereitung** | manuell (SQL/Notebooks) | **automatisierte Kennzahlen-Berechnung** aus dem Tracking |
| **Hypothesen-Abgleich** | manueller Vergleich | **automatischer Abgleich** Ist-Effekt vs. Hypothese-Zielwert |
| **Bewertung** | hängt an DATA-Kapazität | Vorschlag: Ziel erreicht / verfehlt / unklar |
| **Timing** | erst wenn jemand Zeit hat | läuft automatisch nach Ablauf des Messfensters |
| **Rückkopplung** | oft unvollständig | Ergebnis wird direkt an die Iterations-Entscheidung übergeben |

> **Kernnutzen (Zielbild):** Der Outcome & Analytics Agent schließt die Lücke zwischen „live" und „hat es gewirkt?" — er misst automatisch **gegen genau die Hypothese, mit der alles begann**, und macht so den Lernzyklus messbar geschlossen. *(Dieser Agent ist eine geplante Erweiterung des Agentic-PM-Systems.)*

---

*Playbook 11/13 · Agentic PM · InsightArcs*
