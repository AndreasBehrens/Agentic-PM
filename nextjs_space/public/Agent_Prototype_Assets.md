# Prototype & Assets Agent – Dokumentation

## Übersicht

Der Prototype & Assets Agent ist ein **Content-Generator für Lean-Validation-Experimente**. Er nimmt die strategischen Vorgaben einer Hypothese (Titel, Beschreibung, Zielgruppe, Erfolgskriterien) und erzeugt daraus konkrete, sofort nutzbare Marketing-Materialien sowie eine priorisierte Umsetzungs-Roadmap für jedes Experiment.

---

## Zeitplan & Auslöser

| Eigenschaft | Wert |
|---|---|
| **Scheduled Task ID** | 51163 |
| **Laufzeit** | Täglich um **08:00 UTC** (10:00 Berliner Zeit) |
| **Datenbank-Script** | `prototype_agent.py` |

---

## Ablauf Schritt für Schritt

### 1. Kontextaufbau aus der Datenbank

Der Agent liest beim Start drei Datensätze:

- **Aktive Hypothesen** (`status = AKTIV`) inkl. `targetAudience`, `successCriteria`, `priority`
- **Offene Experimente** (`status = GEPLANT` oder `LAUFEND`) mit den zugehörigen Hypothesen-Daten
- **Letzte 20 AgentLog-Einträge** des `PrototypeAgent` zur Deduplizierung

### 2. Deduplizierung

Für jedes Experiment prüft der Agent, ob bereits ein `EXPERIMENT_PROCESSED`-Log existiert. Falls ja → Experiment wird übersprungen. So werden keine doppelten Assets erzeugt.

Beispiel aus dem Lauf vom 24.06.: 17 bestehende Experimente übersprungen, 11 neue verarbeitet.

### 3. Asset-Generierung per LLM

Hier passiert die eigentliche Arbeit. Der Agent übergibt dem LLM einen **strukturierten Prompt** mit:

- **Hypothese:** Titel, Beschreibung, Zielgruppe, Erfolgskriterien, Priorität
- **Experiment:** Typ (z.B. Landing Page Test, Smoke Test, A/B Test), Beschreibung, Status
- **Gewünschtes Output-Format:** Ein definiertes JSON-Schema, das sicherstellt, dass alle Assets in einer einheitlichen Struktur zurückkommen

Das LLM generiert daraufhin **kontextbezogene, sofort einsetzbare Marketing- und Validierungs-Assets** – maßgeschneidert auf Experiment-Typ und Zielgruppe.

### 4. Ergebnisse in die Datenbank schreiben

Die generierten Assets werden als JSON in das `results`-Feld des jeweiligen Experiments geschrieben (`update-experiment-results`). Dabei werden bestehende Daten **gemergt** (nicht überschrieben) – neue Schlüssel ergänzen vorhandene.

### 5. Aktivitäts-Logging

- Für jedes verarbeitete Experiment: ein `EXPERIMENT_PROCESSED`-Log
- Am Ende: ein `DAILY_RUN_COMPLETE`-Summary-Log mit Statistiken

---

## Output-Struktur

Jedes Experiment erhält ein `prototype_assets`-Objekt mit folgenden Bereichen:

### `asset_liste`
Aufstellung aller benötigten Materialien:

| Feld | Beschreibung |
|---|---|
| `name` | Name des Assets (z.B. „Landing Page", „CTA-Element") |
| `zweck` | Wofür das Asset gebraucht wird |
| `status` | `konzipiert` (noch umzusetzen) oder `fertig` (Text liegt vor) |
| `aufwand` | Geschätzter Umsetzungsaufwand (z.B. „0.5 Tage", „2-3 Tage") |
| `prioritaet` | `hoch`, `mittel` oder `niedrig` |

### `marketing_copy`
Sofort einsetzbare Texte:

| Feld | Beschreibung |
|---|---|
| `werbetext` | Längerer Marketing-Text (~150 Wörter), conversion-orientiert |
| `email_vorlage.betreff` | E-Mail-Betreffzeile |
| `email_vorlage.body` | Vollständiger E-Mail-Body mit Anrede, Inhalt und CTA |
| `linkedin_posts` | 3 Varianten mit Hashtags, verschiedene Blickwinkel |

### `landing_page_konzept` *(nur bei Landing-Page-Experimenten)*

| Feld | Beschreibung |
|---|---|
| `headline` | Hauptüberschrift der Landing Page |
| `subheadline` | Ergänzende Unterzeile |
| `cta` | Call-to-Action-Text |
| `key_features` | Liste der wichtigsten Produkt-/Service-Vorteile |
| `value_proposition` | Vollständiger Value-Proposition-Text |
| `zielgruppen_ansprache` | Direktansprache der Zielgruppe in deren Sprache |

---

## Konkretes Beispiel

### Kontext

- **Hypothese:** *„B2B-Lieferketten-Absicherung durch integrierten Compliance-Pass (NIS-2, AI Act, DSGVO)"* (Status: AKTIV)
- **Zielgruppe:** Geschäftsführende Gesellschafter / Vertriebsgeschäftsführer (CSO) mittelständischer Zulieferer
- **Erfolgskriterium:** 6% Conversion Rate auf der Landing Page
- **Experiment:** Landing Page Test (generiert am 24.06.2026)

### Generiertes Landing Page Konzept

```
Headline:     „Compliance-Nachweis in Minuten – Großkunden-Audits souverän bestehen"
Subheadline:  „Self-Service-Generator erstellt NIS-2-, AI-Act- und DSGVO-konforme
               Audit-Dokumente ohne Berater und ohne langen Vorlauf."
CTA:          „Jetzt kostenlosen Muster-Fragebogen herunterladen"
```

**Key Features:**
1. Automatische Erstellung standardisierter Audit-Dokumente (NIS-2, AI Act, DSGVO)
2. Integrierte Mitarbeiter-Richtlinien auf Knopfdruck generieren
3. Compliance-Pass als Vertriebswaffe: Großkunden-Anforderungen proaktiv erfüllen
4. Self-Service in unter 30 Minuten – kein externer Berater erforderlich
5. Muster-Fragebogen für Großkunden-Audits sofort verfügbar und herunterladbar

**Value Proposition:**
> Mittelständische Zulieferer und Dienstleister verlieren Großkunden, weil sie deren Compliance-Anforderungen nicht schnell genug nachweisen können. Der Self-Service Compliance-Pass-Generator löst dieses Problem: In unter 30 Minuten erstellt er ein standardisiertes Audit-Dokument inklusive gesetzlicher Mitarbeiter-Richtlinien – ohne Berater, ohne Aufwand. Compliance wird von der lästigen Pflicht zur existenzsichernden Vertriebswaffe.

### Generierter Werbetext

> Veranstalten Ihre Großkunden schon Compliance-Audits? Dann ist jetzt der richtige Zeitpunkt zu handeln.
>
> Unsere dedizierte Landing Page bringt es auf den Punkt: Mittelständische Zulieferer und Dienstleister, die NIS-2-, AI-Act- und DSGVO-Compliance-Nachweise nicht schnell erbringen können, verlieren Aufträge. Unser Self-Service Compliance-Pass-Generator löst dieses Problem in unter 30 Minuten.
>
> Die Landing Page ist conversion-optimiert: Klare Headline, konkreter CTA, sofortiger Mehrwert. Ziel: 6% Conversion Rate. Wir messen, ob die Botschaft stimmt – und optimieren auf Basis echter Daten.
>
> Jetzt Compliance-Status prüfen und den ersten Schritt zur Vertriebswaffe machen.

### Generierte E-Mail-Vorlage

**Betreff:** *Neue Landing Page live: Compliance-Pass-Generator für mittelständische Zulieferer*

```
Sehr geehrte Damen und Herren,

wir haben eine dedizierte Landing Page für unseren Self-Service
Compliance-Pass-Generator veröffentlicht.

Die Kernbotschaft: Veranstalten Ihre Großkunden schon Compliance-Audits?

Wenn ja, dann ist unser Generator das richtige Werkzeug für Sie.
In unter 30 Minuten erstellt er ein standardisiertes Audit-Dokument
inklusive gesetzlicher Mitarbeiter-Richtlinien – ohne Berater, ohne Aufwand.

Was Sie auf der Landing Page finden:
- Klare Erklärung des Problems und der Lösung
- Direkter CTA: Jetzt Compliance-Status prüfen
- Kostenloser Muster-Fragebogen für Großkunden-Audits

Wir testen die Landing Page mit echtem Traffic und optimieren
auf Basis der Ergebnisse.

Besuchen Sie jetzt die Landing Page und prüfen Sie Ihren Compliance-Status.

Mit freundlichen Grüßen,
Ihr Compliance-Pass-Team
```

### Generierte LinkedIn-Posts (3 Varianten)

**Variante 1 – Ergebnis-Fokus:**
> Landing Page live: Veranstalten Ihre Großkunden schon Compliance-Audits?
>
> Das ist die Frage, die wir mittelständischen Zulieferern in DACH stellen.
> Wenn ja: Unser Self-Service Compliance-Pass-Generator erstellt in unter 30 Minuten ein standardisiertes Audit-Dokument – ohne Berater, ohne Aufwand.
>
> Ziel: 6% Conversion Rate. Wir messen, ob die Botschaft stimmt.
>
> \#LandingPage \#Compliance \#NIS2 \#Mittelstand \#ConversionOptimization

**Variante 2 – Methodik-Fokus:**
> Conversion-optimierte Landing Page für B2B-Compliance-Lösung – was wir testen:
>
> Headline: Veranstalten Ihre Großkunden schon Compliance-Audits?
> CTA: Jetzt Compliance-Status prüfen
> Ziel-Conversion: 6%
>
> Warum diese Headline? Weil sie das Problem direkt anspricht – und die Zielgruppe sofort erkennt, ob sie betroffen ist.
>
> Ergebnisse teilen wir in 2 Wochen.
>
> \#LandingPageTest \#CRO \#Compliance \#Mittelstand \#LeanValidation

**Variante 3 – Lean-Validation-Fokus:**
> Wie testet man eine B2B-Wertversprechen-Botschaft, bevor man das Produkt vollständig entwickelt?
>
> Mit einer Landing Page. Und echtem Traffic.
>
> Wir testen gerade, ob Compliance als Vertriebswaffe die richtige Positionierung für mittelständische Zulieferer in DACH ist. Ziel: 6% Conversion Rate.
>
> Wenn die Zahlen stimmen, bauen wir den vollständigen Generator.
>
> \#LeanValidation \#LandingPageTest \#Compliance \#Mittelstand \#ProductManagement

### Generierte Asset-Liste

| # | Asset | Aufwand | Priorität | Status |
|---|---|---|---|---|
| 1 | Landing Page (Compliance-Pass-Generator) | 2-3 Tage | hoch | konzipiert |
| 2 | CTA-Element: „Jetzt Compliance-Status prüfen" | 0.5 Tage | hoch | konzipiert |
| 3 | Werbetext (Copy) | 0.5 Tage | hoch | ✅ fertig |
| 4 | E-Mail-Vorlage (Traffic-Generierung) | 0.5 Tage | hoch | ✅ fertig |
| 5 | LinkedIn-Posts (3 Varianten) | 0.5 Tage | hoch | ✅ fertig |
| 6 | A/B-Test-Setup (Headline-Varianten) | 1 Tag | mittel | konzipiert |
| 7 | Analytics-Setup (Conversion-Tracking) | 0.5 Tage | hoch | konzipiert |

Die Texte (Werbetext, E-Mail, LinkedIn) sind **sofort einsetzbar**. Die technischen Assets (Landing Page, Analytics) sind als **Konzept mit Aufwandsschätzung** dokumentiert.

---

## Architektur-Diagramm

```
[Scheduled Task 08:00 UTC]
        │
        ▼
  prototype_agent.py (DB-Operationen)
        │
  ┌─────┴──────────────────────┐
  │ read-active-hypotheses     │
  │ read-pending-experiments   │
  │ read-existing-logs         │
  │   (Deduplizierung)         │
  └─────┬──────────────────────┘
        │
        ▼
  LLM generiert Assets
  (strukturierter Prompt mit Hypothese +
   Experiment-Kontext + JSON-Schema)
        │
        ▼
  ┌─────────────────────────────────┐
  │ Output je Experiment:           │
  │  • landing_page_konzept         │
  │  • werbetext                    │
  │  • email_vorlage                │
  │  • linkedin_posts (3x)          │
  │  • asset_liste                  │
  └─────┬───────────────────────────┘
        │
        ▼
  update-experiment-results
  (merge in DB → Experiment.results)
        │
        ▼
  log-activity
  (EXPERIMENT_PROCESSED + DAILY_RUN_COMPLETE)
```

---

## Verfügbare CLI-Befehle

```bash
# Aktive Hypothesen lesen
python3 prototype_agent.py read-active-hypotheses

# Experimente für bestimmte Hypothesen lesen
python3 prototype_agent.py read-experiments-for-hypotheses '["hyp-001", "hyp-002"]'

# Alle offenen Experimente lesen
python3 prototype_agent.py read-pending-experiments

# Experiment-Ergebnisse aktualisieren (merge)
python3 prototype_agent.py update-experiment-results '<experiment_id>' '<json_results>'

# Aktivität loggen
python3 prototype_agent.py log-activity '<json>'

# Letzte Logs eines Agents lesen (Deduplizierung)
python3 prototype_agent.py read-existing-logs 'PrototypeAgent'
```

---

## Einsehbarkeit

Alle generierten Assets sind im Dashboard unter dem jeweiligen Experiment → **Ergebnisse (Rohdaten)** als strukturiertes JSON einsehbar.

---

*Stand: 25. Juni 2026*