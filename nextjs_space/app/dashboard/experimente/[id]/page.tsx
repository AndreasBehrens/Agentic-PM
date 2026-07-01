'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { StatusBadge } from '../../_components/status-badge';
import { FadeIn, SlideIn } from '@/components/ui/animate';
import { ArrowLeft, FlaskConical, Calendar, CheckCircle2, XCircle } from 'lucide-react';
import Link from 'next/link';

export default function ExperimentDetailPage() {
  const params = useParams();
  const router = useRouter();
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const id = params?.id as string;

  useEffect(() => {
    if (!id) return;
    fetch(`/api/experiments/${id}`)
      .then((r) => r.json())
      .then((d) => setData(d))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, [id]);

  const formatDate = (d: string | null | undefined) => {
    if (!d) return '-';
    try { return new Date(d).toLocaleDateString('de-DE', { day: '2-digit', month: 'long', year: 'numeric' }); } catch { return '-'; }
  };

  if (loading) return <div className="text-center py-12 text-muted-foreground">Lade...</div>;
  if (!data || data?.error) return <div className="text-center py-12 text-muted-foreground">Experiment nicht gefunden</div>;

  const results = data?.results ?? {};
  const validationResults = data?.validationResults ?? [];

  return (
    <div className="space-y-6">
      <FadeIn>
        <div className="flex items-center gap-3">
          <Button variant="ghost" size="icon" onClick={() => router.push('/dashboard/experimente')}>
            <ArrowLeft className="h-4 w-4" />
          </Button>
          <div className="flex-1">
            <div className="flex items-center gap-2">
              <FlaskConical className="h-5 w-5 text-blue-400" />
              <h1 className="font-display text-xl font-bold tracking-tight">{data?.type ?? 'Experiment'}</h1>
              <StatusBadge status={data?.status} />
            </div>
            {data?.hypothesis && (
              <Link href={`/dashboard/hypothesen/${data.hypothesis.id}`} className="text-sm hover:underline mt-1 block" style={{ color: '#60a5fa' }}>
                Hypothese: {data.hypothesis?.title ?? ''}
              </Link>
            )}
          </div>
        </div>
      </FadeIn>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-4">
          <SlideIn from="left">
            <Card>
              <CardHeader><CardTitle className="text-sm font-medium" style={{ color: '#a1a1aa' }}>Beschreibung</CardTitle></CardHeader>
              <CardContent><p className="text-sm leading-relaxed" style={{ color: '#d4d4d8' }}>{data?.description ?? 'Keine Beschreibung'}</p></CardContent>
            </Card>
          </SlideIn>

          {Object.keys(results ?? {}).length > 0 && (
            <SlideIn from="left" delay={0.1}>
              <Card>
                <CardHeader><CardTitle className="text-sm font-medium text-zinc-100">Ergebnisse (Rohdaten)</CardTitle></CardHeader>
                <CardContent>
                  <pre className="text-xs text-zinc-400 bg-zinc-900/70 p-4 rounded-lg overflow-auto font-mono max-h-[300px]">
                    {JSON.stringify(results, null, 2)}
                  </pre>
                </CardContent>
              </Card>
            </SlideIn>
          )}

          {validationResults?.length > 0 && (
            <SlideIn from="left" delay={0.2}>
              <Card>
                <CardHeader><CardTitle className="text-sm font-medium" style={{ color: '#a1a1aa' }}>Validierungsergebnisse</CardTitle></CardHeader>
                <CardContent className="space-y-3">
                  {validationResults.map((vr: any) => (
                    <div key={vr?.id} className="p-4 rounded-lg bg-accent/30">
                      <div className="flex items-center gap-2 mb-2">
                        {vr?.validated ? (
                          <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                        ) : (
                          <XCircle className="h-4 w-4 text-amber-400" />
                        )}
                        <span className="text-sm font-medium">{vr?.validated ? 'Validiert' : 'Nicht validiert'}</span>
                        {vr?.score != null && (
                          <span className="text-xs ml-auto" style={{ color: '#a1a1aa' }}>Score: {Number(vr.score)?.toFixed?.(1) ?? '0'}/10</span>
                        )}
                      </div>
                      <p className="text-sm" style={{ color: '#a1a1aa' }}>{vr?.conclusion ?? ''}</p>
                    </div>
                  ))}
                </CardContent>
              </Card>
            </SlideIn>
          )}
        </div>

        <div className="space-y-4">
          <SlideIn from="right">
            <Card>
              <CardHeader><CardTitle className="text-sm font-medium" style={{ color: '#a1a1aa' }}>Zeitraum</CardTitle></CardHeader>
              <CardContent className="space-y-3">
                <div className="flex items-center gap-3">
                  <Calendar className="h-4 w-4" style={{ color: '#a1a1aa' }} />
                  <div>
                    <p className="text-xs" style={{ color: '#a1a1aa' }}>Startdatum</p>
                    <p className="text-sm" style={{ color: '#d4d4d8' }}>{formatDate(data?.startDate)}</p>
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <Calendar className="h-4 w-4" style={{ color: '#a1a1aa' }} />
                  <div>
                    <p className="text-xs" style={{ color: '#a1a1aa' }}>Enddatum</p>
                    <p className="text-sm" style={{ color: '#d4d4d8' }}>{formatDate(data?.endDate)}</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </SlideIn>
        </div>
      </div>
    </div>
  );
}
