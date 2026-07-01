import { PrismaClient } from '@prisma/client';
import bcrypt from 'bcryptjs';

const prisma = new PrismaClient();

async function main() {
  // Seed test account
  // Passwoerter werden aus Umgebungsvariablen gelesen, damit keine Secrets im Code stehen.
  const testPassword = await bcrypt.hash(process.env.SEED_TEST_PASSWORD || 'change-me-test', 12);
  await prisma.user.upsert({
    where: { email: 'john@doe.com' },
    update: {},
    create: {
      email: 'john@doe.com',
      password: testPassword,
      name: 'System Test',
      role: 'admin',
    },
  });

  // Seed admin user
  const hashedPassword = await bcrypt.hash(process.env.SEED_ADMIN_PASSWORD || 'change-me-admin', 12);
  await prisma.user.upsert({
    where: { email: 'andreas.behrens@insightarcs.com' },
    update: {},
    create: {
      email: 'andreas.behrens@insightarcs.com',
      password: hashedPassword,
      name: 'Andreas Behrens',
      role: 'admin',
    },
  });

  // Seed hypotheses
  const hyp1 = await prisma.hypothesis.upsert({
    where: { id: 'hyp-001' },
    update: {},
    create: {
      id: 'hyp-001',
      title: 'KI-gestützter Onboarding-Assistent reduziert Abbruchrate',
      description: 'Neue Nutzer brechen den Registrierungsprozess häufig ab, weil er zu komplex ist. Ein intelligenter Assistent könnte die Abbruchrate um 30% senken.',
      targetAudience: 'SaaS-Neukunden im B2B-Segment, 25-45 Jahre',
      successCriteria: 'Abbruchrate sinkt von 45% auf unter 30% innerhalb von 4 Wochen nach Launch',
      status: 'AKTIV',
      priority: 'HOCH',
    },
  });

  const hyp2 = await prisma.hypothesis.upsert({
    where: { id: 'hyp-002' },
    update: {},
    create: {
      id: 'hyp-002',
      title: 'Personalisierte Dashboard-Widgets erhöhen Engagement',
      description: 'Nutzer, die ihr Dashboard individuell anpassen können, zeigen eine höhere tägliche Nutzung und geringere Churn-Rate.',
      targetAudience: 'Bestehende Power-User mit >3 Monaten Nutzung',
      successCriteria: 'Tägliche Nutzung steigt um 20%, Churn sinkt um 15%',
      status: 'VALIDIERT',
      priority: 'HOCH',
    },
  });

  const hyp3 = await prisma.hypothesis.upsert({
    where: { id: 'hyp-003' },
    update: {},
    create: {
      id: 'hyp-003',
      title: 'Gamification-Elemente steigern Feature-Adoption',
      description: 'Durch Einführung von Badges und Fortschrittsanzeigen steigt die Nutzung von Kernfeatures deutlich an.',
      targetAudience: 'Alle aktiven Nutzer',
      successCriteria: 'Feature-Adoption steigt um 25% in 6 Wochen',
      status: 'ENTWURF',
      priority: 'NIEDRIG',
    },
  });

  const hyp4 = await prisma.hypothesis.upsert({
    where: { id: 'hyp-004' },
    update: {},
    create: {
      id: 'hyp-004',
      title: 'In-App-Feedback-Tool verbessert NPS',
      description: 'Ein kontextbezogenes Feedback-Tool ermöglicht es, Probleme direkt zu melden und verbessert den Net Promoter Score.',
      targetAudience: 'Alle Nutzer nach erstem Monat',
      successCriteria: 'NPS steigt von 32 auf 45+',
      status: 'VERWORFEN',
      priority: 'MITTEL',
    },
  });

  // Seed experiments
  const exp1 = await prisma.experiment.upsert({
    where: { id: 'exp-001' },
    update: {},
    create: {
      id: 'exp-001',
      hypothesisId: 'hyp-001',
      type: 'A/B-Test',
      status: 'LAUFEND',
      startDate: new Date('2026-05-15'),
      description: 'Vergleich: Standard-Onboarding vs. KI-gestütztes Onboarding mit 500 Nutzern pro Variante',
      results: {
        variantA: { users: 500, completionRate: 0.55, avgTime: '4m 32s' },
        variantB: { users: 500, completionRate: 0.72, avgTime: '2m 48s' },
      },
    },
  });

  const exp2 = await prisma.experiment.upsert({
    where: { id: 'exp-002' },
    update: {},
    create: {
      id: 'exp-002',
      hypothesisId: 'hyp-002',
      type: 'Feature-Flag',
      status: 'ABGESCHLOSSEN',
      startDate: new Date('2026-03-01'),
      endDate: new Date('2026-04-15'),
      description: 'Schrittweise Ausrollung personalisierter Widgets für 30% der Nutzer',
      results: {
        controlGroup: { dailyActive: 1200, avgSessionTime: '8m', churnRate: 0.12 },
        testGroup: { dailyActive: 1580, avgSessionTime: '12m', churnRate: 0.08 },
      },
    },
  });

  const exp3 = await prisma.experiment.upsert({
    where: { id: 'exp-003' },
    update: {},
    create: {
      id: 'exp-003',
      hypothesisId: 'hyp-001',
      type: 'Smoke-Test',
      status: 'GEPLANT',
      description: 'Landing-Page-Test zur Messung des Interesses an KI-Onboarding',
    },
  });

  // Seed market insights
  await prisma.marketInsight.upsert({
    where: { id: 'mi-001' },
    update: {},
    create: {
      id: 'mi-001',
      category: 'TREND',
      title: 'KI-Agenten im Produktmanagement wachsen um 340%',
      content: 'Laut aktuellen Marktanalysen steigt die Adoption von KI-Agenten in Produktteams rasant. Besonders im Bereich Nutzerforschung und Validierung werden autonome Agenten eingesetzt, die traditionelle manuelle Prozesse um den Faktor 10 beschleunigen.',
      sources: [{ name: 'Gartner Report 2026', url: 'https://gartner.com' }, { name: 'McKinsey Digital', url: 'https://mckinsey.com' }],
      tags: ['KI', 'Produktmanagement', 'Automation'],
    },
  });

  await prisma.marketInsight.upsert({
    where: { id: 'mi-002' },
    update: {},
    create: {
      id: 'mi-002',
      category: 'WETTBEWERBER',
      title: 'Productboard launcht KI-Validierungsmodul',
      content: 'Productboard hat ein neues KI-Modul vorgestellt, das automatisch Nutzerfeedback analysiert und Hypothesen validiert. Die Funktion ist in der Enterprise-Tier verfügbar und nutzt GPT-basierte Sentiment-Analyse.',
      sources: [{ name: 'TechCrunch', url: 'https://techcrunch.com' }],
      tags: ['Wettbewerber', 'Productboard', 'KI-Validierung'],
    },
  });

  await prisma.marketInsight.upsert({
    where: { id: 'mi-003' },
    update: {},
    create: {
      id: 'mi-003',
      category: 'ZIELGRUPPE',
      title: 'B2B-SaaS-Teams priorisieren datengetriebene Entscheidungen',
      content: '78% der befragten Product Manager in B2B-SaaS-Unternehmen geben an, dass datengetriebene Entscheidungsfindung ihre Top-Priorität für 2026 ist. Gleichzeitig fehlen 65% die Tools, um dies effektiv umzusetzen.',
      sources: [{ name: 'Product Coalition Survey 2026', url: 'https://productcoalition.com' }],
      tags: ['B2B', 'SaaS', 'Datengetrieben'],
    },
  });

  await prisma.marketInsight.upsert({
    where: { id: 'mi-004' },
    update: {},
    create: {
      id: 'mi-004',
      category: 'TREND',
      title: 'Lean Validation als Standard in Scale-ups',
      content: 'Immer mehr Scale-ups setzen auf Lean-Validation-Methoden, bevor sie in die vollständige Entwicklung investieren. Der Trend zeigt eine Verschiebung von feature-first zu validation-first Ansätzen.',
      sources: [{ name: 'Y Combinator Blog', url: 'https://ycombinator.com' }],
      tags: ['Lean', 'Validation', 'Scale-up'],
    },
  });

  // Seed validation results
  await prisma.validationResult.upsert({
    where: { id: 'vr-001' },
    update: {},
    create: {
      id: 'vr-001',
      experimentId: 'exp-002',
      metrics: {
        conversionRate: 0.18,
        userEngagement: 0.74,
        nps: 52,
        retentionRate: 0.88,
        avgSessionDuration: '12m 15s',
        weeklyActiveUsers: 3420,
      },
      conclusion: 'Die personalisierten Dashboard-Widgets zeigen eine signifikante Verbesserung in allen Kernmetriken. Die Hypothese wird als validiert eingestuft. Empfehlung: Vollständige Ausrollung für alle Nutzer.',
      validated: true,
      score: 8.7,
    },
  });

  await prisma.validationResult.upsert({
    where: { id: 'vr-002' },
    update: {},
    create: {
      id: 'vr-002',
      experimentId: 'exp-001',
      metrics: {
        conversionRate: 0.72,
        abbruchRate: 0.28,
        avgOnboardingTime: '2m 48s',
        userSatisfaction: 4.2,
        completionRate: 0.72,
      },
      conclusion: 'Vorläufige Ergebnisse zeigen eine deutliche Verbesserung der Onboarding-Completion-Rate. Der Test läuft noch, aber die Trends sind vielversprechend.',
      validated: false,
      score: 7.4,
    },
  });

  // Seed agent logs
  const now = new Date();
  const logs = [
    { id: 'log-001', agentName: 'Discovery-Agent', action: 'Marktanalyse durchgeführt', details: 'Analyse von 1.200 Nutzer-Reviews auf G2 und Capterra abgeschlossen', status: 'SUCCESS', createdAt: new Date(now.getTime() - 2 * 60 * 60 * 1000) },
    { id: 'log-002', agentName: 'Growth-Agent', action: 'Smoke-Test Landing Page erstellt', details: 'Landing Page für KI-Onboarding-Assistent generiert und auf Staging deployed', status: 'SUCCESS', createdAt: new Date(now.getTime() - 4 * 60 * 60 * 1000) },
    { id: 'log-003', agentName: 'Validation-Agent', action: 'A/B-Test Metriken aktualisiert', details: 'Experiment exp-001: 1.000 Nutzer erreicht, statistische Signifikanz bei 92%', status: 'SUCCESS', createdAt: new Date(now.getTime() - 1 * 60 * 60 * 1000) },
    { id: 'log-004', agentName: 'Discovery-Agent', action: 'Wettbewerber-Update erkannt', details: 'Productboard hat neues KI-Validierungsmodul gelauncht', status: 'SUCCESS', createdAt: new Date(now.getTime() - 6 * 60 * 60 * 1000) },
    { id: 'log-005', agentName: 'Growth-Agent', action: 'Social-Media-Outreach erstellt', details: '3 LinkedIn-Post-Varianten für Zielgruppen-Recruiting generiert', status: 'SUCCESS', createdAt: new Date(now.getTime() - 8 * 60 * 60 * 1000) },
  ];

  for (const log of logs) {
    await prisma.agentLog.upsert({
      where: { id: log.id },
      update: {},
      create: log,
    });
  }

  console.log('Seed abgeschlossen!');
}

main()
  .catch((e) => {
    console.error('Seed-Fehler:', e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
