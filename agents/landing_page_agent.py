#!/usr/bin/env python3
"""
Landing Page Agent — Datenbankoperationen
Erstellt echte Landing Pages aus Landing-Page-Test-Experimenten.

Verwendung:
  python3 landing_page_agent.py read-pending-experiments
  python3 landing_page_agent.py create-landing-page '<json>'
  python3 landing_page_agent.py read-existing-pages
  python3 landing_page_agent.py publish-page '<page_id>'
  python3 landing_page_agent.py log-activity '<json>'
"""

import sys
import json
import os
import random
import string
import time
import re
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


def slugify(text):
    """Erzeugt einen URL-freundlichen Slug."""
    text = text.lower()
    replacements = {'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', 'Ä': 'ae', 'Ö': 'oe', 'Ü': 'ue'}
    for k, v in replacements.items():
        text = text.replace(k, v)
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')[:60]
    return text


def read_pending_experiments():
    """Liest alle Landing-Page-Test-Experimente mit Status LAUFEND, die noch keine LandingPage haben."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e."hypothesisId", e.type, e.status, e.description, e.results,
               h.title as hypothesis_title, h.description as hypothesis_description,
               h."targetAudience", h."successCriteria", h.priority
        FROM "Experiment" e
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        WHERE e.type = 'Landing Page Test'
          AND e.status = 'LAUFEND'
          AND NOT EXISTS (
            SELECT 1 FROM "LandingPage" lp WHERE lp."experimentId" = e.id
          )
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


def read_existing_pages():
    """Liest alle existierenden Landing Pages mit Metriken."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT lp.id, lp.slug, lp.title, lp.headline, lp.published,
               lp.views, lp."ctaClicks", lp.conversions, lp."avgTimeOnPage",
               lp."experimentId",
               e.type as experiment_type, e.status as experiment_status,
               h.title as hypothesis_title
        FROM "LandingPage" lp
        JOIN "Experiment" e ON lp."experimentId" = e.id
        JOIN "Hypothesis" h ON e."hypothesisId" = h.id
        ORDER BY lp."createdAt" DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def create_landing_page(data):
    """Erstellt eine neue Landing Page in der Datenbank."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    page_id = generate_cuid()
    slug = slugify(data.get("title", "page"))
    
    # Prüfe ob Slug schon existiert
    cur.execute('SELECT id FROM "LandingPage" WHERE slug = %s', (slug,))
    if cur.fetchone():
        slug = f"{slug}-{generate_cuid()[-6:]}"
    
    now = datetime.utcnow()
    
    cur.execute("""
        INSERT INTO "LandingPage" (
            id, slug, "experimentId", title, headline, subheadline, 
            "bodyHtml", "ctaText", "brandColor", "heroImage",
            features, testimonial, published, 
            "transparencyMode", "experimentStage", "valueProposition", "nextSteps",
            "leadMagnetTitle", "leadMagnetUrl", "waitlistEnabled", "waitlistBase",
            "ctaMode", "pricingTiers", "bookingUrl",
            views, "uniqueVisitors", "ctaClicks", conversions, 
            "avgTimeOnPage", "bounceCount",
            "createdAt", "updatedAt"
        ) VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s,
            %s, %s, %s,
            %s, %s, %s, %s,
            %s, %s, %s, %s,
            %s, %s, %s,
            0, 0, 0, 0,
            0, 0,
            %s, %s
        )
        RETURNING id, slug, title, published
    """, (
        page_id, slug, data["experimentId"], data["title"], data["headline"],
        data.get("subheadline"),
        data["bodyHtml"], data.get("ctaText", "Jetzt starten"),
        data.get("brandColor", "#6366f1"), data.get("heroImage"),
        json.dumps(data.get("features", []), ensure_ascii=False) if data.get("features") else None,
        json.dumps(data.get("testimonial"), ensure_ascii=False) if data.get("testimonial") else None,
        data.get("published", True),
        data.get("transparencyMode", True), data.get("experimentStage"),
        data.get("valueProposition"),
        json.dumps(data.get("nextSteps"), ensure_ascii=False) if data.get("nextSteps") else None,
        data.get("leadMagnetTitle"), data.get("leadMagnetUrl"),
        data.get("waitlistEnabled", True), data.get("waitlistBase", 0),
        data.get("ctaMode"),
        json.dumps(data.get("pricingTiers"), ensure_ascii=False) if data.get("pricingTiers") else None,
        data.get("bookingUrl"),
        now, now
    ))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def publish_page(page_id):
    """Veröffentlicht eine Landing Page."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        UPDATE "LandingPage" SET published = true, "updatedAt" = %s
        WHERE id = %s
        RETURNING id, slug, title, published
    """, (datetime.utcnow(), page_id))
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return result


def sync_metrics_to_experiment(page_id):
    """Synchronisiert Landing-Page-Metriken zurück in die Experiment-Results."""
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT lp.*, 
               (SELECT COUNT(*) FROM "LandingPageLead" ll WHERE ll."landingPageId" = lp.id) as lead_count
        FROM "LandingPage" lp WHERE lp.id = %s
    """, (page_id,))
    page = cur.fetchone()
    
    if not page:
        cur.close()
        conn.close()
        return None
    
    views = page['views'] or 0
    conv_rate = (page['conversions'] / views * 100) if views > 0 else 0
    ctr = (page['ctaClicks'] / views * 100) if views > 0 else 0
    bounce = (page['bounceCount'] / views * 100) if views > 0 else 0
    
    # Berechne Score (0-100)
    score = int(min(100, max(0,
        conv_rate * 3 +
        ctr * 2 +
        min(page['avgTimeOnPage'] / 3, 30) +
        (100 - bounce) * 0.3 +
        min(page['lead_count'] * 5, 25)
    )))
    
    live_metrics = {
        "source": "live_tracking",
        "landing_page_url": f"/lp/{page['slug']}",
        "views": views,
        "unique_visitors": page['uniqueVisitors'],
        "cta_clicks": page['ctaClicks'],
        "conversions": page['conversions'],
        "leads": page['lead_count'],
        "conversion_rate": round(conv_rate, 2),
        "click_through_rate": round(ctr, 2),
        "bounce_rate": round(bounce, 2),
        "avg_time_on_page": round(page['avgTimeOnPage'], 1),
        "score": score,
        "last_synced": datetime.utcnow().isoformat()
    }
    
    # Merge with existing results
    cur.execute('SELECT results FROM "Experiment" WHERE id = %s', (page['experimentId'],))
    exp = cur.fetchone()
    existing = {}
    if exp and exp.get('results'):
        if isinstance(exp['results'], str):
            try: existing = json.loads(exp['results'])
            except: existing = {}
        else:
            existing = exp['results']
    
    existing['live_metrics'] = live_metrics
    existing['score'] = score
    
    cur.execute("""
        UPDATE "Experiment" SET results = %s, "updatedAt" = %s WHERE id = %s
    """, (json.dumps(existing, ensure_ascii=False), datetime.utcnow(), page['experimentId']))
    
    conn.commit()
    cur.close()
    conn.close()
    return live_metrics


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
        data.get("agentName", "LandingPageAgent"),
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
        print("Usage: landing_page_agent.py <command> [args...]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "read-pending-experiments":
        result = read_pending_experiments()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "read-existing-pages":
        result = read_existing_pages()
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "create-landing-page":
        data = json.loads(sys.argv[2])
        result = create_landing_page(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "publish-page":
        result = publish_page(sys.argv[2])
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    elif command == "sync-metrics":
        result = sync_metrics_to_experiment(sys.argv[2])
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    
    elif command == "log-activity":
        data = json.loads(sys.argv[2])
        result = log_activity(data)
        print(json.dumps(dict(result), ensure_ascii=False, default=str))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
