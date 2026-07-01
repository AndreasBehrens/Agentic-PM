'use client';

import { useEffect, useState, useCallback } from 'react';
import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { FadeIn, Stagger, StaggerItem } from '@/components/ui/animate';
import {
  Globe, Eye, MousePointerClick, TrendingUp, Copy, ToggleLeft, ToggleRight,
  Trash2, Mail, ExternalLink, Share2, Linkedin, MessageCircle, ChevronDown, ChevronUp,
  Pencil, Plus, X, Zap, Settings2,
} from 'lucide-react';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Switch } from '@/components/ui/switch';
import {
  Select, SelectContent, SelectItem, SelectTrigger, SelectValue,
} from '@/components/ui/select';
import { getExperimentTypeLabel } from '@/lib/experiment-types';
import { toast } from 'sonner';
import Link from 'next/link';
import {
  AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent,
  AlertDialogDescription, AlertDialogFooter, AlertDialogHeader,
  AlertDialogTitle, AlertDialogTrigger,
} from '@/components/ui/alert-dialog';
import {
  Dialog, DialogContent, DialogHeader, DialogTitle, DialogDescription,
} from '@/components/ui/dialog';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Textarea } from '@/components/ui/textarea';

interface PricingTier {
  name: string;
  price: string;
  period?: string;
  features?: string[];
  highlighted?: boolean;
}

interface LandingPageItem {
  id: string;
  slug: string;
  title: string;
  headline: string;
  subheadline: string | null;
  ctaText: string;
  published: boolean;
  views: number;
  uniqueVisitors: number;
  ctaClicks: number;
  conversions: number;
  microConversions: number;
  avgTimeOnPage: number;
  bounceCount: number;
  brandColor: string;
  channelStats: Record<string, { views: number; ctaClicks: number; conversions: number; micro?: number }> | null;
  createdAt: string;
  // --- Konfigurierbare Felder (#1/#2/#4) ---
  ctaMode: string | null;
  pricingTiers: PricingTier[] | null;
  bookingUrl: string | null;
  transparencyMode: boolean;
  experimentStage: string | null;
  valueProposition: string | null;
  nextSteps: string[] | null;
  leadMagnetTitle: string | null;
  leadMagnetUrl: string | null;
  waitlistEnabled: boolean;
  waitlistBase: number;
  experiment: {
    id: string;
    type: string;
    status: string;
    hypothesis: { id: string; title: string; status: string };
  };
  _count: { leads: number };
}

const CHANNEL_LABELS: Record<string, string> = {
  direct: 'Direkt',
  linkedin: 'LinkedIn',
  xing: 'Xing',
  x: 'X / Twitter',
  twitter: 'X / Twitter',
  whatsapp: 'WhatsApp',
  email: 'E-Mail',
  newsletter: 'Newsletter',
};

function channelLabel(key: string) {
  return CHANNEL_LABELS[key] || key.charAt(0).toUpperCase() + key.slice(1);
}

export default function LandingPagesPage() {
  const [pages, setPages] = useState<LandingPageItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [outreachPage, setOutreachPage] = useState<LandingPageItem | null>(null);
  const [editPage, setEditPage] = useState<LandingPageItem | null>(null);
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});

  const fetchPages = useCallback(async () => {
    try {
      const res = await fetch('/api/landing-pages');
      if (res.ok) setPages(await res.json());
    } catch { /* ignore */ }
    setLoading(false);
  }, []);

  useEffect(() => { fetchPages(); }, [fetchPages]);

  const togglePublish = async (id: string, current: boolean) => {
    try {
      await fetch(`/api/landing-pages/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ published: !current }),
      });
      toast.success(current ? 'Landing Page deaktiviert' : 'Landing Page veröffentlicht');
      fetchPages();
    } catch {
      toast.error('Fehler beim Aktualisieren');
    }
  };

  const deletePage = async (id: string) => {
    try {
      await fetch(`/api/landing-pages/${id}`, { method: 'DELETE' });
      toast.success('Landing Page gelöscht');
      fetchPages();
    } catch {
      toast.error('Fehler beim Löschen');
    }
  };

  const copyUrl = (slug: string) => {
    const url = `${window.location.origin}/lp/${slug}`;
    navigator.clipboard.writeText(url);
    toast.success('URL kopiert!');
  };

  // Aggregate KPIs
  const totalViews = pages.reduce((s, p) => s + p.views, 0);
  const totalConversions = pages.reduce((s, p) => s + p.conversions, 0);
  const totalLeads = pages.reduce((s, p) => s + p._count.leads, 0);
  const avgConvRate = totalViews > 0 ? ((totalConversions / totalViews) * 100).toFixed(1) : '0';
  const publishedCount = pages.filter(p => p.published).length;

  if (loading) {
    return (
      <div className="p-6 space-y-6">
        <div className="h-8 w-48 bg-muted animate-pulse rounded" />
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {[1,2,3,4].map(i => <div key={i} className="h-24 bg-muted animate-pulse rounded-xl" />)}
        </div>
      </div>
    );
  }

  return (
    <div className="p-6 space-y-8">
      <FadeIn>
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold">Landing Pages</h1>
            <p className="text-sm mt-1" style={{ color: '#a1a1aa' }}>Echte Test-Seiten mit Live-Tracking &amp; Kanal-Attribution</p>
          </div>
          <div className="flex items-center gap-2 text-sm" style={{ color: '#a1a1aa' }}>
            <Globe className="w-4 h-4" />
            {publishedCount} aktiv · {pages.length} gesamt
          </div>
        </div>
      </FadeIn>

      {/* KPI Row */}
      <FadeIn delay={0.1}>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <Card className="bg-card/50 border-border/50">
            <CardContent className="p-4">
              <div className="flex items-center gap-2 text-sm mb-1" style={{ color: '#a1a1aa' }}>
                <Eye className="w-4 h-4" /> Aufrufe
              </div>
              <p className="text-2xl font-bold">{totalViews.toLocaleString('de-DE')}</p>
            </CardContent>
          </Card>
          <Card className="bg-card/50 border-border/50">
            <CardContent className="p-4">
              <div className="flex items-center gap-2 text-sm mb-1" style={{ color: '#a1a1aa' }}>
                <MousePointerClick className="w-4 h-4" /> Conversions
              </div>
              <p className="text-2xl font-bold">{totalConversions.toLocaleString('de-DE')}</p>
            </CardContent>
          </Card>
          <Card className="bg-card/50 border-border/50">
            <CardContent className="p-4">
              <div className="flex items-center gap-2 text-sm mb-1" style={{ color: '#a1a1aa' }}>
                <TrendingUp className="w-4 h-4" /> Conv. Rate
              </div>
              <p className="text-2xl font-bold">{avgConvRate}%</p>
            </CardContent>
          </Card>
          <Card className="bg-card/50 border-border/50">
            <CardContent className="p-4">
              <div className="flex items-center gap-2 text-sm mb-1" style={{ color: '#a1a1aa' }}>
                <Mail className="w-4 h-4" /> Leads
              </div>
              <p className="text-2xl font-bold">{totalLeads.toLocaleString('de-DE')}</p>
            </CardContent>
          </Card>
        </div>
      </FadeIn>

      {/* Landing Pages Grid */}
      {pages.length === 0 ? (
        <FadeIn delay={0.2}>
          <Card className="bg-card/50 border-border/50">
            <CardContent className="p-12 text-center">
              <Globe className="w-12 h-12 mx-auto mb-4 opacity-30" />
              <h3 className="text-lg font-semibold mb-2">Noch keine Landing Pages</h3>
              <p className="text-sm" style={{ color: '#a1a1aa' }}>
                Der Landing Page Agent generiert automatisch Landing Pages für Ihre Experimente.
                Sobald der nächste Lauf stattfindet, erscheinen sie hier.
              </p>
            </CardContent>
          </Card>
        </FadeIn>
      ) : (
        <Stagger>
          <div className="space-y-4">
            {pages.map(page => {
              const convRate = page.views > 0 ? ((page.conversions / page.views) * 100).toFixed(1) : '0';
              const ctrRate = page.views > 0 ? ((page.ctaClicks / page.views) * 100).toFixed(1) : '0';
              const channels = page.channelStats ? Object.entries(page.channelStats).sort((a, b) => b[1].views - a[1].views) : [];
              const isOpen = !!expanded[page.id];

              return (
                <StaggerItem key={page.id}>
                  <Card className="bg-card/50 border-border/50 hover:border-border transition-colors">
                    <CardContent className="p-5">
                      <div className="flex flex-col lg:flex-row lg:items-start gap-4">
                        {/* Left: Info */}
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center gap-3 mb-2">
                            <div className="w-3 h-3 rounded-full flex-shrink-0" style={{ backgroundColor: page.brandColor }} />
                            <h3 className="text-lg font-semibold truncate">{page.title}</h3>
                            {page.published ? (
                              <span className="text-xs px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-400 flex-shrink-0">Live</span>
                            ) : (
                              <span className="text-xs px-2 py-0.5 rounded-full bg-zinc-700/50 text-zinc-400 flex-shrink-0">Entwurf</span>
                            )}
                          </div>
                          <p className="text-sm mb-2 truncate" style={{ color: '#a1a1aa' }}>{page.headline}</p>
                          <div className="flex items-center gap-4 text-xs" style={{ color: '#71717a' }}>
                            <Link href={`/dashboard/hypothesen/${page.experiment.hypothesis.id}`} className="hover:text-blue-400 transition-colors">
                              Hypothese: {page.experiment.hypothesis.title.substring(0, 50)}...
                            </Link>
                          </div>
                        </div>

                        {/* Center: Metrics */}
                        <div className="flex items-center gap-6 text-center flex-shrink-0">
                          <div>
                            <p className="text-lg font-bold">{page.views}</p>
                            <p className="text-xs" style={{ color: '#71717a' }}>Aufrufe</p>
                          </div>
                          <div>
                            <p className="text-lg font-bold">{ctrRate}%</p>
                            <p className="text-xs" style={{ color: '#71717a' }}>CTR</p>
                          </div>
                          <div>
                            <p className="text-lg font-bold" style={{ color: page.conversions > 0 ? '#34d399' : undefined }}>{convRate}%</p>
                            <p className="text-xs" style={{ color: '#71717a' }}>Conv.</p>
                          </div>
                          <div>
                            <p className="text-lg font-bold" style={{ color: page.microConversions > 0 ? '#a78bfa' : undefined }}>{page.microConversions ?? 0}</p>
                            <p className="text-xs flex items-center gap-1" style={{ color: '#71717a' }}><Zap className="w-3 h-3" />Micro</p>
                          </div>
                          <div>
                            <p className="text-lg font-bold">{page._count.leads}</p>
                            <p className="text-xs" style={{ color: '#71717a' }}>Leads</p>
                          </div>
                          <div>
                            <p className="text-lg font-bold">{Math.round(page.avgTimeOnPage)}s</p>
                            <p className="text-xs" style={{ color: '#71717a' }}>Ø Zeit</p>
                          </div>
                        </div>

                        {/* Right: Actions */}
                        <div className="flex items-center gap-1 flex-shrink-0">
                          <Button variant="ghost" size="icon" onClick={() => setEditPage(page)} title="Bearbeiten">
                            <Pencil className="w-4 h-4 text-violet-400" />
                          </Button>
                          <Button variant="ghost" size="icon" onClick={() => setOutreachPage(page)} title="Teilen / Outreach">
                            <Share2 className="w-4 h-4 text-sky-400" />
                          </Button>
                          <Button variant="ghost" size="icon" onClick={() => copyUrl(page.slug)} title="URL kopieren">
                            <Copy className="w-4 h-4" />
                          </Button>
                          {page.published && (
                            <Button variant="ghost" size="icon" asChild title="Seite öffnen">
                              <a href={`/lp/${page.slug}`} target="_blank" rel="noopener noreferrer">
                                <ExternalLink className="w-4 h-4" />
                              </a>
                            </Button>
                          )}
                          <Button
                            variant="ghost"
                            size="icon"
                            onClick={() => togglePublish(page.id, page.published)}
                            title={page.published ? 'Deaktivieren' : 'Veröffentlichen'}
                          >
                            {page.published ? <ToggleRight className="w-4 h-4 text-emerald-400" /> : <ToggleLeft className="w-4 h-4" />}
                          </Button>
                          <AlertDialog>
                            <AlertDialogTrigger asChild>
                              <Button variant="ghost" size="icon" title="Löschen">
                                <Trash2 className="w-4 h-4 text-red-400" />
                              </Button>
                            </AlertDialogTrigger>
                            <AlertDialogContent>
                              <AlertDialogHeader>
                                <AlertDialogTitle>Landing Page löschen?</AlertDialogTitle>
                                <AlertDialogDescription>
                                  Diese Aktion kann nicht rückgängig gemacht werden. Alle Tracking-Daten und Leads gehen verloren.
                                </AlertDialogDescription>
                              </AlertDialogHeader>
                              <AlertDialogFooter>
                                <AlertDialogCancel>Abbrechen</AlertDialogCancel>
                                <AlertDialogAction onClick={() => deletePage(page.id)} className="bg-red-600 hover:bg-red-700">
                                  Endgültig löschen
                                </AlertDialogAction>
                              </AlertDialogFooter>
                            </AlertDialogContent>
                          </AlertDialog>
                        </div>
                      </div>

                      {/* Channel breakdown toggle */}
                      {channels.length > 0 && (
                        <div className="mt-4 pt-4 border-t border-border/40">
                          <button
                            onClick={() => setExpanded(e => ({ ...e, [page.id]: !e[page.id] }))}
                            className="flex items-center gap-1.5 text-xs font-medium transition-colors hover:text-sky-400"
                            style={{ color: '#a1a1aa' }}
                          >
                            {isOpen ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                            Kanal-Attribution ({channels.length} {channels.length === 1 ? 'Kanal' : 'Kanäle'})
                          </button>
                          {isOpen && (
                            <div className="mt-3 overflow-x-auto">
                              <table className="w-full text-xs">
                                <thead>
                                  <tr style={{ color: '#71717a' }} className="text-left">
                                    <th className="font-medium pb-2 pr-4">Kanal</th>
                                    <th className="font-medium pb-2 pr-4 text-right">Aufrufe</th>
                                    <th className="font-medium pb-2 pr-4 text-right">CTA-Klicks</th>
                                    <th className="font-medium pb-2 pr-4 text-right">Micro</th>
                                    <th className="font-medium pb-2 pr-4 text-right">Conversions</th>
                                    <th className="font-medium pb-2 text-right">Conv. Rate</th>
                                  </tr>
                                </thead>
                                <tbody>
                                  {channels.map(([key, s]) => {
                                    const cr = s.views > 0 ? ((s.conversions / s.views) * 100).toFixed(1) : '0';
                                    return (
                                      <tr key={key} className="border-t border-border/30">
                                        <td className="py-2 pr-4 font-medium" style={{ color: '#e4e4e7' }}>{channelLabel(key)}</td>
                                        <td className="py-2 pr-4 text-right" style={{ color: '#d4d4d8' }}>{s.views}</td>
                                        <td className="py-2 pr-4 text-right" style={{ color: '#d4d4d8' }}>{s.ctaClicks}</td>
                                        <td className="py-2 pr-4 text-right" style={{ color: '#c4b5fd' }}>{s.micro ?? 0}</td>
                                        <td className="py-2 pr-4 text-right" style={{ color: '#d4d4d8' }}>{s.conversions}</td>
                                        <td className="py-2 text-right font-semibold" style={{ color: s.conversions > 0 ? '#34d399' : '#a1a1aa' }}>{cr}%</td>
                                      </tr>
                                    );
                                  })}
                                </tbody>
                              </table>
                            </div>
                          )}
                        </div>
                      )}
                    </CardContent>
                  </Card>
                </StaggerItem>
              );
            })}
          </div>
        </Stagger>
      )}

      {/* Outreach Dialog */}
      <OutreachDialog page={outreachPage} onClose={() => setOutreachPage(null)} />

      {/* Edit / Pflegemaske Dialog */}
      <EditDialog page={editPage} onClose={() => setEditPage(null)} onSaved={() => { setEditPage(null); fetchPages(); }} />
    </div>
  );
}

/* ---------------- Outreach Dialog ---------------- */

type Channel = { key: string; label: string; icon: React.ReactNode; shareUrl: (text: string, url: string) => string };

function OutreachDialog({ page, onClose }: { page: LandingPageItem | null; onClose: () => void }) {
  const origin = typeof window !== 'undefined' ? window.location.origin : '';

  if (!page) return null;

  const buildUrl = (src: string) => `${origin}/lp/${page.slug}?src=${src}`;

  const headline = page.headline;
  const sub = page.subheadline || '';
  const cta = page.ctaText || 'Jetzt mehr erfahren';

  const linkedinText =
`💡 ${headline}

${sub}

Wir testen gerade ein neues Konzept und suchen ehrliches Feedback von Praktikern. Wenn dich das Thema betrifft, schau dir die Seite an und sag uns deine Meinung:

👉 ${buildUrl('linkedin')}

#ProductManagement #Innovation #LeanStartup`;

  const xingText =
`${headline}

${sub}

Wir validieren gerade diese Idee und freuen uns über Feedback aus der Praxis:
${buildUrl('xing')}`;

  const xText =
`${headline} ${sub ? '– ' + sub : ''}

${buildUrl('x')}`;

  const emailSubject = headline;
  const emailBody =
`Hallo,

wir arbeiten gerade an einer neuen Lösung: ${headline}

${sub}

Ich würde mich sehr über deine kurze Einschätzung freuen. Hier gibt es alle Infos (dauert keine 2 Minuten):
${buildUrl('email')}

Danke dir & viele Grüße`;

  const whatsappText =
`${headline}
${sub}

Schau mal: ${buildUrl('whatsapp')}`;

  const channels: Channel[] = [
    {
      key: 'linkedin', label: 'LinkedIn', icon: <Linkedin className="w-4 h-4" />,
      shareUrl: (_t, url) => `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`,
    },
    {
      key: 'xing', label: 'Xing', icon: <Share2 className="w-4 h-4" />,
      shareUrl: (_t, url) => `https://www.xing.com/spi/shares/new?url=${encodeURIComponent(url)}`,
    },
    {
      key: 'x', label: 'X / Twitter', icon: <MessageCircle className="w-4 h-4" />,
      shareUrl: (t, url) => `https://twitter.com/intent/tweet?text=${encodeURIComponent(t)}&url=${encodeURIComponent(url)}`,
    },
    {
      key: 'whatsapp', label: 'WhatsApp', icon: <MessageCircle className="w-4 h-4" />,
      shareUrl: (t) => `https://wa.me/?text=${encodeURIComponent(t)}`,
    },
    {
      key: 'email', label: 'E-Mail', icon: <Mail className="w-4 h-4" />,
      shareUrl: (t) => `mailto:?subject=${encodeURIComponent(emailSubject)}&body=${encodeURIComponent(t)}`,
    },
  ];

  const textFor: Record<string, string> = {
    linkedin: linkedinText, xing: xingText, x: xText, whatsapp: whatsappText, email: emailBody,
  };

  const copyText = (t: string) => {
    navigator.clipboard.writeText(t);
    toast.success('Text in Zwischenablage kopiert!');
  };
  const copyLink = (src: string) => {
    navigator.clipboard.writeText(buildUrl(src));
    toast.success('Getrackten Link kopiert!');
  };

  return (
    <Dialog open={!!page} onOpenChange={(o) => { if (!o) onClose(); }}>
      <DialogContent className="max-w-2xl max-h-[85vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle className="flex items-center gap-2">
            <Share2 className="w-5 h-5 text-sky-400" /> Outreach &amp; Teilen
          </DialogTitle>
          <DialogDescription>
            Fertige Beiträge mit getrackten Links. Jeder Kanal hat einen eigenen <code>?src=</code>-Parameter,
            damit du im Dashboard genau siehst, woher die Besucher &amp; Conversions kommen.
          </DialogDescription>
        </DialogHeader>

        <Tabs defaultValue="linkedin" className="w-full">
          <TabsList className="grid grid-cols-5 w-full">
            {channels.map(c => (
              <TabsTrigger key={c.key} value={c.key} className="text-xs gap-1">
                {c.icon}<span className="hidden sm:inline">{c.label}</span>
              </TabsTrigger>
            ))}
          </TabsList>

          {channels.map(c => {
            const text = textFor[c.key];
            return (
              <TabsContent key={c.key} value={c.key} className="space-y-3 mt-4">
                <div className="flex items-center justify-between gap-2">
                  <div className="text-xs font-mono px-2 py-1 rounded bg-muted/50 truncate" style={{ color: '#a1a1aa' }}>
                    {buildUrl(c.key)}
                  </div>
                  <Button variant="outline" size="sm" className="flex-shrink-0" onClick={() => copyLink(c.key)}>
                    <Copy className="w-3.5 h-3.5 mr-1" /> Link
                  </Button>
                </div>
                <Textarea value={text} readOnly rows={c.key === 'x' || c.key === 'whatsapp' ? 5 : 10} className="text-sm resize-none" />
                <div className="flex items-center gap-2">
                  <Button size="sm" onClick={() => copyText(text)}>
                    <Copy className="w-3.5 h-3.5 mr-1" /> Text kopieren
                  </Button>
                  <Button size="sm" variant="secondary" asChild>
                    <a href={c.shareUrl(text, buildUrl(c.key))} target="_blank" rel="noopener noreferrer">
                      {c.icon}<span className="ml-1">In {c.label} öffnen</span>
                    </a>
                  </Button>
                </div>
              </TabsContent>
            );
          })}
        </Tabs>
      </DialogContent>
    </Dialog>
  );
}

/* ---------------- Edit / Pflegemaske Dialog ---------------- */

const CTA_MODE_OPTIONS = [
  { value: 'auto', label: 'Automatisch (nach Experiment-Typ)' },
  { value: 'waitlist', label: 'Warteliste (E-Mail sammeln)' },
  { value: 'pricing', label: 'Preistest (Preisstufen auswählen)' },
  { value: 'booking', label: 'Terminbuchung (Kalender-Link)' },
];

function EditDialog({ page, onClose, onSaved }: { page: LandingPageItem | null; onClose: () => void; onSaved: () => void }) {
  const [saving, setSaving] = useState(false);
  // Basis / Wert-Austausch
  const [ctaText, setCtaText] = useState('');
  const [ctaMode, setCtaMode] = useState('auto');
  const [bookingUrl, setBookingUrl] = useState('');
  const [tiers, setTiers] = useState<PricingTier[]>([]);
  const [transparencyMode, setTransparencyMode] = useState(true);
  const [experimentStage, setExperimentStage] = useState('');
  const [valueProposition, setValueProposition] = useState('');
  const [nextStepsText, setNextStepsText] = useState('');
  const [leadMagnetTitle, setLeadMagnetTitle] = useState('');
  const [leadMagnetUrl, setLeadMagnetUrl] = useState('');
  const [waitlistEnabled, setWaitlistEnabled] = useState(true);
  const [waitlistBase, setWaitlistBase] = useState('0');

  useEffect(() => {
    if (!page) return;
    setCtaText(page.ctaText || '');
    setCtaMode(page.ctaMode || 'auto');
    setBookingUrl(page.bookingUrl || '');
    setTiers(Array.isArray(page.pricingTiers) ? page.pricingTiers.map(t => ({ ...t })) : []);
    setTransparencyMode(page.transparencyMode !== false);
    setExperimentStage(page.experimentStage || '');
    setValueProposition(page.valueProposition || '');
    setNextStepsText(Array.isArray(page.nextSteps) ? page.nextSteps.join('\n') : '');
    setLeadMagnetTitle(page.leadMagnetTitle || '');
    setLeadMagnetUrl(page.leadMagnetUrl || '');
    setWaitlistEnabled(page.waitlistEnabled !== false);
    setWaitlistBase(String(page.waitlistBase ?? 0));
  }, [page]);

  if (!page) return null;

  const addTier = () => setTiers(t => [...t, { name: '', price: '', period: '', features: [], highlighted: false }]);
  const removeTier = (i: number) => setTiers(t => t.filter((_, idx) => idx !== i));
  const updateTier = (i: number, patch: Partial<PricingTier>) =>
    setTiers(t => t.map((tier, idx) => (idx === i ? { ...tier, ...patch } : tier)));

  const save = async () => {
    setSaving(true);
    const cleanTiers = tiers
      .filter(t => t.name.trim() && t.price.trim())
      .map(t => ({
        name: t.name.trim(),
        price: t.price.trim(),
        period: t.period?.trim() || undefined,
        highlighted: !!t.highlighted,
        features: (Array.isArray(t.features) ? t.features : [])
          .map(f => (typeof f === 'string' ? f.trim() : ''))
          .filter(Boolean),
      }));
    const nextSteps = nextStepsText.split('\n').map(s => s.trim()).filter(Boolean);
    const body = {
      ctaText: ctaText.trim() || 'Jetzt starten',
      ctaMode: ctaMode === 'auto' ? null : ctaMode,
      bookingUrl: bookingUrl.trim() || null,
      pricingTiers: cleanTiers.length > 0 ? cleanTiers : null,
      transparencyMode,
      experimentStage: experimentStage.trim() || null,
      valueProposition: valueProposition.trim() || null,
      nextSteps: nextSteps.length > 0 ? nextSteps : null,
      leadMagnetTitle: leadMagnetTitle.trim() || null,
      leadMagnetUrl: leadMagnetUrl.trim() || null,
      waitlistEnabled,
      waitlistBase: parseInt(waitlistBase, 10) || 0,
    };
    try {
      const res = await fetch(`/api/landing-pages/${page.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      if (res.ok) {
        toast.success('Landing Page aktualisiert');
        onSaved();
      } else {
        toast.error('Speichern fehlgeschlagen');
      }
    } catch {
      toast.error('Speichern fehlgeschlagen');
    }
    setSaving(false);
  };

  return (
    <Dialog open={!!page} onOpenChange={(o) => { if (!o) onClose(); }}>
      <DialogContent className="max-w-2xl max-h-[88vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle className="flex items-center gap-2">
            <Settings2 className="w-5 h-5 text-violet-400" /> Landing Page bearbeiten
          </DialogTitle>
          <DialogDescription>
            Steuern Sie CTA-Verhalten, Preisstufen und den Wert-Austausch. Änderungen wirken sofort auf der öffentlichen Seite.
            <span className="block mt-1 text-xs">Experiment-Typ: <strong>{getExperimentTypeLabel(page.experiment.type)}</strong></span>
          </DialogDescription>
        </DialogHeader>

        <Tabs defaultValue="cta" className="w-full">
          <TabsList className="grid grid-cols-2 w-full">
            <TabsTrigger value="cta">CTA &amp; Conversion</TabsTrigger>
            <TabsTrigger value="value">Wert &amp; Transparenz</TabsTrigger>
          </TabsList>

          {/* Tab 1: CTA & Conversion */}
          <TabsContent value="cta" className="space-y-5 mt-4">
            <div className="space-y-2">
              <Label>Button-Text (CTA)</Label>
              <Input value={ctaText} onChange={e => setCtaText(e.target.value)} placeholder="z. B. Frühzugang sichern" />
            </div>

            <div className="space-y-2">
              <Label>CTA-Modus</Label>
              <Select value={ctaMode} onValueChange={setCtaMode}>
                <SelectTrigger><SelectValue /></SelectTrigger>
                <SelectContent>
                  {CTA_MODE_OPTIONS.map(o => <SelectItem key={o.value} value={o.value}>{o.label}</SelectItem>)}
                </SelectContent>
              </Select>
              <p className="text-xs" style={{ color: '#71717a' }}>
                „Automatisch" leitet den Modus aus dem Experiment-Typ ab. Fehlen die nötigen Daten (Preisstufen bzw. Buchungs-Link), fällt die Seite sicher auf die Warteliste zurück.
              </p>
            </div>

            {/* Booking */}
            <div className="space-y-2">
              <Label>Buchungs-Link (für Terminbuchung)</Label>
              <Input value={bookingUrl} onChange={e => setBookingUrl(e.target.value)} placeholder="https://cal.com/... oder Calendly-Link" />
            </div>

            {/* Pricing tiers */}
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <Label>Preisstufen (für Preistest)</Label>
                <Button type="button" variant="outline" size="sm" onClick={addTier}>
                  <Plus className="w-3.5 h-3.5 mr-1" /> Stufe
                </Button>
              </div>
              {tiers.length === 0 && (
                <p className="text-xs" style={{ color: '#71717a' }}>Noch keine Preisstufen. Fügen Sie mind. eine hinzu, um den Preistest-Modus zu aktivieren.</p>
              )}
              {tiers.map((tier, i) => (
                <div key={i} className="rounded-xl border border-border/60 p-3 space-y-2 bg-card/40">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold" style={{ color: '#a1a1aa' }}>Stufe {i + 1}</span>
                    <Button type="button" variant="ghost" size="icon" className="h-7 w-7" onClick={() => removeTier(i)}>
                      <X className="w-3.5 h-3.5 text-red-400" />
                    </Button>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                    <Input value={tier.name} onChange={e => updateTier(i, { name: e.target.value })} placeholder="Name (z. B. Pro)" />
                    <Input value={tier.price} onChange={e => updateTier(i, { price: e.target.value })} placeholder="Preis (z. B. 49 €)" />
                    <Input value={tier.period || ''} onChange={e => updateTier(i, { period: e.target.value })} placeholder="Zeitraum (z. B. Monat)" />
                  </div>
                  <Input
                    value={Array.isArray(tier.features) ? tier.features.join(', ') : ''}
                    onChange={e => updateTier(i, { features: e.target.value.split(',').map(s => s.trim()).filter(Boolean) })}
                    placeholder="Merkmale, mit Komma getrennt"
                  />
                  <label className="flex items-center gap-2 text-xs" style={{ color: '#a1a1aa' }}>
                    <input type="checkbox" checked={!!tier.highlighted} onChange={e => updateTier(i, { highlighted: e.target.checked })} />
                    Als „Beliebt" hervorheben
                  </label>
                </div>
              ))}
            </div>
          </TabsContent>

          {/* Tab 2: Wert & Transparenz */}
          <TabsContent value="value" className="space-y-5 mt-4">
            <div className="flex items-center justify-between rounded-xl border border-border/60 p-3">
              <div>
                <Label>Transparenz-Banner anzeigen</Label>
                <p className="text-xs mt-0.5" style={{ color: '#71717a' }}>Ehrlicher Frühzugang-Hinweis oben auf der Seite</p>
              </div>
              <Switch checked={transparencyMode} onCheckedChange={setTransparencyMode} />
            </div>

            <div className="space-y-2">
              <Label>Experiment-Phase (Banner-Text)</Label>
              <Input value={experimentStage} onChange={e => setExperimentStage(e.target.value)} placeholder="z. B. in früher Testphase" />
            </div>

            <div className="space-y-2">
              <Label>Erfolgs-Überschrift (nach Anmeldung)</Label>
              <Input value={valueProposition} onChange={e => setValueProposition(e.target.value)} placeholder="z. B. Willkommen an Bord!" />
            </div>

            <div className="space-y-2">
              <Label>Nächste Schritte (eine pro Zeile)</Label>
              <Textarea value={nextStepsText} onChange={e => setNextStepsText(e.target.value)} rows={4}
                placeholder={'Sie erhalten in Kürze eine Bestätigung.\nWir melden uns beim Start des Frühzugangs.'} />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div className="space-y-2">
                <Label>Ressourcen-Titel (Lead-Magnet)</Label>
                <Input value={leadMagnetTitle} onChange={e => setLeadMagnetTitle(e.target.value)} placeholder="z. B. Whitepaper herunterladen" />
              </div>
              <div className="space-y-2">
                <Label>Ressourcen-Link</Label>
                <Input value={leadMagnetUrl} onChange={e => setLeadMagnetUrl(e.target.value)} placeholder="https://..." />
              </div>
            </div>

            <div className="flex items-center justify-between rounded-xl border border-border/60 p-3">
              <div>
                <Label>Wartelisten-Position anzeigen</Label>
                <p className="text-xs mt-0.5" style={{ color: '#71717a' }}>Zeigt dem Nutzer seinen Platz nach der Anmeldung</p>
              </div>
              <Switch checked={waitlistEnabled} onCheckedChange={setWaitlistEnabled} />
            </div>

            <div className="space-y-2">
              <Label>Warteliste-Startwert (Basis)</Label>
              <Input type="number" value={waitlistBase} onChange={e => setWaitlistBase(e.target.value)} placeholder="0" />
              <p className="text-xs" style={{ color: '#71717a' }}>Optischer Startwert – die angezeigte Position addiert die echten Anmeldungen hinzu.</p>
            </div>
          </TabsContent>
        </Tabs>

        <div className="flex items-center justify-end gap-2 pt-2 border-t border-border/40 mt-2">
          <Button variant="outline" onClick={onClose} disabled={saving}>Abbrechen</Button>
          <Button onClick={save} disabled={saving}>{saving ? 'Speichert...' : 'Änderungen speichern'}</Button>
        </div>
      </DialogContent>
    </Dialog>
  );
}