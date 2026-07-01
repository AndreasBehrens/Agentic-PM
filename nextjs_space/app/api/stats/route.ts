export const dynamic = 'force-dynamic';

import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';

export async function GET() {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    const [hypothesesCount, activeExperiments, validatedCount, insightsCount, recentLogs, hypothesesByStatus, recentHypotheses] = await Promise.all([
      prisma.hypothesis.count(),
      prisma.experiment.count({ where: { status: 'LAUFEND' } }),
      prisma.validationResult.count({ where: { validated: true } }),
      prisma.marketInsight.count(),
      prisma.agentLog.findMany({ orderBy: { createdAt: 'desc' }, take: 10 }),
      prisma.hypothesis.groupBy({ by: ['status'], _count: true }),
      prisma.hypothesis.findMany({ orderBy: { createdAt: 'desc' }, take: 5, include: { experiments: { select: { id: true, status: true } } } }),
    ]);

    return NextResponse.json({
      kpis: {
        hypothesen: hypothesesCount,
        laufendeExperimente: activeExperiments,
        validiert: validatedCount,
        marketInsights: insightsCount,
      },
      hypothesesByStatus: hypothesesByStatus?.map((h: any) => ({ status: h?.status ?? '', count: h?._count ?? 0 })) ?? [],
      recentLogs: recentLogs ?? [],
      recentHypotheses: recentHypotheses ?? [],
    });
  } catch (error: any) {
    console.error('Stats error:', error);
    return NextResponse.json({ error: 'Serverfehler' }, { status: 500 });
  }
}
