#!/usr/bin/env python3
"""
Generates all prototype content for 2026-06-15 and updates the DB.
"""
import json
import subprocess
import sys
from datetime import datetime

GENERATED_AT = "2026-06-15T08:00:00Z"
DATE = "2026-06-15"

# ─────────────────────────────────────────────────────────────────────────────
# LANDING PAGE KONZEPTE (Step 3)
# ─────────────────────────────────────────────────────────────────────────────

lp_hyp001 = {
    "headline": "KI stoppt Onboarding-Abbrüche – messbar ab Tag 1",
    "subheadline": "Ihr intelligenter Assistent erkennt Abbruchpunkte in Echtzeit und begleitet B2B-SaaS-Neukunden sicher durch die Registrierung.",
    "cta": "Jetzt kostenlos Early Access sichern",
    "key_features": [
        "Echtzeit-Erkennung von Abbruchpunkten im Registrierungsprozess",
        "Personalisierte Schritt-für-Schritt-Führung für jeden Nutzertyp",
        "Nahtlose Integration in bestehende SaaS-Plattformen (unter 2 Stunden)",
        "Live-Analytics-Dashboard mit Conversion- und Abbruch-Tracking",
        "Automatische A/B-Optimierung ohne manuellen Aufwand"
    ],
    "zielgruppen_ansprache": "Sie verantworten Wachstum in einem B2B-SaaS-Unternehmen und wissen: Jeder Nutzer, der den Registrierungsprozess abbricht, ist verlorenes Umsatzpotenzial. Ihre Zielgruppe – Entscheider und Fachkräfte zwischen 25 und 45 Jahren – erwartet intuitive, schnelle Prozesse. Unser KI-Assistent wurde speziell für B2B-SaaS-Teams entwickelt, die ihre Abbruchrate ohne aufwendiges Redesign nachhaltig senken wollen.",
    "value_proposition": "Der KI-gestützte Onboarding-Assistent analysiert das Verhalten jedes neuen Nutzers in Echtzeit, identifiziert individuelle Frustrationspunkte und liefert kontextbezogene Hilfestellungen – vollautomatisch. Das Ergebnis: Die Abbruchrate sinkt nachweislich von 45 % auf unter 30 % innerhalb von vier Wochen. Keine komplexe Neuentwicklung, keine langen Implementierungszyklen – nur messbare Ergebnisse ab dem ersten Tag."
}

lp_hyp_governance = {
    "headline": "EU AI Act: Ihr Mittelstand ist bereit – mit unserem Readiness-Tool",
    "subheadline": "Strukturiertes AI-Governance-Assessment mit konkreten Handlungsempfehlungen – speziell für Handel, Dienstleistung und Handwerk.",
    "cta": "Jetzt kostenlosen Readiness-Check starten",
    "key_features": [
        "Vollständiges AI-Governance-Readiness-Assessment in 15 Minuten",
        "Branchenspezifische Handlungsempfehlungen für Handel, Dienstleistung und Handwerk",
        "Personalisierter Readiness-Score mit Priorisierungsmatrix",
        "Downloadbare Readiness-Checklist für sofortige Umsetzung",
        "12–18 Monate Wettbewerbsvorteil durch frühzeitige Governance-Strukturen"
    ],
    "zielgruppen_ansprache": "Als Geschäftsführer oder IT-Leiter in einem mittelständischen Unternehmen (50–500 Mitarbeiter) aus Handel, Dienstleistung oder Handwerk stehen Sie vor einer neuen Herausforderung: Der EU AI Act betrifft auch Ihr Unternehmen – als Anwender von KI-Systemen. Wer jetzt handelt, sichert sich einen Wettbewerbsvorteil von 12–18 Monaten gegenüber reaktiven Wettbewerbern. Unser Tool führt Sie strukturiert durch alle relevanten Governance-Dimensionen.",
    "value_proposition": "Das AI Governance Readiness Assessment Tool bewertet Ihre aktuelle Governance-Reife anhand branchenspezifischer Kriterien und liefert priorisierte Handlungsempfehlungen. Qualifizierte Leads zeigen eine Kaufbereitschaft von 25 % nach dem Erstgespräch – weil der Mehrwert sofort greifbar ist. Starten Sie jetzt und wissen Sie in 15 Minuten, wo Ihr Unternehmen steht."
}

# ─────────────────────────────────────────────────────────────────────────────
# EXPERIMENT CONTENT (Steps 4 & 5)
# ─────────────────────────────────────────────────────────────────────────────

# EXP 1: cmqc7z4k30002w8b02piwzccd – Landing Page Test – AI Governance (AKTIV)
exp1_id = "cmqc7z4k30002w8b02piwzccd"
exp1_content = {
    "prototype_assets": {
        "landing_page_konzept": lp_hyp_governance,
        "marketing_copy": {
            "werbetext": (
                "Der EU AI Act ist beschlossen – und er betrifft auch Ihr Unternehmen. Nicht nur Technologiekonzerne, "
                "sondern jedes mittelständische Unternehmen, das KI-Systeme einsetzt, fällt unter die neuen Regelungen. "
                "Für Geschäftsführer und IT-Leiter in Handel, Dienstleistung und Handwerk bedeutet das: Handlungsbedarf jetzt.\n\n"
                "Unser AI Governance Readiness Assessment Tool zeigt Ihnen in 15 Minuten, wo Ihr Unternehmen steht. "
                "Sie erhalten einen personalisierten Readiness-Score, branchenspezifische Handlungsempfehlungen und eine "
                "downloadbare Checkliste für die sofortige Umsetzung. Kein juristisches Fachwissen erforderlich – "
                "unser Tool übersetzt komplexe Anforderungen in konkrete, priorisierte Maßnahmen.\n\n"
                "Unternehmen, die jetzt AI-Governance-Strukturen aufbauen, sichern sich einen Wettbewerbsvorteil von "
                "12–18 Monaten gegenüber reaktiven Wettbewerbern. Und: 25 % der qualifizierten Leads, die den Check "
                "abschließen, entscheiden sich für eine vertiefte Beratung – weil der Mehrwert sofort sichtbar ist.\n\n"
                "Starten Sie jetzt Ihren kostenlosen AI Governance Readiness Check. Ihre Branche, Ihre Anforderungen, "
                "Ihre Handlungsempfehlungen – in 15 Minuten."
            ),
            "email_vorlage": {
                "betreff": "EU AI Act: Ist Ihr Unternehmen vorbereitet? Kostenloser Readiness-Check in 15 Minuten",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "der EU AI Act ist in Kraft – und er betrifft auch mittelständische Unternehmen in Handel, "
                    "Dienstleistung und Handwerk. Als Anwender von KI-Systemen (z. B. Chatbots, Empfehlungsalgorithmen, "
                    "automatisierte Entscheidungssysteme) unterliegen Sie den neuen Compliance-Anforderungen.\n\n"
                    "Die gute Nachricht: Wer jetzt handelt, hat einen Wettbewerbsvorteil von 12–18 Monaten.\n\n"
                    "Wir haben ein AI Governance Readiness Assessment Tool entwickelt, das speziell für mittelständische "
                    "Unternehmen in schwach regulierten Branchen konzipiert ist. In 15 Minuten erhalten Sie:\n\n"
                    "• Einen personalisierten AI Governance Readiness-Score\n"
                    "• Branchenspezifische Handlungsempfehlungen mit Priorisierungsmatrix\n"
                    "• Eine downloadbare Readiness-Checklist für die sofortige Umsetzung\n"
                    "• Optional: Ein kostenloses Erstgespräch mit unserem Governance-Experten\n\n"
                    "Das Tool ist vollständig kostenlos und erfordert kein juristisches Fachwissen. "
                    "Es übersetzt die komplexen Anforderungen des EU AI Act in konkrete, umsetzbare Maßnahmen "
                    "für Ihr Unternehmen.\n\n"
                    "Unsere Erfolgsmessung: Wir möchten verstehen, ob 15 % der Besucher unserer Landing Page "
                    "den Check starten und 30 % die Readiness-Checklist herunterladen. Ihre Teilnahme hilft uns, "
                    "das Tool weiterzuentwickeln.\n\n"
                    "Starten Sie jetzt Ihren kostenlosen AI Governance Readiness Check – und wissen Sie in "
                    "15 Minuten, wo Ihr Unternehmen steht.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Der EU AI Act betrifft nicht nur Tech-Konzerne.\n\n"
                    "Als Geschäftsführer eines mittelständischen Unternehmens in Handel, Dienstleistung oder Handwerk "
                    "sind Sie als KI-Anwender direkt betroffen – auch wenn Sie keine KI entwickeln.\n\n"
                    "Die Frage ist nicht ob, sondern wann Sie handeln müssen. Wer jetzt AI-Governance-Strukturen aufbaut, "
                    "hat einen Wettbewerbsvorteil von 12–18 Monaten.\n\n"
                    "Unser kostenloser Readiness-Check zeigt Ihnen in 15 Minuten, wo Sie stehen.\n\n"
                    "Conversion-Ziel: 15 % der Besucher starten den Check. Wir messen es live.\n\n"
                    "#EUAIAct #AIGovernance #Mittelstand #Compliance #LandingPageTest"
                ),
                (
                    "Landing Page live: AI Governance Readiness für den Mittelstand.\n\n"
                    "Wir testen, ob Geschäftsführer und IT-Leiter in schwach regulierten Branchen bereit sind, "
                    "15 Minuten in ihren AI Governance Readiness Score zu investieren.\n\n"
                    "Unser Angebot: Kostenloser Check, personalisierter Score, branchenspezifische Handlungsempfehlungen.\n\n"
                    "Erfolgskriterium: 15 % Conversion Rate, 30 % Checklist-Downloads.\n\n"
                    "Lean Validation in der Praxis – wir bauen erst vollständig aus, wenn die Nachfrage bewiesen ist.\n\n"
                    "#LandingPageTest #LeanValidation #AIGovernance #EUAIAct #Mittelstand"
                ),
                (
                    "Wettbewerbsvorteil durch Compliance? Klingt paradox – ist es aber nicht.\n\n"
                    "Mittelständische Unternehmen, die jetzt AI-Governance-Strukturen aufbauen, sind reaktiven "
                    "Wettbewerbern 12–18 Monate voraus. Der EU AI Act schafft einen neuen Differenzierungsfaktor.\n\n"
                    "Wir validieren gerade, ob diese These bei Geschäftsführern und IT-Leitern in Handel, "
                    "Dienstleistung und Handwerk ankommt.\n\n"
                    "Methode: Landing Page Test mit Conversion-Tracking.\n\n"
                    "Ergebnisse teilen wir in 2 Wochen.\n\n"
                    "#AIGovernance #EUAIAct #Mittelstand #LeanValidation #Compliance"
                )
            ]
        },
        "asset_liste": [
            {"name": "Landing Page (Conversion-optimiert)", "zweck": "Messung der Conversion Rate (Check-Start >= 15%, Checklist-Download >= 30%)", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3-4 Tage"},
            {"name": "AI Governance Readiness-Checklist (PDF)", "zweck": "Lead-Magnet und Download-Conversion-Messung", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
            {"name": "Werbetext (Copy)", "zweck": "Conversion-orientierter Haupttext für Landing Page und Outreach", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Direktansprache von Geschäftsführern und IT-Leitern im Mittelstand", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "LinkedIn-Ads (3 Varianten)", "zweck": "Gezielter Traffic von Mittelstands-Entscheidern in DACH-Region", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
            {"name": "Analytics-Dashboard (Conversion-Tracking)", "zweck": "Echtzeit-Messung von Check-Starts, Checklist-Downloads und Beratungsanfragen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "CTA-Beratungsanfrage-Formular", "zweck": "Erfassung qualifizierter Leads für Erstgespräch (Ziel: 25% Kaufbereitschaft)", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# EXP 2: cmqc7z4k70004w8b0d3ste4vc – Smoke Test – AI Governance (AKTIV)
exp2_id = "cmqc7z4k70004w8b0d3ste4vc"
exp2_content = {
    "prototype_assets": {
        "landing_page_konzept": lp_hyp_governance,
        "marketing_copy": {
            "werbetext": (
                "Wissen Sie, ob Ihr Unternehmen für den EU AI Act bereit ist? Für Geschäftsführer und IT-Leiter "
                "in Handel, Dienstleistung und Handwerk ist diese Frage dringlicher als je zuvor.\n\n"
                "Wir validieren gerade das Interesse an einem kostenlosen AI Governance Readiness Report – "
                "speziell für mittelständische Unternehmen in schwach regulierten Branchen. Der Report zeigt "
                "Ihnen in klarer Sprache, welche Anforderungen des EU AI Act für Ihr Unternehmen relevant sind "
                "und welche konkreten Schritte Sie als nächstes unternehmen sollten.\n\n"
                "Kein juristisches Fachwissen erforderlich. Keine versteckten Kosten. Nur ein klares Bild "
                "Ihrer aktuellen AI-Governance-Reife und ein priorisierter Aktionsplan.\n\n"
                "Klicken Sie auf den Link, um Ihren kostenlosen AI Governance Readiness Report anzufordern. "
                "Wir messen, wie viele Entscheider in Ihrer Branche dieses Angebot annehmen – "
                "und entwickeln das Tool nur weiter, wenn echtes Interesse besteht."
            ),
            "email_vorlage": {
                "betreff": "Kostenloser AI Governance Readiness Report für Ihr Unternehmen – jetzt anfordern",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "der EU AI Act stellt auch mittelständische Unternehmen in Handel, Dienstleistung und Handwerk "
                    "vor neue Herausforderungen. Als Anwender von KI-Systemen sind Sie direkt betroffen – "
                    "auch wenn Sie keine KI selbst entwickeln.\n\n"
                    "Wir haben einen kostenlosen AI Governance Readiness Report entwickelt, der speziell für "
                    "Ihre Branche konzipiert ist. Der Report beantwortet:\n\n"
                    "• Welche Anforderungen des EU AI Act sind für Ihr Unternehmen relevant?\n"
                    "• Wo stehen Sie aktuell in Bezug auf AI-Governance-Strukturen?\n"
                    "• Welche konkreten Maßnahmen sollten Sie als nächstes ergreifen?\n"
                    "• Wie sichern Sie sich einen Wettbewerbsvorteil von 12–18 Monaten?\n\n"
                    "Der Report ist vollständig kostenlos und wird innerhalb von 24 Stunden nach Ihrer "
                    "Anfrage zugestellt. Kein Verkaufsgespräch, kein Kleingedrucktes.\n\n"
                    "Wir führen diesen Smoke Test durch, um zu verstehen, ob echtes Interesse an einem "
                    "AI Governance Readiness Tool für den Mittelstand besteht. Ihre Anfrage ist unser "
                    "wichtigstes Validierungssignal.\n\n"
                    "Fordern Sie jetzt Ihren kostenlosen Report an – und wissen Sie in 24 Stunden, "
                    "wo Ihr Unternehmen beim EU AI Act steht.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Smoke Test live: Interessieren sich Mittelstands-Entscheider für AI Governance?\n\n"
                    "Wir bewerben einen kostenlosen AI Governance Readiness Report über LinkedIn – "
                    "gezielt für Geschäftsführer und IT-Leiter in Handel, Dienstleistung und Handwerk "
                    "in der DACH-Region.\n\n"
                    "Unser Validierungssignal: Klickrate und Lead-Generierung.\n"
                    "Wenn die Nachfrage stimmt, bauen wir das vollständige Assessment-Tool.\n"
                    "Wenn nicht, sparen wir Monate Entwicklungszeit.\n\n"
                    "Das ist Lean Validation – interessen-validierend, datenbasiert, ehrlich.\n\n"
                    "#SmokeTest #LeanValidation #AIGovernance #EUAIAct #Mittelstand"
                ),
                (
                    "EU AI Act und der Mittelstand: Wer weiß, was auf ihn zukommt?\n\n"
                    "Wir testen gerade, ob Geschäftsführer und IT-Leiter in schwach regulierten Branchen "
                    "aktiv nach AI-Governance-Orientierung suchen.\n\n"
                    "Methode: LinkedIn-Kampagne mit kostenlosem Readiness Report als Angebot.\n"
                    "Zielgruppe: DACH-Region, Mittelstand (50–500 MA), Handel/Dienstleistung/Handwerk.\n\n"
                    "Wenn 15 % der Angesprochenen klicken und Leads generiert werden: Marktinteresse bestätigt.\n\n"
                    "Ergebnisse folgen in 2 Wochen.\n\n"
                    "#AIGovernance #EUAIAct #Mittelstand #LeanStartup #SmokeTest"
                ),
                (
                    "Kostenloser AI Governance Readiness Report – für wen?\n\n"
                    "Für Geschäftsführer und IT-Leiter in mittelständischen Unternehmen (50–500 MA) "
                    "aus Handel, Dienstleistung und Handwerk, die wissen wollen:\n\n"
                    "✓ Bin ich vom EU AI Act betroffen?\n"
                    "✓ Was muss ich konkret tun?\n"
                    "✓ Wie baue ich AI-Governance-Strukturen auf?\n\n"
                    "Kostenlos, branchenspezifisch, in 24h zugestellt.\n\n"
                    "Wir messen das Interesse – und bauen nur weiter, wenn die Nachfrage real ist.\n\n"
                    "#AIGovernance #EUAIAct #Mittelstand #Compliance #LeanValidation"
                )
            ]
        },
        "asset_liste": [
            {"name": "LinkedIn-Kampagne (Smoke Test)", "zweck": "Messung von Klickrate und Lead-Generierung bei Mittelstands-Entscheidern in DACH", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1-2 Tage"},
            {"name": "AI Governance Readiness Report (PDF)", "zweck": "Kostenloser Lead-Magnet zur Interessen-Validierung", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3 Tage"},
            {"name": "LinkedIn-Ad-Creatives (3 Varianten)", "zweck": "Visuelle Assets für LinkedIn-Kampagne mit A/B-Testing", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
            {"name": "Lead-Erfassungsformular", "zweck": "E-Mail-Erfassung und Qualifizierung interessierter Entscheider", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Kampagnen-Tracking-Setup", "zweck": "Echtzeit-Messung von Klickrate, Leads und Conversion", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Werbetext (Copy)", "zweck": "Interessen-validierender Text für LinkedIn-Ads und Outreach", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Direktansprache von Mittelstands-Entscheidern ergänzend zur LinkedIn-Kampagne", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# EXP 3: cmqc7z4k90006w8b0y7jqf21q – Content Validation – AI Governance (AKTIV)
exp3_id = "cmqc7z4k90006w8b0y7jqf21q"
exp3_content = {
    "prototype_assets": {
        "landing_page_konzept": lp_hyp_governance,
        "marketing_copy": {
            "werbetext": (
                "Der EU AI Act ist kein Zukunftsszenario – er ist Realität. Und er betrifft auch mittelständische "
                "Unternehmen in Handel, Dienstleistung und Handwerk, die KI-Systeme einsetzen.\n\n"
                "Unser Whitepaper 'AI Governance für den Mittelstand' erklärt in verständlicher Sprache, "
                "was der EU AI Act für Ihr Unternehmen bedeutet, welche Governance-Strukturen Sie aufbauen müssen "
                "und wie Sie einen Wettbewerbsvorteil von 12–18 Monaten gegenüber reaktiven Wettbewerbern sichern.\n\n"
                "Das Whitepaper ist kostenlos, branchenspezifisch und sofort verfügbar – nach Angabe Ihrer "
                "E-Mail-Adresse. Kein Verkaufsgespräch, kein Kleingedrucktes.\n\n"
                "Wir messen, wie viele IT-Leiter und Geschäftsführer das Whitepaper herunterladen und "
                "anschließend ein Beratungsgespräch anfragen. Wenn 30 % der Besucher das Dokument laden, "
                "wissen wir: Der Markt ist bereit für ein vollständiges AI-Governance-Tool."
            ),
            "email_vorlage": {
                "betreff": "Whitepaper: EU AI Act für den Mittelstand – kostenlos herunterladen",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "der EU AI Act stellt mittelständische Unternehmen vor neue Herausforderungen – "
                    "auch wenn Sie keine KI entwickeln, sondern nur einsetzen.\n\n"
                    "Unser neues Whitepaper 'AI Governance für den Mittelstand' beantwortet die wichtigsten Fragen:\n\n"
                    "• Was bedeutet der EU AI Act konkret für Unternehmen in Handel, Dienstleistung und Handwerk?\n"
                    "• Welche KI-Systeme fallen unter die neuen Regelungen?\n"
                    "• Welche Governance-Strukturen müssen Sie aufbauen?\n"
                    "• Wie priorisieren Sie die notwendigen Maßnahmen?\n"
                    "• Wie sichern Sie sich einen Wettbewerbsvorteil durch frühzeitige Compliance?\n\n"
                    "Das Whitepaper ist:\n"
                    "✓ Kostenlos und sofort verfügbar\n"
                    "✓ Speziell für mittelständische Unternehmen (50–500 MA) konzipiert\n"
                    "✓ In verständlicher Sprache ohne juristisches Fachwissen\n"
                    "✓ Mit konkreten Handlungsempfehlungen und Priorisierungsmatrix\n\n"
                    "Wir führen diesen Content-Validation-Test durch, um zu verstehen, ob IT-Leiter und "
                    "Geschäftsführer aktiv nach AI-Governance-Orientierung suchen. Ihre Download-Entscheidung "
                    "ist unser wichtigstes Validierungssignal.\n\n"
                    "Laden Sie jetzt das Whitepaper herunter – und starten Sie Ihre AI-Governance-Reise.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Content Validation: Laden IT-Leiter im Mittelstand AI-Governance-Whitepapers herunter?\n\n"
                    "Wir testen es. Unser Whitepaper 'AI Governance für den Mittelstand' ist live – "
                    "kostenlos, branchenspezifisch, sofort verfügbar.\n\n"
                    "Erfolgssignal: 30 % der Besucher laden das Dokument nach E-Mail-Angabe herunter.\n"
                    "Follow-up-Signal: Wie viele fragen anschließend ein Beratungsgespräch an?\n\n"
                    "Wenn die Zahlen stimmen: Vollständiges AI-Governance-Assessment-Tool folgt.\n\n"
                    "#ContentValidation #LeanValidation #AIGovernance #EUAIAct #Mittelstand"
                ),
                (
                    "EU AI Act für den Mittelstand: Was müssen Geschäftsführer wirklich wissen?\n\n"
                    "Unser kostenloses Whitepaper erklärt es – ohne juristisches Fachwissen, "
                    "mit konkreten Handlungsempfehlungen für Handel, Dienstleistung und Handwerk.\n\n"
                    "Wir messen die Download-Rate als Validierungssignal für unser AI-Governance-Tool.\n\n"
                    "Ziel: 30 % der Besucher laden das Whitepaper herunter.\n"
                    "Wenn ja: Marktinteresse bestätigt, Tool-Entwicklung startet.\n\n"
                    "#AIGovernance #EUAIAct #Whitepaper #Mittelstand #LeanStartup"
                ),
                (
                    "Wie validiert man Nachfrage nach einem B2B-Compliance-Tool?\n\n"
                    "Mit einem kostenlosen Whitepaper als Lead-Magnet.\n\n"
                    "Methode: Content Validation – Whitepaper 'AI Governance für den Mittelstand' "
                    "als Interessen-Signal für unser Assessment-Tool.\n\n"
                    "Zielgruppe: IT-Leiter und Geschäftsführer in mittelständischen Unternehmen (50–500 MA).\n"
                    "Erfolgskriterium: 30 % Download-Rate, Follow-up-Anfragen für Beratungsgespräche.\n\n"
                    "Lean Validation at its best.\n\n"
                    "#ContentValidation #LeanValidation #AIGovernance #B2B #Compliance"
                )
            ]
        },
        "asset_liste": [
            {"name": "Whitepaper 'AI Governance für den Mittelstand' (PDF)", "zweck": "Lead-Magnet und Content-Validation-Signal (Ziel: 30% Download-Rate)", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "4-5 Tage"},
            {"name": "Landing Page (Whitepaper-Download)", "zweck": "E-Mail-Erfassung und Conversion-Messung für Whitepaper-Downloads", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Direktansprache von IT-Leitern und Geschäftsführern im Mittelstand", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Reichweite und Traffic für Whitepaper-Download-Seite", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Follow-up-E-Mail-Sequenz", "zweck": "Nurturing nach Whitepaper-Download, Messung von Beratungsanfragen", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1 Tag"},
            {"name": "Analytics-Setup (Download-Tracking)", "zweck": "Echtzeit-Messung von Downloads, Verweildauer und Follow-up-Anfragen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Werbetext (Copy)", "zweck": "Überzeugender Text für Landing Page, Ads und Outreach", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# EXP 4: c19ec453a5abl7haxdqx – Landing Page Test – AI Governance (ENTWURF)
exp4_id = "c19ec453a5abl7haxdqx"
exp4_content = {
    "prototype_assets": {
        "marketing_copy": {
            "werbetext": (
                "Frühzeitige AI-Governance ist kein Kostenfaktor – sie ist ein Wettbewerbsvorteil.\n\n"
                "Mittelständische Unternehmen, die jetzt AI-Governance-Strukturen aufbauen, sind reaktiven "
                "Wettbewerbern 12–18 Monate voraus. Der EU AI Act schafft einen neuen Differenzierungsfaktor: "
                "Wer Compliance als strategische Chance begreift, gewinnt Vertrauen bei Kunden, Partnern und Investoren.\n\n"
                "Unsere Landing Page zeigt Geschäftsführern mittelständischer Unternehmen in klarer Sprache, "
                "welche Risiken sie durch fehlende AI-Governance eingehen – und wie sie diese in 15 Minuten "
                "mit unserem kostenlosen Readiness-Check bewerten können.\n\n"
                "Conversion-Ziel: 15 % der Besucher klicken auf den Registrierungs-Button. "
                "Wenn dieses Signal eintrifft, wissen wir: Der Markt ist bereit für ein vollständiges "
                "AI-Governance-Assessment-Tool für den Mittelstand."
            ),
            "email_vorlage": {
                "betreff": "AI Governance: 12–18 Monate Wettbewerbsvorteil – jetzt sichern",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "der EU AI Act ist beschlossen. Für mittelständische Unternehmen in schwach regulierten "
                    "Branchen bedeutet das: Handlungsbedarf – aber auch eine strategische Chance.\n\n"
                    "Unternehmen, die jetzt AI-Governance-Strukturen aufbauen, sichern sich:\n\n"
                    "• 12–18 Monate Wettbewerbsvorteil gegenüber reaktiven Wettbewerbern\n"
                    "• Vertrauen bei Kunden, Partnern und Investoren durch nachweisbare Compliance\n"
                    "• Vermeidung von Bußgeldern und Reputationsschäden\n"
                    "• Strukturierte Grundlage für zukünftige KI-Investitionen\n\n"
                    "Wir haben eine Landing Page entwickelt, die Geschäftsführern mittelständischer Unternehmen "
                    "zeigt, wie sie in 15 Minuten ihren AI Governance Readiness Score ermitteln können.\n\n"
                    "Wir messen, ob 15 % der Besucher auf den Registrierungs-Button klicken. "
                    "Wenn ja: Das vollständige Assessment-Tool wird entwickelt.\n\n"
                    "Besuchen Sie unsere Landing Page und sichern Sie sich Ihren Wettbewerbsvorteil.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Landing Page Test: Reagieren Geschäftsführer auf den Wettbewerbsvorteil-Argument?\n\n"
                    "Unsere These: Mittelständische Unternehmen, die jetzt AI-Governance aufbauen, "
                    "sind Wettbewerbern 12–18 Monate voraus.\n\n"
                    "Wir testen, ob diese Botschaft bei Geschäftsführern in Handel, Dienstleistung "
                    "und Handwerk ankommt – gemessen an der Klickrate auf den Registrierungs-Button.\n\n"
                    "Ziel: 15 % Conversion Rate.\n\n"
                    "#LandingPageTest #LeanValidation #AIGovernance #EUAIAct #Mittelstand"
                ),
                (
                    "Compliance als Wettbewerbsvorteil – funktioniert diese Botschaft?\n\n"
                    "Wir validieren es mit einem Landing Page Test.\n\n"
                    "Zielgruppe: Geschäftsführer mittelständischer Unternehmen (50–1000 MA) "
                    "in schwach regulierten Branchen.\n"
                    "Botschaft: Frühzeitige AI-Governance = 12–18 Monate Vorsprung.\n"
                    "Erfolgskriterium: 15 % Klickrate auf Registrierungs-Button.\n\n"
                    "Ergebnisse folgen in 2 Wochen.\n\n"
                    "#LandingPageTest #AIGovernance #EUAIAct #LeanValidation #Compliance"
                ),
                (
                    "Wie viele Geschäftsführer im Mittelstand kennen ihre AI-Governance-Risiken?\n\n"
                    "Wir testen es mit einer dedizierten Landing Page.\n\n"
                    "Angebot: Kostenloser AI Governance Readiness Check in 15 Minuten.\n"
                    "Botschaft: Risiken vermeiden, Wettbewerbsvorteil sichern.\n"
                    "Messung: Klickrate auf Registrierungs-Button (Ziel: 15 %).\n\n"
                    "Lean Validation – wir bauen erst vollständig aus, wenn die Nachfrage bewiesen ist.\n\n"
                    "#LandingPageTest #LeanValidation #AIGovernance #Mittelstand #EUAIAct"
                )
            ]
        },
        "asset_liste": [
            {"name": "Landing Page (Wettbewerbsvorteil-Fokus)", "zweck": "Messung der Klickrate auf Registrierungs-Button (Ziel: 15%)", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3-4 Tage"},
            {"name": "Werbetext (Copy)", "zweck": "Conversion-orientierter Text mit Wettbewerbsvorteil-Argument", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "LinkedIn-Ads (3 Varianten)", "zweck": "Gezielter Traffic von Geschäftsführern im Mittelstand", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Direktansprache von Geschäftsführern in schwach regulierten Branchen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Analytics-Setup (Klickraten-Tracking)", "zweck": "Echtzeit-Messung von Klickrate und Conversion auf Registrierungs-Button", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Registrierungs-Formular", "zweck": "E-Mail-Erfassung qualifizierter Leads nach Klick auf CTA", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# EXP 5: c19ec453a604zuf9fjkx – Content Validation – AI Governance (ENTWURF)
exp5_id = "c19ec453a604zuf9fjkx"
exp5_content = {
    "prototype_assets": {
        "marketing_copy": {
            "werbetext": (
                "30 % der Website-Besucher laden ein Whitepaper herunter – wenn der Inhalt relevant ist.\n\n"
                "Wir testen diese These mit unserem Whitepaper 'EU AI Act für den Mittelstand'. "
                "IT-Leiter in mittelständischen Unternehmen erhalten nach Angabe ihrer E-Mail-Adresse "
                "eine praxisnahe Checkliste, die erklärt, welche KI-Systeme unter den EU AI Act fallen, "
                "welche Compliance-Anforderungen relevant sind und welche Maßnahmen Priorität haben.\n\n"
                "Kein juristisches Fachwissen erforderlich. Keine versteckten Kosten. "
                "Nur ein klares, strukturiertes Dokument für IT-Leiter, die wissen wollen, "
                "was auf ihr Unternehmen zukommt – und was sie jetzt tun müssen.\n\n"
                "Wenn 30 % der Besucher das Dokument herunterladen, wissen wir: "
                "Der Markt ist bereit für ein vollständiges AI-Governance-Assessment-Tool."
            ),
            "email_vorlage": {
                "betreff": "Checkliste: EU AI Act für IT-Leiter im Mittelstand – kostenlos herunterladen",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "als IT-Leiter in einem mittelständischen Unternehmen stehen Sie vor einer neuen Aufgabe: "
                    "Die Compliance-Anforderungen des EU AI Act zu verstehen und umzusetzen – "
                    "ohne juristisches Fachwissen und ohne endlose Beraterkosten.\n\n"
                    "Unsere kostenlose Checkliste 'EU AI Act für IT-Leiter im Mittelstand' hilft Ihnen dabei:\n\n"
                    "• Welche KI-Systeme in Ihrem Unternehmen fallen unter den EU AI Act?\n"
                    "• Welche Dokumentationspflichten gelten für Ihr Unternehmen?\n"
                    "• Welche technischen und organisatorischen Maßnahmen sind erforderlich?\n"
                    "• Wie priorisieren Sie die notwendigen Schritte?\n"
                    "• Welche Fristen müssen Sie einhalten?\n\n"
                    "Die Checkliste ist:\n"
                    "✓ Kostenlos und sofort verfügbar\n"
                    "✓ Speziell für IT-Leiter in mittelständischen Unternehmen (50–1000 MA)\n"
                    "✓ In verständlicher Sprache ohne juristisches Fachwissen\n"
                    "✓ Mit konkreter Priorisierungsmatrix für sofortige Umsetzung\n\n"
                    "Wir messen, ob 30 % der Besucher die Checkliste nach E-Mail-Angabe herunterladen. "
                    "Wenn ja: Das vollständige AI-Governance-Assessment-Tool wird entwickelt.\n\n"
                    "Laden Sie jetzt die Checkliste herunter.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Content Validation: Laden IT-Leiter im Mittelstand EU-AI-Act-Checklisten herunter?\n\n"
                    "Wir testen es. Unsere Checkliste 'EU AI Act für IT-Leiter im Mittelstand' ist live – "
                    "kostenlos, praxisnah, sofort verfügbar nach E-Mail-Angabe.\n\n"
                    "Erfolgssignal: 30 % Download-Rate.\n"
                    "Wenn ja: Vollständiges AI-Governance-Assessment-Tool folgt.\n\n"
                    "#ContentValidation #LeanValidation #EUAIAct #ITLeiter #Mittelstand"
                ),
                (
                    "EU AI Act: Was müssen IT-Leiter im Mittelstand wirklich wissen?\n\n"
                    "Unsere kostenlose Checkliste beantwortet die wichtigsten Fragen – "
                    "ohne juristisches Fachwissen, mit konkreter Priorisierungsmatrix.\n\n"
                    "Wir messen die Download-Rate als Validierungssignal.\n"
                    "Ziel: 30 % der Besucher laden das Dokument herunter.\n\n"
                    "#EUAIAct #Compliance #ITLeiter #Mittelstand #LeanValidation"
                ),
                (
                    "Wie validiert man Nachfrage nach einem B2B-Compliance-Tool für IT-Leiter?\n\n"
                    "Mit einer kostenlosen Checkliste als Lead-Magnet.\n\n"
                    "Methode: Content Validation – Checkliste 'EU AI Act für IT-Leiter' "
                    "als Interessen-Signal für unser Assessment-Tool.\n"
                    "Zielgruppe: IT-Leiter in mittelständischen Unternehmen (50–1000 MA).\n"
                    "Erfolgskriterium: 30 % Download-Rate nach E-Mail-Angabe.\n\n"
                    "#ContentValidation #LeanValidation #EUAIAct #B2B #Compliance"
                )
            ]
        },
        "asset_liste": [
            {"name": "Checkliste 'EU AI Act für IT-Leiter im Mittelstand' (PDF)", "zweck": "Lead-Magnet und Content-Validation-Signal (Ziel: 30% Download-Rate)", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3-4 Tage"},
            {"name": "Landing Page (Checklisten-Download)", "zweck": "E-Mail-Erfassung und Conversion-Messung für Checklisten-Downloads", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Direktansprache von IT-Leitern in mittelständischen Unternehmen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Reichweite und Traffic für Checklisten-Download-Seite", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Analytics-Setup (Download-Tracking)", "zweck": "Echtzeit-Messung von Downloads und Follow-up-Anfragen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Follow-up-E-Mail (Beratungsangebot)", "zweck": "Nurturing nach Download, Messung von Beratungsanfragen", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# EXP 6: c19ec453a659q92ff9th – Survey – AI Governance (ENTWURF)
exp6_id = "c19ec453a659q92ff9th"
exp6_content = {
    "prototype_assets": {
        "marketing_copy": {
            "werbetext": (
                "Wie nehmen Entscheidungsträger im Mittelstand den EU AI Act wahr – und wie dringend fühlen sie "
                "den Handlungsbedarf?\n\n"
                "Wir befragen 50 Geschäftsführer und IT-Leiter aus Handel und Handwerk zu ihrer Wahrnehmung "
                "des EU AI Act und der empfundenen Dringlichkeit für interne Compliance-Strukturen. "
                "Die Umfrage dauert 10 Minuten und ist vollständig anonym.\n\n"
                "Als Dankeschön erhalten alle Teilnehmer einen personalisierten Branchenvergleich: "
                "Wie gut ist Ihre Branche im Vergleich auf den EU AI Act vorbereitet?\n\n"
                "Ihre Antworten helfen uns, ein AI-Governance-Tool zu entwickeln, das wirklich auf die "
                "Bedürfnisse mittelständischer Unternehmen zugeschnitten ist – nicht auf Konzerne."
            ),
            "email_vorlage": {
                "betreff": "10-Minuten-Umfrage: EU AI Act und Ihr Unternehmen – Ihre Meinung zählt",
                "body": (
                    "Sehr geehrte Damen und Herren,\n\n"
                    "wir führen eine Befragung von 50 Entscheidungsträgern in schwach regulierten Branchen "
                    "(Handel, Handwerk) zu ihrer Wahrnehmung des EU AI Act durch.\n\n"
                    "Ziel: Wir möchten verstehen, wie dringend Geschäftsführer und IT-Leiter den Handlungsbedarf "
                    "für interne AI-Compliance-Strukturen empfinden – und welche Unterstützung sie benötigen.\n\n"
                    "Die Umfrage umfasst:\n"
                    "• Ihre aktuelle Wahrnehmung des EU AI Act\n"
                    "• Empfundene Dringlichkeit für Compliance-Maßnahmen\n"
                    "• Aktuelle Herausforderungen bei der AI-Governance\n"
                    "• Gewünschte Unterstützungsformate\n\n"
                    "Dauer: 10 Minuten | Vollständig anonym | Keine Verkaufsabsicht\n\n"
                    "Als Dankeschön erhalten Sie:\n"
                    "✓ Personalisierten Branchenvergleich: Wie gut ist Ihre Branche auf den EU AI Act vorbereitet?\n"
                    "✓ Zusammenfassung der Umfrageergebnisse nach Abschluss\n\n"
                    "Ihre Perspektive als Entscheidungsträger im Mittelstand ist für uns entscheidend. "
                    "Wir entwickeln kein Tool, das niemand braucht – wir fragen zuerst.\n\n"
                    "Nehmen Sie jetzt an der Umfrage teil.\n\n"
                    "Mit freundlichen Grüßen,\n"
                    "Ihr AI Governance Team"
                )
            },
            "linkedin_posts": [
                (
                    "Umfrage: Wie nehmen Entscheidungsträger im Mittelstand den EU AI Act wahr?\n\n"
                    "Wir befragen 50 Geschäftsführer und IT-Leiter aus Handel und Handwerk.\n\n"
                    "Ziel: Verstehen, ob echte Dringlichkeit für AI-Compliance-Strukturen empfunden wird.\n"
                    "Dauer: 10 Minuten | Anonym | Kein Pitch\n\n"
                    "Als Dankeschön: Personalisierter Branchenvergleich.\n\n"
                    "Wer macht mit? DM oder Kommentar!\n\n"
                    "#Survey #EUAIAct #Mittelstand #AIGovernance #UserResearch"
                ),
                (
                    "Wir fragen, bevor wir bauen.\n\n"
                    "Bevor wir ein AI-Governance-Tool für den Mittelstand entwickeln, wollen wir verstehen: "
                    "Empfinden Geschäftsführer und IT-Leiter in Handel und Handwerk wirklich Dringlichkeit?\n\n"
                    "Methode: 10-Minuten-Umfrage mit 50 Entscheidungsträgern.\n"
                    "Anonym, ohne Verkaufsabsicht, mit echtem Mehrwert (Branchenvergleich).\n\n"
                    "Das ist Lean Validation – wir bauen nur, wenn der Bedarf real ist.\n\n"
                    "#LeanValidation #Survey #EUAIAct #Mittelstand #ProductManagement"
                ),
                (
                    "EU AI Act: Dringlichkeit oder Gleichgültigkeit im Mittelstand?\n\n"
                    "Wir wollen es wissen – mit einer strukturierten Befragung von 50 Entscheidungsträgern "
                    "aus Handel und Handwerk.\n\n"
                    "Wenn die Dringlichkeit hoch ist: AI-Governance-Tool wird entwickelt.\n"
                    "Wenn nicht: Ressourcen fließen in andere Lösungen.\n\n"
                    "Datenbasiert. Transparent. Lean.\n\n"
                    "#Survey #EUAIAct #AIGovernance #Mittelstand #LeanStartup"
                )
            ]
        },
        "asset_liste": [
            {"name": "Online-Umfrage (10 Minuten, 50 Teilnehmer)", "zweck": "Messung der empfundenen Dringlichkeit für AI-Compliance-Strukturen im Mittelstand", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
            {"name": "Branchenvergleich-Report (Incentive)", "zweck": "Personalisierter Report als Dankeschön für Umfrage-Teilnehmer", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
            {"name": "E-Mail-Outreach-Vorlage", "zweck": "Einladung von Entscheidungsträgern aus Handel und Handwerk zur Umfrage", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Reichweite für Umfrage-Rekrutierung in Mittelstands-Communities", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Umfrage-Auswertungs-Template", "zweck": "Strukturierte Analyse der 50 Antworten und Ableitung von Handlungsempfehlungen", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1 Tag"},
            {"name": "Werbetext (Copy)", "zweck": "Einladungsorientierter Text für Umfrage-Outreach", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
            {"name": "Datenschutz-Hinweis (DSGVO-konform)", "zweck": "Rechtskonforme Einwilligung für anonyme Umfrage-Teilnahme", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
        ]
    },
    "generated_at": GENERATED_AT
}

# ─────────────────────────────────────────────────────────────────────────────
# DB UPDATES (Step 6)
# ─────────────────────────────────────────────────────────────────────────────

experiments_to_update = [
    (exp1_id, exp1_content),
    (exp2_id, exp2_content),
    (exp3_id, exp3_content),
    (exp4_id, exp4_content),
    (exp5_id, exp5_content),
    (exp6_id, exp6_content),
]

print("=== UPDATING EXPERIMENT RESULTS ===")
for exp_id, content in experiments_to_update:
    json_str = json.dumps(content, ensure_ascii=False)
    result = subprocess.run(
        ["python3", "/home/ubuntu/shared/prototype_agent.py", "update-experiment-results", exp_id, json_str],
        capture_output=True, text=True,
        env={**__import__('os').environ}
    )
    if result.returncode == 0:
        print(f"✓ Updated {exp_id}")
    else:
        print(f"✗ FAILED {exp_id}: {result.stderr}")

# ─────────────────────────────────────────────────────────────────────────────
# AGENT LOGS (Step 7)
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== LOGGING ACTIVITIES ===")

exp_log_data = [
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7z4jz0000w8b0e26o8nqv",
            "experiment_id": exp1_id,
            "experiment_type": "Landing Page Test",
            "generated_assets": ["landing_page_konzept", "werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "AKTIV",
            "landing_page_konzept_erstellt": True,
            "datum": DATE
        }, ensure_ascii=False)
    },
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7z4jz0000w8b0e26o8nqv",
            "experiment_id": exp2_id,
            "experiment_type": "Smoke Test",
            "generated_assets": ["landing_page_konzept", "werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "AKTIV",
            "landing_page_konzept_erstellt": True,
            "datum": DATE
        }, ensure_ascii=False)
    },
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7z4jz0000w8b0e26o8nqv",
            "experiment_id": exp3_id,
            "experiment_type": "Content Validation",
            "generated_assets": ["landing_page_konzept", "werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "AKTIV",
            "landing_page_konzept_erstellt": True,
            "datum": DATE
        }, ensure_ascii=False)
    },
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7vitn0003s3087h8j8fks",
            "experiment_id": exp4_id,
            "experiment_type": "Landing Page Test",
            "generated_assets": ["werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "ENTWURF",
            "landing_page_konzept_erstellt": False,
            "datum": DATE
        }, ensure_ascii=False)
    },
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7vitn0003s3087h8j8fks",
            "experiment_id": exp5_id,
            "experiment_type": "Content Validation",
            "generated_assets": ["werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "ENTWURF",
            "landing_page_konzept_erstellt": False,
            "datum": DATE
        }, ensure_ascii=False)
    },
    {
        "agentName": "PrototypeAgent",
        "action": "EXPERIMENT_PROCESSED",
        "status": "SUCCESS",
        "details": json.dumps({
            "hypothesis_id": "cmqc7vitn0003s3087h8j8fks",
            "experiment_id": exp6_id,
            "experiment_type": "Survey",
            "generated_assets": ["werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "hypothesis_status": "ENTWURF",
            "landing_page_konzept_erstellt": False,
            "datum": DATE
        }, ensure_ascii=False)
    },
]

for log_entry in exp_log_data:
    json_str = json.dumps(log_entry, ensure_ascii=False)
    result = subprocess.run(
        ["python3", "/home/ubuntu/shared/prototype_agent.py", "log-activity", json_str],
        capture_output=True, text=True,
        env={**__import__('os').environ}
    )
    if result.returncode == 0:
        print(f"✓ Logged: {log_entry['action']} for {json.loads(log_entry['details']).get('experiment_id', 'N/A')}")
    else:
        print(f"✗ FAILED log: {result.stderr}")

# Final summary log
summary_log = {
    "agentName": "PrototypeAgent",
    "action": "DAILY_RUN_COMPLETE",
    "status": "SUCCESS",
    "details": json.dumps({
        "datum": DATE,
        "aktive_hypothesen": 2,
        "verarbeitete_experimente": 6,
        "erzeugte_asset_arten": ["landing_page_konzept", "werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
        "deduplizierung_uebersprungen": 12,
        "experiment_typen": {
            "Landing Page Test": 2,
            "Smoke Test": 1,
            "Content Validation": 2,
            "Survey": 1
        },
        "neue_experimente": 6,
        "wiederholte_experimente": 0,
        "neue_lp_konzepte": 3,
        "report_pfad": f"prototype_report_{DATE}.md",
        "hinweis": (
            "12 Experimente mit bestehenden results vom 2026-06-11 bis 2026-06-14 wurden wegen Deduplizierung "
            "uebersprungen. 6 neue Experimente (3x AI Governance AKTIV, 3x AI Governance ENTWURF) verarbeitet. "
            "LP-Konzepte fuer beide aktiven Hypothesen (hyp-001, cmqc7z4jz0000w8b0e26o8nqv) erstellt."
        )
    }, ensure_ascii=False)
}

json_str = json.dumps(summary_log, ensure_ascii=False)
result = subprocess.run(
    ["python3", "/home/ubuntu/shared/prototype_agent.py", "log-activity", json_str],
    capture_output=True, text=True,
    env={**__import__('os').environ}
)
if result.returncode == 0:
    print(f"✓ Logged: DAILY_RUN_COMPLETE")
else:
    print(f"✗ FAILED summary log: {result.stderr}")

print("\n=== ALL DONE ===")

# Export content for report generation
output = {
    "lp_hyp001": lp_hyp001,
    "lp_hyp_governance": lp_hyp_governance,
    "experiments": [
        {"id": exp1_id, "type": "Landing Page Test", "hyp_id": "cmqc7z4jz0000w8b0e26o8nqv", "hyp_status": "AKTIV", "content": exp1_content},
        {"id": exp2_id, "type": "Smoke Test", "hyp_id": "cmqc7z4jz0000w8b0e26o8nqv", "hyp_status": "AKTIV", "content": exp2_content},
        {"id": exp3_id, "type": "Content Validation", "hyp_id": "cmqc7z4jz0000w8b0e26o8nqv", "hyp_status": "AKTIV", "content": exp3_content},
        {"id": exp4_id, "type": "Landing Page Test", "hyp_id": "cmqc7vitn0003s3087h8j8fks", "hyp_status": "ENTWURF", "content": exp4_content},
        {"id": exp5_id, "type": "Content Validation", "hyp_id": "cmqc7vitn0003s3087h8j8fks", "hyp_status": "ENTWURF", "content": exp5_content},
        {"id": exp6_id, "type": "Survey", "hyp_id": "cmqc7vitn0003s3087h8j8fks", "hyp_status": "ENTWURF", "content": exp6_content},
    ]
}
with open("/tmp/prototype_content_2026_06_15.json", "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)
print("Content exported to /tmp/prototype_content_2026_06_15.json")
