#!/usr/bin/env python3
"""Generate all assets for 2026-06-24 PrototypeAgent run."""

import json
import subprocess
import sys
import os

GENERATED_AT = "2026-06-24T08:00:00Z"

# ============================================================
# HYPOTHESEN (AKTIV)
# ============================================================

# Hypothese 1: cmqkqcavv0000p608385oxnsc - B2B Compliance-Pass
hyp_compliance_lp = {
    "headline": "Compliance-Nachweis in Minuten – Großkunden-Audits souverän bestehen",
    "subheadline": "Self-Service-Generator erstellt NIS-2-, AI-Act- und DSGVO-konforme Audit-Dokumente ohne Berater und ohne langen Vorlauf.",
    "cta": "Jetzt kostenlosen Muster-Fragebogen herunterladen",
    "key_features": [
        "Automatische Erstellung standardisierter Audit-Dokumente (NIS-2, AI Act, DSGVO)",
        "Integrierte Mitarbeiter-Richtlinien auf Knopfdruck generieren",
        "Compliance-Pass als Vertriebswaffe: Großkunden-Anforderungen proaktiv erfüllen",
        "Self-Service in unter 30 Minuten – kein externer Berater erforderlich",
        "Muster-Fragebogen für Großkunden-Audits sofort verfügbar und herunterladbar"
    ],
    "zielgruppen_ansprache": (
        "Sie sind geschäftsführender Gesellschafter oder Vertriebsgeschäftsführer (CSO) eines mittelständischen "
        "Zulieferers oder Dienstleisters. Ihre Großkunden stellen zunehmend Compliance-Anforderungen – NIS-2, AI Act, "
        "DSGVO – und Sie müssen diese ad hoc und lückenlos nachweisen können. Bisher kostet das Wochen, externe Berater "
        "und viel Nerven. Mit unserem Self-Service Compliance-Pass-Generator wird Compliance zur Vertriebswaffe: "
        "Sie reagieren schneller als Ihre Wettbewerber und sichern Ihre Großkundenbeziehungen nachhaltig ab."
    ),
    "value_proposition": (
        "Mittelständische Zulieferer und Dienstleister verlieren Großkunden, weil sie deren Compliance-Anforderungen "
        "nicht schnell genug nachweisen können. Der Self-Service Compliance-Pass-Generator löst dieses Problem: "
        "In unter 30 Minuten erstellt er ein standardisiertes Audit-Dokument inklusive gesetzlicher Mitarbeiter-Richtlinien "
        "– ohne Berater, ohne Aufwand. Compliance wird von der lästigen Pflicht zur existenzsichernden Vertriebswaffe."
    )
}

# Hypothese 2: hyp-001 - KI-Onboarding-Assistent
hyp_onboarding_lp = {
    "headline": "Onboarding ohne Abbruch – KI-Assistent führt Neukunden sicher zum Ziel",
    "subheadline": "Intelligenter Onboarding-Assistent reduziert Abbruchrate um 30% und steigert die Aktivierungsrate neuer B2B-Nutzer nachhaltig.",
    "cta": "Jetzt Demo anfordern und Abbruchrate senken",
    "key_features": [
        "KI-gestützter Schritt-für-Schritt-Assistent für komplexe Registrierungsprozesse",
        "Personalisierte Onboarding-Pfade basierend auf Nutzerverhalten und Rolle",
        "Echtzeit-Erkennung von Abbruchsignalen mit proaktiver Intervention",
        "Nahtlose Integration in bestehende SaaS-Plattformen ohne Entwicklungsaufwand",
        "Messbare Ergebnisse: Abbruchrate von 45% auf unter 30% in 4 Wochen"
    ],
    "zielgruppen_ansprache": (
        "Sie sind SaaS-Neukunde im B2B-Segment zwischen 25 und 45 Jahren und kennen das Problem: "
        "Neue Plattformen sind oft zu komplex, der Einstieg frustrierend. Unser KI-Onboarding-Assistent "
        "begleitet Sie vom ersten Klick bis zur ersten erfolgreichen Nutzung – personalisiert, intuitiv und "
        "ohne Wartezeit auf den Support. Sie kommen schneller zum Wert des Produkts, ohne sich durch "
        "komplizierte Dokumentationen kämpfen zu müssen."
    ),
    "value_proposition": (
        "Neue Nutzer brechen den Registrierungsprozess häufig ab, weil er zu komplex und unübersichtlich ist. "
        "Der KI-gestützte Onboarding-Assistent erkennt Abbruchsignale in Echtzeit und greift proaktiv ein – "
        "mit personalisierten Anleitungen, die genau auf den Nutzerkontext zugeschnitten sind. "
        "Das Ergebnis: Die Abbruchrate sinkt von 45% auf unter 30% innerhalb von vier Wochen nach Launch."
    )
}

# ============================================================
# EXPERIMENT ASSETS
# ============================================================

# EXP: c19ee4195c02iz5wilu7 - Smoke Test - Compliance-Pass LinkedIn-Kampagne
exp_smoke_compliance_linkedin = {
    "werbetext": (
        "Veranstalten Ihre Großkunden schon Compliance-Audits? Dann haben Sie jetzt die Chance, als Erster vorbereitet zu sein.\n\n"
        "Mittelständische Zulieferer und Dienstleister in Maschinenbau, Automotive und Elektro stehen vor einer neuen Realität: "
        "Großkunden fordern NIS-2-, AI-Act- und DSGVO-Compliance-Nachweise – und wer nicht liefern kann, verliert den Auftrag. "
        "Nicht in der Zukunft. Jetzt.\n\n"
        "Wir bieten Geschäftsführern und Vertriebsleitern in der DACH-Zulieferindustrie einen kostenlosen Compliance-Pass-Entwurf an. "
        "Kein Berater, kein Aufwand – nur ein erster, konkreter Nachweis, der zeigt, wo Sie stehen und was Sie brauchen.\n\n"
        "Fordern Sie jetzt Ihren kostenlosen Compliance-Pass-Entwurf an. Wir messen, wie viele Führungskräfte wirklich "
        "Interesse haben – und bauen dann das Produkt, das Sie brauchen. Datenbasiert. Lean. Für den Mittelstand."
    ),
    "email_vorlage": {
        "betreff": "Kostenloser Compliance-Pass-Entwurf für Ihr Unternehmen – jetzt anfordern",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "als Geschäftsführer oder Vertriebsleiter in der DACH-Zulieferindustrie (Maschinenbau, Automotive, Elektro) "
            "wissen Sie: Die Compliance-Anforderungen Ihrer Großkunden werden nicht weniger – sie werden mehr.\n\n"
            "NIS-2, AI Act, DSGVO: Wer diese Nachweise nicht schnell und lückenlos erbringen kann, riskiert Aufträge "
            "und langjährige Kundenbeziehungen.\n\n"
            "Wir testen gerade, ob ein Self-Service Compliance-Pass-Generator das richtige Werkzeug für mittelständische "
            "Zulieferer ist. Dafür bieten wir Ihnen einen kostenlosen Compliance-Pass-Entwurf an – ohne Berater, ohne Aufwand.\n\n"
            "Was Sie erhalten:\n"
            "- Einen ersten Compliance-Pass-Entwurf für Ihr Unternehmen (NIS-2, AI Act, DSGVO)\n"
            "- Klare Darstellung Ihrer aktuellen Compliance-Lücken\n"
            "- Konkrete nächste Schritte zur Schließung dieser Lücken\n"
            "- Kostenlosen Muster-Fragebogen für Großkunden-Audits\n\n"
            "Was wir von Ihnen benötigen:\n"
            "- 15 Minuten für ein kurzes Erstgespräch\n"
            "- Grundlegende Informationen zu Ihrem Unternehmen und Ihren Großkunden\n\n"
            "Unser Ziel: Wenn genug Führungskräfte auf dieses Angebot reagieren, wissen wir, dass wir ein echtes Problem "
            "lösen – und entwickeln den vollständigen Generator.\n\n"
            "Fordern Sie jetzt Ihren kostenlosen Compliance-Pass-Entwurf an.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Compliance-Pass-Team"
        )
    },
    "linkedin_posts": [
        (
            "Kostenloser Compliance-Pass-Entwurf für mittelständische Zulieferer – jetzt anfordern.\n\n"
            "NIS-2, AI Act, DSGVO: Ihre Großkunden fragen. Sind Sie vorbereitet?\n\n"
            "Wir testen, ob ein Self-Service Compliance-Pass-Generator das richtige Werkzeug ist. "
            "Dafür bieten wir 20 Unternehmen aus Maschinenbau, Automotive und Elektro einen kostenlosen Entwurf an.\n\n"
            "15 Minuten Erstgespräch. Kein Berater. Kein Aufwand.\n\n"
            "Interesse? DM oder Kommentar!\n\n"
            "#Compliance #NIS2 #DSGVO #Mittelstand #DACH"
        ),
        (
            "Smoke-Test live: Wie viele Geschäftsführer in der DACH-Zulieferindustrie wollen einen kostenlosen Compliance-Pass-Entwurf?\n\n"
            "Das ist unsere Kernfrage. Wir messen das Interesse – bevor wir das Produkt vollständig entwickeln.\n\n"
            "Angebot: Kostenloser Compliance-Pass-Entwurf (NIS-2, AI Act, DSGVO) für 20 Unternehmen.\n\n"
            "Wenn die Klickrate stimmt, bauen wir den vollständigen Self-Service-Generator.\n\n"
            "#LeanValidation #SmokeTest #Compliance #Mittelstand #B2B"
        ),
        (
            "Wie validiert man Kaufbereitschaft im B2B-Mittelstand, bevor man ein Produkt baut?\n\n"
            "Ganz einfach: Man bietet etwas Kostenloses an – und misst, wer klickt.\n\n"
            "Wir testen gerade, ob mittelständische Zulieferer in DACH wirklich einen Compliance-Pass-Generator brauchen. "
            "Methode: Kostenloser Entwurf, LinkedIn-Kampagne, Klickrate messen.\n\n"
            "Ergebnis in 2 Wochen. Wer ist gespannt?\n\n"
            "#LeanValidation #Compliance #NIS2 #Mittelstand #SmokeTest"
        )
    ],
    "asset_liste": [
        {"name": "LinkedIn-Kampagne (DACH-Zulieferindustrie)", "zweck": "Targeting GF/Vertriebsleiter in Maschinenbau, Automotive, Elektro – Klickrate messen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
        {"name": "Kostenloser Compliance-Pass-Entwurf (Angebot)", "zweck": "Lead-Magnet zur Messung echten Interesses ohne vollständige Produktentwicklung", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
        {"name": "Landing Page (Entwurf-Anforderung)", "zweck": "Conversion-Seite für kostenlosen Compliance-Pass-Entwurf", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1-2 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Interessen-validierender Text für LinkedIn-Kampagne und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Outreach)", "zweck": "Direktansprache von GF/Vertriebsleitern in DACH-Zulieferindustrie", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organische Reichweite und Klickraten-Messung in Zielgruppen-Netzwerken", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Klickraten-Tracking-Setup", "zweck": "Messung von Klickrate, Lead-Qualität und Erstgespräch-Conversion", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Erstgespräch-Leitfaden", "zweck": "Strukturiertes 15-Minuten-Gespräch zur Lead-Qualifizierung", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
    ]
}

# EXP: c19ee4195c026x8cf1gj - Content Validation - Muster-Fragebogen Lead-Magnet
exp_content_val_fragebogen = {
    "werbetext": (
        "Laden Sie jetzt den kostenlosen Muster-Fragebogen 'Compliance-Audit Ihres Großkunden' herunter.\n\n"
        "Wissen Sie, welche Fragen Ihr Großkunde bei einem NIS-2-, AI-Act- oder DSGVO-Audit stellen wird? "
        "Mit unserem Muster-Fragebogen sind Sie vorbereitet – bevor die Anfrage kommt.\n\n"
        "Der Fragebogen enthält alle relevanten Prüfpunkte, die Großkunden in der DACH-Zulieferindustrie aktuell einsetzen. "
        "Kostenlos, sofort verfügbar, ohne Registrierung.\n\n"
        "Und wenn Sie nach dem Download wissen möchten, wie Sie die Antworten automatisch und lückenlos dokumentieren können: "
        "Unser Self-Service Compliance-Pass-Generator ist genau dafür gebaut.\n\n"
        "Jetzt herunterladen – und beim nächsten Großkunden-Audit souverän auftreten."
    ),
    "email_vorlage": {
        "betreff": "Kostenloser Download: Muster-Fragebogen für Großkunden-Compliance-Audits",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "Großkunden-Compliance-Audits werden für mittelständische Zulieferer und Dienstleister zur neuen Normalität. "
            "NIS-2, AI Act, DSGVO – die Anforderungen sind komplex, und wer nicht vorbereitet ist, verliert Aufträge.\n\n"
            "Wir haben einen kostenlosen Muster-Fragebogen entwickelt, der Ihnen zeigt, welche Fragen Ihr Großkunde "
            "bei einem Compliance-Audit stellen wird – und wie Sie sich optimal vorbereiten.\n\n"
            "Was der Muster-Fragebogen enthält:\n"
            "- Alle relevanten NIS-2-Prüfpunkte für Zulieferer und Dienstleister\n"
            "- AI-Act-Anforderungen für Unternehmen mit KI-gestützten Prozessen\n"
            "- DSGVO-Checkliste für Datenverarbeitung und Datenweitergabe\n"
            "- Bewertungsmatrix: Wo stehen Sie heute?\n"
            "- Konkrete nächste Schritte zur Lückenschließung\n\n"
            "Der Download ist kostenlos und sofort verfügbar – ohne Registrierung.\n\n"
            "Wenn Sie nach dem Download wissen möchten, wie Sie die Antworten automatisch und lückenlos dokumentieren können, "
            "stellen wir Ihnen unseren Self-Service Compliance-Pass-Generator vor.\n\n"
            "Laden Sie jetzt herunter und bereiten Sie sich auf das nächste Großkunden-Audit vor.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Compliance-Pass-Team"
        )
    },
    "linkedin_posts": [
        (
            "Kostenloser Download: Muster-Fragebogen für Großkunden-Compliance-Audits.\n\n"
            "Welche Fragen stellt Ihr Großkunde bei einem NIS-2-, AI-Act- oder DSGVO-Audit?\n\n"
            "Wir haben den Fragebogen zusammengestellt – mit allen relevanten Prüfpunkten für mittelständische Zulieferer in DACH.\n\n"
            "Kostenlos, sofort, ohne Registrierung.\n\n"
            "Link in den Kommentaren.\n\n"
            "#Compliance #NIS2 #DSGVO #Mittelstand #Download"
        ),
        (
            "Content Validation in der Praxis: Wir messen, ob ein kostenloser Muster-Fragebogen für Großkunden-Audits echtes Interesse weckt.\n\n"
            "Ziel: 35% der Besucher laden den Fragebogen herunter. E-Mail-Opt-in-Rate messen. Follow-up-Anfragen tracken.\n\n"
            "Wenn die Zahlen stimmen, wissen wir: Das Problem ist real – und die Lösung ist gefragt.\n\n"
            "#LeanValidation #ContentMarketing #Compliance #Mittelstand #B2B"
        ),
        (
            "Wie bereiten Sie sich auf Großkunden-Compliance-Audits vor?\n\n"
            "Die meisten mittelständischen Zulieferer: gar nicht – bis die Anfrage kommt.\n\n"
            "Wir haben einen Muster-Fragebogen entwickelt, der das ändert. Kostenlos, sofort verfügbar.\n\n"
            "Und wir messen, wie viele Führungskräfte ihn wirklich herunterladen. Ehrliche Marktvalidierung.\n\n"
            "#Compliance #NIS2 #Mittelstand #ContentValidation #B2B"
        )
    ],
    "asset_liste": [
        {"name": "Muster-Fragebogen (Lead-Magnet PDF)", "zweck": "Kostenloser Download-Anreiz – Messung von Download-Rate (Ziel: 35% der Besucher)", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
        {"name": "Download-Landing-Page", "zweck": "Conversion-Seite für Fragebogen-Download mit E-Mail-Opt-in", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1-2 Tage"},
        {"name": "E-Mail-Opt-in-Formular", "zweck": "E-Mail-Erfassung nach Download für Follow-up-Kommunikation", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Follow-up-E-Mail-Sequenz", "zweck": "Automatisierte Nachfass-E-Mails für Beratungsanfragen nach Download", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1 Tag"},
        {"name": "Werbetext (Copy)", "zweck": "Überzeugender Text für Download-Angebot und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Outreach)", "zweck": "Direktansprache von GF/CSO für Fragebogen-Download", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organische Reichweite für Download-Angebot in Mittelstands-Netzwerken", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "Analytics-Dashboard (Download-Tracking)", "zweck": "Echtzeit-Messung von Download-Rate, Opt-in-Rate und Follow-up-Anfragen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
    ]
}

# EXP: c19ee4195c02p333jn3r - Survey - Befragung GF/CSO
exp_survey_compliance = {
    "werbetext": (
        "Nehmen Sie jetzt an unserer kurzen Befragung teil – und erfahren Sie, wie gut Sie für Großkunden-Compliance-Audits gerüstet sind.\n\n"
        "Wurden Sie bereits von Ihren Großkunden zu NIS-2-, AI-Act- oder DSGVO-Compliance aufgefordert? "
        "Wie hoch ist der empfundene Aufwand? Und würden Sie für ein Tool zahlen, das diesen Aufwand auf unter 30 Minuten reduziert?\n\n"
        "Wir befragen 40 Geschäftsführer und CSOs mittelständischer Zulieferer – und teilen die Ergebnisse mit allen Teilnehmern. "
        "Kostenlos, anonym, in 5 Minuten abgeschlossen.\n\n"
        "Ihre Antworten helfen uns, das richtige Produkt für den Mittelstand zu bauen. "
        "Und Sie erhalten als Erster die Benchmark-Ergebnisse: Wie gut ist Ihre Branche wirklich auf Compliance-Audits vorbereitet?"
    ),
    "email_vorlage": {
        "betreff": "Kurze Befragung: Wie bereiten Sie sich auf Großkunden-Compliance-Audits vor?",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "als Geschäftsführer oder Vertriebsgeschäftsführer eines mittelständischen Zulieferers oder Dienstleisters "
            "sind Sie täglich mit den steigenden Compliance-Anforderungen Ihrer Großkunden konfrontiert.\n\n"
            "Wir führen eine kurze Befragung durch, um zu verstehen:\n"
            "- Wurden Sie bereits von Großkunden zu NIS-2/AI Act/DSGVO-Compliance aufgefordert?\n"
            "- Wie hoch ist der empfundene Aufwand für die Compliance-Dokumentation?\n"
            "- Würden Sie für ein Self-Service-Tool zahlen, das diesen Aufwand auf unter 30 Minuten reduziert?\n\n"
            "Die Befragung dauert 5 Minuten und ist vollständig anonym.\n\n"
            "Als Dankeschön erhalten Sie:\n"
            "- Die vollständigen Benchmark-Ergebnisse der Befragung\n"
            "- Einen kostenlosen Muster-Fragebogen für Großkunden-Compliance-Audits\n"
            "- Frühzeitigen Zugang zu unserem Self-Service Compliance-Pass-Generator\n\n"
            "Ihre Antworten helfen uns, das richtige Produkt für den Mittelstand zu entwickeln – "
            "und Ihnen zu zeigen, wie gut Ihre Branche wirklich auf Compliance-Audits vorbereitet ist.\n\n"
            "Nehmen Sie jetzt an der Befragung teil.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Compliance-Pass-Team"
        )
    },
    "linkedin_posts": [
        (
            "Kurze Frage an Geschäftsführer und CSOs in der DACH-Zulieferindustrie:\n\n"
            "Haben Ihre Großkunden Sie bereits zu NIS-2-, AI-Act- oder DSGVO-Compliance aufgefordert?\n\n"
            "Wir befragen 40 Führungskräfte aus Maschinenbau, Automotive und Elektro – und teilen die Ergebnisse mit allen Teilnehmern.\n\n"
            "5 Minuten. Anonym. Mit Benchmark-Report als Dankeschön.\n\n"
            "Link in den Kommentaren.\n\n"
            "#Compliance #NIS2 #Mittelstand #DACH #Survey"
        ),
        (
            "Wie hoch ist der Aufwand für Compliance-Dokumentation in Ihrem Unternehmen?\n\n"
            "Wir wollen es wissen – und befragen 40 Geschäftsführer und CSOs mittelständischer Zulieferer.\n\n"
            "Ziel: Verstehen, ob ein Self-Service Compliance-Pass-Generator das richtige Werkzeug für den Mittelstand ist.\n\n"
            "Teilnehmer erhalten die vollständigen Benchmark-Ergebnisse. Kostenlos, anonym, 5 Minuten.\n\n"
            "#LeanValidation #Survey #Compliance #Mittelstand #B2B"
        ),
        (
            "Marktvalidierung in der Praxis: Wir befragen 40 Führungskräfte, bevor wir ein Produkt bauen.\n\n"
            "Thema: Compliance-Aufwand für mittelständische Zulieferer in DACH.\n\n"
            "Wenn 60% der Befragten sagen, der Aufwand ist zu hoch – und sie würden für eine Lösung zahlen – "
            "dann bauen wir den Self-Service Compliance-Pass-Generator.\n\n"
            "Wenn nicht, sparen wir Monate Entwicklungszeit.\n\n"
            "#LeanStartup #Survey #Compliance #Mittelstand #ProductManagement"
        )
    ],
    "asset_liste": [
        {"name": "Online-Befragung (40 GF/CSOs)", "zweck": "Validierung des Compliance-Aufwands und der Zahlungsbereitschaft im Mittelstand", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2 Tage"},
        {"name": "Befragungs-Fragebogen (10 Fragen)", "zweck": "Strukturierte Erfassung von Compliance-Erfahrungen und Zahlungsbereitschaft", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Werbetext (Copy)", "zweck": "Überzeugender Text für Befragungs-Einladung und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Einladung)", "zweck": "Direktansprache von GF/CSO für Befragungsteilnahme", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organische Reichweite für Befragungs-Einladung in Mittelstands-Netzwerken", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "Benchmark-Report-Vorlage", "zweck": "Automatisch generierter Report mit Befragungsergebnissen als Incentive", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1-2 Tage"},
        {"name": "Auswertungs-Dashboard", "zweck": "Echtzeit-Auswertung der Befragungsergebnisse", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"}
    ]
}

# EXP: c19ee4195c02k1i1vadt - Landing Page Test - Compliance-Pass Landing Page
exp_lp_test_compliance = {
    "werbetext": (
        "Veranstalten Ihre Großkunden schon Compliance-Audits? Dann ist jetzt der richtige Zeitpunkt zu handeln.\n\n"
        "Unsere dedizierte Landing Page bringt es auf den Punkt: Mittelständische Zulieferer und Dienstleister, "
        "die NIS-2-, AI-Act- und DSGVO-Compliance-Nachweise nicht schnell erbringen können, verlieren Aufträge. "
        "Unser Self-Service Compliance-Pass-Generator löst dieses Problem in unter 30 Minuten.\n\n"
        "Die Landing Page ist conversion-optimiert: Klare Headline, konkreter CTA, sofortiger Mehrwert. "
        "Ziel: 6% Conversion Rate. Wir messen, ob die Botschaft stimmt – und optimieren auf Basis echter Daten.\n\n"
        "Jetzt Compliance-Status prüfen und den ersten Schritt zur Vertriebswaffe machen."
    ),
    "email_vorlage": {
        "betreff": "Neue Landing Page live: Compliance-Pass-Generator für mittelständische Zulieferer",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "wir haben eine dedizierte Landing Page für unseren Self-Service Compliance-Pass-Generator veröffentlicht.\n\n"
            "Die Kernbotschaft: 'Veranstalten Ihre Großkunden schon Compliance-Audits?'\n\n"
            "Wenn ja, dann ist unser Generator das richtige Werkzeug für Sie. In unter 30 Minuten erstellt er "
            "ein standardisiertes Audit-Dokument inklusive gesetzlicher Mitarbeiter-Richtlinien – ohne Berater, ohne Aufwand.\n\n"
            "Was Sie auf der Landing Page finden:\n"
            "- Klare Erklärung des Problems und der Lösung\n"
            "- Konkrete Erfolgskriterien: 6% Conversion Rate, 35% Download-Rate für Muster-Fragebogen\n"
            "- Direkter CTA: 'Jetzt Compliance-Status prüfen'\n"
            "- Kostenloser Muster-Fragebogen für Großkunden-Audits\n\n"
            "Wir testen die Landing Page mit echtem Traffic und optimieren auf Basis der Ergebnisse.\n\n"
            "Besuchen Sie jetzt die Landing Page und prüfen Sie Ihren Compliance-Status.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Compliance-Pass-Team"
        )
    },
    "linkedin_posts": [
        (
            "Landing Page live: 'Veranstalten Ihre Großkunden schon Compliance-Audits?'\n\n"
            "Das ist die Frage, die wir mittelständischen Zulieferern in DACH stellen.\n\n"
            "Wenn ja: Unser Self-Service Compliance-Pass-Generator erstellt in unter 30 Minuten ein standardisiertes "
            "Audit-Dokument – ohne Berater, ohne Aufwand.\n\n"
            "Ziel: 6% Conversion Rate. Wir messen, ob die Botschaft stimmt.\n\n"
            "Link in den Kommentaren.\n\n"
            "#LandingPage #Compliance #NIS2 #Mittelstand #ConversionOptimization"
        ),
        (
            "Conversion-optimierte Landing Page für B2B-Compliance-Lösung – was wir testen:\n\n"
            "Headline: 'Veranstalten Ihre Großkunden schon Compliance-Audits?'\n"
            "CTA: 'Jetzt Compliance-Status prüfen'\n"
            "Ziel-Conversion: 6%\n\n"
            "Warum diese Headline? Weil sie das Problem direkt anspricht – und die Zielgruppe sofort erkennt, ob sie betroffen ist.\n\n"
            "Ergebnisse teilen wir in 2 Wochen.\n\n"
            "#LandingPageTest #CRO #Compliance #Mittelstand #LeanValidation"
        ),
        (
            "Wie testet man eine B2B-Wertversprechen-Botschaft, bevor man das Produkt vollständig entwickelt?\n\n"
            "Mit einer Landing Page. Und echtem Traffic.\n\n"
            "Wir testen gerade, ob 'Compliance als Vertriebswaffe' die richtige Positionierung für mittelständische "
            "Zulieferer in DACH ist. Ziel: 6% Conversion Rate.\n\n"
            "Wenn die Zahlen stimmen, bauen wir den vollständigen Generator.\n\n"
            "#LeanValidation #LandingPageTest #Compliance #Mittelstand #ProductManagement"
        )
    ],
    "asset_liste": [
        {"name": "Landing Page (Compliance-Pass-Generator)", "zweck": "Conversion-optimierte Seite mit Headline 'Veranstalten Ihre Großkunden schon Compliance-Audits?'", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
        {"name": "CTA-Element 'Jetzt Compliance-Status prüfen'", "zweck": "Primärer Call-to-Action für 6% Conversion Rate", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Conversion-orientierter Text für Landing Page und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Traffic-Generierung)", "zweck": "Direktansprache von GF/CSO für Landing-Page-Besuch", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organischer Traffic für Landing Page aus Mittelstands-Netzwerken", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "A/B-Test-Setup (Headline-Varianten)", "zweck": "Optimierung der Headline für maximale Conversion Rate", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1 Tag"},
        {"name": "Analytics-Setup (Conversion-Tracking)", "zweck": "Echtzeit-Messung von Conversion Rate und Nutzerverhalten", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
    ]
}

# EXP: exp-003 - Smoke-Test - KI-Onboarding Landing Page
exp_smoke_onboarding = {
    "werbetext": (
        "Wie viele Ihrer Neukunden brechen den Registrierungsprozess ab, bevor sie den ersten echten Wert erleben?\n\n"
        "Für die meisten B2B-SaaS-Produkte liegt die Antwort bei 40-50%. Das ist kein Nutzer-Problem – "
        "das ist ein Onboarding-Problem.\n\n"
        "Wir testen, ob ein KI-gestützter Onboarding-Assistent das ändert. Unsere Landing Page zeigt, "
        "wie der Assistent funktioniert: Er erkennt Abbruchsignale in Echtzeit und greift proaktiv ein – "
        "mit personalisierten Anleitungen, die genau auf den Nutzerkontext zugeschnitten sind.\n\n"
        "Ziel: Abbruchrate von 45% auf unter 30% in 4 Wochen. Kein Versprechen – ein messbares Ziel.\n\n"
        "Interessiert? Dann ist diese Landing Page der erste Schritt."
    ),
    "email_vorlage": {
        "betreff": "KI-Onboarding-Assistent: Senken Sie Ihre Abbruchrate um 30% in 4 Wochen",
        "body": (
            "Guten Tag,\n\n"
            "als SaaS-Anbieter im B2B-Segment kennen Sie das Problem: Neue Nutzer brechen den Registrierungsprozess "
            "ab, weil er zu komplex ist. Die durchschnittliche Abbruchrate liegt bei 40-50% – und jeder Abbruch "
            "ist ein verlorener Kunde.\n\n"
            "Wir haben einen KI-gestützten Onboarding-Assistenten entwickelt, der genau dieses Problem löst. "
            "Der Assistent erkennt Abbruchsignale in Echtzeit und greift proaktiv ein – mit personalisierten "
            "Anleitungen, die genau auf den Nutzerkontext zugeschnitten sind.\n\n"
            "Was Sie erwartet:\n"
            "- Echtzeit-Erkennung von Abbruchsignalen während des Onboardings\n"
            "- Personalisierte Schritt-für-Schritt-Anleitungen basierend auf Nutzerverhalten\n"
            "- Proaktive Intervention bei Inaktivität oder Verwirrung\n"
            "- Messbare Ergebnisse: Abbruchrate von 45% auf unter 30% in 4 Wochen\n\n"
            "Wir testen gerade das Interesse an dieser Lösung. Wenn Sie mehr erfahren möchten, "
            "besuchen Sie unsere Landing Page oder antworten Sie direkt auf diese E-Mail.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "45% Abbruchrate beim Onboarding – das ist kein Nutzer-Problem, das ist ein Produkt-Problem.\n\n"
            "Wir testen, ob ein KI-gestützter Onboarding-Assistent das ändert.\n\n"
            "Methode: Landing Page, echter Traffic, Interesse messen.\n\n"
            "Wenn die Klickrate stimmt, entwickeln wir den vollständigen Assistenten.\n\n"
            "Wer kennt das Problem?\n\n"
            "#SaaS #Onboarding #KI #LeanValidation #ProductManagement"
        ),
        (
            "KI-Onboarding-Assistent: Abbruchrate von 45% auf unter 30% in 4 Wochen.\n\n"
            "Das ist unser Ziel. Und wir testen gerade, ob der Markt dafür bereit ist.\n\n"
            "Methode: Smoke-Test mit Landing Page. Wenn 6% der Besucher konvertieren, ist das Signal klar.\n\n"
            "Wie löst ihr das Onboarding-Problem in euren Produkten?\n\n"
            "#SaaS #Onboarding #KI #B2B #ProductManagement"
        ),
        (
            "Lean Validation für KI-Features: Erst messen, dann bauen.\n\n"
            "Wir testen gerade das Interesse an einem KI-gestützten Onboarding-Assistenten für B2B-SaaS.\n\n"
            "Nicht mit einer vollständigen Entwicklung – sondern mit einer Landing Page und echtem Traffic.\n\n"
            "Wenn die Zahlen stimmen, bauen wir. Wenn nicht, sparen wir Monate Entwicklungszeit.\n\n"
            "#LeanValidation #SmokeTest #KI #SaaS #Onboarding"
        )
    ],
    "asset_liste": [
        {"name": "Landing Page (KI-Onboarding-Assistent)", "zweck": "Smoke-Test zur Messung des Interesses an KI-Onboarding-Lösung", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Interessen-validierender Text für Landing Page und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Outreach)", "zweck": "Direktansprache von B2B-SaaS-Anbietern für Landing-Page-Besuch", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organischer Traffic für Landing Page aus SaaS-Communities", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Klickraten-Tracking-Setup", "zweck": "Messung von Klickrate und Conversion Rate auf der Landing Page", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "CTA-Formular (Demo-Anfrage)", "zweck": "Erfassung von Interessenten für Demo-Gespräch", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
    ]
}

# EXP: c19eba04c582kfke9osf - A/B-Test - First-Value-Onboarding
exp_ab_first_value = {
    "werbetext": (
        "Variante A oder Variante B – welches Onboarding-Erlebnis reduziert die 7-Tage-Churn-Rate stärker?\n\n"
        "Das ist die Kernfrage unseres aktuellen A/B-Tests. Wir teilen Neukunden zufällig in zwei Gruppen:\n\n"
        "Variante A (Kontrollgruppe): Standard-Onboarding ohne zusätzliche Unterstützung.\n"
        "Variante B (Testgruppe): Proaktives First-Value-Onboarding mit personalisierten Schritt-für-Schritt-Anleitungen "
        "zum ersten Aha-Moment innerhalb der ersten Sitzung.\n\n"
        "Was messen wir? 7-Tage-Churn-Rate und First-Session-Completion-Rate über 4 Wochen. "
        "Unsere Hypothese: Variante B reduziert die Churn-Rate um mindestens 25%.\n\n"
        "Datenbasiert. Transparent. Lean."
    ),
    "email_vorlage": {
        "betreff": "A/B-Test gestartet: Proaktives First-Value-Onboarding vs. Standard-Onboarding",
        "body": (
            "Guten Tag,\n\n"
            "wir führen derzeit einen kontrollierten A/B-Test durch, um zu verstehen, ob proaktives "
            "First-Value-Onboarding die 7-Tage-Churn-Rate bei KI-nativen SaaS-Produkten signifikant reduziert.\n\n"
            "Was das für Sie bedeutet:\n\n"
            "Variante A (Kontrollgruppe – 50% der Neukunden):\n"
            "Sie durchlaufen das Standard-Onboarding ohne zusätzliche Unterstützung. "
            "Ihre Erfahrung bleibt unverändert.\n\n"
            "Variante B (Testgruppe – 50% der Neukunden):\n"
            "Sie erhalten ein proaktives First-Value-Onboarding mit personalisierten Schritt-für-Schritt-Anleitungen, "
            "die Sie zum ersten Aha-Moment innerhalb der ersten Sitzung führen.\n\n"
            "Warum führen wir diesen Test durch?\n"
            "Wir möchten verstehen, ob proaktives Onboarding die 7-Tage-Churn-Rate um mindestens 25% reduziert "
            "und die First-Session-Completion-Rate messbar steigert.\n\n"
            "Nach Abschluss des Tests (4 Wochen) werden wir die Ergebnisse transparent kommunizieren.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "A/B-Test live: Proaktives First-Value-Onboarding vs. Standard-Onboarding.\n\n"
            "Variante A: Standard-Onboarding (Kontrollgruppe).\n"
            "Variante B: Personalisierte Schritt-für-Schritt-Anleitungen zum ersten Aha-Moment.\n\n"
            "Messung: 7-Tage-Churn-Rate und First-Session-Completion-Rate über 4 Wochen.\n\n"
            "Unsere Hypothese: Variante B reduziert die Churn-Rate um 25%.\n\n"
            "Ergebnisse teilen wir in 4 Wochen. Wer tippt auf Variante B?\n\n"
            "#ABTest #Onboarding #SaaS #ChurnReduction #ProductManagement"
        ),
        (
            "Cancellation-Cliff bei KI-nativen SaaS-Produkten: Das stille Problem, das Wachstum kostet.\n\n"
            "Nutzer registrieren sich, erleben keinen ersten Wert – und churnen in den ersten 7 Tagen.\n\n"
            "Wir testen, ob proaktives First-Value-Onboarding das ändert. Kontrollierter A/B-Test, 4 Wochen, 50/50-Split.\n\n"
            "Wenn Variante B gewinnt: Proaktives Onboarding wird Standard.\n\n"
            "#SaaS #Onboarding #ABTest #ChurnReduction #LeanValidation"
        ),
        (
            "Wie entscheidet ihr, ob ein Onboarding-Feature es wert ist, vollständig entwickelt zu werden?\n\n"
            "Wir nutzen A/B-Tests als Entscheidungsgrundlage.\n\n"
            "Aktuell: Proaktives First-Value-Onboarding vs. Status quo.\n"
            "Wenn Variante B gewinnt: Onboarding-Roadmap wird priorisiert.\n"
            "Wenn nicht: Ressourcen fließen in andere Features.\n\n"
            "Kein HiPPO-Effekt. Nur Daten.\n\n"
            "#ProductManagement #ABTest #Onboarding #SaaS #LeanValidation"
        )
    ],
    "asset_liste": [
        {"name": "Variante A: Standard-Onboarding (Kontrollgruppe)", "zweck": "Baseline-Messung ohne proaktive Onboarding-Unterstützung für 50% der Neukunden", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0 Tage (kein Aufwand)"},
        {"name": "Variante B: Proaktives First-Value-Onboarding (Testgruppe)", "zweck": "Personalisierte Schritt-für-Schritt-Anleitungen zum ersten Aha-Moment für 50% der Neukunden", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3-5 Tage"},
        {"name": "A/B-Test-Setup (50/50-Split)", "zweck": "Technische Implementierung der Nutzergruppen-Aufteilung", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Analytics-Dashboard (Churn-Tracking)", "zweck": "Echtzeit-Tracking von 7-Tage-Churn-Rate und First-Session-Completion-Rate", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Werbetext (Copy)", "zweck": "Klar beschreibender Text zu Variante A und B für Kommunikation", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Nutzer-Information)", "zweck": "Transparente Kommunikation des A/B-Tests an Testgruppe und Kontrollgruppe", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Community-Awareness und Ergebniskommunikation nach Testabschluss", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "Statistische Signifikanz-Berechnung", "zweck": "Sicherstellung der Validität der A/B-Test-Ergebnisse", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
    ]
}

# EXP: c19eba04e107eosvlv1o - Smoke Test - In-App-Trigger Onboarding
exp_smoke_inapp_trigger = {
    "werbetext": (
        "Was passiert, wenn ein Nutzer nach 10 Minuten Inaktivität in der ersten Sitzung keine Kernfunktion genutzt hat?\n\n"
        "Bei den meisten SaaS-Produkten: nichts. Der Nutzer verlässt die App – und kommt vielleicht nie wieder.\n\n"
        "Wir testen einen einfachen In-App-Trigger: Wenn ein Nutzer nach 10 Minuten Inaktivität keine Kernfunktion "
        "genutzt hat, erscheint ein proaktiver Assistent mit der Frage 'Was möchten Sie als Erstes erreichen?'\n\n"
        "Kein vollständiges Feature. Kein aufwendiges Redesign. Nur ein klares Signal: Wir sind da, um zu helfen.\n\n"
        "Unser Smoke-Test liefert in wenigen Tagen ein klares Signal: Wenn die Interaktionsrate hoch ist, "
        "investieren wir in proaktives Onboarding. Wenn nicht, sparen wir Monate Entwicklungszeit."
    ),
    "email_vorlage": {
        "betreff": "Exklusiver Einblick: Proaktiver Onboarding-Assistent kommt – Ihre Meinung zählt",
        "body": (
            "Guten Tag,\n\n"
            "als aktiver Nutzer unserer Plattform möchten wir Sie als Erste über eine spannende Entwicklung informieren: "
            "Wir erkunden, ob ein proaktiver In-App-Assistent Ihre erste Nutzungserfahrung verbessern kann.\n\n"
            "Was bedeutet das konkret? Wenn Sie nach 10 Minuten Inaktivität in Ihrer ersten Sitzung keine Kernfunktion "
            "genutzt haben, erscheint ein freundlicher Assistent mit der Frage: 'Was möchten Sie als Erstes erreichen?'\n\n"
            "Bevor wir dieses Feature entwickeln, möchten wir verstehen: Würde das Ihnen helfen?\n\n"
            "In den nächsten Tagen werden Sie möglicherweise diesen Assistenten sehen – das ist unser Smoke-Test. "
            "Ihre Reaktion darauf ist unser wichtigstes Validierungssignal.\n\n"
            "Warum erzählen wir Ihnen das? Weil wir transparent sein wollen. Wir entwickeln keine Features, "
            "die niemand braucht. Wir messen zuerst das echte Interesse – und bauen dann.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "Wie validiert man proaktives Onboarding, bevor man auch nur eine Zeile Code schreibt?\n\n"
            "Ganz einfach: Man zeigt einen einfachen In-App-Trigger – und misst die Interaktionsrate.\n\n"
            "Kein vollständiges Feature. Nur ein Assistent, der fragt: 'Was möchten Sie als Erstes erreichen?'\n\n"
            "Wenn aktive Nutzer darauf reagieren, ist das ein echtes Signal. Wenn nicht, hat man sich Monate gespart.\n\n"
            "Das ist Lean Validation in der Praxis.\n\n"
            "#LeanValidation #SmokeTest #Onboarding #SaaS #ProductManagement"
        ),
        (
            "10 Minuten Inaktivität in der ersten Sitzung – das ist das kritische Signal.\n\n"
            "Wenn ein Nutzer nach 10 Minuten keine Kernfunktion genutzt hat, ist die Wahrscheinlichkeit hoch, "
            "dass er churnt.\n\n"
            "Wir testen, ob ein proaktiver Assistent das ändert. Smoke-Test, wenige Tage, klares Signal.\n\n"
            "Wie geht ihr mit Inaktivität in der ersten Nutzersitzung um?\n\n"
            "#SaaS #Onboarding #ChurnPrevention #SmokeTest #ProductManagement"
        ),
        (
            "Smoke-Test-Erkenntnis: Das günstigste Experiment ist oft das wirkungsvollste.\n\n"
            "Statt Monate in proaktives Onboarding zu investieren, testen wir zuerst das grundsätzliche Interesse.\n\n"
            "Methode: In-App-Trigger nach 10 Minuten Inaktivität, Interaktionsrate messen, Signal interpretieren.\n\n"
            "Einfach. Schnell. Datenbasiert.\n\n"
            "#SmokeTest #LeanValidation #Onboarding #SaaS #DataDriven"
        )
    ],
    "asset_liste": [
        {"name": "In-App-Trigger (Inaktivitäts-Assistent)", "zweck": "Proaktiver Assistent nach 10 Minuten Inaktivität – Interaktionsrate messen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1-2 Tage"},
        {"name": "Interaktionsraten-Tracking-Setup", "zweck": "Messung der Nutzerreaktion auf den proaktiven Assistenten", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Interessen-validierender Text für Nutzer-Kommunikation", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Nutzer-Ankündigung)", "zweck": "Transparente Kommunikation des Smoke-Tests an aktive Nutzer", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Awareness und Community-Feedback zu proaktivem Onboarding", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "Auswertungs-Dashboard", "zweck": "Echtzeit-Messung der Interaktionsrate und Nutzerreaktion", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Entscheidungsmatrix (Go/No-Go)", "zweck": "Klare Kriterien für Weiterentwicklung basierend auf Interaktionsrate", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"}
    ]
}

# EXP: c19ebf2b1d43a8uyx0or - Landing Page Test - KI-Governance-Dashboard
exp_lp_governance = {
    "werbetext": (
        "Enterprise Product Manager und Compliance-Verantwortliche stehen vor einem Paradox: "
        "Sie wollen KI-Tools einsetzen – aber Datenschutz- und Governance-Anforderungen blockieren die Adoption.\n\n"
        "Unser Trust-First KI-Governance-Dashboard löst dieses Problem. Es macht KI-Entscheidungen transparent, "
        "nachvollziehbar und compliance-konform – mit Confidence-Score-Visualisierung und Datenschutz-Compliance-Tracking.\n\n"
        "Unsere Landing Page richtet sich direkt an Enterprise PMs und Compliance-Verantwortliche in Unternehmen "
        "mit mehr als 500 Mitarbeitern. Ziel: 8% Conversion Rate auf Demo-Anfragen.\n\n"
        "Conversion-orientiert. Vertrauen aufbauend. Enterprise-ready."
    ),
    "email_vorlage": {
        "betreff": "KI-Governance-Dashboard: Adoptionsbarrieren überwinden – Demo anfordern",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "als Enterprise Product Manager oder Compliance-Verantwortlicher kennen Sie die Herausforderung: "
            "KI-Tools bieten enormes Potenzial – aber Datenschutz- und Governance-Anforderungen machen die "
            "Adoption im Enterprise-Umfeld schwierig.\n\n"
            "Unser Trust-First KI-Governance-Dashboard wurde genau für diese Situation entwickelt. "
            "Es macht KI-Entscheidungen transparent, nachvollziehbar und compliance-konform:\n\n"
            "- Confidence-Score-Visualisierung: Jede KI-Entscheidung mit Vertrauenswert und Begründung\n"
            "- Datenschutz-Compliance-Tracking: DSGVO-konforme Dokumentation aller KI-Aktivitäten\n"
            "- Audit-Trail: Vollständige Nachvollziehbarkeit für interne und externe Prüfungen\n"
            "- Integration in bestehende Enterprise-Systeme ohne Entwicklungsaufwand\n\n"
            "Ziel: 30% Steigerung der KI-Tool-Adoptionsrate innerhalb von 60 Tagen nach Einführung.\n\n"
            "Fordern Sie jetzt eine Demo an und erfahren Sie, wie das Dashboard Ihre KI-Adoption beschleunigt.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "Enterprise KI-Adoption scheitert oft nicht an der Technologie – sondern an Governance und Datenschutz.\n\n"
            "Unser Trust-First KI-Governance-Dashboard macht KI-Entscheidungen transparent und compliance-konform.\n\n"
            "Landing Page live. Ziel: 8% Conversion Rate auf Demo-Anfragen.\n\n"
            "Wer kennt das Problem?\n\n"
            "#EnterpriseKI #Governance #Datenschutz #DSGVO #ProductManagement"
        ),
        (
            "Confidence-Score-Visualisierung für KI-Entscheidungen – das ist der Kern unseres Governance-Dashboards.\n\n"
            "Jede KI-Entscheidung mit Vertrauenswert und Begründung. Vollständiger Audit-Trail. DSGVO-konform.\n\n"
            "Wir testen, ob Enterprise PMs und Compliance-Verantwortliche das brauchen. Landing Page Test, 2 Wochen.\n\n"
            "#KIGovernance #EnterpriseKI #Compliance #LandingPageTest #ProductManagement"
        ),
        (
            "30% höhere KI-Tool-Adoptionsrate in 60 Tagen – das ist unser Versprechen.\n\n"
            "Wie? Mit einem Trust-First KI-Governance-Dashboard, das Adoptionsbarrieren durch Transparenz überwindet.\n\n"
            "Wir testen die Botschaft mit einer Landing Page. Wenn 8% der Besucher eine Demo anfragen, ist das Signal klar.\n\n"
            "#KIAdoption #Governance #EnterpriseKI #LeanValidation #ProductManagement"
        )
    ],
    "asset_liste": [
        {"name": "Landing Page (KI-Governance-Dashboard)", "zweck": "Conversion-optimierte Seite für Enterprise PMs und Compliance-Verantwortliche", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "2-3 Tage"},
        {"name": "Demo-Anfrage-Formular", "zweck": "Primärer CTA für 8% Conversion Rate auf Demo-Anfragen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Conversion-orientierter Text für Landing Page und Outreach", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (Enterprise-Outreach)", "zweck": "Direktansprache von Enterprise PMs und Compliance-Verantwortlichen", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Organischer Traffic für Landing Page aus Enterprise-Communities", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Analytics-Setup (Conversion-Tracking)", "zweck": "Echtzeit-Messung von Conversion Rate und Nutzerverhalten", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Trust-Elemente (Testimonials, Zertifikate)", "zweck": "Vertrauensaufbau für Enterprise-Zielgruppe auf Landing Page", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1-2 Tage"}
    ]
}

# EXP: c19ebf2b35d89dwvwzdf - Nutzerinterview - KI-Governance Enterprise PMs
exp_interview_governance = {
    "werbetext": (
        "Wir suchen Enterprise Product Manager und Compliance-Beauftragte für strukturierte Tiefeninterviews "
        "zum Thema KI-Governance und Datenschutz.\n\n"
        "Welche spezifischen Datenschutz- und Governance-Anforderungen blockieren die KI-Tool-Adoption in Ihrem Unternehmen? "
        "Welche Funktionen eines Governance-Dashboards würden Ihre Entscheidung für oder gegen KI-Tools beeinflussen?\n\n"
        "8-10 strukturierte Tiefeninterviews, 60 Minuten, remote oder vor Ort. "
        "Als Dankeschön erhalten Sie frühzeitigen Zugang zu unserem Trust-First KI-Governance-Dashboard "
        "und einen personalisierten KI-Governance-Readiness-Report für Ihr Unternehmen.\n\n"
        "Ihre Erfahrungen helfen uns, das richtige Produkt für Enterprise-Teams zu bauen."
    ),
    "email_vorlage": {
        "betreff": "Interview-Einladung: KI-Governance und Datenschutz in Enterprise-Unternehmen",
        "body": (
            "Sehr geehrte Damen und Herren,\n\n"
            "als Enterprise Product Manager oder Compliance-Beauftragter in einem Unternehmen mit mehr als "
            "500 Mitarbeitern haben Sie täglich mit den Herausforderungen der KI-Tool-Adoption zu tun.\n\n"
            "Wir führen 8-10 strukturierte Tiefeninterviews durch, um zu verstehen:\n"
            "- Welche spezifischen Datenschutz- und Governance-Anforderungen blockieren die KI-Tool-Adoption?\n"
            "- Welche Funktionen eines Governance-Dashboards würden Ihre Entscheidung beeinflussen?\n"
            "- Wie sieht ein ideales KI-Governance-Framework für Enterprise-Teams aus?\n\n"
            "Was Sie erwartet:\n"
            "- 60-minütiges strukturiertes Tiefeninterview (remote oder vor Ort)\n"
            "- Fokus auf Ihre spezifischen Erfahrungen und Anforderungen\n"
            "- Frühzeitiger Zugang zu unserem Trust-First KI-Governance-Dashboard\n"
            "- Personalisierter KI-Governance-Readiness-Report für Ihr Unternehmen\n\n"
            "Ihre Erfahrungen helfen uns, das richtige Produkt für Enterprise-Teams zu entwickeln.\n\n"
            "Haben Sie Interesse? Antworten Sie einfach auf diese E-Mail oder buchen Sie direkt einen Termin.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "Wir suchen Enterprise Product Manager und Compliance-Beauftragte für strukturierte Tiefeninterviews.\n\n"
            "Thema: KI-Governance und Datenschutz in Unternehmen mit >500 Mitarbeitern.\n\n"
            "60 Minuten, remote, mit personalisierten KI-Governance-Readiness-Report als Dankeschön.\n\n"
            "Wer kennt die Herausforderungen und möchte seine Erfahrungen teilen?\n\n"
            "#UserResearch #KIGovernance #EnterpriseKI #Datenschutz #ProductManagement"
        ),
        (
            "Nutzerinterview-Recruiting: Wir wollen verstehen, was Enterprise-Teams bei der KI-Adoption blockiert.\n\n"
            "Nicht durch Annahmen – sondern durch echte Gespräche mit echten Nutzern.\n\n"
            "8-10 Tiefeninterviews, 60 Minuten, remote. Frühzeitiger Tool-Zugang als Dankeschön.\n\n"
            "Interesse? DM oder Kommentar!\n\n"
            "#UserResearch #KIAdoption #EnterpriseKI #Governance #ProductManagement"
        ),
        (
            "Wie entwickelt man ein KI-Governance-Dashboard, das Enterprise-Teams wirklich nutzen?\n\n"
            "Indem man zuerst zuhört. Wir führen strukturierte Tiefeninterviews mit Enterprise PMs und "
            "Compliance-Beauftragten durch – bevor wir eine einzige Zeile Code schreiben.\n\n"
            "Das ist nutzerzentrierte Produktentwicklung in der Praxis.\n\n"
            "#UserResearch #ProductManagement #KIGovernance #EnterpriseKI #LeanStartup"
        )
    ],
    "asset_liste": [
        {"name": "Interview-Leitfaden (60 Minuten)", "zweck": "Strukturiertes Tiefeninterview zu KI-Governance-Anforderungen in Enterprise-Unternehmen", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1-2 Tage"},
        {"name": "Recruiting-E-Mail-Vorlage", "zweck": "Direktansprache von Enterprise PMs und Compliance-Beauftragten für Interview-Teilnahme", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Reichweite in Enterprise- und PM-Communities für Interview-Recruiting", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Kalender-Buchungslink", "zweck": "Einfache Terminvereinbarung für Interview-Sessions", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "KI-Governance-Readiness-Report-Vorlage", "zweck": "Personalisierter Report als Incentive für Interview-Teilnehmer", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "2 Tage"},
        {"name": "Auswertungs-Framework (Interview-Insights)", "zweck": "Strukturierte Analyse der Interview-Ergebnisse für Produktentscheidungen", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "1 Tag"}
    ]
}

# EXP: c19ebf2b703cjgc699wa - MVP Recruiting - Agentic-PM-Training
exp_mvp_pm_training = {
    "werbetext": (
        "Sie sind erfahrener Product Manager mit 3+ Jahren Erfahrung und nutzen KI-Tools bereits in Ihrer täglichen Arbeit – "
        "aber eine strukturierte Methodik für das Management autonomer KI-Agenten fehlt Ihnen noch?\n\n"
        "Wir haben ein kostenloses Pilot-Training entwickelt: 2x90 Minuten zum Thema KI-Orchestrator-Methodik. "
        "Inhalte: Goal-Vector-Framework, Constitutional-AI-Grundlagen und praktische Übungen mit echten KI-Agenten-Workflows.\n\n"
        "Wir suchen 20-30 erfahrene Product Manager aus B2B-SaaS-Unternehmen für unsere Pilot-Phase. "
        "Kostenlos, remote, mit direktem Einfluss auf die Weiterentwicklung des Trainings.\n\n"
        "Ihr Ziel: Innerhalb von 30 Tagen nach dem Training mindestens einen autonomen KI-Agenten-Workflow "
        "in Ihrer täglichen Arbeit einsetzen."
    ),
    "email_vorlage": {
        "betreff": "Kostenlose Pilot-Einladung: KI-Orchestrator-Training für erfahrene Product Manager",
        "body": (
            "Guten Tag,\n\n"
            "als erfahrener Product Manager in einem B2B-SaaS-Unternehmen nutzen Sie KI-Tools bereits – "
            "aber das Management autonomer KI-Agenten-Workflows ist noch Neuland.\n\n"
            "Wir haben ein kostenloses Pilot-Training entwickelt, das genau hier ansetzt:\n\n"
            "Inhalt (2x90 Minuten, remote):\n"
            "- Goal-Vector-Framework: Wie Sie KI-Agenten mit klaren Zielvektoren steuern\n"
            "- Constitutional-AI-Grundlagen: Wie Sie Leitplanken für autonome KI-Agenten definieren\n"
            "- Praktische Übungen: Echte KI-Agenten-Workflows aus dem PM-Alltag\n\n"
            "Für unsere Pilot-Phase suchen wir 20-30 erfahrene Product Manager (3+ Jahre) aus B2B-SaaS-Unternehmen.\n\n"
            "Was Sie erhalten:\n"
            "- Kostenloses Training (2x90 Minuten, remote)\n"
            "- Direkten Einfluss auf die Weiterentwicklung des Trainings\n"
            "- Bevorzugten Zugang zum vollständigen Kurs nach dem Launch\n\n"
            "Was wir von Ihnen benötigen:\n"
            "- Teilnahme an beiden Trainings-Sessions\n"
            "- Ehrliches Feedback zur Qualität und zum Mehrwert\n"
            "- Bereitschaft, innerhalb von 30 Tagen mindestens einen KI-Agenten-Workflow auszuprobieren\n\n"
            "Haben Sie Interesse? Antworten Sie einfach auf diese E-Mail.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "Kostenlose Pilot-Einladung: KI-Orchestrator-Training für erfahrene Product Manager.\n\n"
            "2x90 Minuten, remote, kostenlos.\n\n"
            "Inhalte: Goal-Vector-Framework, Constitutional-AI-Grundlagen, praktische KI-Agenten-Workflows.\n\n"
            "Wir suchen 20-30 erfahrene PMs aus B2B-SaaS-Unternehmen für unsere Pilot-Phase.\n\n"
            "Interesse? DM oder Kommentar!\n\n"
            "#ProductManagement #KI #AIAgents #Training #LeanValidation"
        ),
        (
            "Product Manager als KI-Orchestratoren – das ist die nächste Evolutionsstufe des PM-Berufs.\n\n"
            "Aber wie managt man autonome KI-Agenten strukturiert und effektiv?\n\n"
            "Wir entwickeln ein Training dafür – und suchen 20-30 erfahrene PMs für unsere Pilot-Phase.\n\n"
            "Kostenlos, remote, mit direktem Einfluss auf das Endprodukt.\n\n"
            "#ProductManagement #KIOrchestrator #AIAgents #Training #SaaS"
        ),
        (
            "Wie viele KI-Agenten-Workflows habt ihr als Product Manager in den letzten 30 Tagen eingesetzt?\n\n"
            "Für die meisten PMs lautet die ehrliche Antwort: keinen – nicht weil KI unwichtig ist, "
            "sondern weil eine strukturierte Methodik fehlt.\n\n"
            "Wir entwickeln genau diese Methodik. Und suchen Pilot-Teilnehmer.\n\n"
            "20-30 Plätze. Kostenlos. Remote.\n\n"
            "#ProductManagement #KI #AIAgents #Orchestrator #LeanValidation"
        )
    ],
    "asset_liste": [
        {"name": "Pilot-Training-Curriculum (2x90 Minuten)", "zweck": "Strukturiertes KI-Orchestrator-Training für erfahrene Product Manager", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "3-5 Tage"},
        {"name": "Recruiting-E-Mail-Vorlage", "zweck": "Direktansprache von erfahrenen PMs aus B2B-SaaS-Unternehmen", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Reichweite in PM-Communities für Pilot-Recruiting", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Bewerbungsformular (Pilot-Teilnehmer)", "zweck": "Strukturierte Erfassung und Qualifizierung von Pilot-Kandidaten", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Onboarding-Materialien (Pilot)", "zweck": "Einführung der Pilot-Teilnehmer in das Training und den Prozess", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "2 Tage"},
        {"name": "Feedback-Fragebogen (Post-Training)", "zweck": "Strukturiertes Feedback der Pilot-Teilnehmer zur Trainingsqualität", "status": "konzipiert", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "30-Tage-Follow-up-Protokoll", "zweck": "Messung der KI-Agenten-Workflow-Adoption nach dem Training", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"}
    ]
}

# EXP: c19ebf2b8c48qnr3trkw - A/B-Test - Orchestrator-Training Positionierung
exp_ab_orchestrator_positioning = {
    "werbetext": (
        "Variante A oder Variante B – welche Positionierung des KI-Orchestrator-Trainings überzeugt erfahrene Product Manager mehr?\n\n"
        "Das ist die Kernfrage unseres aktuellen A/B-Tests. Wir testen zwei verschiedene Positionierungen "
        "in E-Mail-Kampagnen und LinkedIn-Posts:\n\n"
        "Variante A: Fokus auf Produktivitätssteigerung – '25% mehr Output durch KI-Agenten-Management'\n"
        "Variante B: Fokus auf Karriereentwicklung – 'Werde zum KI-Orchestrator: Die neue Kernkompetenz für PMs'\n\n"
        "Was messen wir? Öffnungsrate, Klickrate und Anmelderate für das Pilot-Training. "
        "Die Positionierung mit der höheren Anmelderate wird für den vollständigen Launch verwendet.\n\n"
        "Datenbasiert. Transparent. Lean."
    ),
    "email_vorlage": {
        "betreff": "A/B-Test: Welche Botschaft überzeugt Product Manager mehr?",
        "body": (
            "Guten Tag,\n\n"
            "wir führen derzeit einen kontrollierten A/B-Test durch, um zu verstehen, welche Positionierung "
            "unseres KI-Orchestrator-Trainings bei erfahrenen Product Managern besser ankommt.\n\n"
            "Was das für Sie bedeutet:\n\n"
            "Variante A (Produktivitätsfokus):\n"
            "Betreff: '25% mehr Output durch KI-Agenten-Management – kostenloses Pilot-Training'\n"
            "Fokus: Messbare Produktivitätssteigerung durch strukturiertes KI-Agenten-Management.\n\n"
            "Variante B (Karrierefokus):\n"
            "Betreff: 'Werde zum KI-Orchestrator: Die neue Kernkompetenz für Product Manager'\n"
            "Fokus: Karriereentwicklung und Positionierung als KI-Orchestrator in der PM-Community.\n\n"
            "Warum führen wir diesen Test durch?\n"
            "Wir möchten verstehen, welche Botschaft erfahrene PMs mehr anspricht – "
            "um das Training optimal zu positionieren und die Anmelderate zu maximieren.\n\n"
            "Nach Abschluss des Tests werden wir die Ergebnisse transparent kommunizieren.\n\n"
            "Mit freundlichen Grüßen,\n"
            "Ihr Produktteam"
        )
    },
    "linkedin_posts": [
        (
            "A/B-Test live: Welche Botschaft überzeugt Product Manager mehr?\n\n"
            "Variante A: '25% mehr Output durch KI-Agenten-Management'\n"
            "Variante B: 'Werde zum KI-Orchestrator: Die neue Kernkompetenz für PMs'\n\n"
            "Messung: Öffnungsrate, Klickrate, Anmelderate für Pilot-Training.\n\n"
            "Wer tippt auf Variante A? Wer auf Variante B?\n\n"
            "#ABTest #ProductManagement #KI #Messaging #LeanValidation"
        ),
        (
            "Produktivität vs. Karriere – welche Botschaft motiviert Product Manager mehr?\n\n"
            "Das ist die Frage, die wir mit unserem A/B-Test beantworten wollen.\n\n"
            "Variante A: Fokus auf messbaren Output.\n"
            "Variante B: Fokus auf Karriereentwicklung.\n\n"
            "Ergebnisse teilen wir in 2 Wochen. Wer ist gespannt?\n\n"
            "#ABTest #ProductManagement #KIOrchestrator #Messaging #DataDriven"
        ),
        (
            "Wie findet ihr die richtige Positionierung für ein neues Produkt?\n\n"
            "Wir testen es rigoros. Kein Bauchgefühl, keine Annahmen – nur Daten.\n\n"
            "Methode: A/B-Test mit zwei verschiedenen Positionierungen in E-Mail und LinkedIn.\n"
            "Messung: Öffnungsrate, Klickrate, Anmelderate.\n"
            "Entscheidung: Die bessere Positionierung wird für den Launch verwendet.\n\n"
            "#ABTest #ProductManagement #Messaging #LeanValidation #KI"
        )
    ],
    "asset_liste": [
        {"name": "Variante A: Produktivitätsfokus-Kampagne", "zweck": "E-Mail und LinkedIn-Posts mit Fokus auf '25% mehr Output durch KI-Agenten-Management'", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "Variante B: Karrierefokus-Kampagne", "zweck": "E-Mail und LinkedIn-Posts mit Fokus auf 'Werde zum KI-Orchestrator'", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "1 Tag"},
        {"name": "A/B-Test-Setup (E-Mail-Kampagne)", "zweck": "Technische Implementierung des A/B-Tests in E-Mail-Marketing-Tool", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Analytics-Dashboard (Öffnungs- und Klickraten)", "zweck": "Echtzeit-Tracking von Öffnungsrate, Klickrate und Anmelderate beider Varianten", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "Werbetext (Copy)", "zweck": "Klar beschreibender Text zu Variante A und B für Kommunikation", "status": "fertig", "prioritaet": "hoch", "aufwand": "0.5 Tage"},
        {"name": "E-Mail-Vorlage (A/B-Test-Kommunikation)", "zweck": "Transparente Kommunikation des A/B-Tests an Stakeholder", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "LinkedIn-Posts (3 Varianten)", "zweck": "Community-Awareness und Ergebniskommunikation nach Testabschluss", "status": "fertig", "prioritaet": "mittel", "aufwand": "0.5 Tage"},
        {"name": "Statistische Signifikanz-Berechnung", "zweck": "Sicherstellung der Validität der A/B-Test-Ergebnisse", "status": "konzipiert", "prioritaet": "hoch", "aufwand": "0.5 Tage"}
    ]
}

# ============================================================
# BUILD RESULTS JSON FOR EACH EXPERIMENT
# ============================================================

experiments_data = {
    "c19ee4195c02iz5wilu7": {
        "hyp_id": "cmqkqcavv0000p608385oxnsc",
        "hyp_status": "AKTIV",
        "exp_type": "Smoke Test",
        "assets": exp_smoke_compliance_linkedin,
        "lp": hyp_compliance_lp
    },
    "c19ee4195c026x8cf1gj": {
        "hyp_id": "cmqkqcavv0000p608385oxnsc",
        "hyp_status": "AKTIV",
        "exp_type": "Content Validation",
        "assets": exp_content_val_fragebogen,
        "lp": hyp_compliance_lp
    },
    "c19ee4195c02p333jn3r": {
        "hyp_id": "cmqkqcavv0000p608385oxnsc",
        "hyp_status": "AKTIV",
        "exp_type": "Survey",
        "assets": exp_survey_compliance,
        "lp": hyp_compliance_lp
    },
    "c19ee4195c02k1i1vadt": {
        "hyp_id": "cmqkqcavv0000p608385oxnsc",
        "hyp_status": "AKTIV",
        "exp_type": "Landing Page Test",
        "assets": exp_lp_test_compliance,
        "lp": hyp_compliance_lp
    },
    "exp-003": {
        "hyp_id": "hyp-001",
        "hyp_status": "AKTIV",
        "exp_type": "Smoke-Test",
        "assets": exp_smoke_onboarding,
        "lp": hyp_onboarding_lp
    },
    "c19eba04c582kfke9osf": {
        "hyp_id": "c19eba0450c5rfuinrhf",
        "hyp_status": "ENTWURF",
        "exp_type": "A/B-Test",
        "assets": exp_ab_first_value,
        "lp": None
    },
    "c19eba04e107eosvlv1o": {
        "hyp_id": "c19eba0450c5rfuinrhf",
        "hyp_status": "ENTWURF",
        "exp_type": "Smoke Test",
        "assets": exp_smoke_inapp_trigger,
        "lp": None
    },
    "c19ebf2b1d43a8uyx0or": {
        "hyp_id": "c19ebf2aaa13o95zes2k",
        "hyp_status": "ENTWURF",
        "exp_type": "Landing Page Test",
        "assets": exp_lp_governance,
        "lp": None
    },
    "c19ebf2b35d89dwvwzdf": {
        "hyp_id": "c19ebf2aaa13o95zes2k",
        "hyp_status": "ENTWURF",
        "exp_type": "Nutzerinterview",
        "assets": exp_interview_governance,
        "lp": None
    },
    "c19ebf2b703cjgc699wa": {
        "hyp_id": "c19ebf2b037fgww340yu",
        "hyp_status": "ENTWURF",
        "exp_type": "MVP Recruiting",
        "assets": exp_mvp_pm_training,
        "lp": None
    },
    "c19ebf2b8c48qnr3trkw": {
        "hyp_id": "c19ebf2b037fgww340yu",
        "hyp_status": "ENTWURF",
        "exp_type": "A/B-Test",
        "assets": exp_ab_orchestrator_positioning,
        "lp": None
    }
}

def build_results_json(exp_id, data):
    """Build the results JSON for an experiment."""
    assets = data["assets"]
    lp = data["lp"]
    
    prototype_assets = {
        "marketing_copy": {
            "werbetext": assets["werbetext"],
            "email_vorlage": assets["email_vorlage"],
            "linkedin_posts": assets["linkedin_posts"]
        },
        "asset_liste": assets["asset_liste"]
    }
    
    if lp is not None:
        prototype_assets["landing_page_konzept"] = lp
    
    return {
        "prototype_assets": prototype_assets,
        "generated_at": GENERATED_AT
    }

def run_update(exp_id, results_json):
    """Run the update-experiment-results command."""
    json_str = json.dumps(results_json, ensure_ascii=False)
    cmd = f"source /home/ubuntu/shared/.env && python3 /home/ubuntu/shared/prototype_agent.py update-experiment-results '{exp_id}' '{json_str}'"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, executable='/bin/bash')
    if result.returncode != 0:
        print(f"ERROR updating {exp_id}: {result.stderr}", file=sys.stderr)
        return False
    print(f"OK: Updated {exp_id}")
    return True

def run_log(log_json):
    """Run the log-activity command."""
    json_str = json.dumps(log_json, ensure_ascii=False)
    cmd = f"source /home/ubuntu/shared/.env && python3 /home/ubuntu/shared/prototype_agent.py log-activity '{json_str}'"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, executable='/bin/bash')
    if result.returncode != 0:
        print(f"ERROR logging: {result.stderr}", file=sys.stderr)
        return False
    print(f"OK: Logged activity")
    return True

if __name__ == "__main__":
    print("=== Starting PrototypeAgent 2026-06-24 ===")
    
    success_count = 0
    for exp_id, data in experiments_data.items():
        results = build_results_json(exp_id, data)
        if run_update(exp_id, results):
            success_count += 1
            # Log individual experiment
            log_entry = {
                "agentName": "PrototypeAgent",
                "action": "EXPERIMENT_PROCESSED",
                "status": "SUCCESS",
                "details": {
                    "hypothesis_id": data["hyp_id"],
                    "experiment_id": exp_id,
                    "experiment_type": data["exp_type"],
                    "generated_assets": ["werbetext", "email_vorlage", "linkedin_posts", "asset_liste"] + (["landing_page_konzept"] if data["lp"] else []),
                    "datum": "2026-06-24",
                    "neu": True,
                    "hinweis": f"Neue Assets generiert fuer Experiment {exp_id} (Typ: {data['exp_type']})"
                }
            }
            run_log(log_entry)
    
    print(f"\n=== Updated {success_count}/{len(experiments_data)} experiments ===")
    
    # Final summary log
    summary_log = {
        "agentName": "PrototypeAgent",
        "action": "DAILY_RUN_COMPLETE",
        "status": "SUCCESS",
        "details": {
            "datum": "2026-06-24",
            "aktive_hypothesen": 2,
            "verarbeitete_experimente": success_count,
            "neue_lp_konzepte": 2,
            "erzeugte_asset_arten": ["landing_page_konzept", "werbetext", "email_vorlage", "linkedin_posts", "asset_liste"],
            "experiment_typen": {
                "Smoke Test": 3,
                "Smoke-Test": 1,
                "Content Validation": 1,
                "Survey": 1,
                "Landing Page Test": 2,
                "A/B-Test": 2,
                "Nutzerinterview": 1,
                "MVP Recruiting": 1
            },
            "deduplizierung_uebersprungen": 17,
            "report_pfad": "prototype_report_2026-06-24.md",
            "hinweis": (
                f"{success_count} neue Experimente verarbeitet: "
                "4x Compliance-Pass (cmqkqcavv0000p608385oxnsc, AKTIV), "
                "1x KI-Onboarding (hyp-001, AKTIV), "
                "2x First-Value-Onboarding (c19eba0450c5rfuinrhf, ENTWURF), "
                "2x KI-Governance-Dashboard (c19ebf2aaa13o95zes2k, ENTWURF), "
                "2x Agentic-PM-Training (c19ebf2b037fgww340yu, ENTWURF). "
                "17 bestehende Experimente mit vorhandenen AgentLog-Eintraegen uebersprungen (Deduplizierung). "
                "2 neue Landing-Page-Konzepte fuer aktive Hypothesen generiert."
            )
        }
    }
    run_log(summary_log)
    print("=== Done ===")
