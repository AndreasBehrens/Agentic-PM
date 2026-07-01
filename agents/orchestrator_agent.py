#!/usr/bin/env python3
"""
Orchestrator Agent — Datenbankabfragen für den täglichen Orchestrierungs-Lauf.

Befehle:
  python3 orchestrator_agent.py agent-health-check
  python3 orchestrator_agent.py open-hypotheses
  python3 orchestrator_agent.py open-experiments
  python3 orchestrator_agent.py validation-summary
  python3 orchestrator_agent.py market-insights-today
  python3 orchestrator_agent.py bottleneck-analysis
  python3 orchestrator_agent.py log-activity '<json>'
"""

import sys
import json
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime, timedelta
import random
import string
import time

def get_connection():
    database_url = os.environ.get("DATABASE_URL", "")
    if not database_url:
        from dotenv import load_dotenv
        load_dotenv("/home/ubuntu/shared/.env")
        database_url = os.environ.get("DATABASE_URL", "")
    return psycopg2.connect(database_url)

def generate_cuid():
    timestamp = hex(int(time.time() * 1000))[2:]
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"c{timestamp}{random_part}"

def agent_health_check():
    """Prüft welche Agenten heute aktiv waren und Logs geschrieben haben."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    today = datetime.utcnow().date()

    # Erwartete Agenten und deren Soll-Zeitfenster
    expected_agents = [
        {"name": "MarketIntelligenceAgent", "aliases": ["MarketIntelligenceAgent", "Discovery-Agent"], "schedule": "04:00"},
        {"name": "HypothesisAgent", "aliases": ["HypothesisAgent"], "schedule": "06:00"},
        {"name": "PrototypeAgent", "aliases": ["PrototypeAgent"], "schedule": "08:00"},
        {"name": "GrowthAgent", "aliases": ["GrowthAgent", "Growth-Agent"], "schedule": "10:00"},
        {"name": "InterviewAgent", "aliases": ["InterviewAgent"], "schedule": "12:00"},
        {"name": "DeliveryAgent", "aliases": ["DeliveryAgent"], "schedule": "14:00"},
        {"name": "ValidationAgent", "aliases": ["ValidationAgent", "Validation-Agent"], "schedule": "20:00"},
    ]

    # Alle heutigen Logs abrufen
    cur.execute("""
        SELECT "agentName", action, status, details, "createdAt"
        FROM "AgentLog"
        WHERE "createdAt"::date = %s
        ORDER BY "createdAt" ASC
    """, (today,))
    todays_logs = cur.fetchall()

    # Auch gestrige Logs holen (falls Orchestrator kurz nach Mitternacht läuft)
    yesterday = today - timedelta(days=1)
    cur.execute("""
        SELECT "agentName", action, status, details, "createdAt"
        FROM "AgentLog"
        WHERE "createdAt"::date = %s
        ORDER BY "createdAt" ASC
    """, (yesterday,))
    yesterdays_logs = cur.fetchall()

    health_report = {
        "date": today.isoformat(),
        "total_logs_today": len(todays_logs),
        "total_logs_yesterday": len(yesterdays_logs),
        "agents": []
    }

    for agent in expected_agents:
        agent_logs = [l for l in todays_logs if l["agentName"] in agent["aliases"]]
        if not agent_logs:
            agent_logs = [l for l in yesterdays_logs if l["agentName"] in agent["aliases"]]
            source = "gestern"
        else:
            source = "heute"

        success_count = sum(1 for l in agent_logs if l["status"] == "SUCCESS")
        error_count = sum(1 for l in agent_logs if l["status"] != "SUCCESS")
        last_activity = max((l["createdAt"] for l in agent_logs), default=None)

        status = "AKTIV" if agent_logs and success_count > 0 else ("FEHLER" if error_count > 0 else "INAKTIV")

        health_report["agents"].append({
            "name": agent["name"],
            "schedule": agent["schedule"],
            "status": status,
            "log_count": len(agent_logs),
            "success_count": success_count,
            "error_count": error_count,
            "last_activity": last_activity.isoformat() if last_activity else None,
            "source": source,
            "actions": [l["action"] for l in agent_logs]
        })

    active = sum(1 for a in health_report["agents"] if a["status"] == "AKTIV")
    health_report["active_agents"] = active
    health_report["inactive_agents"] = len(expected_agents) - active
    health_report["system_health"] = "GUT" if active >= 5 else ("WARNUNG" if active >= 3 else "KRITISCH")

    cur.close()
    conn.close()
    return health_report

def open_hypotheses():
    """Liest alle nicht-abgeschlossenen Hypothesen mit Experiment-Statistiken."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT h.id, h.title, h.description, h."targetAudience",
               h."successCriteria", h.status, h.priority, h."createdAt",
               COUNT(e.id) as experiment_count,
               SUM(CASE WHEN e.status = 'ABGESCHLOSSEN' THEN 1 ELSE 0 END) as completed_experiments,
               SUM(CASE WHEN e.status = 'LAUFEND' THEN 1 ELSE 0 END) as running_experiments,
               SUM(CASE WHEN e.status = 'GEPLANT' THEN 1 ELSE 0 END) as planned_experiments,
               AVG(vr.score) as avg_validation_score
        FROM "Hypothesis" h
        LEFT JOIN "Experiment" e ON e."hypothesisId" = h.id
        LEFT JOIN "ValidationResult" vr ON vr."experimentId" = e.id
        WHERE h.status NOT IN ('VALIDIERT', 'VERWORFEN')
        GROUP BY h.id
        ORDER BY
            CASE h.priority WHEN 'HOCH' THEN 1 WHEN 'MITTEL' THEN 2 WHEN 'NIEDRIG' THEN 3 END,
            h."createdAt" ASC
    """)
    rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
        if r.get("avg_validation_score"):
            r["avg_validation_score"] = round(float(r["avg_validation_score"]), 1)
    cur.close()
    conn.close()
    return rows

def open_experiments():
    """Liest alle nicht-abgeschlossenen Experimente mit Hypothesen-Kontext."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description,
               e."startDate", e."endDate", e."createdAt",
               h.title as hypothesis_title, h.priority as hypothesis_priority,
               (SELECT COUNT(*) FROM "ValidationResult" vr WHERE vr."experimentId" = e.id) as validation_count
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status != 'ABGESCHLOSSEN'
        ORDER BY
            CASE e.status WHEN 'LAUFEND' THEN 1 WHEN 'GEPLANT' THEN 2 END,
            CASE h.priority WHEN 'HOCH' THEN 1 WHEN 'MITTEL' THEN 2 WHEN 'NIEDRIG' THEN 3 END
    """)
    rows = cur.fetchall()
    for r in rows:
        for key in ["startDate", "endDate", "createdAt"]:
            if r.get(key):
                r[key] = r[key].isoformat()
    cur.close()
    conn.close()
    return rows

def validation_summary():
    """Zusammenfassung aller Validierungsergebnisse mit Trends."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT vr.id, vr."experimentId", vr.metrics, vr.conclusion,
               vr.validated, vr.score, vr."createdAt",
               e.type as experiment_type, e.status as experiment_status,
               h.title as hypothesis_title, h.priority
        FROM "ValidationResult" vr
        JOIN "Experiment" e ON vr."experimentId" = e.id
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        ORDER BY vr."createdAt" DESC
    """)
    rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()

    total = len(rows)
    validated_count = sum(1 for r in rows if r["validated"])
    scores = [r["score"] for r in rows if r["score"] is not None]
    avg_score = round(sum(scores) / len(scores), 1) if scores else 0

    cur.close()
    conn.close()
    return {
        "total_validations": total,
        "validated_count": validated_count,
        "failed_count": total - validated_count,
        "average_score": avg_score,
        "scores": scores,
        "details": rows
    }

def market_insights_today():
    """Heute erstellte Market Insights."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    today = datetime.utcnow().date()
    cur.execute("""
        SELECT id, category, title, tags, "createdAt"
        FROM "MarketInsight"
        WHERE "createdAt"::date = %s
        ORDER BY "createdAt" DESC
    """, (today,))
    rows = cur.fetchall()
    if not rows:
        yesterday = today - timedelta(days=1)
        cur.execute("""
            SELECT id, category, title, tags, "createdAt"
            FROM "MarketInsight"
            WHERE "createdAt"::date = %s
            ORDER BY "createdAt" DESC
        """, (yesterday,))
        rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
    # Also total count
    cur.execute("SELECT COUNT(*) as total FROM \"MarketInsight\"")
    total = cur.fetchone()["total"]
    cur.close()
    conn.close()
    return {"insights_today": rows, "total_insights": total}

def bottleneck_analysis():
    """Identifiziert Engpässe im System."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    bottlenecks = []

    # 1. Zu viele offene Experimente
    cur.execute("SELECT COUNT(*) as c FROM \"Experiment\" WHERE status != 'ABGESCHLOSSEN'")
    open_exp = cur.fetchone()["c"]
    if open_exp > 5:
        bottlenecks.append({
            "type": "ÜBERLAST",
            "severity": "HOCH" if open_exp > 8 else "MITTEL",
            "description": f"{open_exp} offene Experimente — Risiko der Ressourcenüberlastung",
            "recommendation": "Priorisierung der laufenden Experimente, niedrig-priorisierte pausieren"
        })

    # 2. Hypothesen ohne Experimente
    cur.execute("""
        SELECT h.id, h.title, h.status, h.priority
        FROM "Hypothesis" h
        LEFT JOIN "Experiment" e ON e."hypothesisId" = h.id
        WHERE h.status IN ('ENTWURF', 'AKTIV')
        GROUP BY h.id
        HAVING COUNT(e.id) = 0
    """)
    orphan_hyps = cur.fetchall()
    if orphan_hyps:
        bottlenecks.append({
            "type": "BLOCKADE",
            "severity": "HOCH",
            "description": f"{len(orphan_hyps)} Hypothese(n) ohne zugeordnete Experimente",
            "affected": [{"id": h["id"], "title": h["title"]} for h in orphan_hyps],
            "recommendation": "Experiment-Designs erstellen und zuordnen"
        })

    # 3. Lange laufende Experimente ohne Ergebnis
    cur.execute("""
        SELECT e.id, e.type, e."startDate", h.title
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status = 'LAUFEND'
        AND e."startDate" < NOW() - INTERVAL '14 days'
    """)
    stale_exp = cur.fetchall()
    if stale_exp:
        bottlenecks.append({
            "type": "STAGNATION",
            "severity": "MITTEL",
            "description": f"{len(stale_exp)} Experiment(e) laufen seit über 14 Tagen ohne Abschluss",
            "affected": [{"id": e["id"], "type": e["type"]} for e in stale_exp],
            "recommendation": "Ergebnisse evaluieren oder Experiment abbrechen"
        })

    # 4. Niedrige Validierungsrate
    cur.execute("SELECT COUNT(*) as total FROM \"Experiment\" WHERE status = 'ABGESCHLOSSEN'")
    completed = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) as total FROM \"ValidationResult\"")
    validations = cur.fetchone()["total"]
    if completed > 0 and validations < completed:
        bottlenecks.append({
            "type": "LÜCKE",
            "severity": "MITTEL",
            "description": f"Nur {validations} Validierungen für {completed} abgeschlossene Experimente",
            "recommendation": "Fehlende Validierungen nachholen"
        })

    # 5. Zu viele GEPLANT-Experimente (nicht gestartet)
    cur.execute("SELECT COUNT(*) as c FROM \"Experiment\" WHERE status = 'GEPLANT'")
    planned = cur.fetchone()["c"]
    if planned > 4:
        bottlenecks.append({
            "type": "STAU",
            "severity": "MITTEL",
            "description": f"{planned} geplante Experimente warten auf Start",
            "recommendation": "Kapazitäten prüfen, Experimente nach Priorität starten"
        })

    # 6. Ungleichgewicht Market Insights
    cur.execute("""
        SELECT category, COUNT(*) as c
        FROM "MarketInsight"
        GROUP BY category
    """)
    categories = {r["category"]: r["c"] for r in cur.fetchall()}
    expected = ["TREND", "COMPETITOR", "TARGET_GROUP"]
    for cat in expected:
        if categories.get(cat, 0) == 0:
            bottlenecks.append({
                "type": "DATENLÜCKE",
                "severity": "NIEDRIG",
                "description": f"Keine Market Insights in Kategorie {cat}",
                "recommendation": f"Market Intelligence Agent sollte {cat}-Insights priorisieren"
            })

    cur.close()
    conn.close()
    return {
        "total_bottlenecks": len(bottlenecks),
        "critical_count": sum(1 for b in bottlenecks if b["severity"] == "HOCH"),
        "bottlenecks": bottlenecks
    }

def log_activity(data):
    """Loggt eine Orchestrator-Aktivität."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    log_id = generate_cuid()
    now = datetime.utcnow()
    cur.execute("""
        INSERT INTO "AgentLog" (id, "agentName", action, details, status, "createdAt")
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id, "agentName", action, status
    """, (
        log_id,
        data.get("agentName", "OrchestratorAgent"),
        data["action"],
        data.get("details", ""),
        data.get("status", "SUCCESS"),
        now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: orchestrator_agent.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "agent-health-check":
        print(json.dumps(agent_health_check(), ensure_ascii=False, indent=2, default=str))
    elif command == "open-hypotheses":
        print(json.dumps(open_hypotheses(), ensure_ascii=False, indent=2, default=str))
    elif command == "open-experiments":
        print(json.dumps(open_experiments(), ensure_ascii=False, indent=2, default=str))
    elif command == "validation-summary":
        print(json.dumps(validation_summary(), ensure_ascii=False, indent=2, default=str))
    elif command == "market-insights-today":
        print(json.dumps(market_insights_today(), ensure_ascii=False, indent=2, default=str))
    elif command == "bottleneck-analysis":
        print(json.dumps(bottleneck_analysis(), ensure_ascii=False, indent=2, default=str))
    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        print(json.dumps(dict(log_activity(data)), ensure_ascii=False, default=str))
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
