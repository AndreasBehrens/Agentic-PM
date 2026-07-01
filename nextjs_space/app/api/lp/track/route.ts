import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/db';

export const dynamic = 'force-dynamic';

type ChannelEntry = { views: number; ctaClicks: number; conversions: number; micro?: number };
type ChannelStats = Record<string, ChannelEntry>;

function normalizeChannel(raw: unknown): string {
  if (typeof raw !== 'string' || !raw.trim()) return 'direct';
  return raw.trim().toLowerCase().substring(0, 40);
}

export async function POST(request: NextRequest) {
  try {
    let body: any = {};
    try {
      const raw = await request.text();
      body = raw ? JSON.parse(raw) : {};
    } catch {
      return NextResponse.json({ error: 'Invalid JSON' }, { status: 400 });
    }
    const { landingPageId, event, visitorId, channel, data } = body;

    if (!landingPageId || !event) {
      return NextResponse.json({ error: 'Missing fields' }, { status: 400 });
    }

    const ch = normalizeChannel(channel);

    // Helper to update channelStats JSON
    const bumpChannel = async (field: keyof ChannelEntry) => {
      const page = await prisma.landingPage.findUnique({
        where: { id: landingPageId },
        select: { channelStats: true },
      });
      const stats: ChannelStats = (page?.channelStats as ChannelStats) || {};
      const entry = stats[ch] || { views: 0, ctaClicks: 0, conversions: 0 };
      entry[field] = (entry[field] || 0) + 1;
      stats[ch] = entry;
      await prisma.landingPage.update({
        where: { id: landingPageId },
        data: { channelStats: stats },
      });
    };

    // Update counters on LandingPage
    switch (event) {
      case 'pageview':
        await prisma.landingPage.update({
          where: { id: landingPageId },
          data: {
            views: { increment: 1 },
            ...(visitorId ? { uniqueVisitors: { increment: 1 } } : {}),
          },
        });
        await bumpChannel('views');
        break;

      case 'cta_click':
        await prisma.landingPage.update({
          where: { id: landingPageId },
          data: { ctaClicks: { increment: 1 } },
        });
        await bumpChannel('ctaClicks');
        break;

      case 'micro_conversion':
        await prisma.landingPage.update({
          where: { id: landingPageId },
          data: { microConversions: { increment: 1 } },
        });
        await bumpChannel('micro');
        break;

      case 'time_on_page':
        if (data?.seconds) {
          const page = await prisma.landingPage.findUnique({
            where: { id: landingPageId },
            select: { avgTimeOnPage: true, views: true },
          });
          if (page && page.views > 0) {
            // Running average
            const newAvg = ((page.avgTimeOnPage * (page.views - 1)) + data.seconds) / page.views;
            await prisma.landingPage.update({
              where: { id: landingPageId },
              data: { avgTimeOnPage: Math.round(newAvg * 100) / 100 },
            });
          }
        }
        break;

      case 'bounce':
        await prisma.landingPage.update({
          where: { id: landingPageId },
          data: { bounceCount: { increment: 1 } },
        });
        break;
    }

    return NextResponse.json({ ok: true });
  } catch (error) {
    console.error('Track error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
