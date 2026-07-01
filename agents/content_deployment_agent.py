#!/usr/bin/env python3
"""
Content Deployment Agent – Datenbankoperationen
Sammelt fertige Marketing-Assets (Werbetexte, E-Mails, LinkedIn-Posts) aus Experimenten
und versendet sie per E-Mail an das Team.

Verwendung:
  python3 content_deployment_agent.py read-ready-content
  python3 content_deployment_agent.py mark-content-sent '<experiment_id>'
  python3 content_deployment_agent.py log-activity '<json>'
  python3 content_deployment_agent.py read-existing-logs 'ContentDeploymentAgent'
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


def read_ready_content():
    """
    Liest alle Experimente mit fertigen Marketing-Assets (marketing_copy im results-Feld),
    die noch nicht als versendet markiert wurden (content_deployed != true).
    Gibt die Assets strukturiert zurück, gruppiert nach Hypothese.
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.results,
               h.title as hypothesis_title, h.status as hypothesis_status,
               h.priority, h."targetAudience"
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.results IS NOT NULL
          AND e.results::text != '{}'
        ORDER BY h.priority DESC, e."createdAt" ASC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    ready_content = []
    
    for row in rows:
        results = row.get('results') or {}
        if isinstance(results, str):
            try:
                results = json.loads(results)
            except:
                continue
        
        prototype_assets = results.get('prototype_assets', {})
        marketing_copy = prototype_assets.get('marketing_copy', {})
        landing_page = prototype_assets.get('landing_page_konzept', {})
        
        # Prüfe ob marketing_copy vorhanden ist
        if not marketing_copy:
            continue
        
        # Prüfe ob schon versendet
        if results.get('content_deployed'):
            continue
        
        entry = {
            'experiment_id': row['id'],
            'hypothesis_id': row['hypothesisId'],
            'hypothesis_title': row['hypothesis_title'],
            'hypothesis_status': row['hypothesis_status'],
            'experiment_type': row['type'],
            'experiment_status': row['status'],
            'priority': row['priority'],
            'target_audience': row['targetAudience'],
            'werbetext': marketing_copy.get('werbetext', ''),
            'email_vorlage': marketing_copy.get('email_vorlage', {}),
            'linkedin_posts': marketing_copy.get('linkedin_posts', []),
            'landing_page_konzept': landing_page if landing_page else None
        }
        ready_content.append(entry)
    
    # Gruppierung nach Hypothese
    by_hypothesis = {}
    for item in ready_content:
        hyp_id = item['hypothesis_id']
        if hyp_id not in by_hypothesis:
            by_hypothesis[hyp_id] = {
                'hypothesis_title': item['hypothesis_title'],
                'hypothesis_status': item['hypothesis_status'],
                'priority': item['priority'],
                'target_audience': item['target_audience'],
                'experiments': []
            }
        by_hypothesis[hyp_id]['experiments'].append(item)
    
    return {
        'total_ready': len(ready_content),
        'hypotheses_count': len(by_hypothesis),
        'by_hypothesis': by_hypothesis
    }


def mark_content_sent(experiment_id):
    """
    Markiert ein Experiment als versendet, indem content_deployed=true
    in das results-Feld gemergt wird.
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    # Erst bestehende results lesen
    cur.execute('SELECT results FROM "Experiment" WHERE id = %s', (experiment_id,))
    row = cur.fetchone()
    existing = row.get('results') or {} if row else {}
    if isinstance(existing, str):
        try:
            existing = json.loads(existing)
        except:
            existing = {}
    
    existing['content_deployed'] = True
    existing['content_deployed_at'] = datetime.utcnow().isoformat() + 'Z'
    merged_json = json.dumps(existing, ensure_ascii=False)
    now = datetime.utcnow()
    
    cur.execute("""
        UPDATE "Experiment"
        SET results = %s::jsonb, "updatedAt" = %s
        WHERE id = %s
        RETURNING id, type, status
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
        data.get("agentName", "ContentDeploymentAgent"),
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
        print("Usage: content_deployment_agent.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "read-ready-content":
        result = read_ready_content()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "mark-content-sent":
        result = mark_content_sent(sys.argv[2])
        print(json.dumps(dict(result) if result else {"error": "Not found"}, ensure_ascii=False, default=str))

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
