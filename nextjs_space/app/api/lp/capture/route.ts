import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/db';

export const dynamic = 'force-dynamic';

type ChannelEntry = { views: number; ctaClicks: number; conversions: number };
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
    const { landingPageId, email, name, visitorId, channel, selectedTier } = body;

    if (!landingPageId || !email) {
      return NextResponse.json({ error: 'Missing email' }, { status: 400 });
    }

    const ch = normalizeChannel(channel);

    // Check for duplicate
    const existing = await prisma.landingPageLead.findFirst({
      where: { landingPageId, email },
    });

    if (existing) {
      // Position auch bei Wiederkehrern konsistent zurückgeben
      const pageInfo = await prisma.landingPage.findUnique({
        where: { id: landingPageId },
        select: { conversions: true, waitlistBase: true },
      });
      const pos = (pageInfo?.waitlistBase || 0) + (pageInfo?.conversions || 0);
      return NextResponse.json({ ok: true, message: 'Already registered', position: pos });
    }

    // Create lead
    await prisma.landingPageLead.create({
      data: {
        landingPageId,
        email,
        name: name || null,
        source: visitorId || null,
        channel: ch,
        selectedTier: selectedTier || null,
      },
    });

    // Increment conversion counter
    const updated = await prisma.landingPage.update({
      where: { id: landingPageId },
      data: { conversions: { increment: 1 } },
      select: { conversions: true, waitlistBase: true },
    });
    const position = (updated.waitlistBase || 0) + updated.conversions;

    // Update channelStats conversions
    const page = await prisma.landingPage.findUnique({
      where: { id: landingPageId },
      select: { channelStats: true },
    });
    const stats: ChannelStats = (page?.channelStats as ChannelStats) || {};
    const entry = stats[ch] || { views: 0, ctaClicks: 0, conversions: 0 };
    entry.conversions = (entry.conversions || 0) + 1;
    stats[ch] = entry;
    await prisma.landingPage.update({
      where: { id: landingPageId },
      data: { channelStats: stats },
    });

    return NextResponse.json({ ok: true, position });
  } catch (error) {
    console.error('Capture error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
