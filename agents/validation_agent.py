#!/usr/bin/env python3
"""
Validation & Testing Agent — Datenbankoperationen
Liest laufende Experimente, erstellt Validation Results, aktualisiert Status.

Verwendung:
  python3 validation_agent.py read-running-experiments
  python3 validation_agent.py read-hypothesis '<hypothesis_id>'
  python3 validation_agent.py create-validation '<json>'
  python3 validation_agent.py update-experiment '<experiment_id>' '<json>'
  python3 validation_agent.py update-hypothesis '<hypothesis_id>' '<json>'
  python3 validation_agent.py check-hypothesis-experiments '<hypothesis_id>'
  python3 validation_agent.py log-activity '<json>'
"""

import sys
import json
import os
import random
import math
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
    import time, string
    timestamp = hex(int(time.time() * 1000))[2:]
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"c{timestamp}{random_part}"

def read_running_experiments():
    """Liest alle Experimente mit Status LAUFEND inkl. zugehöriger Hypothese."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description,
               e."startDate", e."endDate", e.results, e."createdAt",
               h.title as hypothesis_title, h.description as hypothesis_description,
               h.priority as hypothesis_priority, h.status as hypothesis_status,
               h."successCriteria" as hypothesis_success_criteria
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.status = 'LAUFEND'
        ORDER BY e."createdAt" ASC
    """)
    rows = cur.fetchall()
    for r in rows:
        for key in ["startDate", "endDate", "createdAt"]:
            if r.get(key):
                r[key] = r[key].isoformat()
        if isinstance(r.get("results"), str):
            try:
                r["results"] = json.loads(r["results"])
            except:
                pass
    cur.close()
    conn.close()
    return rows

def read_hypothesis(hypothesis_id):
    """Liest eine einzelne Hypothese mit allen Experimenten."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT h.*, 
               (SELECT json_agg(json_build_object(
                   'id', e.id, 'type', e.type, 'status', e.status, 'results', e.results
               )) FROM "Experiment" e WHERE e."hypothesisId" = h.id) as experiments
        FROM "Hypothesis" h
        WHERE h.id = %s
    """, (hypothesis_id,))
    row = cur.fetchone()
    if row:
        for key in ["createdAt", "updatedAt"]:
            if row.get(key):
                row[key] = row[key].isoformat()
    cur.close()
    conn.close()
    return row

def create_validation(data):
    """Erstellt ein neues ValidationResult."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    val_id = generate_cuid()
    now = datetime.utcnow()
    metrics = data["metrics"] if isinstance(data["metrics"], str) else json.dumps(data["metrics"])
    cur.execute("""
        INSERT INTO "ValidationResult" (id, "experimentId", metrics, conclusion, validated, score, "createdAt")
        VALUES (%s, %s, %s::jsonb, %s, %s, %s, %s)
        RETURNING id, "experimentId", validated, score
    """, (
        val_id,
        data["experimentId"],
        metrics,
        data["conclusion"],
        data.get("validated", False),
        data.get("score"),
        now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def update_experiment(experiment_id, data):
    """Aktualisiert ein Experiment (status, results, endDate)."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    now = datetime.utcnow()
    
    set_parts = ['"updatedAt" = %s']
    values = [now]
    
    if "status" in data:
        set_parts.append('"status" = %s')
        values.append(data["status"])
    if "results" in data:
        results_json = data["results"] if isinstance(data["results"], str) else json.dumps(data["results"])
        set_parts.append('"results" = %s::jsonb')
        values.append(results_json)
    if "endDate" in data:
        set_parts.append('"endDate" = %s')
        values.append(data["endDate"])
    
    values.append(experiment_id)
    sql = f'UPDATE "Experiment" SET {", ".join(set_parts)} WHERE id = %s RETURNING id, status, results'
    cur.execute(sql, values)
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def update_hypothesis(hypothesis_id, data):
    """Aktualisiert eine Hypothese (status)."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    now = datetime.utcnow()
    
    set_parts = ['"updatedAt" = %s']
    values = [now]
    
    if "status" in data:
        set_parts.append('"status" = %s')
        values.append(data["status"])
    
    values.append(hypothesis_id)
    sql = f'UPDATE "Hypothesis" SET {", ".join(set_parts)} WHERE id = %s RETURNING id, title, status'
    cur.execute(sql, values)
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result

def check_hypothesis_experiments(hypothesis_id):
    """Prüft ob alle Experimente einer Hypothese abgeschlossen sind und gibt Validation-Daten zurück."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e.status, 
               (SELECT json_agg(json_build_object('score', vr.score, 'validated', vr.validated))
                FROM "ValidationResult" vr WHERE vr."experimentId" = e.id) as validations
        FROM "Experiment" e
        WHERE e."hypothesisId" = %s
    """, (hypothesis_id,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    total_experiments = len(rows)
    completed = sum(1 for r in rows if r["status"] == "ABGESCHLOSSEN")
    scores = []
    for r in rows:
        if r.get("validations"):
            for v in r["validations"]:
                if v.get("score") is not None:
                    scores.append(v["score"])
    
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return {
        "hypothesisId": hypothesis_id,
        "total_experiments": total_experiments,
        "completed_experiments": completed,
        "all_completed": completed == total_experiments and total_experiments > 0,
        "validation_scores": scores,
        "average_score": round(avg_score, 1)
    }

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
        data.get("agentName", "ValidationAgent"),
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

def simulate_metrics(priority, experiment_type):
    """Simuliert realistische Metriken basierend auf Hypothesen-Priorität."""
    # Basisfaktoren nach Priorität
    base = {"HOCH": 0.72, "MITTEL": 0.55, "NIEDRIG": 0.38}.get(priority, 0.50)
    
    # Typ-Modifikatoren (kalibrierte Werte). Neue Typen (Variante A) nutzen den
    # Standard-Modifikator 0.0, bis eine gezielte Kalibrierung gewuenscht ist.
    type_mod = {
        "A/B-Test": 0.05, "Landing Page Test": 0.03, "Smoke Test": -0.02,
        "Smoke-Test": -0.02, "MVP Recruiting": -0.05, "Nutzerinterview": 0.0,
        "Feature-Flag": 0.04, "Content Validation": 0.0, "Survey": 0.0,
        # Neue Typen (Variante A: Standard-Gewichtung 0.0)
        "Fake-Door-Test": 0.0, "Preistest": 0.0,
        "Concierge-MVP": 0.0, "Wizard-of-Oz": 0.0,
    }.get(experiment_type, 0.0)
    
    base += type_mod
    
    def clamp(v, lo=0.0, hi=1.0):
        return max(lo, min(hi, v))
    
    noise = lambda: random.gauss(0, 0.08)
    
    conversion_rate = clamp(base * 0.25 + noise() * 0.05, 0.02, 0.35)
    user_engagement = clamp(base + noise(), 0.15, 0.95)
    bounce_rate = clamp(1.0 - base * 0.85 + noise(), 0.10, 0.80)
    click_through_rate = clamp(base * 0.18 + noise() * 0.03, 0.01, 0.25)
    time_on_page = max(15, int(base * 300 + random.gauss(0, 40)))
    
    # Gesamtscore: gewichtete Kombination
    score = int(clamp(
        conversion_rate * 120 +
        user_engagement * 35 +
        (1 - bounce_rate) * 25 +
        click_through_rate * 80 +
        min(time_on_page / 300, 1.0) * 10,
        0, 100
    ))
    
    return {
        "metrics": {
            "conversion_rate": round(conversion_rate, 4),
            "user_engagement": round(user_engagement, 4),
            "bounce_rate": round(bounce_rate, 4),
            "click_through_rate": round(click_through_rate, 4),
            "time_on_page": time_on_page
        },
        "score": score
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: validation_agent.py <command> [args...]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "read-running-experiments":
        result = read_running_experiments()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "read-hypothesis":
        result = read_hypothesis(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "create-validation":
        data = json.loads(sys.argv[2])
        result = create_validation(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "update-experiment":
        data = json.loads(sys.argv[3])
        result = update_experiment(sys.argv[2], data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "update-hypothesis":
        data = json.loads(sys.argv[3])
        result = update_hypothesis(sys.argv[2], data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "check-hypothesis-experiments":
        result = check_hypothesis_experiments(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "simulate-metrics":
        priority = sys.argv[2] if len(sys.argv) > 2 else "MITTEL"
        exp_type = sys.argv[3] if len(sys.argv) > 3 else "A/B-Test"
        result = simulate_metrics(priority, exp_type)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
