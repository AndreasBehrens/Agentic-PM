#!/usr/bin/env python3
"""
Tägliche Email-Zusammenfassung: Sammelt alle Agenten-Aktivitäten der letzten 24h
aus der PostgreSQL-Datenbank und gibt die Daten als JSON aus.

Befehle:
  python3 daily_email_summary.py collect-data     -> JSON mit allen Tagesinformationen
  python3 daily_email_summary.py send-email '<json>'  -> Sendet HTML-Email via Abacus API
"""

import sys
import json
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime, timedelta
import urllib.request
import urllib.error


def load_env():
    """Load env vars from the NextJS app .env file."""
    env_path = "/home/ubuntu/agentic_product_management/nextjs_space/.env"
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    if key and value:
                        os.environ.setdefault(key, value)
    # Also load shared .env for DATABASE_URL fallback
    shared_env = "/home/ubuntu/shared/.env"
    if os.path.exists(shared_env):
        with open(shared_env, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    if key and value:
                        os.environ.setdefault(key, value)


def get_connection():
    load_env()
    database_url = os.environ.get("DATABASE_URL", "")
    if not database_url:
        raise ValueError("DATABASE_URL not found in environment")
    return psycopg2.connect(database_url)


def collect_data():
    """Collect all daily summary data from the database."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    result = {}

    # 1. KPI counts
    kpi_queries = {
        "total_hypotheses": 'SELECT COUNT(*) as cnt FROM "Hypothesis"',
        "active_hypotheses": "SELECT COUNT(*) as cnt FROM \"Hypothesis\" WHERE status = 'AKTIV'",
        "draft_hypotheses": "SELECT COUNT(*) as cnt FROM \"Hypothesis\" WHERE status = 'ENTWURF'",
        "validated_hypotheses": "SELECT COUNT(*) as cnt FROM \"Hypothesis\" WHERE status = 'VALIDIERT'",
        "rejected_hypotheses": "SELECT COUNT(*) as cnt FROM \"Hypothesis\" WHERE status = 'VERWORFEN'",
        "total_experiments": 'SELECT COUNT(*) as cnt FROM "Experiment"',
        "running_experiments": "SELECT COUNT(*) as cnt FROM \"Experiment\" WHERE status = 'RUNNING'",
        "planned_experiments": "SELECT COUNT(*) as cnt FROM \"Experiment\" WHERE status = 'PLANNED'",
        "completed_experiments": "SELECT COUNT(*) as cnt FROM \"Experiment\" WHERE status = 'COMPLETED'",
        "total_validations": 'SELECT COUNT(*) as cnt FROM "ValidationResult"',
        "total_insights": 'SELECT COUNT(*) as cnt FROM "MarketInsight"',
    }
    kpis = {}
    for key, query in kpi_queries.items():
        try:
            cur.execute(query)
            row = cur.fetchone()
            kpis[key] = row["cnt"] if row else 0
        except Exception as e:
            kpis[key] = f"ERROR: {e}"
            conn.rollback()
    result["kpis"] = kpis

    # 2. Agent logs from last 24 hours
    try:
        cur.execute("""
            SELECT id, "agentName", action, details, status, "createdAt"
            FROM "AgentLog"
            WHERE "createdAt" >= NOW() - INTERVAL '24 hours'
            ORDER BY "createdAt" DESC
        """)
        logs = cur.fetchall()
        for log in logs:
            log["createdAt"] = log["createdAt"].isoformat() if log["createdAt"] else None
            if isinstance(log.get("details"), str):
                try:
                    log["details"] = json.loads(log["details"])
                except (json.JSONDecodeError, TypeError):
                    pass
        result["agent_logs"] = logs
    except Exception as e:
        result["agent_logs"] = []
        result["agent_logs_error"] = str(e)
        conn.rollback()

    # 3. Hypothesis status changes in last 24 hours
    try:
        cur.execute("""
            SELECT id, title, status, priority, "updatedAt", "createdAt"
            FROM "Hypothesis"
            WHERE "updatedAt" >= NOW() - INTERVAL '24 hours'
               OR "createdAt" >= NOW() - INTERVAL '24 hours'
            ORDER BY "updatedAt" DESC
        """)
        hyp_changes = cur.fetchall()
        for h in hyp_changes:
            h["updatedAt"] = h["updatedAt"].isoformat() if h.get("updatedAt") else None
            h["createdAt"] = h["createdAt"].isoformat() if h.get("createdAt") else None
        result["hypothesis_changes"] = hyp_changes
    except Exception as e:
        result["hypothesis_changes"] = []
        result["hypothesis_changes_error"] = str(e)
        conn.rollback()

    # 4. New experiments in last 24 hours
    try:
        cur.execute("""
            SELECT e.id, e.type, e.status, e.description, e."createdAt",
                   h.title as hypothesis_title
            FROM "Experiment" e
            LEFT JOIN "Hypothesis" h ON e."hypothesisId" = h.id
            WHERE e."createdAt" >= NOW() - INTERVAL '24 hours'
            ORDER BY e."createdAt" DESC
        """)
        new_experiments = cur.fetchall()
        for exp in new_experiments:
            exp["createdAt"] = exp["createdAt"].isoformat() if exp.get("createdAt") else None
        result["new_experiments"] = new_experiments
    except Exception as e:
        result["new_experiments"] = []
        result["new_experiments_error"] = str(e)
        conn.rollback()

    # 5. Agent activity summary (grouped counts)
    try:
        cur.execute("""
            SELECT "agentName", COUNT(*) as action_count,
                   COUNT(CASE WHEN status = 'SUCCESS' THEN 1 END) as success_count,
                   COUNT(CASE WHEN status = 'ERROR' THEN 1 END) as error_count,
                   MAX("createdAt") as last_activity
            FROM "AgentLog"
            WHERE "createdAt" >= NOW() - INTERVAL '24 hours'
            GROUP BY "agentName"
            ORDER BY action_count DESC
        """)
        agent_summary = cur.fetchall()
        for a in agent_summary:
            a["last_activity"] = a["last_activity"].isoformat() if a.get("last_activity") else None
        result["agent_summary"] = agent_summary
    except Exception as e:
        result["agent_summary"] = []
        conn.rollback()

    cur.close()
    conn.close()
    return result


def send_email(html_body, subject, date_str):
    """Send the HTML email via the Abacus notification API."""
    load_env()
    api_key = os.environ.get("ABACUSAI_API_KEY", "")
    app_id = os.environ.get("WEB_APP_ID", "")
    notif_id = os.environ.get("NOTIF_ID_TGLICHE_AGENTENZUSAMMENFASSUNG", "")

    if not all([api_key, app_id, notif_id]):
        missing = []
        if not api_key: missing.append("ABACUSAI_API_KEY")
        if not app_id: missing.append("WEB_APP_ID")
        if not notif_id: missing.append("NOTIF_ID_TGLICHE_AGENTENZUSAMMENFASSUNG")
        return {"success": False, "error": f"Missing env vars: {', '.join(missing)}"}

    payload = {
        "deployment_token": api_key,
        "app_id": app_id,
        "notification_id": notif_id,
        "subject": subject,
        "body": html_body,
        "is_html": True,
        "recipient_email": "andreas.behrens@insightarcs.com",
        "sender_email": "noreply@agenticpm.insightarcs.com",
        "sender_alias": "Agentic PM System"
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "https://apps.abacus.ai/api/sendNotificationEmail",
        data=data,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 AgenticPM/1.0"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            response_body = resp.read().decode("utf-8")
            return {"success": True, "status_code": resp.status, "response": response_body}
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else ""
        return {"success": False, "status_code": e.code, "error": error_body}
    except Exception as e:
        return {"success": False, "error": str(e)}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: daily_email_summary.py <command> [args]")
        print("Commands: collect-data, send-email '<json>'")
        sys.exit(1)

    command = sys.argv[1]

    if command == "collect-data":
        data = collect_data()
        print(json.dumps(data, default=str, ensure_ascii=False, indent=2))

    elif command == "send-email":
        if len(sys.argv) < 3:
            print("Usage: send-email '{\"html_body\":\"...\",\"subject\":\"...\",\"date_str\":\"...\"}'")
            sys.exit(1)
        params = json.loads(sys.argv[2])
        result = send_email(params["html_body"], params["subject"], params.get("date_str", ""))
        print(json.dumps(result, ensure_ascii=False))

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
