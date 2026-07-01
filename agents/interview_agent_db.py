#!/usr/bin/env python3
"""
Interview & Insight Agent — Datenbankoperationen
Liest Validierungsergebnisse, Experimente, Hypothesen und MarketInsights,
erstellt neue ZIELGRUPPE-Insights und AgentLog-Einträge.

Kommandos:
  python3 interview_agent_db.py read-all-data
  python3 interview_agent_db.py read-existing-insight-titles
  python3 interview_agent_db.py create-insight '<json>'
  python3 interview_agent_db.py log-activity '<json>'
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
        from dotenv import load_dotenv
        load_dotenv("/home/ubuntu/shared/.env")
        database_url = os.environ.get("DATABASE_URL", "")
    return psycopg2.connect(database_url)


def generate_cuid():
    timestamp = hex(int(time.time() * 1000))[2:]
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"c{timestamp}{random_part}"


def read_all_data():
    """Liest alle relevanten Daten für die qualitative Analyse:
    - Alle Hypothesen mit Status und Priorität
    - Alle Experimente mit Results
    - Alle ValidationResults mit Metriken und Conclusions
    - Alle bestehenden MarketInsights (für Deduplizierung und Kontext)
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    # Hypothesen
    cur.execute("""
        SELECT id, title, description, "targetAudience", "successCriteria",
               status, priority, "createdAt"
        FROM "Hypothesis"
        ORDER BY "createdAt" DESC
    """)
    hypotheses = cur.fetchall()

    # Experimente mit Hypothesen-Titel
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description,
               e.results, e."startDate", e."endDate", e."createdAt",
               h.title as hypothesis_title, h.priority as hypothesis_priority,
               h."targetAudience" as hypothesis_target_audience
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        ORDER BY e."createdAt" DESC
    """)
    experiments = cur.fetchall()

    # ValidationResults mit Experiment-Kontext
    cur.execute("""
        SELECT vr.id, vr."experimentId", vr.metrics, vr.conclusion,
               vr.validated, vr.score, vr."createdAt",
               e.type as experiment_type, e.status as experiment_status,
               h.title as hypothesis_title, h."targetAudience" as target_audience
        FROM "ValidationResult" vr
        JOIN "Experiment" e ON vr."experimentId" = e.id
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        ORDER BY vr."createdAt" DESC
    """)
    validation_results = cur.fetchall()

    # Bestehende MarketInsights
    cur.execute("""
        SELECT id, category, title, content, sources, tags, "createdAt"
        FROM "MarketInsight"
        ORDER BY "createdAt" DESC
    """)
    market_insights = cur.fetchall()

    cur.close()
    conn.close()

    def serialize(rows):
        result = []
        for r in rows:
            row = dict(r)
            for key, val in row.items():
                if isinstance(val, datetime):
                    row[key] = val.isoformat()
            result.append(row)
        return result

    return {
        "hypotheses": serialize(hypotheses),
        "experiments": serialize(experiments),
        "validation_results": serialize(validation_results),
        "market_insights": serialize(market_insights)
    }


def read_existing_insight_titles():
    """Gibt alle existierenden MarketInsight-Titel zurück (für Deduplizierung)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('SELECT title FROM "MarketInsight"')
    titles = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return titles


def create_insight(data):
    """Erstellt einen neuen MarketInsight-Eintrag.
    Erwartete Felder: category, title, content, sources (Array von {url, name}), tags (Array von Strings)
    """
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    insight_id = generate_cuid()
    now = datetime.utcnow()

    sources_json = data.get("sources", [])
    if isinstance(sources_json, list):
        sources_json = json.dumps(sources_json)

    tags = data.get("tags", [])
    if isinstance(tags, str):
        tags = json.loads(tags)

    cur.execute("""
        INSERT INTO "MarketInsight" (id, category, title, content, sources, tags, "createdAt", "updatedAt")
        VALUES (%s, %s, %s, %s, %s::jsonb, %s, %s, %s)
        RETURNING id, category, title
    """, (
        insight_id,
        data.get("category", "ZIELGRUPPE"),
        data["title"],
        data["content"],
        sources_json,
        tags,
        now,
        now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def log_activity(data):
    """Loggt eine InterviewAgent-Aktivität in AgentLog."""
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
        data.get("agentName", "InterviewAgent"),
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
        print("Usage: interview_agent_db.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "read-all-data":
        result = read_all_data()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "read-existing-insight-titles":
        titles = read_existing_insight_titles()
        print(json.dumps(titles, ensure_ascii=False))

    elif command == "create-insight":
        data = json.loads(sys.argv[2])
        result = create_insight(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))

    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))

    else:
        print(f"Unbekanntes Kommando: {command}")
        sys.exit(1)
