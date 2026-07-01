#!/usr/bin/env python3
"""
Progression Agent – Datenbankoperationen
Automatisiert Statusübergänge:
  1. ENTWURF → AKTIV (wenn Qualitätskriterien erfüllt)
  2. GEPLANT → LAUFEND (wenn Hypothese AKTIV und Assets vorhanden)

Verwendung:
  python3 progression_agent.py read-qualifying-drafts
  python3 progression_agent.py activate-hypothesis '<hypothesis_id>'
  python3 progression_agent.py read-ready-experiments
  python3 progression_agent.py start-experiment '<experiment_id>'
  python3 progression_agent.py log-activity '<json>'
  python3 progression_agent.py read-existing-logs 'ProgressionAgent'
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


def read_qualifying_drafts():
    """
    Liest alle ENTWURF-Hypothesen und prüft Qualitätskriterien:
    - Mindestens 2 zugeordnete Experimente
    - targetAudience ausgefüllt (nicht leer)
    - successCriteria ausgefüllt (nicht leer)
    - Priorität >= MITTEL (HOCH oder MITTEL)
    
    Gibt alle qualifizierten Hypothesen zurück mit Metadaten.
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT h.id, h.title, h.description, h."targetAudience", h."successCriteria",
               h.status, h.priority, h."createdAt",
               COUNT(e.id) as experiment_count,
               ARRAY_AGG(e.type) FILTER (WHERE e.id IS NOT NULL) as experiment_types
        FROM "Hypothesis" h
        LEFT JOIN "Experiment" e ON e."hypothesisId" = h.id
        WHERE h.status = 'ENTWURF'
        GROUP BY h.id
        ORDER BY 
            CASE h.priority WHEN 'HOCH' THEN 1 WHEN 'MITTEL' THEN 2 WHEN 'NIEDRIG' THEN 3 END,
            h."createdAt" ASC
    """)
    rows = cur.fetchall()
    
    qualifying = []
    not_qualifying = []
    
    for row in rows:
        reasons = []
        is_qualifying = True
        
        # Kriterium 1: Mindestens 2 Experimente
        if row['experiment_count'] < 2:
            is_qualifying = False
            reasons.append(f"Nur {row['experiment_count']} Experiment(e), min. 2 erforderlich")
        
        # Kriterium 2: Zielgruppe ausgefüllt
        if not row['targetAudience'] or row['targetAudience'].strip() == '':
            is_qualifying = False
            reasons.append("Zielgruppe (targetAudience) nicht ausgefüllt")
        
        # Kriterium 3: Erfolgskriterien ausgefüllt
        if not row['successCriteria'] or row['successCriteria'].strip() == '':
            is_qualifying = False
            reasons.append("Erfolgskriterien (successCriteria) nicht ausgefüllt")
        
        # Kriterium 4: Priorität HOCH oder MITTEL
        if row['priority'] not in ('HOCH', 'MITTEL'):
            is_qualifying = False
            reasons.append(f"Priorität {row['priority']} zu niedrig (min. MITTEL)")
        
        entry = {
            'id': row['id'],
            'title': row['title'],
            'priority': row['priority'],
            'experiment_count': row['experiment_count'],
            'experiment_types': row['experiment_types'] or [],
            'has_target_audience': bool(row['targetAudience'] and row['targetAudience'].strip()),
            'has_success_criteria': bool(row['successCriteria'] and row['successCriteria'].strip()),
            'qualifying': is_qualifying,
            'reasons': reasons if not is_qualifying else ['Alle Kriterien erfüllt']
        }
        
        if is_qualifying:
            qualifying.append(entry)
        else:
            not_qualifying.append(entry)
    
    cur.close()
    conn.close()
    
    return {
        'qualifying': qualifying,
        'not_qualifying': not_qualifying,
        'summary': {
            'total_drafts': len(rows),
            'qualifying_count': len(qualifying),
            'not_qualifying_count': len(not_qualifying)
        }
    }


def activate_hypothesis(hypothesis_id):
    """Setzt eine Hypothese von ENTWURF auf AKTIV."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    now = datetime.utcnow()
    cur.execute("""
        UPDATE "Hypothesis"
        SET status = 'AKTIV', "updatedAt" = %s
        WHERE id = %s AND status = 'ENTWURF'
        RETURNING id, title, status, priority
    """, (now, hypothesis_id))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def read_ready_experiments():
    """
    Liest alle GEPLANT-Experimente, deren Hypothese AKTIV ist
    und die bereits prototype_assets im results-Feld haben.
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description, e.results,
               h.title as hypothesis_title, h.status as hypothesis_status, h.priority
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status = 'GEPLANT'
          AND h.status = 'AKTIV'
        ORDER BY 
            CASE h.priority WHEN 'HOCH' THEN 1 WHEN 'MITTEL' THEN 2 WHEN 'NIEDRIG' THEN 3 END,
            e."createdAt" ASC
    """)
    rows = cur.fetchall()
    
    ready = []
    not_ready = []
    
    for row in rows:
        results = row.get('results') or {}
        if isinstance(results, str):
            try:
                results = json.loads(results)
            except:
                results = {}
        
        has_assets = bool(results.get('prototype_assets'))
        
        entry = {
            'id': row['id'],
            'hypothesisId': row['hypothesisId'],
            'type': row['type'],
            'hypothesis_title': row['hypothesis_title'],
            'hypothesis_status': row['hypothesis_status'],
            'priority': row['priority'],
            'has_prototype_assets': has_assets,
            'ready': has_assets
        }
        
        if has_assets:
            ready.append(entry)
        else:
            not_ready.append(entry)
    
    cur.close()
    conn.close()
    
    return {
        'ready': ready,
        'not_ready': not_ready,
        'summary': {
            'total_planned_active': len(rows),
            'ready_count': len(ready),
            'not_ready_count': len(not_ready)
        }
    }


def start_experiment(experiment_id):
    """Setzt ein Experiment von GEPLANT auf LAUFEND und setzt startDate."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    now = datetime.utcnow()
    cur.execute("""
        UPDATE "Experiment"
        SET status = 'LAUFEND', "startDate" = %s, "updatedAt" = %s
        WHERE id = %s AND status = 'GEPLANT'
        RETURNING id, type, status, "startDate"
    """, (now, now, experiment_id))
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
        data.get("agentName", "ProgressionAgent"),
        data["action"],
        json.dumps(data.get("details", ""), ensure_ascii=False) if isinstance(data.get("details"), dict) else data.get("details", ""),
        data.get("status", "SUCCESS"),
        now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def read_existing_logs(agent_name):
    """Liest die letzten 20 Log-Einträge eines Agents."""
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
        print("Usage: progression_agent.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "read-qualifying-drafts":
        result = read_qualifying_drafts()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "activate-hypothesis":
        result = activate_hypothesis(sys.argv[2])
        print(json.dumps(dict(result) if result else {"error": "Not found or not ENTWURF"}, ensure_ascii=False, default=str))

    elif command == "read-ready-experiments":
        result = read_ready_experiments()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "start-experiment":
        result = start_experiment(sys.argv[2])
        print(json.dumps(dict(result) if result else {"error": "Not found or not GEPLANT"}, ensure_ascii=False, default=str))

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
