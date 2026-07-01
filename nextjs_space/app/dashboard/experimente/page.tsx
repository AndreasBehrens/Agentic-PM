'use client';

import { useEffect, useState, useCallback, useMemo } from 'react';
import Link from 'next/link';
import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { StatusBadge } from '../_components/status-badge';
import { FadeIn, Stagger, StaggerItem } from '@/components/ui/animate';
import {
  FlaskConical, Calendar, ArrowRight, Clock, Target, Pause, Play, Sparkles,
} from 'lucide-react';
import { toast } from 'sonner';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { EXPERIMENT_TYPES, getExperimentTypeLabel } from '@/lib/experiment-types';

const STATUS_OPTIONS = ['ALLE', 'GEPLANT', 'LAUFEND', 'PAUSIERT', 'ABGESCHLOSSEN'];
const PRIO_RANK: Record<string, number> = { HOCH: 3, MITTEL: 2, NIEDRIG: 1 };

export default function ExperimentePage() {
  const [experiments, setExperiments] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [statusFilter, setStatusFilter] = useState('ALLE');
  const [typeFilter, setTypeFilter] = useState('ALLE');
  const [busyId, setBusyId] = useState<string | null>(null);

  const fetchData = useCallback(() => {
    fetch('/api/experiments')
      .then((r) => r.json())
      .then((data) => setExperiments(Array.isArray(data) ? data : []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => { fetchData(); }, [fetchData]);

  const formatDate = (d: string | null | undefined) => {
    if (!d) return '-';
    try { return new Date(d).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }); } catch { return '-'; }
  };

  const changeStatus = async (id: string, newStatus: string) => {
    setBusyId(id);
    try {
      const res = await fetch(`/api/experiments/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: newStatus }),
      });
      if (!res.ok) throw new Error();
      setExperiments((prev) => prev.map((e) => (e.id === id ? { ...e, status: newStatus } : e)));
      toast.success(newStatus === 'PAUSIERT' ? 'Experiment pausiert' : 'Experiment reaktiviert');
    } catch {
      toast.error('Status konnte nicht geändert werden');
    } finally {
      setBusyId(null);
    }
  };

  // ---- Fokus-Empfehlung (aus allen Experimenten) ----
  const focus = useMemo(() => {
    const running = experiments.filter((e) => e?.status === 'LAUFEND');
    // Gruppiere laufende Experimente nach Hypothese
    const byHypo = new Map<string, { id: string; title: string; priority: string; count: number }>();
    for (const e of running) {
      const h = e?.hypothesis;
      if (!h?.id) continue;
      const cur = byHypo.get(h.id) || { id: h.id, title: h.title, priority: h.priority || 'MITTEL', count: 0 };
      cur.count += 1;
      byHypo.set(h.id, cur);
    }
    const ranked = Array.from(byHypo.values()).sort((a, b) => {
      const pr = (PRIO_RANK[b.priority] || 0) - (PRIO_RANK[a.priority] || 0);
      if (pr !== 0) return pr;
      return b.count - a.count;
    });
    return {
      runningCount: running.length,
      hypoCount: byHypo.size,
      top: ranked.slice(0, 3),
      overloaded: running.length > 5,
    };
  }, [experiments]);

  const filtered = useMemo(() => {
    return experiments.filter((e) => {
      const statusOk = statusFilter === 'ALLE' || e?.status === statusFilter;
      const typeOk = typeFilter === 'ALLE' || e?.type === typeFilter;
      return statusOk && typeOk;
    });
  }, [experiments, statusFilter, typeFilter]);

  return (
    <div className="space-y-6">
      <FadeIn>
        <div>
          <h1 className="font-display text-2xl font-bold tracking-tight">Experimente</h1>
          <p className="text-sm text-muted-foreground mt-1">Alle laufenden und abgeschlossenen Experimente im Überblick</p>
        </div>
      </FadeIn>

      {/* Fokus-Empfehlung */}
      {!loading && focus.runningCount > 0 && (
        <FadeIn>
          <Card className="border-border/60" style={{ background: 'linear-gradient(135deg, rgba(56,189,248,0.08), rgba(99,102,241,0.06))' }}>
            <CardContent className="p-5">
              <div className="flex items-start gap-3">
                <div className="w-9 h-9 rounded-lg flex items-center justify-center flex-shrink-0" style={{ backgroundColor: 'rgba(56,189,248,0.15)' }}>
                  <Target className="w-5 h-5" style={{ color: '#38bdf8' }} />
                </div>
                <div className="flex-1 min-w-0">
                  <h3 className="text-sm font-semibold flex items-center gap-2">
                    Fokus-Empfehlung
                    <Sparkles className="w-3.5 h-3.5" style={{ color: '#38bdf8' }} />
                  </h3>
                  <p className="text-sm mt-1" style={{ color: '#a1a1aa' }}>
                    Aktuell laufen <strong style={{ color: '#e4e4e7' }}>{focus.runningCount} Experimente</strong> über{' '}
                    <strong style={{ color: '#e4e4e7' }}>{focus.hypoCount} Hypothesen</strong> parallel.{' '}
                    {focus.overloaded
                      ? 'Das ist viel – bündle die Energie auf die wichtigsten Hypothesen und pausiere nachrangige Experimente, um schneller belastbare Ergebnisse zu erhalten.'
                      : 'Eine gesunde Anzahl – halte den Fokus auf den priorisierten Hypothesen.'}
                  </p>
                  {focus.top.length > 0 && (
                    <div className="mt-3 flex flex-wrap gap-2">
                      {focus.top.map((h, i) => (
                        <Link
                          key={h.id}
                          href={`/dashboard/hypothesen/${h.id}`}
                          className="flex items-center gap-2 text-xs px-3 py-1.5 rounded-lg border border-border/50 hover:border-sky-500/50 transition-colors"
                          style={{ backgroundColor: 'rgba(24,24,27,0.5)' }}
                        >
                          <span className="font-bold" style={{ color: '#38bdf8' }}>{i + 1}.</span>
                          <StatusBadge status={h.priority} />
                          <span className="truncate max-w-[220px]" style={{ color: '#d4d4d8' }}>{h.title}</span>
                          <span style={{ color: '#71717a' }}>· {h.count} Exp.</span>
                        </Link>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            </CardContent>
          </Card>
        </FadeIn>
      )}

      <div className="flex flex-wrap items-center gap-3">
        <div className="flex gap-2 flex-wrap">
          {STATUS_OPTIONS.map((s) => (
            <Button key={s} variant={statusFilter === s ? 'default' : 'outline'} size="sm" onClick={() => setStatusFilter(s)}>
              {s === 'ALLE' ? 'Alle' : s.charAt(0) + s.slice(1).toLowerCase()}
            </Button>
          ))}
        </div>
        <div className="ml-auto">
          <Select value={typeFilter} onValueChange={setTypeFilter}>
            <SelectTrigger className="w-[200px]" title="Nach Experiment-Typ filtern">
              <SelectValue placeholder="Alle Typen" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="ALLE">Alle Typen</SelectItem>
              {EXPERIMENT_TYPES.map((t) => (
                <SelectItem key={t.value} value={t.value}>{t.label}</SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>
      </div>

      {loading ? (
        <div className="text-center text-muted-foreground py-12">Lade...</div>
      ) : (filtered?.length ?? 0) === 0 ? (
        <Card><CardContent className="py-12 text-center text-muted-foreground">Keine Experimente gefunden</CardContent></Card>
      ) : (
        <Stagger staggerDelay={0.05}>
          <div className="space-y-3">
            {filtered.map((exp: any) => {
              const isRunning = exp?.status === 'LAUFEND';
              const isPaused = exp?.status === 'PAUSIERT';
              return (
                <StaggerItem key={exp?.id}>
                  <Card className="hover:bg-accent/50 transition-colors">
                    <CardContent className="p-5">
                      <div className="flex items-start justify-between gap-4">
                        <Link href={`/dashboard/experimente/${exp?.id}`} className="flex-1 min-w-0">
                          <div className="flex items-center gap-2 flex-wrap mb-1">
                            <FlaskConical className="h-4 w-4 text-blue-400 shrink-0" />
                            <span className="text-xs font-medium text-muted-foreground">{getExperimentTypeLabel(exp?.type)}</span>
                            <StatusBadge status={exp?.status} />
                          </div>
                          <h3 className="text-sm font-semibold">{exp?.hypothesis?.title ?? 'Ohne Hypothese'}</h3>
                          <p className="text-sm text-muted-foreground line-clamp-1 mt-1">{exp?.description ?? ''}</p>
                          <div className="flex items-center gap-4 mt-2 text-xs text-muted-foreground">
                            <span className="flex items-center gap-1"><Calendar className="h-3 w-3" /> Start: {formatDate(exp?.startDate)}</span>
                            {exp?.endDate && <span className="flex items-center gap-1"><Clock className="h-3 w-3" /> Ende: {formatDate(exp?.endDate)}</span>}
                            <span>{exp?.validationResults?.length ?? 0} Ergebnis(se)</span>
                          </div>
                        </Link>
                        <div className="flex items-center gap-2 shrink-0">
                          {isRunning && (
                            <Button
                              variant="outline" size="sm" disabled={busyId === exp.id}
                              onClick={() => changeStatus(exp.id, 'PAUSIERT')}
                              title="Experiment pausieren (aus dem Fokus nehmen)"
                            >
                              <Pause className="h-3.5 w-3.5 mr-1" /> Pausieren
                            </Button>
                          )}
                          {isPaused && (
                            <Button
                              variant="outline" size="sm" disabled={busyId === exp.id}
                              onClick={() => changeStatus(exp.id, 'LAUFEND')}
                              title="Experiment reaktivieren"
                            >
                              <Play className="h-3.5 w-3.5 mr-1" /> Reaktivieren
                            </Button>
                          )}
                          <Link href={`/dashboard/experimente/${exp?.id}`}>
                            <ArrowRight className="h-4 w-4 text-muted-foreground" />
                          </Link>
                        </div>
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
