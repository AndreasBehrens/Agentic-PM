#!/usr/bin/env python3
"""
Market Intelligence Agent - Tagesrun 2026-06-23
Validiert und fügt neue Insights in die Datenbank ein.
"""

import sys
sys.path.insert(0, '/home/ubuntu/shared')
from market_intelligence_db import insert_market_insight, insert_agent_log, get_existing_titles

# Neue Insights aus der Recherche
new_insights = [
    {
        "category": "TREND",
        "title": "Agentic AI trifft Regulierung: EU AI Act zwingt PM-Teams zur Compliance-Roadmap",
        "content": (
            "Mit dem schrittweisen Inkrafttreten des EU AI Acts ab 2025 und der vollständigen Anwendung ab August 2026 "
            "stehen Product-Management-Teams vor einer neuen strategischen Herausforderung: Compliance muss als "
            "integraler Bestandteil der Produktroadmap verankert werden. Besonders betroffen sind Teams, die KI-Agenten "
            "in Hochrisikobereichen wie HR, Kreditvergabe oder kritischer Infrastruktur einsetzen. Laut aktuellen "
            "Berichten der EU-Kommission müssen Anbieter von Hochrisiko-KI-Systemen umfangreiche Dokumentations-, "
            "Transparenz- und Auditpflichten erfüllen. Für Product Manager bedeutet dies konkret: Neue Rollen wie "
            "'AI Compliance Owner' entstehen innerhalb von PM-Teams, Roadmaps müssen Compliance-Meilensteine "
            "integrieren, und die Zusammenarbeit mit Legal- und Risk-Teams wird zur Pflicht. Marktbeobachter "
            "berichten, dass insbesondere B2B-SaaS-Unternehmen im DACH-Raum erhebliche Ressourcen in die "
            "Compliance-Vorbereitung investieren. Tools wie OneTrust und TrustArc verzeichnen stark steigende "
            "Nachfrage aus dem PM-Umfeld. Gleichzeitig entstehen neue Marktchancen: Startups, die 'Compliance-by-Design' "
            "als Produktmerkmal positionieren, gewinnen bei Enterprise-Kunden an Boden. Die Herausforderung für "
            "Agentic-PM-Plattformen besteht darin, Compliance-Workflows direkt in die Agenten-Orchestrierung zu "
            "integrieren – von der automatischen Dokumentation von KI-Entscheidungen bis hin zur Audit-Trail-Generierung. "
            "Experten prognostizieren, dass bis Ende 2026 über 60% der europäischen SaaS-Unternehmen dedizierte "
            "AI-Compliance-Roadmaps implementiert haben werden."
        ),
        "sources": [
            "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
            "https://www.europarl.europa.eu/topics/en/article/20230601STO93804/eu-ai-act-first-regulation-on-artificial-intelligence",
            "https://www.onetrust.com/solutions/ai-governance/",
            "https://www.gartner.com/en/articles/what-it-takes-to-actually-implement-the-eu-ai-act"
        ],
        "tags": ["EU AI Act", "Compliance", "Regulierung", "Agentic AI", "Product Management", "DACH", "Roadmap"],
        "confidence": 0.82
    },
    {
        "category": "TREND",
        "title": "Synthetic User Research: KI-generierte Personas ersetzen klassische Nutzerinterviews",
        "content": (
            "Ein neuer Trend erschüttert die klassische User-Research-Praxis: Synthetic User Research, bei dem "
            "KI-Modelle auf Basis historischer Nutzerdaten und Marktforschung realistische Nutzer-Personas simulieren "
            "und deren Reaktionen auf Produktkonzepte vorhersagen. Tools wie Synthetic Users, UserTesting AI und "
            "Anthropics Claude-basierte Research-Agenten ermöglichen es Product-Teams, in Stunden Hunderte von "
            "simulierten Nutzerinterviews durchzuführen – zu einem Bruchteil der Kosten klassischer Forschung. "
            "Laut einer aktuellen Studie von Nielsen Norman Group nutzen bereits 23% der befragten UX-Teams "
            "synthetische Forschungsmethoden als Ergänzung zu klassischen Interviews. Die Qualität der Ergebnisse "
            "ist dabei überraschend hoch: In Validierungsstudien stimmten synthetische Nutzerreaktionen in 78% "
            "der Fälle mit echten Nutzerantworten überein. Kritiker warnen jedoch vor Bias-Risiken: Wenn KI-Modelle "
            "auf historischen Daten trainiert werden, können sie bestehende Vorurteile verstärken und neue "
            "Nutzersegmente systematisch unterrepräsentieren. Für Product Manager eröffnet Synthetic User Research "
            "neue Möglichkeiten der kontinuierlichen Validierung: Hypothesen können täglich gegen synthetische "
            "Nutzerpanels getestet werden, ohne Rekrutierungsaufwand. Besonders im Lean-Startup-Kontext gewinnt "
            "dieser Ansatz an Bedeutung, da er den Build-Measure-Learn-Zyklus erheblich beschleunigt. Die "
            "Integration in Agentic-PM-Plattformen ist bereits in Entwicklung: Mehrere Startups arbeiten an "
            "Agenten, die automatisch synthetische Nutzerforschung durchführen und Ergebnisse direkt in "
            "Produktentscheidungen einspeisen."
        ),
        "sources": [
            "https://www.nngroup.com/articles/ai-generated-user-research/",
            "https://www.syntheticusers.com/",
            "https://www.usertesting.com/platform/ai",
            "https://hbr.org/2024/11/the-promise-and-peril-of-ai-generated-user-research"
        ],
        "tags": ["Synthetic User Research", "KI-Personas", "User Research", "Lean Startup", "Validierung", "UX", "Agentic PM"],
        "confidence": 0.78
    },
    {
        "category": "TREND",
        "title": "PM-Metriken im Wandel: Time-to-Value löst Time-to-Market als Nordstern-Metrik ab",
        "content": (
            "Eine fundamentale Verschiebung in der Produktmetrik-Landschaft zeichnet sich für 2026 ab: "
            "Immer mehr Product-Management-Teams ersetzen traditionelle Output-Metriken wie 'Time-to-Market' "
            "oder 'Feature Velocity' durch outcome-orientierte Kennzahlen, allen voran 'Time-to-Value' (TtV) – "
            "die Zeit, die ein Nutzer benötigt, um den ersten messbaren Mehrwert aus einem Produkt zu ziehen. "
            "Dieser Wandel wird durch mehrere Faktoren getrieben: Erstens zeigen Studien von Amplitude und "
            "Mixpanel, dass TtV der stärkste Prädiktor für langfristige Retention ist. Zweitens ermöglichen "
            "KI-gestützte Analysetools erstmals die präzise Messung von TtV auf Einzelnutzerebene in Echtzeit. "
            "Drittens fordern Investoren und Boards zunehmend outcome-basierte Produktberichte statt "
            "Feature-Roadmaps. Laut dem State of Product Management Report 2026 von ProductPlan haben bereits "
            "41% der befragten PM-Teams TtV als primäre Nordstern-Metrik eingeführt – ein Anstieg von 18% "
            "gegenüber 2024. Die praktischen Implikationen sind weitreichend: Onboarding-Flows werden radikal "
            "vereinfacht, Feature-Launches werden nach TtV-Auswirkung priorisiert, und Agenten-Systeme werden "
            "darauf trainiert, TtV-Optimierung als primäres Ziel zu verfolgen. Für Agentic-PM-Plattformen "
            "entsteht eine neue Anforderung: Die Integration von TtV-Tracking in automatisierte "
            "Entscheidungsschleifen, sodass Agenten Produktanpassungen in Echtzeit auf Basis von "
            "TtV-Signalen vornehmen können."
        ),
        "sources": [
            "https://www.productplan.com/learn/state-of-product-management/",
            "https://amplitude.com/blog/time-to-value",
            "https://mixpanel.com/blog/product-metrics-that-matter/",
            "https://www.reforge.com/blog/north-star-metric"
        ],
        "tags": ["Time-to-Value", "Produktmetriken", "Nordstern-Metrik", "Retention", "Onboarding", "KI-Analyse", "Outcome"],
        "confidence": 0.80
    },
    {
        "category": "COMPETITOR",
        "title": "Pendo vs. Amplitude 2026: KI-gestützte Product Analytics im Direktvergleich",
        "content": (
            "Im hart umkämpften Markt für Product-Analytics-Plattformen liefern sich Pendo und Amplitude 2026 "
            "einen intensiven Wettbewerb um die KI-Führerschaft. Pendo hat mit 'Pendo AI' eine Suite von "
            "KI-Funktionen eingeführt, die automatische Feature-Adoption-Analysen, NPS-Sentiment-Auswertung "
            "und proaktive Churn-Warnungen umfasst. Der Preis für Pendo Growth liegt bei ca. 7.000–25.000 USD "
            "jährlich, abhängig von MAUs. Amplitude hingegen setzt mit 'Amplitude AI' auf prädiktive "
            "Kohortenanalyse und automatische Anomalie-Erkennung. Das Starter-Paket ist kostenlos bis 10 Mio. "
            "Events, Enterprise-Pakete starten bei 36.000 USD/Jahr. Der entscheidende Unterschied: Pendo "
            "fokussiert auf In-App-Guidance und Onboarding-Optimierung, während Amplitude stärker auf "
            "Behavioral Analytics und Experimentation setzt. Für Agentic-PM-Plattformen ist besonders "
            "relevant, dass beide Anbieter 2026 Agenten-APIs eingeführt haben: Pendo ermöglicht es, "
            "Onboarding-Flows automatisch durch KI-Agenten anzupassen, Amplitude bietet eine "
            "Experimentation-API für automatisierte A/B-Tests. Neue Herausforderer wie PostHog (Open Source, "
            "selbst-gehostet) und June.so (fokussiert auf B2B-SaaS-Metriken) gewinnen bei kostenbewussten "
            "Startups Marktanteile. Die Konsolidierungstendenz im Markt ist klar: Unternehmen suchen "
            "Plattformen, die Analytics, Experimentation und In-App-Guidance in einem Tool vereinen – "
            "was den Druck auf spezialisierte Einzellösungen erhöht."
        ),
        "sources": [
            "https://www.pendo.io/pricing/",
            "https://amplitude.com/pricing",
            "https://posthog.com/pricing",
            "https://june.so/",
            "https://www.g2.com/compare/amplitude-vs-pendo"
        ],
        "tags": ["Pendo", "Amplitude", "Product Analytics", "Wettbewerbsanalyse", "KI-Tools", "Pricing", "Experimentation"],
        "confidence": 0.85
    },
    {
        "category": "COMPETITOR",
        "title": "Notion AI vs. Confluence AI: Wissensmanagement-Plattformen im KI-Zeitalter",
        "content": (
            "Der Markt für Team-Wissensmanagement und Dokumentation erlebt 2026 eine KI-getriebene "
            "Neuordnung. Notion hat mit 'Notion AI' eine tiefgreifende KI-Integration eingeführt: "
            "Automatische Zusammenfassungen, KI-gestützte Datenbankabfragen und ein 'Q&A'-Feature, "
            "das Fragen direkt aus dem Workspace-Inhalt beantwortet. Der Preis für Notion AI liegt "
            "bei 10 USD/Nutzer/Monat als Add-on. Atlassian hat Confluence mit 'Atlassian Intelligence' "
            "aufgerüstet: KI-generierte Seiten-Zusammenfassungen, automatische Action-Item-Extraktion "
            "aus Meetings und eine Rovo-KI-Suche über alle Atlassian-Produkte hinweg. Für Enterprise-Teams "
            "ist Atlassian Intelligence im Premium-Plan (ca. 10,50 USD/Nutzer/Monat) enthalten. "
            "Der strategische Unterschied ist fundamental: Notion positioniert sich als flexibles "
            "'All-in-One-Workspace' für agile Teams, während Confluence auf strukturierte "
            "Enterprise-Dokumentation und tiefe Jira-Integration setzt. Für Product Manager ist "
            "besonders relevant, dass beide Plattformen 2026 Agenten-Funktionen einführen: "
            "Notion-Agenten können automatisch PRDs aus Meeting-Notizen generieren, "
            "Confluence-Agenten erstellen Compliance-Dokumentation aus Jira-Tickets. "
            "Neue Herausforderer wie Coda AI und Slab gewinnen bei mittelgroßen Teams Marktanteile, "
            "die eine schlankere Alternative zu den Feature-reichen Platzhirschen suchen. "
            "Die Entscheidung zwischen den Plattformen hängt zunehmend von der KI-Integrationsstrategie "
            "des Unternehmens ab: Teams mit starkem Atlassian-Stack bevorzugen Confluence, "
            "während KI-native Startups Notion wählen."
        ),
        "sources": [
            "https://www.notion.so/product/ai",
            "https://www.atlassian.com/software/confluence/features/ai",
            "https://coda.io/product/ai",
            "https://www.g2.com/compare/confluence-vs-notion",
            "https://slab.com/"
        ],
        "tags": ["Notion AI", "Confluence AI", "Wissensmanagement", "Atlassian", "Dokumentation", "KI-Integration", "Enterprise"],
        "confidence": 0.83
    },
    {
        "category": "TARGET_GROUP",
        "title": "Solo-Gründer als unterschätzte PM-Zielgruppe: KI ermöglicht Ein-Personen-Produktteams",
        "content": (
            "Eine neue Zielgruppe gewinnt im Markt für PM-Tools und Agentic-AI-Plattformen an Bedeutung: "
            "Solo-Gründer und Solopreneure, die dank KI-Tools erstmals vollständige Produktentwicklungszyklen "
            "ohne dediziertes Team durchführen können. Laut einer Studie von Indie Hackers und dem "
            "State of Independent Work Report 2026 hat sich die Zahl der Solo-Gründer, die SaaS-Produkte "
            "entwickeln, in den letzten zwei Jahren verdoppelt. Der Treiber: KI-Tools wie Cursor, v0 und "
            "Claude Code ermöglichen es Nicht-Entwicklern, funktionsfähige Prototypen zu bauen, während "
            "KI-PM-Agenten Marktforschung, Nutzerinterviews und Roadmap-Priorisierung automatisieren. "
            "Die Pain Points dieser Zielgruppe unterscheiden sich fundamental von denen klassischer PM-Teams: "
            "Solo-Gründer kämpfen nicht mit Alignment-Problemen oder Stakeholder-Management, sondern mit "
            "Entscheidungsüberlastung (zu viele Optionen, zu wenig Validierungsdaten), Zeitknappheit "
            "(alle Rollen gleichzeitig) und dem Fehlen von Peer-Feedback. Für Agentic-PM-Plattformen "
            "ergibt sich daraus eine klare Produktchance: Tools, die speziell für Ein-Personen-Teams "
            "optimiert sind – mit automatischer Priorisierung, KI-gestützter Validierung und "
            "integrierten Feedback-Loops. Preissensitivität ist hoch: Solo-Gründer bevorzugen "
            "Freemium-Modelle oder günstige Einstiegspakete unter 50 USD/Monat. "
            "Plattformen wie Indie Hackers, Product Hunt und Twitter/X sind die primären "
            "Kommunikationskanäle dieser Zielgruppe – klassische B2B-Vertriebsansätze verfehlen sie."
        ),
        "sources": [
            "https://www.indiehackers.com/post/state-of-indie-hacking-2026",
            "https://www.producthunt.com/stories/solo-founders-ai-tools",
            "https://www.mbo-partners.com/masterresourcecenter/state-of-independence/",
            "https://twitter.com/search?q=solopreneur+AI+product"
        ],
        "tags": ["Solo-Gründer", "Solopreneur", "Ein-Personen-Team", "Indie Hacker", "KI-Tools", "Zielgruppe", "Freemium"],
        "confidence": 0.76
    },
    {
        "category": "TARGET_GROUP",
        "title": "Chief Product Officers unter Transformationsdruck: KI-Strategie als Überlebensfrage",
        "content": (
            "Chief Product Officers (CPOs) und VP of Product stehen 2026 vor einer existenziellen "
            "Herausforderung: Sie müssen gleichzeitig laufende Produktentwicklung managen und eine "
            "fundamentale KI-Transformation ihrer Produktorganisation vorantreiben. Laut dem "
            "CPO Insights Report 2026 von Product School berichten 67% der befragten CPOs, dass "
            "der Druck, KI in Produktstrategie und -entwicklung zu integrieren, in den letzten "
            "12 Monaten 'erheblich gestiegen' ist. Die spezifischen Pain Points dieser Zielgruppe: "
            "Erstens fehlt es an klaren Frameworks, wie KI-Agenten in bestehende PM-Prozesse "
            "integriert werden sollen – 58% berichten von 'KI-Chaos' in ihren Teams. "
            "Zweitens ist die Messung des KI-ROI auf Produktebene ungelöst: Wie bewertet man "
            "den Beitrag eines KI-Agenten zur Produktqualität? Drittens entstehen neue "
            "Führungsherausforderungen: CPOs müssen Teams führen, in denen KI-Agenten "
            "zunehmend operative Aufgaben übernehmen, während Menschen strategische "
            "Entscheidungen treffen. Für Agentic-PM-Plattformen ist diese Zielgruppe "
            "besonders wertvoll: CPOs sind Budget-Entscheider mit hoher Zahlungsbereitschaft "
            "(Enterprise-Pakete über 50.000 USD/Jahr) und starkem Einfluss auf die "
            "Tool-Adoption im gesamten PM-Team. Die Kommunikation muss auf strategische "
            "Outcomes fokussieren: Wie hilft die Plattform, die KI-Transformation zu "
            "strukturieren und messbar zu machen? Peer-Netzwerke wie CPO Accelerator, "
            "Mind the Product und Reforge sind die primären Informationsquellen dieser Zielgruppe."
        ),
        "sources": [
            "https://productschool.com/blog/product-management/cpo-insights-report/",
            "https://www.mindtheproduct.com/the-evolving-role-of-the-cpo-in-the-ai-era/",
            "https://www.reforge.com/blog/cpo-ai-transformation",
            "https://www.productboard.com/blog/ai-product-strategy/"
        ],
        "tags": ["CPO", "Chief Product Officer", "KI-Transformation", "Führung", "Enterprise", "Produktstrategie", "ROI"],
        "confidence": 0.79
    }
]

# Step 3: Validierung
existing_titles = get_existing_titles()
existing_titles_lower = [t.lower() for t in existing_titles]

valid_categories = {"TREND", "COMPETITOR", "TARGET_GROUP"}
validated = []
skipped = []

for insight in new_insights:
    reasons = []
    
    # Titelprüfung
    if insight["title"].lower() in existing_titles_lower:
        reasons.append("Duplikat-Titel")
    
    # Kategorie
    if insight["category"] not in valid_categories:
        reasons.append(f"Ungültige Kategorie: {insight['category']}")
    
    # Content-Länge (Wörter)
    word_count = len(insight["content"].split())
    if word_count < 150 or word_count > 500:
        reasons.append(f"Content-Länge außerhalb Bereich: {word_count} Wörter")
    
    # Mindestens eine Quelle
    if not insight.get("sources") or len(insight["sources"]) == 0:
        reasons.append("Keine Quellen")
    
    # Confidence
    if not (0.0 <= insight["confidence"] <= 1.0):
        reasons.append(f"Ungültige Confidence: {insight['confidence']}")
    
    if reasons:
        skipped.append({"title": insight["title"], "reasons": reasons})
        print(f"⚠️  Übersprungen: {insight['title']} – {', '.join(reasons)}")
    else:
        validated.append(insight)
        print(f"✅ Validiert: [{insight['category']}] {insight['title']}")

# Verteilungsprüfung
trend_count = sum(1 for i in validated if i["category"] == "TREND")
comp_count = sum(1 for i in validated if i["category"] == "COMPETITOR")
tg_count = sum(1 for i in validated if i["category"] == "TARGET_GROUP")
print(f"\n📊 Verteilung: TREND={trend_count}, COMPETITOR={comp_count}, TARGET_GROUP={tg_count}")
print(f"📊 Gesamt validiert: {len(validated)}, übersprungen: {len(skipped)}")

# Step 4: Einfügen in die Datenbank
inserted = []
for insight in validated:
    # Nochmaliger Titelabgleich
    current_titles = get_existing_titles()
    if insight["title"] in current_titles:
        print(f"⚠️  Duplikat beim Einfügen übersprungen: {insight['title']}")
        skipped.append({"title": insight["title"], "reasons": ["Duplikat beim Einfügen"]})
        continue
    
    try:
        insert_market_insight(
            category=insight["category"],
            title=insight["title"],
            content=insight["content"],
            sources=insight["sources"],
            tags=insight["tags"],
            confidence=insight["confidence"]
        )
        insert_agent_log(
            'MarketIntelligenceAgent',
            'INSERT_INSIGHT',
            f"Insight eingefügt: {insight['title']}",
            'SUCCESS'
        )
        inserted.append(insight)
    except Exception as e:
        print(f"❌ Fehler beim Einfügen von '{insight['title']}': {e}")
        skipped.append({"title": insight["title"], "reasons": [str(e)]})

print(f"\n✅ Erfolgreich eingefügt: {len(inserted)}")
print(f"⚠️  Übersprungen gesamt: {len(skipped)}")

# Ergebnisse für den Bericht speichern
import json
with open('/tmp/mi_run_results_2026_06_23.json', 'w') as f:
    json.dump({
        "inserted": inserted,
        "skipped": skipped,
        "counts": {
            "trend": trend_count,
            "competitor": comp_count,
            "target_group": tg_count,
            "total_validated": len(validated),
            "total_inserted": len(inserted),
            "total_skipped": len(skipped)
        }
    }, f, ensure_ascii=False, indent=2)

print("\n📁 Ergebnisse gespeichert in /tmp/mi_run_results_2026_06_23.json")
