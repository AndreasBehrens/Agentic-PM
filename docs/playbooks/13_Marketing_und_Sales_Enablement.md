# Playbook 13 — Marketing- & Sales-Enablement

**Prozessphase:** Aus validierten Experiment-Ergebnissen konkrete Werbe- und Vertriebsmaßnahmen machen
**Agentic-PM-Agent:** Marketing Activation Agent *(Konzept / geplante Erweiterung)*

---

## 1. Ziel der Phase

Die messbaren Ergebnisse aus dem Validierungsprozess (Phasen 4–5) systematisch in **bezahlte Vermarktung und Vertrieb** überführen: Gewinner-Botschaften werden zu Anzeigen, Kanal-Performance steuert das Werbebudget, validierte Zahlen werden zu Sales-Argumenten, und erfasste Leads werden zu einer priorisierten Pipeline.

**Grundidee:** Es wird nur mit dem geworben und verkauft, was **belegbar funktioniert hat** — nicht mit Vermutungen. „Validiert" ersetzt „geglaubt".

**Ergebnis am Ende der Phase:** Datenbasierte Ad-Kampagne (Copy + Budgetverteilung je Kanal) + Sales-Enablement-Material (Proof Points, One-Pager) + priorisierte Lead-Pipeline.

---

## 2. Rollen & Verantwortlichkeiten (ohne Agentic PM)

| Rolle | Verantwortung in dieser Phase |
|---|---|
| **GRO** | Ad-Copy ableiten, Kampagnen aufsetzen, Budget je Kanal steuern |
| **PM** | Freigabe der Aussagen, Prüfung der Belastbarkeit (Stichprobe) |
| **DATA** | Kanal-Performance & Conversion aufbereiten, Budget-Empfehlung |
| **Sales/OPS** | Proof Points ins Verkaufsgespräch/Deck übernehmen, Leads nachfassen |
| **DES** | Anzeigen-Assets aus Gewinner-Varianten produzieren |

---

## 3. Prozessablauf ohne Agentic PM

1. **Gewinner identifizieren** (DATA/GRO): Welche Landing-Page-/Botschafts-Variante hatte die höchste Conversion?
2. **Belastbarkeit prüfen** (PM/DATA): Ist die Stichprobe groß genug für eine Werbeaussage?
3. **Ad-Copy ableiten** (GRO): Gewinner-Headline & Value Proposition in Anzeigen-Varianten übersetzen.
4. **Budget verteilen** (DATA/GRO): Kanal-Performance (Conversion je Kanal) → Budget auf starke Kanäle, schwache pausieren.
5. **Sales-Material bauen** (Sales/PM): Validierte Zahlen & Zahlungsbereitschaft als Proof Points in One-Pager/Deck.
6. **Leads priorisieren** (Sales): Erfasste Leads nach Kanalqualität sortieren und nachfassen.
7. **Messen & nachsteuern** (DATA): Kampagnen-Ergebnis gegen die Test-Baseline prüfen, Budget anpassen.

---

## 4. Tools & Inputs

- **Inputs:** Validierungsergebnisse & Score (Phase 5), Kanalstatistik `channelStats` (Views/CTA/Conversions je Kanal, Phase 4), erfasste Leads inkl. Kanalherkunft, Zahlungsbereitschaft (Preistests), Market Insights (Sprache/Pain Points der Zielgruppe), generierte Marketing-Assets (Content Deployment Agent, Phase 3)
- **Tools:** Ad-Plattformen (Meta/Google/LinkedIn Ads), CRM/Sales-Tool, Analytics, Copy-/Creative-Tools

---

## 5. Outputs / Artefakte

- **Ad-Kampagne:** validierte Copy-Varianten + Budgetverteilung je Kanal
- **Sales-Enablement:** One-Pager/Deck mit belegten Proof Points (Conversion, Score, Zahlungsbereitschaft)
- **Priorisierte Lead-Pipeline** (nach Kanalqualität)
- **Kampagnen-Report** (Ergebnis vs. Test-Baseline)

---

## 6. Frequenz & typischer Zeitaufwand (Startup)

| Aktivität | Aufwand |
|---|---|
| Ad-Copy aus Gewinner ableiten | 0,25–0,5 Tag je Kampagne |
| Budget-/Kanalanalyse | 2–4 Std. je Runde |
| Sales-Material aktualisieren | 0,25–0,5 Tag |
| **Realistische Frequenz** | je validierter Botschaft / laufend bei aktiven Kampagnen |

---

## 7. Stolpersteine & Risiken

- **Zu kleine Stichprobe hochskaliert:** 10-Klick-Test wird zur großen Kampagnen-Aussage → verbranntes Budget.
- **Übertreibung:** „validiert" wird als „garantiert" verkauft → Glaubwürdigkeitsverlust.
- **Kanal-Blindflug:** Budget nach Bauchgefühl statt nach Conversion je Kanal.
- **Copy-Drift:** Anzeige weicht von der getesteten Gewinner-Botschaft ab → Testwert verpufft.
- **Leads verwaisen:** erfasste Kontakte werden nicht (rechtzeitig) nachgefasst.
- **Attribution unsauber:** ohne `channelStats`/Kanal-Tag kein belastbarer ROI-Nachweis.

---

## 8. Handoffs

- **← Phase 4:** liefert Kanal-Performance (`channelStats`) & erfasste Leads.
- **← Phase 5:** liefert Validierungs-Score, Conversion & Zahlungsbereitschaft als Proof Points.
- **← Phase 3:** liefert generierte Marketing-Assets/Copy als Rohmaterial.
- **→ Phase 11:** Kampagnen- & Vertriebsergebnisse fließen in die Post-Launch-Messung.
- **→ Phase 12:** Marktresonanz stützt die Scale/Iterate/Kill-Entscheidung.
- **→ Phase 7:** Kampagnen-Status & Pipeline fließen in die Orchestrierung.

---

## 9. Vergleich: Ohne vs. Mit Agentic PM

| Dimension | Ohne Agentic PM | Mit Agentic PM (Marketing Activation Agent, geplant) |
|---|---|---|
| **Ad-Copy** | manuell aus Ergebnissen abgeleitet | **automatisch generierte Ad-Varianten** aus der Gewinner-Botschaft |
| **Budgetverteilung** | Bauchgefühl / manuelle Analyse | **datenbasierte Budget-Empfehlung** je Kanal aus `channelStats` |
| **Sales-Material** | manuell zusammengestellt | **automatisch befüllter One-Pager** mit validierten Proof Points |
| **Belastbarkeits-Check** | leicht übersehen | Agent markiert zu kleine Stichproben als „nicht werbetauglich" |
| **Lead-Priorisierung** | manuell / gar nicht | Leads nach Kanalqualität vorsortiert & routbar |
| **Konsistenz** | schwankt | einheitliche, belegbare Aussagen über alle Kanäle |

> **Kernnutzen (Zielbild):** Der Marketing Activation Agent schließt die Lücke zwischen „getestet" und „vermarktet": Er verwandelt Experiment-Gewinner automatisch in **werbetaugliche Copy, datenbasierte Budgetvorschläge und belegte Sales-Argumente** — mit eingebauter Ehrlichkeits-Leitplanke (nur belastbare Ergebnisse werden zu Werbeaussagen). *(Dieser Agent ist eine geplante Erweiterung des Agentic-PM-Systems; die finale Freigabe von Aussagen bleibt beim Menschen.)*

---

*Playbook 13/13 · Agentic PM · InsightArcs*
