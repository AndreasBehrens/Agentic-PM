#!/usr/bin/env python3
"""
Experimentation & Hypothesis Agent
Liest Market Insights, generiert Hypothesen-Vorschläge als JSON,
und schreibt neue Hypothesen + Experimente in die Datenbank.

Verwendung:
  1. python3 hypothesis_agent.py read-insights   -> gibt Market Insights als JSON aus
  2. python3 hypothesis_agent.py read-hypotheses  -> gibt existierende Hypothesen als JSON aus
  3. python3 hypothesis_agent.py create-hypothesis '{"title":"...","description":"...","targetAudience":"...","successCriteria":"...","priority":"HOCH"}'
  4. python3 hypothesis_agent.py create-experiment '{"hypothesisId":"...","type":"...","description":"..."}'
  5. python3 hypothesis_agent.py log-activity '{"agentName":"...","action":"...","details":"...","status":"SUCCESS"}'
"""

import sys
import json
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

# Zentrale, kuratierte Liste aller gueltigen Experiment-Typen (Single Source of Truth).
# Muss mit nextjs_space/lib/experiment-types.ts synchron gehalten werden.
EXPERIMENT_TYPES = [
    "Smoke Test",
    "Landing Page Test",
    "A/B-Test",
    "Content Validation",
    "Survey",
    "MVP Recruiting",
    "Nutzerinterview",
    "Feature-Flag",
    # Neue Typen (Variante A: nur sichtbar, Standard-Gewichtung)
    "Fake-Door-Test",
    "Preistest",
    "Concierge-MVP",
    "Wizard-of-Oz",
]

# Bekannte Schreibvarianten auf den kanonischen Wert abbilden.
_TYPE_ALIASES = {
    "smoke-test": "Smoke Test",
    "smoke test": "Smoke Test",
    "a/b test": "A/B-Test",
    "a/b-test": "A/B-Test",
    "ab-test": "A/B-Test",
    "fake door test": "Fake-Door-Test",
    "fake-door": "Fake-Door-Test",
    "concierge mvp": "Concierge-MVP",
    "wizard of oz": "Wizard-of-Oz",
    "preis-test": "Preistest",
}


def normalize_experiment_type(value):
    """Vereinheitlicht den Experiment-Typ auf einen kanonischen Wert."""
    if not value:
        return value
    raw = str(value).strip()
    # Exakter Treffer
    for t in EXPERIMENT_TYPES:
        if raw == t:
            return t
    # Alias / Case-insensitiver Treffer
    key = raw.lower()
    if key in _TYPE_ALIASES:
        return _TYPE_ALIASES[key]
    for t in EXPERIMENT_TYPES:
        if key == t.lower():
            return t
    # Unbekannt -> unveraendert lassen (Freitext weiterhin erlaubt)
    return raw


def get_connection():
    database_url = os.environ.get("DATABASE_URL", "")
    if not database_url:
        from dotenv import load_dotenv
        load_dotenv("/home/ubuntu/shared/.env")
        database_url = os.environ.get("DATABASE_URL", "")
    return psycopg2.connect(database_url)

def generate_cuid():
    """Simple cuid-like ID generator"""
    import random, string, time
    timestamp = hex(int(time.time() * 1000))[2:]
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"c{timestamp}{random_part}"

def read_insights():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT id, category, title, content, sources, tags, "createdAt"
        FROM "MarketInsight"
        ORDER BY "createdAt" DESC
    """)
    rows = cur.fetchall()
    for r in rows:
        r["createdAt"] = r["createdAt"].isoformat() if r["createdAt"] else None
        if isinstance(r.get("sources"), str):
            try:
                r["sources"] = json.loads(r["sources"])
            except:
                pass
    cur.close()
    conn.close()
    return rows

def read_hypotheses():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT h.id, h.title, h.description, h."targetAudience", h."successCriteria",
               h.status, h.priority, h."createdAt"
        FROM "Hypothesis" h
        ORDER BY h."createdAt" DESC
    """)
    rows = cur.fetchall()
    for r in rows:
        r["createdAt"] = r["createdAt"].isoformat() if r["createdAt"] else None
    cur.close()
    conn.close()
    return rows

def create_hypothesis(data):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    hyp_id = generate_cuid()
    now = datetime.utcnow()
    cur.execute("""
        INSERT INTO "Hypothesis" (id, title, description, "targetAudience", "successCriteria", status, priority, "createdAt", "updatedAt")
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id, title, status, priority
    """, (
        hyp_id,
        data["title"],
        data["description"],
        data.get("targetAudience", ""),
        data.get("successCriteria", ""),
        "ENTWURF",
        data.get("priority", "MITTEL"),
        now, now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def create_experiment(data):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    exp_id = generate_cuid()
    now = datetime.utcnow()
    cur.execute("""
        INSERT INTO "Experiment" (id, "hypothesisId", type, status, description, "createdAt", "updatedAt")
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id, "hypothesisId", type, status
    """, (
        exp_id,
        data["hypothesisId"],
        normalize_experiment_type(data["type"]),
        "GEPLANT",
        data.get("description", ""),
        now, now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def log_activity(data):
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
        data.get("agentName", "HypothesisAgent"),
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
        print("Usage: hypothesis_agent.py <command> [json_data]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "read-insights":
        result = read_insights()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    elif command == "read-hypotheses":
        result = read_hypotheses()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    elif command == "create-hypothesis":
        data = json.loads(sys.argv[2])
        result = create_hypothesis(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    elif command == "create-experiment":
        data = json.loads(sys.argv[2])
        result = create_experiment(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
