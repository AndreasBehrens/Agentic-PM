'use client';

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { StatusBadge } from './status-badge';
import { Bot, Clock } from 'lucide-react';

function formatTimeAgo(dateStr: string | null | undefined): string {
  if (!dateStr) return '';
  try {
    const diff = Date.now() - new Date(dateStr).getTime();
    const mins = Math.floor(diff / 60000);
    if (mins < 60) return `vor ${mins}m`;
    const hours = Math.floor(mins / 60);
    if (hours < 24) return `vor ${hours}h`;
    const days = Math.floor(hours / 24);
    return `vor ${days}T`;
  } catch {
    return '';
  }
}

export function RecentActivity({ logs }: { logs: Array<any> }) {
  const safeData = logs ?? [];

  return (
    <Card>
      <CardHeader className="pb-3">
        <CardTitle className="text-sm font-medium text-muted-foreground flex items-center gap-2">
          <Bot className="h-4 w-4" />
          Letzte Agenten-Aktivitäten
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          {safeData?.length === 0 && (
            <p className="text-sm text-muted-foreground">Keine Aktivitäten vorhanden</p>
          )}
          {safeData.map((log: any) => (
            <div key={log?.id ?? Math.random()} className="flex items-start gap-3 py-2 border-b border-border/30 last:border-0">
              <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-primary/10">
                <Bot className="h-4 w-4 text-primary" />
              </div>
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="text-sm font-medium">{log?.agentName ?? 'Agent'}</span>
                  <StatusBadge status={log?.status} />
                </div>
                <p className="text-sm text-muted-foreground truncate">{log?.action ?? ''}</p>
              </div>
              <span className="text-xs text-muted-foreground flex items-center gap-1 shrink-0">
                <Clock className="h-3 w-3" />
                {formatTimeAgo(log?.createdAt)}
              </span>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
