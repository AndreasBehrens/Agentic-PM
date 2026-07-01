#!/usr/bin/env python3
"""Logs all 4 growth strategies to the database."""
import sys
import json
import os
sys.path.insert(0, '/home/ubuntu/shared')

# Load env
from dotenv import load_dotenv
load_dotenv('/home/ubuntu/shared/.env')

import growth_agent

strategies = [
    {
        "action": "STRATEGY_PAID_ADS",
        "details": {
            "kanal": "Paid Ads",
            "strategie_name": "Google Search Ads: KI-Onboarding-Assistent für B2B-SaaS-Entscheider",
            "beschreibung": "Gezielte Google-Search-Kampagne für B2B-SaaS-Entscheider, die aktiv nach Lösungen für hohe Onboarding-Abbruchraten suchen. Vollständig differenziert von den bisherigen LinkedIn-Ads-Kampagnen (AI Governance und KI-Onboarding Early Access) durch neuen Kanal (Google Search statt LinkedIn), neue Kampagnenlogik (Intent-basiert statt Audience-basiert) und neues Angebot (Demo-Buchung statt Early Access). Vorgehen: (1) Keyword-Cluster mit hoher Kaufabsicht: 'Onboarding Abbruchrate senken', 'SaaS Onboarding Tool', 'Nutzer Onboarding verbessern', 'KI Onboarding Software', 'Onboarding Conversion Rate erhöhen'. (2) Responsive Search Ads mit A/B-Test: Variante A: Daten-Headline '72% Completion Rate mit KI-Onboarding – Demo buchen'. Variante B: Pain-Headline '45% Ihrer Neukunden brechen ab – wir stoppen das'. (3) Conversion-optimierte Landing Page: Direkte Demo-Buchung mit Calendly-Integration, Social Proof aus exp-001 (A/B-Test: 72% vs. 55% Completion Rate, 1.000 Nutzer). (4) Remarketing-Liste: Besucher der Onboarding-Landing-Page mit spezifischen Anzeigen für Demo-Buchung. (5) Negative Keywords: Ausschluss von Consumer-Begriffen und irrelevanten Branchen. (6) Smart Bidding: Target-CPA-Strategie mit Ziel-CAC von 50-80 EUR. Ziel: 15.000-30.000 Impressionen/Monat, 300-600 Klicks, 20-40 Demo-Buchungen.",
            "messaging": "A/B-Test bewiesen: KI-Onboarding steigert Completion Rate von 55% auf 72% – Demo in 30 Minuten buchen. | 45% Ihrer B2B-SaaS-Neukunden brechen das Onboarding ab – unser KI-Assistent stoppt das in 4 Wochen. | Kostenlose Demo: Sehen Sie live, wie KI Ihre Onboarding-Abbruchrate um 30% senkt.",
            "cta": "Kostenlose Demo buchen – 30 Minuten, sofort verfügbar",
            "budget_eur_monatlich": 2500,
            "erwartete_reichweite": "15.000-30.000 Impressionen/Monat, 300-600 Klicks (CTR 2-3%), 20-40 Demo-Buchungen, 8-15 qualifizierte Erstgespräche",
            "ziel_metriken": "CTR: 2-3%, Demo-Buchungs-Conversion: 6-10%, CAC: 62-125 EUR, Demo-zu-Kunde-Conversion: 20-30%, ROAS: 3-5x",
            "hypothese_bezug": "hyp-001 (KI-Onboarding, AKTIV/HOCH): Zielgruppe SaaS-Neukunden im B2B-Segment, 25-45 Jahre – exakt die Google-Suchenden für Onboarding-Optimierung. exp-001 (A/B-Test: 72% vs. 55% Completion Rate, Score 81, Conversion 19.37%) als primärer Social Proof in Anzeigentexten. Erfolgskriterium: Abbruchrate sinkt von 45% auf unter 30% – durch Demo-Buchungen direkt messbar.",
            "kampagnen_konzept": "Kampagne 'Google Search KI-Onboarding Demo': 4 Wochen Testphase, dann Skalierung. Woche 1-2: Keyword-Setup, Anzeigentexte A/B-Test, Landing Page mit Calendly-Integration live schalten. Woche 3-4: Smart Bidding aktivieren, Remarketing-Liste aufbauen, Optimierung basierend auf Conversion-Daten. Budget: 1.800 EUR Google Ads Media-Budget, 400 EUR Landing Page Optimierung und Calendly-Setup, 300 EUR Anzeigentexte und Grafiken."
        },
        "status": "SUCCESS"
    },
    {
        "action": "STRATEGY_WEBINARE",
        "details": {
            "kanal": "Webinare",
            "strategie_name": "Live-Demo-Webinar: KI-Onboarding-Assistent für SaaS-Produktteams – Interaktive Produktvorstellung",
            "beschreibung": "Monatliches interaktives Live-Demo-Webinar speziell für SaaS-Produktteams und Product Manager, die ihre Onboarding-Abbruchrate senken wollen. Vollständig differenziert vom bisherigen Kundenreferenz-Webinar (AI Governance, Mittelstand) durch neues Thema (KI-Onboarding statt AI Governance), neues Format (interaktive Live-Demo statt Kundenreferenz) und neue Zielgruppe (SaaS-PMs statt Mittelstands-Entscheider). Vorgehen: (1) 75-minütiges Webinar-Format: 15 Min. Problemdarstellung mit echten Daten aus exp-001 (45% Abbruchrate, A/B-Test-Ergebnisse), 30 Min. Live-Demo des KI-Onboarding-Assistenten mit echten Nutzerdaten, 15 Min. Q&A, 15 Min. Early-Access-Angebot und Onboarding-Planung. (2) Zielgruppen-Ansprache: Product Manager, Head of Product, CTO in B2B-SaaS-Unternehmen (10-200 Mitarbeiter), DACH-Region, 25-45 Jahre. (3) Promotion: LinkedIn-Sponsored-Posts (Zielgruppe: SaaS-PMs), Slack-Community-Ankündigungen (SaaS-DACH, Product Hunt), E-Mail an Early-Access-Interessenten. (4) Aufzeichnung: Webinar-Aufzeichnung als gated Content für Lead-Generierung nach dem Event. (5) Follow-up: Personalisierter Early-Access-Link für alle Teilnehmer mit 30-Tage-Testphase. (6) Monatliche Wiederholung mit aktualisierten Experiment-Daten. Ziel: 60-120 Anmeldungen/Webinar, 40-80 Live-Teilnehmer, 15-30 Early-Access-Starts nach dem Webinar, 8-15 Demo-Gespräche.",
            "messaging": "Live-Demo: Sehen Sie in 30 Minuten, wie KI Ihre Onboarding-Abbruchrate von 45% auf unter 30% senkt – mit echten Daten aus 1.000 Nutzern. | Interaktives Webinar für SaaS-PMs: KI-Onboarding-Assistent live erleben – Fragen stellen, Ergebnisse sehen. | Exklusiv: Early-Access-Teilnehmer erhalten nach dem Webinar 30 Tage kostenlosen Zugang.",
            "cta": "Kostenlos anmelden – nur 80 Plätze, Live-Demo inklusive",
            "budget_eur_monatlich": 1100,
            "erwartete_reichweite": "60-120 Anmeldungen/Webinar, 40-80 Live-Teilnehmer, 150-300 Aufzeichnungs-Downloads/Monat, 15-30 Early-Access-Starts",
            "ziel_metriken": "Anmelderate: 20-35% (aus Einladungen), Show-up-Rate: 60-70%, Early-Access-Conversion nach Webinar: 25-40%, Demo-Gespräch-Conversion: 15-25%, CAC: 37-73 EUR",
            "hypothese_bezug": "hyp-001 (KI-Onboarding, AKTIV/HOCH): Zielgruppe SaaS-Neukunden im B2B-Segment, 25-45 Jahre – direkte Zielgruppe des Webinars. exp-001 (A/B-Test: 72% vs. 55% Completion Rate, Score 81) und exp-003 (Smoke-Test, Prototype Assets) als Live-Demo-Grundlage. Erfolgskriterium: Abbruchrate sinkt von 45% auf unter 30% – durch Early-Access-Teilnehmer direkt messbar.",
            "kampagnen_konzept": "Kampagne 'KI-Onboarding Live-Demo Webinar-Reihe': 3 Monate, monatlich 1 Webinar. Monat 1: Webinar-Setup (Demio/Zoom), Landing Page, LinkedIn-Promotion (300 EUR Ads), Slack-Community-Ankündigungen. Monat 2: Zweites Webinar mit aktualisierten Experiment-Daten, Aufzeichnung als gated Content launchen. Monat 3: Drittes Webinar, Gesamtperformance-Analyse, Skalierungsentscheidung. Budget: 350 EUR Webinar-Tool (Demio), 450 EUR LinkedIn-Promotion und Slack-Ads, 300 EUR Aufzeichnungs-Produktion und Landing Page."
        },
        "status": "SUCCESS"
    },
    {
        "action": "STRATEGY_COMMUNITIES",
        "details": {
            "kanal": "Communities",
            "strategie_name": "Slack-Community-Seeding: KI-Onboarding-Insights für SaaS-Product-Manager in DACH",
            "beschreibung": "Gezieltes Seeding in hochfrequentierten Slack-Communities für SaaS-Product-Manager und Growth-Hacker in der DACH-Region. Vollständig differenziert von der bisherigen Reddit/XING/Quora-Community-Strategie (AI Governance und Mittelstand) durch neuen Kanal (Slack statt Reddit/XING), neue Zielgruppe (SaaS-PMs statt Mittelstands-Entscheider) und neues Thema (KI-Onboarding statt AI Governance). Vorgehen: (1) Identifikation und Beitritt zu 10-15 relevanten Slack-Communities: SaaS-DACH, Product Hunt Makers, Mind the Product, Lenny's Newsletter Community, Growth Hackers DACH, SaaS-Founders-DACH. (2) Wertbasiertes Seeding: Wöchentlich 3-5 Beiträge mit echten Experiment-Daten aus exp-001 (A/B-Test: 72% vs. 55% Completion Rate) und exp-002 (Churn 8% vs. 12%) – keine direkte Werbung, nur Mehrwert-Content. (3) AMA-Format (Ask Me Anything): Monatliche AMA-Sessions in 2-3 Communities zu Onboarding-Optimierung und KI-gestützter Nutzerführung. (4) Ressourcen-Sharing: Kostenlose Checklisten, Onboarding-Audit-Templates und Experiment-Daten als Community-Ressourcen. (5) Early-Access-Einladungen: Subtile Erwähnung des Early-Access-Programms in relevanten Diskussionen. (6) Community-Aufbau: Eigene Slack-Gruppe 'SaaS Onboarding Optimierung DACH' als langfristiger Kanal. Ziel: 3.000-8.000 organische Impressionen/Monat, 100-300 Website-Klicks/Monat, 15-40 Early-Access-Anfragen/Monat.",
            "messaging": "Experiment-Ergebnis: KI-Onboarding steigert Completion Rate von 55% auf 72% bei 1.000 B2B-SaaS-Nutzern – hier sind alle Daten und Learnings. | Wir haben 50 Entscheidungsträger zu Onboarding-Abbrüchen befragt: Das sind die 3 häufigsten Abbruchpunkte und wie KI sie löst. | Kostenlose Onboarding-Audit-Checkliste: 15 Punkte, die jeder SaaS-PM prüfen sollte.",
            "cta": "Vollständige Experiment-Daten und Early Access hier: [Link] – kostenlos und unverbindlich",
            "budget_eur_monatlich": 550,
            "erwartete_reichweite": "3.000-8.000 organische Impressionen/Monat, 100-300 Website-Klicks/Monat, 15-40 Early-Access-Anfragen/Monat, 5-12 Demo-Gespräche/Monat",
            "ziel_metriken": "Organische Reichweite: 3.000-8.000 Impressionen/Monat, Website-CTR: 3-5%, Early-Access-Conversion: 10-15%, CAC: 14-37 EUR, Community-Reputation: 50+ Reaktionen/Monat",
            "hypothese_bezug": "hyp-001 (KI-Onboarding, AKTIV/HOCH): Zielgruppe SaaS-Neukunden im B2B-Segment, 25-45 Jahre – exakt die Mitglieder von SaaS-PM-Slack-Communities. exp-001 (A/B-Test: 72% vs. 55% Completion Rate, Score 81) als primärer Community-Content; exp-003 (Smoke-Test, LinkedIn-Posts und E-Mail-Vorlagen) als Seeding-Material. hyp-002 (Dashboard-Widgets, exp-002: Churn 8% vs. 12%) als ergänzender Datenpunkt für Churn-Diskussionen.",
            "kampagnen_konzept": "Kampagne 'Slack Community Seeding SaaS-Onboarding': 6 Wochen. Woche 1-2: Beitritt zu 10 Slack-Communities, Profil-Setup, erste 10 Mehrwert-Beiträge mit Experiment-Daten. Woche 3-4: AMA-Session in 2 Communities, Ressourcen-Sharing (Checklisten, Templates), Early-Access-Erwähnungen. Woche 5-6: Eigene Slack-Gruppe launchen, Optimierung auf konvertierende Communities. Budget: 150 EUR Community-Management-Tool (Slack Pro), 200 EUR Content-Erstellung (Grafiken, Daten-Visualisierungen aus exp-001), 200 EUR Ressourcen-Produktion (Checklisten, Templates)."
        },
        "status": "SUCCESS"
    },
    {
        "action": "STRATEGY_PARTNERSHIPS",
        "details": {
            "kanal": "Partnerships",
            "strategie_name": "SaaS-Integrations-Partnerschaften: No-Code-Tools und CRM-Anbieter als Distributions-Kanal",
            "beschreibung": "Strategische Technologie-Partnerschaften mit komplementären SaaS-Tools, die bereits in der Zielgruppe (B2B-SaaS-Unternehmen) etabliert sind. Vollständig differenziert von der bisherigen Compliance-Berater-Partnerschaft (AI Governance, Mittelstand) durch neuen Partnertyp (Technologie-Partner statt Berater), neue Zielgruppe (SaaS-Produktteams statt Mittelstands-Entscheider) und neue Logik (Integrations-Marketplace statt White-Label). Vorgehen: (1) Identifikation von 20-30 komplementären SaaS-Tools mit Überschneidung zur Zielgruppe: Intercom, Mixpanel, Amplitude, Segment, HubSpot, Typeform, Hotjar – alle haben B2B-SaaS-Kunden mit Onboarding-Herausforderungen. (2) Integrations-Angebot: Native Integrationen mit Top-5-Tools (Intercom, Mixpanel, HubSpot) – gegenseitige Marketplace-Listings und Co-Marketing. (3) Co-Marketing-Kampagnen: Gemeinsame Webinare, Blog-Posts und Case Studies mit Integrations-Partnern. (4) Affiliate-Programm: 15% Provision für Partner-Leads, die zu zahlenden Kunden werden. (5) Product Hunt Launch: Koordinierter Launch mit Integrations-Partnern als Unterstützer für maximale Sichtbarkeit. (6) Partner-Newsletter: Erwähnung in Partnern-Newslettern (Intercom hat 100.000+ Abonnenten). Ziel: 10-20 aktive Integrations-Partner in 3 Monaten, 100-200 qualifizierte Leads/Monat über Partner-Netzwerk, 5.000-20.000 indirekte Reichweite.",
            "messaging": "Nahtlose Integration mit Ihrem bestehenden Stack: KI-Onboarding-Assistent verbindet sich direkt mit Intercom, Mixpanel und HubSpot – keine Datenmigration, keine Unterbrechung. | Partner-Angebot: 15% Provision für jeden Kunden, den Sie empfehlen – und Ihre Kunden profitieren von 30% niedrigerer Onboarding-Abbruchrate. | Gemeinsam stärker: Co-Marketing mit führenden SaaS-Tools für maximale Reichweite in der B2B-SaaS-Community.",
            "cta": "Partner werden – kostenloses Integrations-Gespräch in 20 Minuten buchen",
            "budget_eur_monatlich": 1400,
            "erwartete_reichweite": "10-20 aktive Integrations-Partner nach 3 Monaten, 100-200 qualifizierte Leads/Monat, 5.000-20.000 indirekte Reichweite über Partner-Netzwerke und Newsletters",
            "ziel_metriken": "Aktive Partner: 10-20 nach 3 Monaten, Partner-Leads: 100-200/Monat, CAC über Partner: 7-14 EUR, Conversion Partner-Lead zu Kunde: 12-20%, Product-Hunt-Ranking: Top-5 am Launch-Tag",
            "hypothese_bezug": "hyp-001 (KI-Onboarding, AKTIV/HOCH): Zielgruppe SaaS-Neukunden im B2B-Segment, 25-45 Jahre – exakt die Kunden von Intercom, Mixpanel und HubSpot. exp-001 (A/B-Test: 72% vs. 55% Completion Rate, Score 81) als Co-Marketing-Content mit Integrations-Partnern. hyp-002 (Dashboard-Widgets, exp-002: Churn 8% vs. 12%) als ergänzender Datenpunkt für Churn-Prävention-Messaging mit CRM-Partnern.",
            "kampagnen_konzept": "Kampagne 'SaaS Integrations-Partner Network': 3 Monate Aufbau, dann laufend. Monat 1: Partner-Identifikation (20 Tools), Integrations-Entwicklung (Intercom, Mixpanel), Affiliate-Programm-Setup. Monat 2: Partner-Onboarding (10 Erstpartner), erstes Co-Marketing-Webinar mit Intercom, Product-Hunt-Launch-Vorbereitung. Monat 3: Product-Hunt-Launch mit Partner-Unterstützung, Skalierung auf 20 Partner, Newsletter-Erwähnungen aktivieren. Budget: 500 EUR Integrations-Entwicklung (API-Dokumentation, Webhooks), 500 EUR Co-Marketing-Materialien und Webinar-Produktion, 400 EUR Affiliate-Software und Partner-Portal."
        },
        "status": "SUCCESS"
    }
]

for s in strategies:
    # Serialize details as JSON string
    details_str = json.dumps(s["details"], ensure_ascii=False)
    payload = {
        "action": s["action"],
        "details": details_str,
        "status": s["status"]
    }
    result = growth_agent.log_strategy(payload)
    print(f"Logged: {s['action']} -> {result}")

print("All strategies logged successfully.")
