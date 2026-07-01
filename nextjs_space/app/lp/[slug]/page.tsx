'use client';

import { useEffect, useState, useCallback, useRef } from 'react';
import { useParams } from 'next/navigation';
import { CheckCircle, ArrowRight, Star, Shield, Zap, BarChart3, Users, Clock, FlaskConical, Download, Sparkles, ListChecks, CalendarClock, CreditCard, ChevronDown } from 'lucide-react';
import { deriveCtaMode } from '@/lib/experiment-types';

interface PricingTier {
  name: string;
  price: string;
  period?: string;
  features?: string[];
  highlighted?: boolean;
}

interface LandingPageData {
  id: string;
  slug: string;
  title: string;
  headline: string;
  subheadline: string | null;
  bodyHtml: string;
  ctaText: string;
  brandColor: string;
  heroImage: string | null;
  features: { title: string; description: string; icon?: string }[] | null;
  testimonial: { quote: string; author: string; role: string } | null;
  transparencyMode: boolean;
  experimentStage: string | null;
  valueProposition: string | null;
  nextSteps: string[] | null;
  leadMagnetTitle: string | null;
  leadMagnetUrl: string | null;
  waitlistEnabled: boolean;
  waitlistBase: number;
  conversions: number;
  ctaMode: string | null;
  pricingTiers: PricingTier[] | null;
  bookingUrl: string | null;
  experiment: {
    type: string | null;
    hypothesis: {
      title: string;
      targetAudience: string;
    };
  };
}

const ICON_MAP: Record<string, React.ComponentType<{ className?: string; style?: React.CSSProperties }>> = {
  star: Star, shield: Shield, zap: Zap, chart: BarChart3, users: Users, clock: Clock, check: CheckCircle,
};

export default function LandingPageView() {
  const params = useParams();
  const slug = params?.slug as string;
  const [page, setPage] = useState<LandingPageData | null>(null);
  const [loading, setLoading] = useState(true);
  const [notFound, setNotFound] = useState(false);
  const [email, setEmail] = useState('');
  const [name, setName] = useState('');
  const [submitted, setSubmitted] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [position, setPosition] = useState<number | null>(null);
  const [selectedTier, setSelectedTier] = useState<string | null>(null);
  const [formRevealed, setFormRevealed] = useState(false);
  const [showAllFeatures, setShowAllFeatures] = useState(false);
  const startTime = useRef(Date.now());
  const tracked = useRef(false);
  const microFired = useRef<Set<string>>(new Set());
  const ctaRef = useRef<HTMLElement>(null);
  const visitorId = useRef('');
  const channel = useRef('direct');

  // Generate anonymous visitor ID + detect traffic channel
  useEffect(() => {
    let vid = '';
    if (typeof window !== 'undefined') {
      vid = localStorage.getItem('lp_visitor_id') || '';
      if (!vid) {
        vid = 'v_' + Math.random().toString(36).substring(2) + Date.now().toString(36);
        localStorage.setItem('lp_visitor_id', vid);
      }
      // Detect channel from URL (?src= or ?utm_source=)
      const sp = new URLSearchParams(window.location.search);
      const src = sp.get('src') || sp.get('utm_source') || 'direct';
      channel.current = src.trim().toLowerCase().substring(0, 40) || 'direct';
    }
    visitorId.current = vid;
  }, []);

  // Fetch landing page
  useEffect(() => {
    if (!slug) return;
    fetch(`/api/lp/${slug}`)
      .then(r => { if (!r.ok) throw new Error('not found'); return r.json(); })
      .then(data => { setPage(data); setLoading(false); })
      .catch(() => { setNotFound(true); setLoading(false); });
  }, [slug]);

  // Track pageview
  useEffect(() => {
    if (!page || tracked.current) return;
    tracked.current = true;
    fetch('/api/lp/track', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ landingPageId: page.id, event: 'pageview', visitorId: visitorId.current, channel: channel.current }),
    }).catch(() => {});
  }, [page]);

  // Track time on page on unmount
  useEffect(() => {
    const handleUnload = () => {
      if (!page) return;
      const timeSpent = Math.round((Date.now() - startTime.current) / 1000);
      navigator.sendBeacon('/api/lp/track', JSON.stringify({
        landingPageId: page.id, event: 'time_on_page', visitorId: visitorId.current,
        data: { seconds: timeSpent },
      }));
    };
    window.addEventListener('beforeunload', handleUnload);
    return () => window.removeEventListener('beforeunload', handleUnload);
  }, [page]);

  const trackClick = useCallback(() => {
    if (!page) return;
    fetch('/api/lp/track', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ landingPageId: page.id, event: 'cta_click', visitorId: visitorId.current, channel: channel.current }),
    }).catch(() => {});
  }, [page]);

  // Micro-Conversions (#5): kleine Absichts-Signale, jeweils einmal pro Sitzung
  const trackMicro = useCallback((kind: string) => {
    if (!page) return;
    if (microFired.current.has(kind)) return;
    microFired.current.add(kind);
    fetch('/api/lp/track', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ landingPageId: page.id, event: 'micro_conversion', visitorId: visitorId.current, channel: channel.current, data: { kind } }),
    }).catch(() => {});
  }, [page]);

  // Engagement-Signal: CTA-Bereich sichtbar = tiefes Interesse (Micro-Conversion)
  useEffect(() => {
    if (!page) return;
    const el = ctaRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') return;
    const obs = new IntersectionObserver((entries) => {
      entries.forEach(e => { if (e.isIntersecting) { trackMicro('engaged'); obs.disconnect(); } });
    }, { threshold: 0.4 });
    obs.observe(el);
    return () => obs.disconnect();
  }, [page, trackMicro]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!page || !email) return;
    setSubmitting(true);
    trackClick();
    try {
      const res = await fetch('/api/lp/capture', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ landingPageId: page.id, email, name, visitorId: visitorId.current, channel: channel.current, selectedTier }),
      });
      if (res.ok) {
        try {
          const json = await res.json();
          if (typeof json?.position === 'number' && json.position > 0) setPosition(json.position);
        } catch {}
        setSubmitted(true);
      }
    } catch {}
    setSubmitting(false);
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-950">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-500" />
      </div>
    );
  }

  if (notFound || !page) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center bg-gray-950 text-white">
        <h1 className="text-4xl font-bold mb-4">Seite nicht gefunden</h1>
        <p className="text-gray-400">Diese Landing Page existiert nicht oder wurde deaktiviert.</p>
      </div>
    );
  }

  const brandColor = page.brandColor || '#6366f1';
  const features = (page.features || []) as { title: string; description: string; icon?: string }[];
  const testimonial = page.testimonial as { quote: string; author: string; role: string } | null;

  // --- Wert-Austausch (#1) & Transparenz (#4) ---
  const showTransparency = page.transparencyMode !== false;
  const stageLabel = page.experimentStage?.trim() || 'In früher Testphase';
  const nextSteps = (Array.isArray(page.nextSteps) && page.nextSteps.length > 0)
    ? page.nextSteps
    : [
        'Sie erhalten in Kürze eine Bestätigung per E-Mail.',
        'Wir informieren Sie als Erste(r), sobald der Frühzugang startet.',
        'Optional: Antworten Sie auf die E-Mail und teilen Sie uns Ihren größten Wunsch mit.',
      ];
  const valueHeadline = page.valueProposition?.trim() || 'Sie sind dabei!';
  const waitPos = page.waitlistEnabled !== false
    ? (position ?? ((page.waitlistBase || 0) + (page.conversions || 0) + 1))
    : null;

  // --- CTA-Modus je Experiment-Typ (#2) ---
  const pricingTiers = (Array.isArray(page.pricingTiers) ? page.pricingTiers : []) as PricingTier[];
  const bookingUrl = page.bookingUrl?.trim() || null;
  let ctaMode = deriveCtaMode(page.experiment?.type, page.ctaMode);
  // Robuste Fallbacks: fehlen die nötigen Daten, auf Warteliste zurückfallen
  if (ctaMode === 'pricing' && pricingTiers.length === 0) ctaMode = 'waitlist';
  if (ctaMode === 'booking' && !bookingUrl) ctaMode = 'waitlist';

  // Wiederverwendbares E-Mail-Formular (in allen Modi genutzt)
  const emailForm = (
    <form onSubmit={handleSubmit} className="flex flex-col sm:flex-row gap-3 max-w-lg mx-auto">
      <input
        type="text"
        placeholder="Ihr Name (optional)"
        value={name}
        onChange={e => setName(e.target.value)}
        className="flex-1 px-4 py-3 bg-gray-800 border border-gray-700 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:border-transparent"
        style={{ '--tw-ring-color': brandColor } as React.CSSProperties}
      />
      <input
        type="email"
        placeholder="ihre@email.de"
        value={email}
        onChange={e => setEmail(e.target.value)}
        required
        className="flex-1 px-4 py-3 bg-gray-800 border border-gray-700 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:border-transparent"
        style={{ '--tw-ring-color': brandColor } as React.CSSProperties}
      />
      <button
        type="submit"
        disabled={submitting}
        className="px-6 py-3 rounded-xl font-semibold transition-all hover:scale-105 disabled:opacity-50 whitespace-nowrap"
        style={{ backgroundColor: brandColor, color: '#fff' }}
      >
        {submitting ? '...' : page.ctaText}
      </button>
    </form>
  );

  return (
    <div className="min-h-screen bg-gray-950 text-white" style={{ fontFamily: "'Inter', 'DM Sans', system-ui, sans-serif" }}>
      {/* Transparenz-Banner (#4) */}
      {showTransparency && (
        <div className="relative z-20 w-full text-center text-sm py-2.5 px-4 flex items-center justify-center gap-2 flex-wrap"
          style={{ backgroundColor: `${brandColor}1a`, borderBottom: `1px solid ${brandColor}33`, color: '#e5e7eb' }}>
          <FlaskConical className="w-4 h-4 flex-shrink-0" style={{ color: brandColor }} />
          <span>
            <strong style={{ color: '#fff' }}>Frühzugang:</strong> Dieses Angebot befindet sich aktuell {stageLabel.toLowerCase()}.
            Sichern Sie sich Ihren Platz und gestalten Sie es mit.
          </span>
        </div>
      )}

      {/* Hero Section */}
      <header className="relative overflow-hidden">
        <div className="absolute inset-0 opacity-20" style={{
          background: `radial-gradient(ellipse at 50% 0%, ${brandColor}40, transparent 70%)`
        }} />
        <nav className="relative z-10 max-w-6xl mx-auto px-6 py-6 flex items-center justify-between">
          <span className="text-lg font-bold" style={{ color: brandColor }}>{page.title}</span>
          <a href="#cta" className="text-sm px-4 py-2 rounded-lg transition-colors hover:opacity-90" style={{ backgroundColor: brandColor, color: '#fff' }}>
            {page.ctaText}
          </a>
        </nav>

        <div className="relative z-10 max-w-4xl mx-auto px-6 pt-16 pb-24 text-center">
          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight leading-tight mb-6">
            {page.headline}
          </h1>
          {page.subheadline && (
            <p className="text-lg sm:text-xl text-gray-400 max-w-2xl mx-auto mb-10 leading-relaxed">
              {page.subheadline}
            </p>
          )}
          <a
            href="#cta"
            onClick={() => { trackClick(); setFormRevealed(true); }}
            className="inline-flex items-center gap-2 px-8 py-4 rounded-xl text-lg font-semibold transition-all hover:scale-105 shadow-lg"
            style={{ backgroundColor: brandColor, color: '#fff', boxShadow: `0 8px 32px ${brandColor}40` }}
          >
            {page.ctaText} <ArrowRight className="w-5 h-5" />
          </a>
        </div>
      </header>

      {/* Body Content */}
      {page.bodyHtml && (
        <section className="max-w-4xl mx-auto px-6 py-16">
          <div
            className="prose prose-invert prose-lg max-w-none"
            dangerouslySetInnerHTML={{ __html: page.bodyHtml }}
          />
        </section>
      )}

      {/* Features */}
      {features.length > 0 && (
        <section className="max-w-6xl mx-auto px-6 py-16">
          <h2 className="text-3xl font-bold text-center mb-12">Vorteile</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {(showAllFeatures ? features : features.slice(0, 3)).map((f, i) => {
              const IconComp = ICON_MAP[f.icon || 'check'] || CheckCircle;
              return (
                <div key={i} className="bg-gray-900/60 border border-gray-800 rounded-2xl p-6 hover:border-gray-700 transition-colors">
                  <div className="w-12 h-12 rounded-xl flex items-center justify-center mb-4" style={{ backgroundColor: `${brandColor}20` }}>
                    <IconComp className="w-6 h-6" style={{ color: brandColor }} />
                  </div>
                  <h3 className="text-lg font-semibold mb-2">{f.title}</h3>
                  <p className="text-gray-400 text-sm leading-relaxed">{f.description}</p>
                </div>
              );
            })}
          </div>
          {/* Progressive Disclosure (#3): weitere Vorteile erst auf Wunsch zeigen */}
          {features.length > 3 && !showAllFeatures && (
            <div className="text-center mt-8">
              <button
                type="button"
                onClick={() => { setShowAllFeatures(true); trackMicro('features_expand'); }}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-sm font-medium border transition-colors hover:bg-gray-800/60"
                style={{ borderColor: `${brandColor}55`, color: '#e5e7eb' }}
              >
                Alle {features.length} Vorteile anzeigen <ChevronDown className="w-4 h-4" />
              </button>
            </div>
          )}
        </section>
      )}

      {/* Testimonial */}
      {testimonial && (
        <section className="max-w-3xl mx-auto px-6 py-16">
          <div className="bg-gray-900/60 border border-gray-800 rounded-2xl p-8 text-center">
            <Star className="w-8 h-8 mx-auto mb-4" style={{ color: brandColor }} />
            <blockquote className="text-xl italic text-gray-300 mb-6">&ldquo;{testimonial.quote}&rdquo;</blockquote>
            <p className="font-semibold">{testimonial.author}</p>
            <p className="text-sm text-gray-500">{testimonial.role}</p>
          </div>
        </section>
      )}

      {/* CTA / Email Capture */}
      <section id="cta" ref={ctaRef} className="max-w-2xl mx-auto px-6 py-20">
        <div className="bg-gray-900/80 border border-gray-800 rounded-2xl p-8 sm:p-12 text-center">
          {submitted ? (
            <div className="py-4 text-left">
              <div className="text-center">
                <CheckCircle className="w-16 h-16 mx-auto mb-4" style={{ color: brandColor }} />
                <h3 className="text-2xl font-bold mb-2">{valueHeadline}</h3>
              </div>

              {/* Wartelisten-Position */}
              {waitPos && (
                <div className="mt-4 mb-6 mx-auto max-w-sm rounded-xl px-5 py-4 text-center"
                  style={{ backgroundColor: `${brandColor}1a`, border: `1px solid ${brandColor}40` }}>
                  <div className="flex items-center justify-center gap-2 text-sm" style={{ color: '#d1d5db' }}>
                    <Sparkles className="w-4 h-4" style={{ color: brandColor }} /> Ihre Position auf der Warteliste
                  </div>
                  <p className="text-4xl font-extrabold mt-1" style={{ color: brandColor }}>#{waitPos}</p>
                </div>
              )}

              {/* Sofortige Ressource / Frühzugang-Aktion */}
              {page.leadMagnetUrl && (
                <a
                  href={page.leadMagnetUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center justify-center gap-2 w-full mb-6 px-6 py-4 rounded-xl text-base font-semibold transition-all hover:scale-[1.02] shadow-lg"
                  style={{ backgroundColor: brandColor, color: '#fff', boxShadow: `0 8px 32px ${brandColor}40` }}
                >
                  <Download className="w-5 h-5" />
                  {page.leadMagnetTitle?.trim() || 'Jetzt Ressource herunterladen'}
                </a>
              )}

              {/* Konkrete nächste Schritte */}
              <div className="mt-2">
                <div className="flex items-center gap-2 text-sm font-semibold mb-3" style={{ color: '#e5e7eb' }}>
                  <ListChecks className="w-4 h-4" style={{ color: brandColor }} /> So geht es jetzt weiter
                </div>
                <ul className="space-y-2.5">
                  {nextSteps.map((step, i) => (
                    <li key={i} className="flex items-start gap-3 text-sm" style={{ color: '#d1d5db' }}>
                      <span className="flex-shrink-0 w-5 h-5 rounded-full flex items-center justify-center text-xs font-bold mt-0.5"
                        style={{ backgroundColor: `${brandColor}30`, color: brandColor }}>{i + 1}</span>
                      <span>{step}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          ) : ctaMode === 'booking' ? (
            /* --- Booking-Modus (Concierge / Demo / Interview) --- */
            <>
              <h2 className="text-2xl sm:text-3xl font-bold mb-4">Buchen Sie Ihren persönlichen Termin</h2>
              <p className="text-gray-400 mb-8">Sichern Sie sich ein unverbindliches Gespräch – wir zeigen Ihnen alles live und beantworten Ihre Fragen.</p>
              <a
                href={bookingUrl!}
                target="_blank"
                rel="noopener noreferrer"
                onClick={trackClick}
                className="inline-flex items-center justify-center gap-2 px-8 py-4 rounded-xl text-lg font-semibold transition-all hover:scale-105 shadow-lg"
                style={{ backgroundColor: brandColor, color: '#fff', boxShadow: `0 8px 32px ${brandColor}40` }}
              >
                <CalendarClock className="w-5 h-5" /> {page.ctaText || 'Termin buchen'}
              </a>
              <div className="mt-8 pt-6 border-t border-gray-800">
                <p className="text-sm text-gray-500 mb-4">Noch nicht bereit? Lassen Sie Ihre E-Mail da – wir melden uns.</p>
                {emailForm}
              </div>
            </>
          ) : ctaMode === 'pricing' ? (
            /* --- Pricing-Modus (Preistest / Zahlungsbereitschaft) --- */
            <>
              <h2 className="text-2xl sm:text-3xl font-bold mb-3">Wählen Sie Ihr passendes Paket</h2>
              <p className="text-gray-400 mb-8">Sagen Sie uns, welche Variante am besten zu Ihnen passt – so gestalten Sie das Angebot aktiv mit.</p>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mb-8 text-left">
                {pricingTiers.map((tier, i) => {
                  const isSel = selectedTier === tier.name;
                  return (
                    <button
                      key={i}
                      type="button"
                      onClick={() => { setSelectedTier(tier.name); trackMicro('tier_select'); }}
                      className="relative rounded-2xl p-5 border-2 text-left transition-all hover:scale-[1.02]"
                      style={{
                        borderColor: isSel ? brandColor : (tier.highlighted ? `${brandColor}80` : '#27272a'),
                        backgroundColor: isSel ? `${brandColor}1a` : 'rgba(24,24,27,0.6)',
                      }}
                    >
                      {tier.highlighted && !isSel && (
                        <span className="absolute -top-2.5 left-1/2 -translate-x-1/2 text-[10px] font-bold px-2 py-0.5 rounded-full"
                          style={{ backgroundColor: brandColor, color: '#fff' }}>BELIEBT</span>
                      )}
                      {isSel && (
                        <CheckCircle className="absolute top-3 right-3 w-5 h-5" style={{ color: brandColor }} />
                      )}
                      <p className="text-sm font-semibold mb-1" style={{ color: '#e5e7eb' }}>{tier.name}</p>
                      <p className="text-2xl font-extrabold" style={{ color: isSel ? brandColor : '#fff' }}>
                        {tier.price}
                        {tier.period && <span className="text-sm font-medium text-gray-500"> / {tier.period}</span>}
                      </p>
                      {Array.isArray(tier.features) && tier.features.length > 0 && (
                        <ul className="mt-3 space-y-1.5">
                          {tier.features.map((f, j) => (
                            <li key={j} className="flex items-start gap-2 text-xs" style={{ color: '#a1a1aa' }}>
                              <CheckCircle className="w-3.5 h-3.5 flex-shrink-0 mt-0.5" style={{ color: brandColor }} /> {f}
                            </li>
                          ))}
                        </ul>
                      )}
                    </button>
                  );
                })}
              </div>
              {selectedTier ? (
                <div className="animate-in fade-in duration-300">
                  <p className="text-sm mb-4" style={{ color: '#d1d5db' }}>
                    <CreditCard className="inline w-4 h-4 mr-1" style={{ color: brandColor }} />
                    Gewählt: <strong style={{ color: '#fff' }}>{selectedTier}</strong> – hinterlassen Sie Ihre E-Mail, um sich diesen Preis zu sichern.
                  </p>
                  {emailForm}
                </div>
              ) : (
                <p className="text-sm text-gray-500">↑ Wählen Sie ein Paket, um fortzufahren.</p>
              )}
            </>
          ) : (
            /* --- Waitlist-Modus (Default) mit Progressive Disclosure (#3) --- */
            <>
              <h2 className="text-2xl sm:text-3xl font-bold mb-4">Sichern Sie sich den Frühzugang</h2>
              <p className="text-gray-400 mb-8">Tragen Sie sich ein und Sie erhalten sofort Ihren Wartelisten-Platz sowie alle nächsten Schritte – ganz ohne Verpflichtung.</p>
              {formRevealed ? (
                <div className="animate-in fade-in slide-in-from-bottom-2 duration-300">
                  {emailForm}
                </div>
              ) : (
                <button
                  type="button"
                  onClick={() => { setFormRevealed(true); trackMicro('intent'); }}
                  className="inline-flex items-center gap-2 px-8 py-4 rounded-xl text-lg font-semibold transition-all hover:scale-105 shadow-lg"
                  style={{ backgroundColor: brandColor, color: '#fff', boxShadow: `0 8px 32px ${brandColor}40` }}
                >
                  {page.ctaText} <ArrowRight className="w-5 h-5" />
                </button>
              )}
            </>
          )}
        </div>
      </section>

      {/* Footer */}
      <footer className="text-center py-8 text-gray-600 text-sm border-t border-gray-900">
        <p>&copy; 2026 {page.title}</p>
      </footer>
    </div>
  );
}