'use client';

import { Card, CardContent } from '@/components/ui/card';
import { Zap, Send, Search, CheckCircle2, FlaskConical, TrendingUp, MessageSquare, Boxes, Brain, Package, Rocket } from 'lucide-react';

const agents = [
  {
    name: 'Market Intelligence',
    description: 'Trends, Wettbewerber & Zielgruppen',
    icon: Search,
    color: 'bg-purple-500/15 text-purple-400',
    status: 'Aktiv',
  },
  {
    name: 'Experimentation & Hypothesis',
    description: 'Hypothesen & Experimente generieren',
    icon: FlaskConical,
    color: 'bg-blue-500/15 text-blue-400',
    status: 'Aktiv',
  },
  {
    name: 'Validation & Testing',
    description: 'Datenanalyse & Validierung',
    icon: CheckCircle2,
    color: 'bg-emerald-500/15 text-emerald-400',
    status: 'Aktiv',
  },
  {
    name: 'Growth & Acquisition',
    description: 'Marketing & Early Adopter Akquise',
    icon: TrendingUp,
    color: 'bg-amber-500/15 text-amber-400',
    status: 'Aktiv',
  },
  {
    name: 'Interview & Insight',
    description: 'Qualitative Analyse & User Feedback',
    icon: MessageSquare,
    color: 'bg-pink-500/15 text-pink-400',
    status: 'Aktiv',
  },
  {
    name: 'Prototype & Asset',
    description: 'Landing Pages & Marketing Assets',
    icon: Boxes,
    color: 'bg-cyan-500/15 text-cyan-400',
    status: 'Aktiv',
  },
  {
    name: 'Product Delivery',
    description: 'Produktbau & Auslieferung',
    icon: Package,
    color: 'bg-orange-500/15 text-orange-400',
    status: 'Aktiv',
  },
  {
    name: 'Orchestrator',
    description: 'Zentrale Steuerung & Koordination',
    icon: Brain,
    color: 'bg-indigo-500/15 text-indigo-400',
    status: 'Aktiv',
  },
  {
    name: 'Progression',
    description: 'Auto-Aktivierung & Experiment-Start',
    icon: Zap,
    color: 'bg-yellow-500/15 text-yellow-400',
    status: 'Aktiv',
  },
  {
    name: 'Content Deployment',
    description: 'Fertige Assets per E-Mail versenden',
    icon: Send,
    color: 'bg-rose-500/15 text-rose-400',
    status: 'Aktiv',
  },
  {
    name: 'Landing Page',
    description: 'Echte Test-Seiten generieren',
    icon: Rocket,
    color: 'bg-sky-500/15 text-sky-400',
    status: 'Aktiv',
  },
];

export function AgentStatusCards() {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {agents.map((agent) => (
        <Card key={agent.name} className="relative overflow-hidden">
          <CardContent className="p-5">
            <div className="flex items-center gap-3">
              <div className={`flex h-10 w-10 items-center justify-center rounded-lg ${agent.color}`}>
                <agent.icon className="h-5 w-5" />
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium truncate">{agent.name}</p>
                <p className="text-xs text-muted-foreground">{agent.description}</p>
              </div>
              <div className="flex items-center gap-1.5">
                <div className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse" />
                <span className="text-xs text-emerald-400">{agent.status}</span>
              </div>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
