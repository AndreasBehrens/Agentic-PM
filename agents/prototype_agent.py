#!/usr/bin/env python3
"""
Prototype & Asset Agent — Datenbankoperationen
Liest aktive Hypothesen und geplante/laufende Experimente, aktualisiert Experiment-Results mit Asset-Referenzen.

Verwendung:
  python3 prototype_agent.py read-active-hypotheses
  python3 prototype_agent.py read-experiments-for-hypotheses '<json_array_of_hyp_ids>'
  python3 prototype_agent.py read-pending-experiments
  python3 prototype_agent.py update-experiment-results '<experiment_id>' '<json_results>'
  python3 prototype_agent.py log-activity '<json>'
  python3 prototype_agent.py read-existing-logs '<agent_name>'
"""

import sys
import json
import os
import random
import string
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime


def get_connection():
    database_url = os.environ.get("DATABASE_URL", "")
    if not database_url:
        try:
            from dotenv import load_dotenv
            load_dotenv("/home/ubuntu/shared/.env")
        except ImportError:
            pass
        database_url = os.environ.get("DATABASE_URL", "")
    return psycopg2.connect(database_url)


def generate_cuid():
    timestamp = hex(int(time.time() * 1000))[2:]
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"c{timestamp}{random_part}"


def read_active_hypotheses():
    """Liest alle Hypothesen mit Status AKTIV inkl. Zielgruppe und Erfolgskriterien."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT id, title, description, "targetAudience", "successCriteria", status, priority
        FROM "Hypothesis"
        WHERE status = 'AKTIV'
        ORDER BY priority DESC, "createdAt" ASC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def read_experiments_for_hypotheses(hypothesis_ids):
    """Liest alle Experimente für gegebene Hypothesen-IDs."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description, e.results,
               h.title as hypothesis_title, h."targetAudience", h."successCriteria", h.priority
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e."hypothesisId" = ANY(%s)
        ORDER BY e."createdAt" ASC
    """, (hypothesis_ids,))
    rows = cur.fetchall()
    for r in rows:
        if isinstance(r.get("results"), str):
            try:
                r["results"] = json.loads(r["results"])
            except:
                pass
    cur.close()
    conn.close()
    return rows


def read_pending_experiments():
    """Liest alle Experimente mit Status GEPLANT oder LAUFEND inkl. Hypothesen-Daten."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description, e.results,
               h.title as hypothesis_title, h."targetAudience", h."successCriteria",
               h.priority, h.status as hypothesis_status
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status IN ('GEPLANT', 'LAUFEND')
        ORDER BY h.priority DESC, e."createdAt" ASC
    """)
    rows = cur.fetchall()
    for r in rows:
        if isinstance(r.get("results"), str):
            try:
                r["results"] = json.loads(r["results"])
            except:
                pass
    cur.close()
    conn.close()
    return rows


def update_experiment_results(experiment_id, results_data):
    """Aktualisiert das results-Feld eines Experiments (merge mit existierenden Daten)."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    # Erst bestehende results lesen
    cur.execute('SELECT results FROM "Experiment" WHERE id = %s', (experiment_id,))
    row = cur.fetchone()
    existing = row.get("results") or {} if row else {}
    if isinstance(existing, str):
        try:
            existing = json.loads(existing)
        except:
            existing = {}
    # Merge: neue Daten überschreiben existierende Schlüssel
    merged = {**existing, **results_data}
    merged_json = json.dumps(merged, ensure_ascii=False)
    now = datetime.utcnow()
    cur.execute("""
        UPDATE "Experiment"
        SET results = %s::jsonb, "updatedAt" = %s
        WHERE id = %s
        RETURNING id, status, results
    """, (merged_json, now, experiment_id))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def log_activity(data):
    """Loggt eine Agent-Aktivität."""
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
        data.get("agentName", "PrototypeAgent"),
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


def read_existing_logs(agent_name):
    """Liest die letzten 20 Log-Einträge eines Agents zur Deduplizierung."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT id, action, details, status, "createdAt"
        FROM "AgentLog"
        WHERE "agentName" = %s
        ORDER BY "createdAt" DESC
        LIMIT 20
    """, (agent_name,))
    rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
    cur.close()
    conn.close()
    return rows


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: prototype_agent.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "read-active-hypotheses":
        result = read_active_hypotheses()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "read-experiments-for-hypotheses":
        ids = json.loads(sys.argv[2])
        result = read_experiments_for_hypotheses(ids)
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "read-pending-experiments":
        result = read_pending_experiments()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "update-experiment-results":
        data = json.loads(sys.argv[3])
        result = update_experiment_results(sys.argv[2], data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))

    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))

    elif command == "read-existing-logs":
        result = read_existing_logs(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
