# Agentic PM — Priorisiertes Verbesserungs-Backlog

**Aus dem Marktvergleich abgeleitet · Quick Wins zuerst · Aufwand/Wirkung-Priorisierung**

**Stand:** Juli 2026 · InsightArcs · Agentic Product Management

---

## Wie dieses Backlog zu lesen ist

Die acht Verbesserungspotenziale aus dem Marktvergleich sind hier in eine **umsetzungsreife Reihenfolge** gebracht. Jedes Item ist nach **Wirkung** (Wettbewerbsrelevanz + Kundennutzen) und **Aufwand** (Umsetzungskomplexität für ein kleines Team) bewertet und daraus in einen **Prioritäts-Score** überführt.

| Begriff | Bedeutung |
|---|---|
| **Wirkung** | Hoch = schließt eine sichtbare Lücke zum Wettbewerb oder senkt Kaufhürde spürbar |
| **Aufwand** | Niedrig = in Tagen/wenigen Wochen machbar; Hoch = mehrwöchiges Vorhaben / externe Abhängigkeit |
| **Hebel-Typ** | *Quick Win* (viel Wirkung, wenig Aufwand) · *Big Bet* (viel Wirkung, viel Aufwand) · *Filler* (wenig Aufwand, mittlere Wirkung) |

> **Priorisierungslogik:** Zuerst hohe Wirkung bei niedrigem Aufwand (Quick Wins), dann strategische Big Bets, zuletzt Ergänzungen. Die Reihenfolge unten ist die empfohlene Umsetzungsreihenfolge.

---

## Priorisierungs-Übersicht

| Rang | Item | Wirkung | Aufwand | Hebel-Typ | Phase |
|---|---|---|---|---|---|
| **1** | Human-in-the-Loop als Feature sichtbar machen | Hoch | Niedrig | Quick Win | übergreifend |
| **2** | Methodische Anschlussfähigkeit (OST + Outcome-Metriken) | Hoch | Niedrig–Mittel | Quick Win | 2 / 5 |
| **3** | Ensemble-/Median-Validierung + Zitier-Pflicht | Hoch | Mittel | Quick Win | 5 |
| **4** | Recherche-Tiefe: Multi-Source-RAG | Hoch | Mittel | Quick Win | 1 |
| **5** | Dual-Track (Discovery ∥ Delivery) sichtbar machen | Mittel | Niedrig | Filler | 7 |
| **6** | Synthetic Users als günstige Vorstufe | Mittel–Hoch | Mittel | Filler/Bet | 2 → 5 |
| **7** | Phase 9 via Engineering-Agenten (Devin/Claude Code) | Hoch | Hoch | Big Bet | 9 |
| **8** | Tiefe Stack-Integration (Linear/Jira/GitHub/Slack) | Hoch | Hoch | Big Bet | übergreifend |

---

## Sprint-Empfehlung (grobe Wellen)

- **Welle 1 — Vertrauen & Positionierung (Quick Wins ohne große Technik):** Items **1, 2, 5.** Machen den bestehenden Prozess glaubwürdiger und anschlussfähiger — überwiegend Darstellung, Artefakte und klare Freigabepunkte.
- **Welle 2 — Substanz-Aufholung zum Wettbewerb:** Items **3, 4.** Schließen die im Marktvergleich identifizierten harten Lücken (Halluzinations-Schutz, Recherche-Breite).
- **Welle 3 — Strategische Erweiterungen:** Items **6, 7, 8.** Größere Vorhaben mit externen Abhängigkeiten — bewusst als eigene Initiativen planen.

---

## Die Items im Detail

### 1 · Human-in-the-Loop als Feature sichtbar machen  
*Quick Win · Wirkung: Hoch · Aufwand: Niedrig · übergreifend*

**Was:** Klare, benannte Freigabe- und Review-Punkte im Prozess explizit ausweisen (Dashboard-Kennzeichnung „wartet auf Freigabe", Übersicht der menschlichen Entscheidungspunkte).  
**Warum (Markt):** Markt-Konsens ist „Agenten rechnen, Mensch entscheidet". Sichtbare Kontrolle senkt die Einführungshürde bei skeptischen Käufern direkt.  
**Warum zuerst:** Kaum Technik, hoher Vertrauens- und Verkaufseffekt. Nutzt vorhandene Strukturen.  
**Fertig, wenn:** Jeder Agentenlauf mit menschlicher Konsequenz hat einen sichtbaren Freigabestatus; es gibt eine Übersicht offener Entscheidungen.

### 2 · Methodische Anschlussfähigkeit — OST & Outcome-Metriken  
*Quick Win · Wirkung: Hoch · Aufwand: Niedrig–Mittel · Phase 2/5*

**Was:** Opportunity Solution Tree als Artefakt und explizite Outcome-Metriken (statt nur Output) in Hypothesen-/Validierungslogik aufnehmen.  
**Warum (Markt):** Teresa Torres / Marty Cagan sind die gedankliche Messlatte der Zielkunden. Wer ihre Sprache spricht, wirkt sofort glaubwürdig.  
**Warum früh:** Überwiegend Struktur/Vokabular, kein tiefer Umbau — großer Effekt auf wahrgenommene Reife.  
**Fertig, wenn:** Hypothesen sind an ein Outcome geknüpft; ein OST-artiges Artefakt ist erzeugbar/darstellbar.

### 3 · Ensemble-/Median-Validierung + Zitier-Pflicht  
*Quick Win · Wirkung: Hoch · Aufwand: Mittel · Phase 5*

**Was:** Validierungs-/Analyse-Ergebnisse über mehrere Modelle laufen lassen und den Median/Konsens bilden; jede Kernaussage mit Quelle/Trace versehen (auditierbar).  
**Warum (Markt):** Direkte Validierungs-Wettbewerber (z. B. Preuve AI) sind bei Halluzinations-Robustheit weiter. Genau hier haken kritische Käufer.  
**Warum wichtig:** Macht „validiert statt geglaubt" technisch belegbar — stützt zugleich Phase 13 (belegbare Werbeaussagen).  
**Fertig, wenn:** Ergebnisse tragen einen Konfidenz-/Konsenswert und nachvollziehbare Quellen.

### 4 · Recherche-Tiefe — Multi-Source-RAG  
*Quick Win · Wirkung: Hoch · Aufwand: Mittel · Phase 1*

**Was:** Market-Intelligence-Agent auf mehrere Live-Quellen erweitern (Reddit, G2, Capterra, Foren, Finanzdaten) statt schmalerer Basis.  
**Warum (Markt):** Führende Plattformen ziehen aus 50+ Quellen parallel; Datenbreite ist ein sichtbarer Reifegrad-Faktor.  
**Abhängigkeit:** Quellen-Zugänge/APIs prüfen; schrittweise Quelle für Quelle ausbauen.  
**Fertig, wenn:** Insights speisen sich aus ≥3 unabhängigen Quelltypen mit Quellenangabe.

### 5 · Dual-Track sichtbar machen  
*Filler · Wirkung: Mittel · Aufwand: Niedrig · Phase 7*

**Was:** Discovery und Delivery parallel darstellen — als bewusstes Feature der Orchestrierung (Phase 7).  
**Warum (Markt):** Etablierte Denkschulen erwarten Dual-Track. Es ist bei uns faktisch vorhanden, aber nicht als solches ausgewiesen.  
**Warum als Filler:** Kleiner Darstellungs-/Framing-Aufwand, rundet die Positionierung ab.  
**Fertig, wenn:** Die Orchestrierungs-Sicht zeigt beide Tracks nebeneinander.

### 6 · Synthetic Users als günstige Vorstufe  
*Filler/Big Bet · Wirkung: Mittel–Hoch · Aufwand: Mittel · Phase 2 → 5*

**Was:** KI-Personas screenen Hypothesen billig und schnell vor, **bevor** echte Akquise-Budgets fließen.  
**Warum (Markt):** Ergänzt echte Validierung um eine frühe, günstige Filterstufe — reduziert verschwendetes Budget.  
**Achtung:** Klar als Vor-Screening kennzeichnen, nicht als Ersatz echter Validierung (Ehrlichkeits-Leitplanke).  
**Fertig, wenn:** Vor einer teuren Kampagne existiert ein optionaler synthetischer Vorab-Check mit Ampel-Ergebnis.

### 7 · Phase 9 via Engineering-Agenten orchestrieren  
*Big Bet · Wirkung: Hoch · Aufwand: Hoch · Phase 9*

**Was:** Bestehende autonome Entwickler-Agenten (Devin, Claude Code) einbinden statt Eigenbau — Code + Testausführung + PR-Review, Mensch gibt Merge frei.  
**Warum (Markt):** Devin & Co. sind der Maßstab autonomer Entwicklung; Orchestrierung ist schneller und robuster als Eigenentwicklung.  
**Warum später:** Externe Abhängigkeit, Sicherheits-/Freigabe-Design nötig. Als eigene Initiative planen.  
**Fertig, wenn:** Ein spezifiziertes Backlog-Item durchläuft prototypisch Code→Test→PR mit menschlicher Merge-Freigabe.

### 8 · Tiefe Stack-Integration  
*Big Bet · Wirkung: Hoch · Aufwand: Hoch · übergreifend*

**Was:** Native Hooks zu Linear/Jira/GitHub/Slack, damit Agentic PM sich in bestehende Team-Workflows einfügt statt daneben zu stehen.  
**Warum (Markt):** Einzeltools punkten mit tiefer Integration; ohne Anbindung bleibt Reibung bei der Einführung.  
**Warum später:** Pro Integration eigener Aufwand + Wartung. Nach Kundennachfrage priorisieren (mit welcher Integration die meisten Zielkunden arbeiten, zuerst).  
**Fertig, wenn:** Mindestens eine Kern-Integration bidirektional produktiv läuft.

---

## Empfohlener nächster Schritt

Mit **Welle 1 (Items 1, 2, 5)** starten — hohe Wirkung, geringer Aufwand, kein externer Blocker. Parallel die Quellen-/API-Zugänge für **Item 4** und das Modell-Setup für **Item 3** vorbereiten, damit Welle 2 nahtlos anschließt. Die Big Bets (7, 8) erst nach einer bewussten Go-Entscheidung als eigene Initiativen aufsetzen.

---

*Verbesserungs-Backlog · Agentic PM · InsightArcs · Juli 2026*
