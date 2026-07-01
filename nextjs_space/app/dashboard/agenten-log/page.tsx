'use client';

import { useEffect, useState } from 'react';
import { Card, CardContent } from '@/components/ui/card';
import { StatusBadge } from '../_components/status-badge';
import { FadeIn, Stagger, StaggerItem } from '@/components/ui/animate';
import { Activity, Bot, Clock, Search, Zap, CheckCircle2 } from 'lucide-react';

const agentIcons: Record<string, any> = {
  'Discovery-Agent': Search,
  'Growth-Agent': Zap,
  'Validation-Agent': CheckCircle2,
};

export default function AgentenLogPage() {
  const [logs, setLogs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/agent-logs')
      .then((r) => r.json())
      .then((data) => setLogs(Array.isArray(data) ? data : []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  const formatDate = (d: string | null | undefined) => {
    if (!d) return '';
    try {
      return new Date(d).toLocaleString('de-DE', {
        day: '2-digit', month: '2-digit', year: 'numeric',
        hour: '2-digit', minute: '2-digit',
      });
    } catch { return ''; }
  };

  return (
    <div className="space-y-6">
      <FadeIn>
        <div>
          <h1 className="font-display text-2xl font-bold tracking-tight">Agenten-Log</h1>
          <p className="text-sm text-muted-foreground mt-1">Chronologische Aktivitäten aller KI-Agenten</p>
        </div>
      </FadeIn>

      {loading ? (
        <div className="text-center text-muted-foreground py-12">Lade...</div>
      ) : (logs?.length ?? 0) === 0 ? (
        <Card><CardContent className="py-12 text-center text-muted-foreground">Keine Log-Einträge vorhanden</CardContent></Card>
      ) : (
        <Stagger staggerDelay={0.03}>
          <div className="space-y-2">
            {logs.map((log: any) => {
              const IconComp = agentIcons[log?.agentName ?? ''] ?? Bot;
              return (
                <StaggerItem key={log?.id}>
                  <Card className="hover:bg-accent/30 transition-colors border-border/50">
                    <CardContent className="p-4">
                      <div className="flex items-start gap-3">
                        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-primary/10">
                          <IconComp className="h-4 w-4 text-primary" />
                        </div>
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center gap-2 flex-wrap">
                            <span className="text-sm font-semibold text-foreground">{log?.agentName ?? 'Agent'}</span>
                            <StatusBadge status={log?.status} />
                          </div>
                          <p className="text-sm font-medium text-foreground mt-0.5">{log?.action ?? ''}</p>
                          {log?.details && (
                            <p className="text-xs mt-1 line-clamp-3" style={{ color: '#a1a1aa' }}>{(() => { try { const d = typeof log.details === 'string' ? JSON.parse(log.details) : log.details; return typeof d === 'object' ? JSON.stringify(d, null, 2) : String(d); } catch { return String(log.details); } })()}</p>
                          )}
                        </div>
                        <span className="text-xs flex items-center gap-1 shrink-0" style={{ color: '#a1a1aa' }}>
                          <Clock className="h-3 w-3" />
                          {formatDate(log?.createdAt)}
                        </span>
                      </div>
                    </CardContent>
                  </Card>
                </StaggerItem>
              );
            })}
          </div>
        </Stagger>
      )}
    </div>
  );
}