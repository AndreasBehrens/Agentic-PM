#!/usr/bin/env python3
"""
Growth & Acquisition Agent — Datenbankoperationen
Liest validierte Hypothesen, aktive Experimente und speichert Strategien als AgentLog.

Verwendung:
  python3 growth_agent.py read-validated-hypotheses
  python3 growth_agent.py read-active-experiments
  python3 growth_agent.py read-recent-market-insights
  python3 growth_agent.py log-strategy '<json>'
  python3 growth_agent.py log-activity '<json>'
  python3 growth_agent.py read-previous-strategies
"""

import sys
import json
import os
import random
import string
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime, timedelta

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

def read_validated_hypotheses():
    """Liest alle Hypothesen mit Status VALIDIERT oder AKTIV inkl. Experimenten."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT h.id, h.title, h.description, h."targetAudience", h."successCriteria",
               h.status, h.priority,
               (SELECT json_agg(json_build_object(
                   'id', e.id, 'type', e.type, 'status', e.status,
                   'results', e.results, 'description', e.description
               )) FROM "Experiment" e WHERE e."hypothesisId" = h.id) as experiments
        FROM "Hypothesis" h
        WHERE h.status IN ('VALIDIERT', 'AKTIV')
        ORDER BY 
            CASE h.priority WHEN 'HOCH' THEN 1 WHEN 'MITTEL' THEN 2 ELSE 3 END,
            h."createdAt" DESC
    """)
    rows = cur.fetchall()
    for r in rows:
        for key in ["createdAt", "updatedAt"]:
            if r.get(key):
                r[key] = r[key].isoformat()
    cur.close()
    conn.close()
    return rows

def read_active_experiments():
    """Liest alle abgeschlossenen Experimente mit positiven Ergebnissen."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.results, e.description,
               h.title as hypothesis_title, h."targetAudience", h.priority
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status = 'ABGESCHLOSSEN' AND e.results IS NOT NULL
        ORDER BY e."createdAt" DESC
        LIMIT 20
    """)
    rows = cur.fetchall()
    for r in rows:
        for key in ["startDate", "endDate", "createdAt"]:
            if r.get(key):
                r[key] = r[key].isoformat()
    cur.close()
    conn.close()
    return rows

def read_recent_market_insights():
    """Liest die neuesten Market Insights der letzten 7 Tage (falls Tabelle existiert)."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cur.execute("""
            SELECT id, category, title, content, sources, tags, confidence, "createdAt"
            FROM "MarketInsight"
            WHERE "createdAt" >= NOW() - INTERVAL '7 days'
            ORDER BY confidence DESC, "createdAt" DESC
            LIMIT 10
        """)
        rows = cur.fetchall()
        for r in rows:
            if r.get("createdAt"):
                r["createdAt"] = r["createdAt"].isoformat()
        cur.close()
        conn.close()
        return rows
    except Exception:
        conn.rollback()
        cur.close()
        conn.close()
        return []

def read_previous_strategies():
    """Liest vorherige GrowthAgent-Strategien der letzten 14 Tage zur Deduplizierung."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT id, action, details, "createdAt"
        FROM "AgentLog"
        WHERE "agentName" = 'GrowthAgent'
        AND action LIKE 'STRATEGY_%'
        AND "createdAt" >= NOW() - INTERVAL '14 days'
        ORDER BY "createdAt" DESC
    """)
    rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
    cur.close()
    conn.close()
    return rows

def log_strategy(data):
    """Loggt eine Marketing-Strategie als AgentLog-Eintrag mit strukturierten Details."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    log_id = generate_cuid()
    now = datetime.utcnow()
    
    # Details als JSON-String speichern
    details_str = data.get("details", "")
    if isinstance(details_str, dict):
        details_str = json.dumps(details_str, ensure_ascii=False)
    
    action = data.get("action", "STRATEGY_GENERAL")
    
    cur.execute("""
        INSERT INTO "AgentLog" (id, "agentName", action, details, status, "createdAt")
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id, "agentName", action, status
    """, (
        log_id,
        "GrowthAgent",
        action,
        details_str,
        data.get("status", "SUCCESS"),
        now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def log_activity(data):
    """Loggt eine allgemeine Agent-Aktivität."""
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
        data.get("agentName", "GrowthAgent"),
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
        print("Usage: growth_agent.py <command> [args...]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "read-validated-hypotheses":
        result = read_validated_hypotheses()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "read-active-experiments":
        result = read_active_experiments()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "read-recent-market-insights":
        result = read_recent_market_insights()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "read-previous-strategies":
        result = read_previous_strategies()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "log-strategy":
        data = json.loads(sys.argv[2])
        result = log_strategy(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
