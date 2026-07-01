'use client';

import { useEffect, useState } from 'react';
import { Sparkles, FlaskConical, CheckCircle2, Globe, Bot } from 'lucide-react';
import { KpiCard } from './_components/kpi-card';
import { AgentStatusCards } from './_components/agent-status-card';
import { ChartsOverview } from './_components/charts-overview';
import { RecentActivity } from './_components/recent-activity';
import { FadeIn, SlideIn, Stagger, StaggerItem } from '@/components/ui/animate';

export default function DashboardPage() {
  const [stats, setStats] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/stats')
      .then((r) => r.json())
      .then((data) => setStats(data))
      .catch((err) => console.error('Stats fetch error:', err))
      .finally(() => setLoading(false));
  }, []);

  const kpis = stats?.kpis ?? { hypothesen: 0, laufendeExperimente: 0, validiert: 0, marketInsights: 0 };

  return (
    <div className="space-y-6">
      <FadeIn>
        <div>
          <h1 className="font-display text-2xl font-bold tracking-tight">Dashboard-Übersicht</h1>
          <p className="text-sm text-muted-foreground mt-1">
            Zentrale Steuerkonsole für das Agentic Product Management System
          </p>
        </div>
      </FadeIn>

      {/* KPI Cards */}
      <Stagger staggerDelay={0.1}>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StaggerItem>
            <KpiCard title="Hypothesen" value={kpis.hypothesen} icon={Sparkles} color="bg-purple-500/15 text-purple-400" subtitle="Gesamt" />
          </StaggerItem>
          <StaggerItem>
            <KpiCard title="Laufende Experimente" value={kpis.laufendeExperimente} icon={FlaskConical} color="bg-blue-500/15 text-blue-400" subtitle="Aktuell aktiv" />
          </StaggerItem>
          <StaggerItem>
            <KpiCard title="Validiert" value={kpis.validiert} icon={CheckCircle2} color="bg-emerald-500/15 text-emerald-400" subtitle="Erfolgreich bestätigt" />
          </StaggerItem>
          <StaggerItem>
            <KpiCard title="Market Insights" value={kpis.marketInsights} icon={Globe} color="bg-amber-500/15 text-amber-400" subtitle="Gesammelt" />
          </StaggerItem>
        </div>
      </Stagger>

      {/* Agent Status */}
      <SlideIn from="bottom" delay={0.2}>
        <div>
          <h2 className="text-sm font-medium text-muted-foreground mb-3 flex items-center gap-2">
            <Bot className="h-4 w-4" /> KI-Agenten Status
          </h2>
          <AgentStatusCards />
        </div>
      </SlideIn>

      {/* Charts */}
      <SlideIn from="bottom" delay={0.3}>
        <ChartsOverview hypothesesByStatus={stats?.hypothesesByStatus ?? []} />
      </SlideIn>

      {/* Recent Activity */}
      <SlideIn from="bottom" delay={0.4}>
        <RecentActivity logs={stats?.recentLogs ?? []} />
      </SlideIn>
    </div>
  );
}
