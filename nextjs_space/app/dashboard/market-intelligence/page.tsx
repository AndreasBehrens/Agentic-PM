'use client';

import { useEffect, useState, useCallback } from 'react';
import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { StatusBadge } from '../_components/status-badge';
import { Badge } from '@/components/ui/badge';
import { FadeIn, Stagger, StaggerItem } from '@/components/ui/animate';
import { Globe, Search, Calendar, ExternalLink, Plus } from 'lucide-react';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Label } from '@/components/ui/label';
import { Textarea } from '@/components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';

const CATEGORIES = ['ALLE', 'TREND', 'WETTBEWERBER', 'ZIELGRUPPE'];

export default function MarketIntelligencePage() {
  const [insights, setInsights] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('ALLE');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [form, setForm] = useState({ title: '', content: '', category: 'TREND', tags: '' });
  const [creating, setCreating] = useState(false);
  const [expanded, setExpanded] = useState<string | null>(null);

  const fetchData = useCallback(() => {
    const params = new URLSearchParams();
    if (categoryFilter !== 'ALLE') params.set('category', categoryFilter);
    if (search) params.set('search', search);
    fetch(`/api/market-insights?${params.toString()}`)
      .then((r) => r.json())
      .then((data) => setInsights(Array.isArray(data) ? data : []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, [categoryFilter, search]);

  useEffect(() => { fetchData(); }, [fetchData]);

  const handleCreate = async () => {
    if (!form.title || !form.content || !form.category) {
      toast.error('Titel, Inhalt und Kategorie sind erforderlich');
      return;
    }
    setCreating(true);
    try {
      const res = await fetch('/api/market-insights', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...form,
          tags: form.tags?.split(',')?.map((t: string) => t?.trim())?.filter(Boolean) ?? [],
        }),
      });
      if (!res.ok) throw new Error();
      toast.success('Insight erstellt');
      setDialogOpen(false);
      setForm({ title: '', content: '', category: 'TREND', tags: '' });
      fetchData();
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
            <h1 className="font-display text-2xl font-bold tracking-tight">Market Intelligence</h1>
            <p className="text-sm text-muted-foreground mt-1">Trends, Wettbewerber-Analysen und Zielgruppen-Insights</p>
          </div>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button><Plus className="h-4 w-4 mr-2" /> Neuer Insight</Button>
            </DialogTrigger>
            <DialogContent className="max-w-lg">
              <DialogHeader><DialogTitle className="font-display">Neuen Market Insight erstellen</DialogTitle></DialogHeader>
              <div className="space-y-4 mt-2">
                <div className="space-y-2">
                  <Label>Kategorie *</Label>
                  <Select value={form.category} onValueChange={(v: string) => setForm({ ...form, category: v })}>
                    <SelectTrigger><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem value="TREND">Trend</SelectItem>
                      <SelectItem value="WETTBEWERBER">Wettbewerber</SelectItem>
                      <SelectItem value="ZIELGRUPPE">Zielgruppe</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label>Titel *</Label>
                  <Input placeholder="Insight-Titel" value={form.title} onChange={(e: React.ChangeEvent<HTMLInputElement>) => setForm({ ...form, title: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Inhalt *</Label>
                  <Textarea placeholder="Beschreiben Sie den Insight..." rows={4} value={form.content} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setForm({ ...form, content: e.target.value })} />
                </div>
                <div className="space-y-2">
                  <Label>Tags (kommagetrennt)</Label>
                  <Input placeholder="KI, Trend, SaaS" value={form.tags} onChange={(e: React.ChangeEvent<HTMLInputElement>) => setForm({ ...form, tags: e.target.value })} />
                </div>
                <Button className="w-full" onClick={handleCreate} disabled={creating}>
                  {creating ? 'Erstelle...' : 'Insight erstellen'}
                </Button>
              </div>
            </DialogContent>
          </Dialog>
        </div>
      </FadeIn>

      <div className="flex flex-col sm:flex-row gap-3">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input placeholder="Insights durchsuchen..." className="pl-10" value={search} onChange={(e: React.ChangeEvent<HTMLInputElement>) => setSearch(e.target.value)} />
        </div>
        <div className="flex gap-2 flex-wrap">
          {CATEGORIES.map((c) => (
            <Button key={c} variant={categoryFilter === c ? 'default' : 'outline'} size="sm" onClick={() => setCategoryFilter(c)}>
              {c === 'ALLE' ? 'Alle' : c.charAt(0) + c.slice(1).toLowerCase()}
            </Button>
          ))}
        </div>
      </div>

      {loading ? (
        <div className="text-center text-muted-foreground py-12">Lade...</div>
      ) : (insights?.length ?? 0) === 0 ? (
        <Card><CardContent className="py-12 text-center text-muted-foreground">Keine Insights gefunden</CardContent></Card>
      ) : (
        <Stagger staggerDelay={0.05}>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {insights.map((insight: any) => (
              <StaggerItem key={insight?.id}>
                <Card
                  className="cursor-pointer hover:bg-accent/50 transition-colors h-full"
                  onClick={() => setExpanded(expanded === insight?.id ? null : insight?.id)}
                >
                  <CardContent className="p-5">
                    <div className="flex items-start gap-3">
                      <Globe className="h-5 w-5 text-primary shrink-0 mt-0.5" />
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center gap-2 flex-wrap mb-1">
                          <StatusBadge status={insight?.category} />
                          <span className="text-xs flex items-center gap-1" style={{ color: '#a1a1aa' }}>
                            <Calendar className="h-3 w-3" /> {formatDate(insight?.createdAt)}
                          </span>
                        </div>
                        <h3 className="text-sm font-semibold" style={{ color: '#e4e4e7' }}>{insight?.title ?? ''}</h3>
                        <p className={`text-sm mt-1 ${expanded === insight?.id ? '' : 'line-clamp-3'}`} style={{ color: '#a1a1aa' }}>
                          {insight?.content ?? ''}
                        </p>
                        <div className="flex flex-wrap gap-1.5 mt-3">
                          {(insight?.tags ?? []).map((tag: string, i: number) => (
                            <Badge key={i} variant="secondary" className="text-[10px]" style={{ color: '#a1a1aa', backgroundColor: 'rgba(63,63,70,0.5)' }}>{tag}</Badge>
                          ))}
                        </div>
                        {expanded === insight?.id && (insight?.sources as any[])?.length > 0 && (
                          <div className="mt-3 pt-3 border-t border-border/30">
                            <p className="text-xs font-medium text-muted-foreground mb-1">Quellen:</p>
                            {(insight?.sources as any[])?.map((src: any, i: number) => (
                              <div key={i} className="flex items-center gap-1 text-xs text-primary">
                                <ExternalLink className="h-3 w-3" />
                                <span>{src?.name ?? src?.url ?? ''}</span>
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </StaggerItem>
            ))}
          </div>
        </Stagger>
      )}
    </div>
  );
}
