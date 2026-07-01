#!/usr/bin/env python3
import subprocess, json, os, sys

DB_URL = os.environ["DATABASE_URL"]  # aus der Umgebung lesen – keine Secrets im Code

def log(action, details):
    payload = json.dumps({
        "agentName": "OrchestratorAgent",
        "action": action,
        "details": json.dumps(details, ensure_ascii=False),
        "status": "SUCCESS"
    }, ensure_ascii=False)
    env = os.environ.copy()
    env["DATABASE_URL"] = DB_URL
    result = subprocess.run(
        ["python3", "/home/ubuntu/shared/orchestrator_agent.py", "log-activity", payload],
        capture_output=True, text=True, env=env
    )
    print(f"Action: {action}")
    print("STDOUT:", result.stdout[:500])
    if result.stderr:
        print("STDERR:", result.stderr[:300])
    print()

# Log 1: HEALTH_CHECK
log("HEALTH_CHECK", {
    "system_health": "GUT",
    "active_agents": 7,
    "inactive_agents": 0,
    "agents": {
        "MarketIntelligenceAgent": {"status": "AKTIV", "log_count": 8, "last_activity": "2026-06-23T02:11:31", "actions": ["INSERT_INSIGHT x7", "DAILY_RUN_COMPLETE"]},
        "HypothesisAgent": {"status": "AKTIV", "log_count": 4, "last_activity": "2026-06-23T04:12:14", "actions": ["DAILY_RUN_START", "EXPERIMENT_REVIEW x2", "DAILY_RUN_COMPLETE"]},
        "PrototypeAgent": {"status": "AKTIV", "log_count": 12, "last_activity": "2026-06-23T06:21:32", "actions": ["EXPERIMENT_PROCESSED x11", "DAILY_RUN_COMPLETE"]},
        "GrowthAgent": {"status": "AKTIV", "log_count": 6, "last_activity": "2026-06-23T08:12:15", "actions": ["STRATEGY_PAID_ADS", "STRATEGY_CONTENT", "STRATEGY_COMMUNITIES", "STRATEGY_EMAIL", "STRATEGY_WEBINARE", "DAILY_GROWTH_RUN"]},
        "InterviewAgent": {"status": "AKTIV", "log_count": 1, "last_activity": "2026-06-23T10:13:03", "actions": ["DAILY_INSIGHT_ANALYSIS"]},
        "DeliveryAgent": {"status": "AKTIV", "log_count": 1, "last_activity": "2026-06-23T12:15:35", "actions": ["DAILY_RUN_COMPLETE"]},
        "ValidationAgent": {"status": "AKTIV", "log_count": 1, "last_activity": "2026-06-23T18:04:11", "actions": ["DAILY_RUN_NO_EXPERIMENTS"]}
    },
    "zusammenfassung": "Alle 7 Agenten heute aktiv, 33 Log-Eintraege gesamt, keine Fehler"
})

# Log 2: PRIORITIZATION
log("PRIORITIZATION", {
    "hypothesen_rangliste": [
        {"rang": 1, "id": "hyp-001", "titel": "KI-gestuetzter Onboarding-Assistent reduziert Abbruchrate", "prioritaet": "HOCH", "begruendung": "Einzige Hypothese mit abgeschlossenen Experimenten und validiertem Score (81/100). Sofortige Skalierung empfohlen."},
        {"rang": 2, "id": "c19eb70430db9w32k7ps", "titel": "Lean-Validation-Dashboard beschleunigt PM-Entscheidungen", "prioritaet": "HOCH", "begruendung": "2 geplante Experimente (Landing Page + Interview), klare Zielgruppe, hohe Marktrelevanz. Sofortstart empfohlen."},
        {"rang": 3, "id": "c19eba042bd2pctol3lz", "titel": "KI-Workflow-Redesign-Assistent steigert messbare KI-Wertschoepfung", "prioritaet": "HOCH", "begruendung": "McKinsey-Studie als Grundlage, 2 geplante Experimente, starker Markttrend."},
        {"rang": 4, "id": "c19eba0450c5rfuinrhf", "titel": "Proaktives First-Value-Onboarding reduziert Cancellation-Cliff", "prioritaet": "HOCH", "begruendung": "2 geplante Experimente, direkte Verbindung zu validiertem Onboarding-Thema (hyp-001)."},
        {"rang": 5, "id": "c19ebf2b037fgww340yu", "titel": "Agentic-PM-Orchestrator-Training", "prioritaet": "HOCH", "begruendung": "Einzigartiger Markt, 2 Experimente geplant, hohe strategische Relevanz."},
        {"rang": 6, "id": "c19ebf2aaa13o95zes2k", "titel": "Trust-First KI-Governance-Dashboard", "prioritaet": "HOCH", "begruendung": "Enterprise-Segment, 2 Experimente geplant, EU AI Act als Treiber."},
        {"rang": 7, "id": "c19eb7044e078a4960g8", "titel": "KI-Agent zur automatischen Hypothesengenerierung", "prioritaet": "HOCH", "begruendung": "2 Experimente geplant, Gartner-Wachstum 340%, aber noch kein Validierungsscore."},
        {"rang": 8, "id": "cmqkqcavv0000p608385oxnsc", "titel": "B2B-Lieferketten-Absicherung Compliance-Pass", "prioritaet": "MITTEL", "begruendung": "4 Experimente geplant, 2 bereits terminiert (ab 23.06.), DACH-Markt."},
        {"rang": 9, "id": "cmqno9bhn0001rq08n0dql0en", "titel": "OEM White-Label Bedarf", "prioritaet": "MITTEL", "begruendung": "3 Experimente geplant, industrieller Markt, gute Differenzierung."},
        {"rang": 10, "id": "cmqno5k140000rq08d0wma4dp", "titel": "Compliance + Predictive Maintenance Kombination", "prioritaet": "MITTEL", "begruendung": "3 Experimente geplant, Synergie mit OEM White-Label."},
        {"rang": 11, "id": "c19eba047206y6gw4ynt", "titel": "Interaktiver Outcome-Pricing-Simulator", "prioritaet": "MITTEL", "begruendung": "1 Experiment geplant, Nischenthema, mittlere Dringlichkeit."},
        {"rang": 12, "id": "c19ebf2ad3256oq60l6c", "titel": "B2A-Readiness-Zertifizierung", "prioritaet": "MITTEL", "begruendung": "1 Experiment geplant, zukunftsrelevant aber noch frueh."},
        {"rang": 13, "id": "c19eb7046b8flnamyfa7", "titel": "Gefuehrter Smoke-Test-Generator", "prioritaet": "MITTEL", "begruendung": "1 Experiment geplant, Enabler-Tool, mittlere Prioritaet."},
        {"rang": 14, "id": "hyp-003", "titel": "Gamification-Elemente steigern Feature-Adoption", "prioritaet": "NIEDRIG", "begruendung": "Niedrige Prioritaet, kein Validierungsscore, 2 Experimente geplant."}
    ]
})

# Log 3: RECOMMENDATIONS
log("RECOMMENDATIONS", {
    "hypothesen_voranbringen": [
        "hyp-001: KI-Onboarding-Assistent skalieren - Validierungsscore 81/100, sofortige Produktionsuebernahme",
        "c19eb70430db9w32k7ps: Lean-Validation-Dashboard - Landing Page und Interview-Experimente sofort starten",
        "c19eba042bd2pctol3lz: KI-Workflow-Redesign - Landing Page Test und Nutzerinterviews aktivieren"
    ],
    "experimente_starten": [
        "c19eb7048583540mlzhd: Landing Page Test Lean-Validation-Dashboard (Budget 500 EUR, LinkedIn-Ads)",
        "c19eb704a09cryn52x32: Nutzerinterview Lean-Validation-Dashboard (8-10 B2B-SaaS-PMs)",
        "c19eba0497830vwd9rn8: Landing Page Test KI-Workflow-Redesign-Assistent",
        "c19ee4195c026x8cf1gj: Content Validation Compliance-Pass (startet heute 23.06.)",
        "c19ee4195c02iz5wilu7: LinkedIn Smoke Test Compliance-Pass (startet 25.06.)"
    ],
    "experimente_stoppen": [],
    "experimente_pausieren": [
        "Niedrig-priorisierte Experimente (hyp-003 Gamification) zugunsten HOCH-priorisierter Hypothesen pausieren"
    ],
    "daten_bedarf": [
        "Validierungsdaten fuer 13 ENTWURF-Hypothesen fehlen vollstaendig - ValidationAgent muss aktiviert werden",
        "Market Insights zu OEM-Segment vertiefen (Maschinenbau, Intralogistik)",
        "Nutzerinterviews fuer Enterprise PM Governance-Hypothese priorisieren",
        "Conversion-Daten fuer laufende Landing Page Tests benoetigt"
    ],
    "engpass_loesungen": [
        "28 offene Experimente: Kapazitaetsplanung erstellen, max. 5 parallele Experimente pro Woche",
        "Priorisierungsmatrix anwenden: HOCH-Prioritaet zuerst, NIEDRIG pausieren",
        "ValidationAgent fuer geplante Experimente aktivieren sobald Daten vorliegen"
    ]
})

# Log 4: DAILY_ORCHESTRATION_COMPLETE
log("DAILY_ORCHESTRATION_COMPLETE", {
    "datum": "2026-06-23",
    "verarbeitete_datenpunkte": {
        "agent_logs": 33,
        "hypothesen": 14,
        "experimente_offen": 28,
        "validierungen": 7,
        "market_insights_heute": 10,
        "market_insights_gesamt": 116
    },
    "erkannte_engpaesse": 2,
    "engpass_typen": ["UEBERLAST (HOCH)", "STAU (MITTEL)"],
    "empfehlungen_count": 10,
    "system_status": "GUT",
    "aktive_agenten": 7,
    "inaktive_agenten": 0,
    "validierungsquote": "85.7%",
    "durchschnittlicher_validierungsscore": 57.6,
    "naechste_schritte": [
        "Lean-Validation-Dashboard Experimente starten",
        "KI-Onboarding-Assistent in Produktion ueberfuehren",
        "Compliance-Pass Experimente aktivieren (ab heute)",
        "Kapazitaetsplanung fuer 28 offene Experimente erstellen"
    ],
    "status": "SUCCESS"
})
