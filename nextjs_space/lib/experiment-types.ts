// Zentrale, kuratierte Liste aller Experiment-Typen (Single Source of Truth fuer die UI).
// Bei Erweiterungen hier ergaenzen und gleichzeitig in shared/hypothesis_agent.py
// (Referenzliste) sowie ggf. shared/validation_agent.py (Multiplikator) pflegen.

export interface ExperimentTypeDef {
  value: string;       // exakter, in der DB gespeicherter Wert
  label: string;       // Anzeigename in der UI
  description: string;  // kurze Erklaerung des Test-Zwecks
}

export const EXPERIMENT_TYPES: ExperimentTypeDef[] = [
  { value: 'Smoke Test', label: 'Smoke Test', description: 'Frueher Nachfrage-Test ueber eine minimale Ankuendigung.' },
  { value: 'Landing Page Test', label: 'Landing Page Test', description: 'Eigenstaendige Landing Page zur Messung von Interesse & Conversion.' },
  { value: 'A/B-Test', label: 'A/B-Test', description: 'Vergleich zweier Varianten zur Optimierung einer Metrik.' },
  { value: 'Content Validation', label: 'Content Validation', description: 'Validierung von Inhalten/Botschaften an der Zielgruppe.' },
  { value: 'Survey', label: 'Survey', description: 'Strukturierte Umfrage zur quantitativen Einschaetzung.' },
  { value: 'MVP Recruiting', label: 'MVP Recruiting', description: 'Rekrutierung von Test-Nutzern fuer ein MVP.' },
  { value: 'Nutzerinterview', label: 'Nutzerinterview', description: 'Qualitatives Interview zur Problem- & Loesungsexploration.' },
  { value: 'Feature-Flag', label: 'Feature-Flag', description: 'Schrittweises Ausrollen eines Features an Teilgruppen.' },
  // --- Neue Typen (Variante A: nur sichtbar, Standard-Gewichtung) ---
  { value: 'Fake-Door-Test', label: 'Fake-Door-Test', description: 'Misst Nachfrage ueber einen Button/Link zu einem noch nicht existierenden Feature.' },
  { value: 'Preistest', label: 'Preistest', description: 'Validiert Zahlungsbereitschaft und konkrete Preispunkte.' },
  { value: 'Concierge-MVP', label: 'Concierge-MVP', description: 'Manuell erbrachter Service statt gebautem Produkt, um den Kernnutzen zu testen.' },
  { value: 'Wizard-of-Oz', label: 'Wizard-of-Oz', description: 'Feature wird vorne simuliert, hinten manuell erbracht.' },
];

export const EXPERIMENT_TYPE_VALUES: string[] = EXPERIMENT_TYPES.map((t) => t.value);

export function getExperimentTypeLabel(value: string | null | undefined): string {
  if (!value) return '';
  return EXPERIMENT_TYPES.find((t) => t.value === value)?.label ?? value;
}

// --- CTA-Modus je Experiment-Typ (#2) ---
// Steuert, wie sich die Landing Page verhaelt: einfache Warteliste, Preisstufen-Auswahl
// (Zahlungsbereitschaft) oder direkte Terminbuchung.
export type CtaMode = 'waitlist' | 'pricing' | 'booking';

// Zuordnung Experiment-Typ -> empfohlener CTA-Modus. Nicht gelistete Typen -> 'waitlist'.
const EXPERIMENT_TYPE_CTA_MODE: Record<string, CtaMode> = {
  'Preistest': 'pricing',
  'Concierge-MVP': 'booking',
  'Nutzerinterview': 'booking',
  'MVP Recruiting': 'booking',
};

// Leitet den CTA-Modus ab. Ein expliziter Override (page.ctaMode) hat Vorrang;
// andernfalls wird er aus dem Experiment-Typ bestimmt (Fallback: 'waitlist').
export function deriveCtaMode(
  experimentType: string | null | undefined,
  override?: string | null,
): CtaMode {
  const ov = (override || '').trim().toLowerCase();
  if (ov === 'waitlist' || ov === 'pricing' || ov === 'booking') return ov;
  if (experimentType && EXPERIMENT_TYPE_CTA_MODE[experimentType]) {
    return EXPERIMENT_TYPE_CTA_MODE[experimentType];
  }
  return 'waitlist';
}
