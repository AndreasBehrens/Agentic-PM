# Playbook 12 — Iteration & Skalierung

**Prozessphase:** Auf Basis der Wirkungsmessung entscheiden — verbessern, skalieren oder einstellen
**Agentic-PM-Agent:** Iteration & Scaling Agent *(Konzept / geplante Erweiterung)*

---

## 1. Ziel der Phase

Aus dem Wirkungsergebnis (Phase 11) eine **klare Entscheidung** ableiten und den Kreis schließen: Feature **skalieren** (mehr Nutzer, Ausbau), **iterieren** (verbessern, neue Hypothese) oder **einstellen** (Kill). Erkenntnisse fließen zurück in Phase 1/2 — der Zyklus beginnt von vorn, aber datenreicher.

**Ergebnis am Ende der Phase:** Dokumentierte Skalieren-/Iterieren-/Kill-Entscheidung + abgeleitete Folge-Hypothesen für den nächsten Zyklus.

---

## 2. Rollen & Verantwortlichkeiten (ohne Agentic PM)

| Rolle | Verantwortung in dieser Phase |
|---|---|
| **PM** | Entscheidung (scale/iterate/kill), Ableitung neuer Hypothesen |
| **DATA** | Evidenz liefern, Szenarien/Prognosen |
| **GRO** | Skalierungs-/Wachstumsplan bei „scale" |
| **OPS** | Ressourcen-Reallokation, Kommunikation der Entscheidung |

---

## 3. Prozessablauf ohne Agentic PM

1. **Ergebnis würdigen** (PM/DATA): Wirkung vs. Ziel aus Phase 11 zusammenfassen.
2. **Entscheidung treffen** (PM): Skalieren, iterieren oder einstellen?
3. **Bei „scale"** (GRO/PM): Wachstums-/Rollout-Plan, Ressourcen hochfahren.
4. **Bei „iterate"** (PM): Verbesserungen ableiten → neue Hypothese formulieren.
5. **Bei „kill"** (PM/OPS): Sauber einstellen, Lernings sichern.
6. **Lernings zurückspielen** (PM): Erkenntnisse in Discovery/Hypothesen-Backlog (Phase 1/2).
7. **Ressourcen neu ausrichten** (OPS): Kapazität auf nächste Priorität lenken.

---

## 4. Tools & Inputs

- **Inputs:** Wirkungs-/Outcome-Report (Phase 11), strategische Ziele, Kapazität
- **Tools:** Entscheidungs-Frameworks (scale/iterate/kill), Hypothesen-Backlog, Roadmap-Tools

---

## 5. Outputs / Artefakte

- **Entscheidung** (scale / iterate / kill) — dokumentiert & begründet
- **Folge-Hypothesen** für den nächsten Zyklus (Input Phase 2)
- **Skalierungsplan** (bei „scale") bzw. gesicherte Lernings (bei „kill")

---

## 6. Frequenz & typischer Zeitaufwand (Startup)

| Aktivität | Aufwand |
|---|---|
| Entscheidungs-Runde | 2–4 Std. je Feature |
| Folge-Hypothesen ableiten | 0,25–0,5 Tag |
| Skalierungsplan (falls „scale") | 0,5–1 Tag |
| **Realistische Frequenz** | nach jeder Wirkungsmessung |

---

## 7. Stolpersteine & Risiken

- **Sunk-Cost-Falle:** Am Feature festhalten, obwohl Daten „kill" sagen.
- **Kein sauberer Kill:** eingestellte Features hinterlassen Ballast.
- **Lernings gehen verloren:** Erkenntnisse fließen nicht in den nächsten Zyklus.
- **Verfrühtes Skalieren:** Ausbau ohne belastbaren Wirkungsnachweis.
- **Offener Kreis:** Zyklus schließt nicht zurück zu Discovery/Hypothesen.

---

## 8. Handoffs

- **← Phase 11:** liefert die Wirkungsmessung als Entscheidungsgrundlage.
- **→ Phase 1/2 (Loop):** Folge-Hypothesen & Lernings starten den nächsten Zyklus.
- **→ Phase 7:** Entscheidung & Ressourcen-Ausrichtung fließen in die Orchestrierung.

---

## 9. Vergleich: Ohne vs. Mit Agentic PM

| Dimension | Ohne Agentic PM | Mit Agentic PM (Iteration & Scaling Agent, geplant) |
|---|---|---|
| **Entscheidungsgrundlage** | manuell zusammengetragen | **automatisch aufbereitete Evidenz** aus Phase 11 |
| **Scale/Iterate/Kill** | subjektiv, oft verzögert | datengestützter Entscheidungsvorschlag |
| **Folge-Hypothesen** | oft gar nicht formuliert | **automatisch abgeleitete Hypothesen** für den nächsten Zyklus |
| **Loop-Schluss** | bricht häufig ab | Lernings werden systematisch nach Phase 1/2 zurückgespielt |
| **Ressourcenfokus** | Trägheit / Sunk Cost | klare, datenbasierte Reallokations-Empfehlung |

> **Kernnutzen (Zielbild):** Der Iteration & Scaling Agent **schließt den Lernzyklus** — aus Wirkung wird Entscheidung, aus Entscheidung werden neue Hypothesen. So wird aus einem einmaligen Validierungslauf ein **kontinuierlicher, datengetriebener Produktkreislauf**. *(Dieser Agent ist eine geplante Erweiterung des Agentic-PM-Systems.)*

---

*Playbook 12/13 · Agentic PM · InsightArcs*
