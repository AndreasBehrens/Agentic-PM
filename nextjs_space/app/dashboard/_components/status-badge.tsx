'use client';

import { Badge } from '@/components/ui/badge';
import { cn } from '@/lib/utils';

const statusStyles: Record<string, { color: string; backgroundColor: string; borderColor: string }> = {
  ENTWURF: { color: '#cbd5e1', backgroundColor: 'rgba(100,116,139,0.2)', borderColor: 'rgba(100,116,139,0.3)' },
  AKTIV: { color: '#93c5fd', backgroundColor: 'rgba(59,130,246,0.2)', borderColor: 'rgba(59,130,246,0.3)' },
  LAUFEND: { color: '#93c5fd', backgroundColor: 'rgba(59,130,246,0.2)', borderColor: 'rgba(59,130,246,0.3)' },
  VALIDIERT: { color: '#6ee7b7', backgroundColor: 'rgba(16,185,129,0.2)', borderColor: 'rgba(16,185,129,0.3)' },
  ABGESCHLOSSEN: { color: '#6ee7b7', backgroundColor: 'rgba(16,185,129,0.2)', borderColor: 'rgba(16,185,129,0.3)' },
  VERWORFEN: { color: '#fca5a5', backgroundColor: 'rgba(239,68,68,0.2)', borderColor: 'rgba(239,68,68,0.3)' },
  GEPLANT: { color: '#fcd34d', backgroundColor: 'rgba(245,158,11,0.2)', borderColor: 'rgba(245,158,11,0.3)' },
  PAUSIERT: { color: '#d4d4d8', backgroundColor: 'rgba(113,113,122,0.25)', borderColor: 'rgba(113,113,122,0.4)' },
  HOCH: { color: '#fca5a5', backgroundColor: 'rgba(239,68,68,0.2)', borderColor: 'rgba(239,68,68,0.3)' },
  MITTEL: { color: '#fcd34d', backgroundColor: 'rgba(245,158,11,0.2)', borderColor: 'rgba(245,158,11,0.3)' },
  NIEDRIG: { color: '#cbd5e1', backgroundColor: 'rgba(100,116,139,0.2)', borderColor: 'rgba(100,116,139,0.3)' },
  SUCCESS: { color: '#a7f3d0', backgroundColor: 'rgba(16,185,129,0.25)', borderColor: 'rgba(16,185,129,0.3)' },
  ERROR: { color: '#fca5a5', backgroundColor: 'rgba(239,68,68,0.2)', borderColor: 'rgba(239,68,68,0.3)' },
  TREND: { color: '#d8b4fe', backgroundColor: 'rgba(168,85,247,0.2)', borderColor: 'rgba(168,85,247,0.3)' },
  WETTBEWERBER: { color: '#fdba74', backgroundColor: 'rgba(249,115,22,0.2)', borderColor: 'rgba(249,115,22,0.3)' },
  ZIELGRUPPE: { color: '#67e8f9', backgroundColor: 'rgba(6,182,212,0.2)', borderColor: 'rgba(6,182,212,0.3)' },
};

const defaultStyle = { color: '#a1a1aa', backgroundColor: 'rgba(63,63,70,0.3)', borderColor: 'rgba(63,63,70,0.5)' };

export function StatusBadge({ status, className }: { status: string | null | undefined; className?: string }) {
  const s = status ?? 'ENTWURF';
  const style = statusStyles[s] ?? defaultStyle;
  return (
    <Badge
      variant="outline"
      className={cn('text-[11px] font-medium border', className)}
      style={style}
    >
      {s}
    </Badge>
  );
}
