#!/usr/bin/env python3
"""
Market Intelligence Agent - Datenbankmodul
Fügt Market Insights und Agent Logs direkt in die PostgreSQL-Datenbank ein.
"""

import json
import os
import sys
import uuid
import datetime
import psycopg2

def get_connection():
    """Stellt Verbindung zur Datenbank her."""
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        # Try loading from .env file
        env_path = "/home/ubuntu/shared/.env"
        if os.path.exists(env_path):
            with open(env_path) as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("DATABASE_URL="):
                        database_url = line.split("=", 1)[1].strip('"').strip("'")
                        break
    if not database_url:
        raise RuntimeError("DATABASE_URL nicht gefunden")
    return psycopg2.connect(database_url)

def generate_cuid():
    """Erzeugt eine cuid-ähnliche ID."""
    return "cl" + uuid.uuid4().hex[:23]

def insert_market_insight(category, title, content, sources, tags=None, confidence=0.7):
    """Fügt ein Market Insight in die Datenbank ein."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        insight_id = generate_cuid()
        now = datetime.datetime.utcnow()
        
        # Sources um confidence erweitern
        sources_with_confidence = {
            "urls": sources if isinstance(sources, list) else [],
            "confidence": confidence,
            "timestamp": now.isoformat()
        }
        
        cur.execute(
            '''INSERT INTO "MarketInsight" (id, category, title, content, sources, tags, "createdAt", "updatedAt")
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
               RETURNING id''',
            (insight_id, category, title, content, 
             json.dumps(sources_with_confidence), 
             tags or [], now, now)
        )
        conn.commit()
        result_id = cur.fetchone()[0]
        print(f"✅ Insight eingefügt: [{category}] {title} (ID: {result_id})")
        return result_id
    except Exception as e:
        conn.rollback()
        print(f"❌ Fehler beim Einfügen: {e}")
        raise
    finally:
        conn.close()

def insert_agent_log(agent_name, action, details=None, status="SUCCESS"):
    """Fügt einen Agent Log Eintrag ein."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        log_id = generate_cuid()
        now = datetime.datetime.utcnow()
        cur.execute(
            '''INSERT INTO "AgentLog" (id, "agentName", action, details, status, "createdAt")
               VALUES (%s, %s, %s, %s, %s, %s)''',
            (log_id, agent_name, action, details, status, now)
        )
        conn.commit()
        print(f"📝 Log: [{agent_name}] {action} - {status}")
    except Exception as e:
        conn.rollback()
        print(f"❌ Log-Fehler: {e}")
    finally:
        conn.close()

def get_existing_titles():
    """Holt alle existierenden Insight-Titel zur Deduplizierung."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute('SELECT title FROM "MarketInsight"')
        return [row[0] for row in cur.fetchall()]
    finally:
        conn.close()

if __name__ == "__main__":
    # Test: Verbindung prüfen
    try:
        titles = get_existing_titles()
        print(f"✅ DB-Verbindung OK. {len(titles)} existierende Insights gefunden.")
        for t in titles:
            print(f"  - {t}")
    except Exception as e:
        print(f"❌ DB-Fehler: {e}")
        sys.exit(1)
