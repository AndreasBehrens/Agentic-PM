#!/usr/bin/env python3
"""
Product Delivery Agent — Datenbankoperationen
Liest validierte Hypothesen, erstellt Delivery-Artefakte, loggt Aktivitäten.

Kommandos:
  python3 delivery_agent.py read-validated-hypotheses
  python3 delivery_agent.py check-already-delivered
  python3 delivery_agent.py log-delivery '<json>'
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


def read_validated_hypotheses():
    """Liest alle validierten Hypothesen mit Experimenten, Scores und ValidationResults."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT 
            h.id, h.title, h.description, h."targetAudience", 
            h."successCriteria", h.status, h.priority, h."createdAt",
            (
                SELECT json_agg(json_build_object(
                    'id', e.id,
                    'type', e.type,
                    'status', e.status,
                    'results', e.results,
                    'description', e.description
                ) ORDER BY e."createdAt")
                FROM "Experiment" e WHERE e."hypothesisId" = h.id
            ) as experiments,
            (
                SELECT AVG(vr.score)
                FROM "ValidationResult" vr
                JOIN "Experiment" e ON vr."experimentId" = e.id
                WHERE e."hypothesisId" = h.id
            ) as avg_validation_score,
            (
                SELECT json_agg(json_build_object(
                    'experimentId', vr."experimentId",
                    'score', vr.score,
                    'validated', vr.validated,
                    'conclusion', vr.conclusion,
                    'metrics', vr.metrics
                ) ORDER BY vr."createdAt" DESC)
                FROM "ValidationResult" vr
                JOIN "Experiment" e ON vr."experimentId" = e.id
                WHERE e."hypothesisId" = h.id
            ) as validation_results
        FROM "Hypothesis" h
        WHERE h.status = 'VALIDIERT'
        ORDER BY 
            CASE h.priority 
                WHEN 'HOCH' THEN 1 
                WHEN 'MITTEL' THEN 2 
                WHEN 'NIEDRIG' THEN 3 
            END,
            avg_validation_score DESC NULLS LAST
    """)
    rows = cur.fetchall()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
        if r.get("avg_validation_score") is not None:
            r["avg_validation_score"] = round(float(r["avg_validation_score"]), 1)
    cur.close()
    conn.close()
    return rows


def check_already_delivered():
    """Prüft welche Hypothesen bereits ein Delivery-Artefakt haben (via AgentLog)."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT DISTINCT details::text as details, action, "createdAt"
        FROM "AgentLog"
        WHERE "agentName" = 'DeliveryAgent'
        AND action IN ('PRODUCT_SPEC', 'DELIVERY_ROADMAP', 'CONSULTING_PACKAGE', 'GTM_PLAN', 'FULL_DELIVERY')
        ORDER BY "createdAt" DESC
    """)
    rows = cur.fetchall()
    delivered_hyp_ids = set()
    for r in rows:
        if r.get("createdAt"):
            r["createdAt"] = r["createdAt"].isoformat()
        # Extract hypothesisId from details JSON
        try:
            details = json.loads(r.get("details", "{}"))
            if "hypothesisId" in details:
                delivered_hyp_ids.add(details["hypothesisId"])
        except (json.JSONDecodeError, TypeError):
            pass
    cur.close()
    conn.close()
    return {
        "delivered_hypothesis_ids": list(delivered_hyp_ids),
        "delivery_logs": rows
    }


def log_delivery(data):
    """Loggt eine Delivery-Aktivität mit strukturiertem JSON in details."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    log_id = generate_cuid()
    now = datetime.utcnow()
    
    details = data.get("details", "")
    if isinstance(details, dict):
        details = json.dumps(details, ensure_ascii=False)
    
    cur.execute("""
        INSERT INTO "AgentLog" (id, "agentName", action, details, status, "createdAt")
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id, "agentName", action, status
    """, (
        log_id,
        "DeliveryAgent",
        data["action"],
        details,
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
        print("Usage: delivery_agent.py <command> [args...]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "read-validated-hypotheses":
        result = read_validated_hypotheses()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "check-already-delivered":
        result = check_already_delivered()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))

    elif command == "log-delivery":
        data = json.loads(sys.argv[2])
        result = log_delivery(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))

    else:
        print(f"Unbekannter Befehl: {command}")
        sys.exit(1)
