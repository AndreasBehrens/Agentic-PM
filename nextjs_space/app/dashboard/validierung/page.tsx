'use client';

import { useEffect, useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { StatusBadge } from '../_components/status-badge';
import { FadeIn, SlideIn, Stagger, StaggerItem } from '@/components/ui/animate';
import { CheckCircle2, XCircle, TrendingUp, Users, Target, BarChart3 } from 'lucide-react';
import Link from 'next/link';
import dynamic from 'next/dynamic';

const ValidationCharts = dynamic(() => import('./_components/validation-charts'), {
  ssr: false,
  loading: () => <div className="h-[300px] flex items-center justify-center text-muted-foreground text-sm">Lade Charts...</div>,
});

export default function ValidierungPage() {
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/validation-results')
      .then((r) => r.json())
      .then((data) => setResults(Array.isArray(data) ? data : []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  const validatedCount = results?.filter((r: any) => r?.validated)?.length ?? 0;
  const avgScore = results?.length > 0
    ? (results.reduce((sum: number, r: any) => sum + (Number(r?.score) || 0), 0) / results.length)
    : 0;

  return (
    <div className="space-y-6">
      <FadeIn>
        <div>
          <h1 className="font-display text-2xl font-bold tracking-tight">Validierungsergebnisse</h1>
          <p className="text-sm text-muted-foreground mt-1">Metriken, Ergebnisse und A/B-Test-Auswertungen im Überblick</p>
        </div>
      </FadeIn>

      {/* Summary KPIs */}
      <Stagger staggerDelay={0.1}>
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <StaggerItem>
            <Card>
              <CardContent className="p-5 flex items-center gap-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-emerald-500/15 text-emerald-400">
                  <CheckCircle2 className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-sm text-muted-foreground">Validiert</p>
                  <p className="font-display text-2xl font-bold">{validatedCount} / {results?.length ?? 0}</p>
                </div>
              </CardContent>
            </Card>
          </StaggerItem>
          <StaggerItem>
            <Card>
              <CardContent className="p-5 flex items-center gap-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-blue-500/15 text-blue-400">
                  <TrendingUp className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-sm text-muted-foreground">Ø Score</p>
                  <p className="font-display text-2xl font-bold">{avgScore?.toFixed?.(1) ?? '0'}/10</p>
                </div>
              </CardContent>
            </Card>
          </StaggerItem>
          <StaggerItem>
            <Card>
              <CardContent className="p-5 flex items-center gap-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-purple-500/15 text-purple-400">
                  <BarChart3 className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-sm text-muted-foreground">Erfolgsrate</p>
                  <p className="font-display text-2xl font-bold">
                    {results?.length > 0 ? Math.round((validatedCount / results.length) * 100) : 0}%
                  </p>
                </div>
              </CardContent>
            </Card>
          </StaggerItem>
        </div>
      </Stagger>

      {/* Charts */}
      <SlideIn from="bottom" delay={0.2}>
        <ValidationCharts results={results} />
      </SlideIn>

      {/* Result Cards */}
      <Stagger staggerDelay={0.05}>
        <div className="space-y-3">
          {loading ? (
            <div className="text-center text-muted-foreground py-12">Lade...</div>
          ) : (results?.length ?? 0) === 0 ? (
            <Card><CardContent className="py-12 text-center text-muted-foreground">Keine Validierungsergebnisse vorhanden</CardContent></Card>
          ) : (
            results.map((result: any) => (
              <StaggerItem key={result?.id}>
                <Card>
                  <CardContent className="p-5">
                    <div className="flex items-start gap-4">
                      <div className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-lg ${result?.validated ? 'bg-emerald-500/15 text-emerald-400' : 'bg-amber-500/15 text-amber-400'}`}>
                        {result?.validated ? <CheckCircle2 className="h-5 w-5" /> : <XCircle className="h-5 w-5" />}
                      </div>
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center gap-2 flex-wrap mb-1">
                          <span className="text-sm font-semibold">{result?.experiment?.hypothesis?.title ?? 'Unbekannt'}</span>
                          <StatusBadge status={result?.validated ? 'VALIDIERT' : 'ENTWURF'} />
                          {result?.score != null && (
                            <span className="text-xs font-mono text-muted-foreground">Score: {Number(result.score)?.toFixed?.(1) ?? '0'}/10</span>
                          )}
                        </div>
                        <p className="text-sm text-muted-foreground">{result?.conclusion ?? ''}</p>
                        {result?.metrics && (
                          <div className="flex flex-wrap gap-3 mt-3">
                            {Object.entries(result.metrics ?? {}).map(([key, val]: [string, any]) => (
                              <div key={key} className="text-xs bg-muted/50 px-2.5 py-1.5 rounded-md">
                                <span className="text-muted-foreground">{key}: </span>
                                <span className="font-medium font-mono">{typeof val === 'number' ? (val < 1 ? `${(val * 100).toFixed(0)}%` : val) : String(val ?? '')}</span>
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </StaggerItem>
            ))
          )}
        </div>
      </Stagger>
    </div>
  );
}
