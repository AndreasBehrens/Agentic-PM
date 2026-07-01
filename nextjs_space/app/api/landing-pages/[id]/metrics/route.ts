import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/db';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function GET(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  const session = await getServerSession(authOptions);
  if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

  try {
    const page = await prisma.landingPage.findUnique({
      where: { id: params.id },
      select: {
        id: true,
        slug: true,
        title: true,
        views: true,
        uniqueVisitors: true,
        ctaClicks: true,
        conversions: true,
        avgTimeOnPage: true,
        bounceCount: true,
        published: true,
        createdAt: true,
        _count: { select: { leads: true } },
      },
    });

    if (!page) return NextResponse.json({ error: 'Not found' }, { status: 404 });

    // Compute derived metrics
    const conversionRate = page.views > 0 ? (page.conversions / page.views) * 100 : 0;
    const clickThroughRate = page.views > 0 ? (page.ctaClicks / page.views) * 100 : 0;
    const bounceRate = page.views > 0 ? (page.bounceCount / page.views) * 100 : 0;

    return NextResponse.json({
      ...page,
      metrics: {
        conversionRate: Math.round(conversionRate * 100) / 100,
        clickThroughRate: Math.round(clickThroughRate * 100) / 100,
        bounceRate: Math.round(bounceRate * 100) / 100,
        avgTimeOnPage: Math.round(page.avgTimeOnPage),
        totalLeads: page._count.leads,
      },
    });
  } catch (error) {
    console.error('Metrics error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
