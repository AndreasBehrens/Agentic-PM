'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { StatusBadge } from '../../_components/status-badge';
import { FadeIn, SlideIn } from '@/components/ui/animate';
import { ArrowLeft, Target, Calendar, FlaskConical, CheckCircle2, Trash2, Edit } from 'lucide-react';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';
import Link from 'next/link';
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle, AlertDialogTrigger } from '@/components/ui/alert-dialog';

export default function HypothesisDetailPage() {
  const params = useParams();
  const router = useRouter();
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const id = params?.id as string;

  useEffect(() => {
    if (!id) return;
    fetch(`/api/hypotheses/${id}`)
      .then((r) => r.json())
      .then((d) => setData(d))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, [id]);

  const updateStatus = async (status: string) => {
    try {
      await fetch(`/api/hypotheses/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status }),
      });
      setData((prev: any) => ({ ...(prev ?? {}), status }));
      toast.success(`Status auf ${status} geändert`);
    } catch {
      toast.error('Aktualisierung fehlgeschlagen');
    }
  };

  const handleDelete = async () => {
    try {
      await fetch(`/api/hypotheses/${id}`, { method: 'DELETE' });
      toast.success('Hypothese gelöscht');
      router.push('/dashboard/hypothesen');
    } catch {
      toast.error('Löschen fehlgeschlagen');
    }
  };

  const formatDate = (d: string | null | undefined) => {
    if (!d) return '-';
    try { return new Date(d).toLocaleDateString('de-DE', { day: '2-digit', month: 'long', year: 'numeric' }); } catch { return '-'; }
  };

  if (loading) return <div className="text-center py-12 text-muted-foreground">Lade...</div>;
  if (!data || data?.error) return <div className="text-center py-12 text-muted-foreground">Hypothese nicht gefunden</div>;

  const experiments = data?.experiments ?? [];

  return (
    <div className="space-y-6">
      <FadeIn>
        <div className="flex items-center gap-3">
          <Button variant="ghost" size="icon" onClick={() => router.push('/dashboard/hypothesen')}>
            <ArrowLeft className="h-4 w-4" />
          </Button>
          <div className="flex-1">
            <h1 className="font-display text-xl font-bold tracking-tight">{data?.title ?? ''}</h1>
            <div className="flex items-center gap-2 mt-1">
              <StatusBadge status={data?.status} />
              <StatusBadge status={data?.priority} />
            </div>
          </div>
          <Select value={data?.status ?? 'ENTWURF'} onValueChange={updateStatus}>
            <SelectTrigger className="w-[160px]"><SelectValue /></SelectTrigger>
            <SelectContent>
              <SelectItem value="ENTWURF">Entwurf</SelectItem>
              <SelectItem value="AKTIV">Aktiv</SelectItem>
              <SelectItem value="VALIDIERT">Validiert</SelectItem>
              <SelectItem value="VERWORFEN">Verworfen</SelectItem>
            </SelectContent>
          </Select>
          <AlertDialog>
            <AlertDialogTrigger asChild>
              <Button variant="destructive" size="icon"><Trash2 className="h-4 w-4" /></Button>
            </AlertDialogTrigger>
            <AlertDialogContent>
              <AlertDialogHeader>
                <AlertDialogTitle>Hypothese löschen?</AlertDialogTitle>
                <AlertDialogDescription>Diese Aktion kann nicht rückgängig gemacht werden. Alle zugeordneten Experimente werden ebenfalls gelöscht.</AlertDialogDescription>
              </AlertDialogHeader>
              <AlertDialogFooter>
                <AlertDialogCancel>Abbrechen</AlertDialogCancel>
                <AlertDialogAction onClick={handleDelete}>Löschen</AlertDialogAction>
              </AlertDialogFooter>
            </AlertDialogContent>
          </AlertDialog>
        </div>
      </FadeIn>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-4">
          <SlideIn from="left">
            <Card>
              <CardHeader><CardTitle className="text-sm font-medium text-muted-foreground">Beschreibung</CardTitle></CardHeader>
              <CardContent><p className="text-sm leading-relaxed">{data?.description ?? ''}</p></CardContent>
            </Card>
          </SlideIn>

          <SlideIn from="left" delay={0.1}>
            <Card>
              <CardHeader><CardTitle className="text-sm font-medium text-muted-foreground">Erfolgskriterien</CardTitle></CardHeader>
              <CardContent><p className="text-sm leading-relaxed">{data?.successCriteria ?? '-'}</p></CardContent>
            </Card>
          </SlideIn>

          {/* Experiments */}
          <SlideIn from="left" delay={0.2}>
            <Card>
              <CardHeader>
                <CardTitle className="text-sm font-medium text-muted-foreground flex items-center gap-2">
                  <FlaskConical className="h-4 w-4" /> Zugeordnete Experimente ({experiments?.length ?? 0})
                </CardTitle>
              </CardHeader>
              <CardContent>
                {experiments?.length === 0 ? (
                  <p className="text-sm text-muted-foreground">Keine Experimente zugeordnet</p>
                ) : (
                  <div className="space-y-3">
                    {experiments.map((exp: any) => (
                      <Link key={exp?.id} href={`/dashboard/experimente/${exp?.id}`}>
                        <div className="flex items-center justify-between p-3 rounded-lg bg-accent/30 hover:bg-accent/50 transition-colors cursor-pointer">
                          <div>
                            <p className="text-sm font-medium">{exp?.type ?? ''}</p>
                            <p className="text-xs text-muted-foreground">{exp?.description ?? ''}</p>
                          </div>
                          <StatusBadge status={exp?.status} />
                        </div>
                      </Link>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </SlideIn>
        </div>

        <div className="space-y-4">
          <SlideIn from="right">
            <Card>
              <CardHeader><CardTitle className="text-sm font-medium text-muted-foreground">Details</CardTitle></CardHeader>
              <CardContent className="space-y-4">
                <div className="flex items-center gap-3">
                  <Target className="h-4 w-4 text-muted-foreground" />
                  <div>
                    <p className="text-xs text-muted-foreground">Zielgruppe</p>
                    <p className="text-sm">{data?.targetAudience ?? '-'}</p>
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <Calendar className="h-4 w-4 text-muted-foreground" />
                  <div>
                    <p className="text-xs text-muted-foreground">Erstellt am</p>
                    <p className="text-sm">{formatDate(data?.createdAt)}</p>
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <Calendar className="h-4 w-4 text-muted-foreground" />
                  <div>
                    <p className="text-xs text-muted-foreground">Aktualisiert am</p>
                    <p className="text-sm">{formatDate(data?.updatedAt)}</p>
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
