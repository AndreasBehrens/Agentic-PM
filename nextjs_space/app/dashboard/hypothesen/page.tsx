'use client';

import { useEffect, useState, useCallback } from 'react';
import Link from 'next/link';
import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { StatusBadge } from '../_components/status-badge';
import { FadeIn, Stagger, StaggerItem } from '@/components/ui/animate';
import { Plus, Search, Sparkles, Target, Calendar, ArrowRight, Filter } from 'lucide-react';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Label } from '@/components/ui/label';
import { Textarea } from '@/components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';

const STATUS_OPTIONS = ['ALLE', 'ENTWURF', 'AKTIV', 'VALIDIERT', 'VERWORFEN'];

export default function HypothesenPage() {
  const [hypotheses, setHypotheses] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('ALLE');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [form, setForm] = useState({ title: '', description: '', targetAudience: '', successCriteria: '', priority: 'MITTEL' });
  const [creating, setCreating] = useState(false);

  const fetchHypotheses = useCallback(() => {
    const params = new URLSearchParams();
    if (statusFilter !== 'ALLE') params.set('status', statusFilter);
    if (search) params.set('search', search);
    fetch(`/api/hypotheses?${params.toString()}`)
      .then((r) => r.json())
      .then((data) => setHypotheses(Array.isArray(data) ? data : []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, [statusFilter, search]);

  useEffect(() => {
    fetchHypotheses();
  }, [fetchHypotheses]);

  const handleCreate = async () => {
    if (!form.title || !form.description) {
      toast.error('Titel und Beschreibung sind erforderlich');
      return;
    }
    setCreating(true);
    try {
      const res = await fetch('/api/hypotheses', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      });
      if (!res.ok) throw new Error();
      toast.success('Hypothese erstellt');
      setDialogOpen(false);
      setForm({ title: '', description: '', targetAudience: '', successCriteria: '', priority: 'MITTEL' });
      fetchHypotheses();
    } catch {
      toast.error('Erstellen fehlgeschlagen');
    } finally {
      setCreating(false);
    }
  };

  const formatDate = (d: string | null | undefined) => {
    if (!d) return '';
    try { return new Date(d).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }); } catch { return ''; }
  };

  return (
    <div className="space-y-6">
      <FadeIn>
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <h1 className="font-display text-2xl font-bold tracking-tight">Hypothesen</h1>
            <p className="text-sm text-muted-foreground mt-1">Verwalten und verfolgen Sie Ihre Produkthypothesen</p>
          </div>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button><Plus className="h-4 w-4 mr-2" /> Neue Hypothese</Button>
            </DialogTrigger>
            <DialogContent className="max-w-lg">
              <DialogHeader>
                <DialogTitle className="font-display">Neue Hypothese erstellen</DialogTitle>
              </DialogHeader>
              <div className="space-y-4 mt-2">
                <div className="space-y-2">
                  <Label>Titel *</Label>
                  <Input placeholder="z.B. KI-Chat verbessert Conversion" value={form.title} onChange={(e: React.ChangeEvent<HTMLInputElement>) => setForm({ ...form, title: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Beschreibung *</Label>
                  <Textarea placeholder="Beschreiben Sie Ihre Hypothese..." rows={3} value={form.description} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setForm({ ...form, description: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Zielgruppe</Label>
                  <Input placeholder="z.B. B2B SaaS-Teams, 25-45 Jahre" value={form.targetAudience} onChange={(e: React.ChangeEvent<HTMLInputElement>) => setForm({ ...form, targetAudience: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Erfolgskriterien</Label>
                  <Textarea placeholder="z.B. Conversion steigt um 20%" rows={2} value={form.successCriteria} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setForm({ ...form, successCriteria: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Priorität</Label>
                  <Select value={form.priority} onValueChange={(v: string) => setForm({ ...form, priority: v })}>
                    <SelectTrigger><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem value="HOCH">Hoch</SelectItem>
                      <SelectItem value="MITTEL">Mittel</SelectItem>
                      <SelectItem value="NIEDRIG">Niedrig</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <Button className="w-full" onClick={handleCreate} disabled={creating}>
                  {creating ? 'Erstelle...' : 'Hypothese erstellen'}
                </Button>
              </div>
            </DialogContent>
          </Dialog>
        </div>
      </FadeIn>

      {/* Filters */}
      <div className="flex flex-col sm:flex-row gap-3">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Hypothesen durchsuchen..."
            className="pl-10"
            value={search}
            onChange={(e: React.ChangeEvent<HTMLInputElement>) => setSearch(e.target.value)}
          />
        </div>
        <div className="flex gap-2 flex-wrap">
          {STATUS_OPTIONS.map((s) => (
            <Button
              key={s}
              variant={statusFilter === s ? 'default' : 'outline'}
              size="sm"
              onClick={() => setStatusFilter(s)}
            >
              {s === 'ALLE' ? 'Alle' : s.charAt(0) + s.slice(1).toLowerCase()}
            </Button>
          ))}
        </div>
      </div>

      {/* List */}
      {loading ? (
        <div className="text-center text-muted-foreground py-12">Lade...</div>
      ) : (hypotheses?.length ?? 0) === 0 ? (
        <Card><CardContent className="py-12 text-center text-muted-foreground">Keine Hypothesen gefunden</CardContent></Card>
      ) : (
        <Stagger staggerDelay={0.05}>
          <div className="space-y-3">
            {hypotheses.map((h: any) => (
              <StaggerItem key={h?.id}>
                <Link href={`/dashboard/hypothesen/${h?.id}`}>
                  <Card className="hover:bg-accent/50 transition-colors cursor-pointer">
                    <CardContent className="p-5">
                      <div className="flex items-start justify-between gap-4">
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center gap-2 flex-wrap mb-1">
                            <Sparkles className="h-4 w-4 text-primary shrink-0" />
                            <h3 className="text-sm font-semibold truncate">{h?.title ?? 'Ohne Titel'}</h3>
                            <StatusBadge status={h?.status} />
                            <StatusBadge status={h?.priority} />
                          </div>
                          <p className="text-sm text-muted-foreground line-clamp-2 mt-1">{h?.description ?? ''}</p>
                          <div className="flex items-center gap-4 mt-2 text-xs text-muted-foreground">
                            <span className="flex items-center gap-1"><Target className="h-3 w-3" /> {h?.targetAudience ?? '-'}</span>
                            <span className="flex items-center gap-1"><Calendar className="h-3 w-3" /> {formatDate(h?.createdAt)}</span>
                            <span>{h?.experiments?.length ?? 0} Experiment(e)</span>
                          </div>
                        </div>
                        <ArrowRight className="h-4 w-4 text-muted-foreground shrink-0 mt-1" />
                      </div>
                    </CardContent>
                  </Card>
                </Link>
              </StaggerItem>
            ))}
          </div>
        </Stagger>
      )}
    </div>
  );
}
