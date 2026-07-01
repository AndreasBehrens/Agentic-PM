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
      include: {
        experiment: {
          include: {
            hypothesis: { select: { id: true, title: true, status: true } },
          },
        },
        leads: { orderBy: { createdAt: 'desc' }, take: 50 },
        _count: { select: { leads: true } },
      },
    });

    if (!page) return NextResponse.json({ error: 'Not found' }, { status: 404 });
    return NextResponse.json(page);
  } catch (error) {
    console.error('Landing page fetch error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}

export async function PUT(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  const session = await getServerSession(authOptions);
  if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

  try {
    const body = await request.json();
    const allowedFields = ['title', 'headline', 'subheadline', 'bodyHtml', 'ctaText', 'brandColor', 'heroImage', 'features', 'testimonial', 'published',
      'transparencyMode', 'experimentStage', 'valueProposition', 'nextSteps', 'leadMagnetTitle', 'leadMagnetUrl', 'waitlistEnabled', 'waitlistBase',
      'ctaMode', 'pricingTiers', 'bookingUrl'];
    const data: Record<string, unknown> = {};
    for (const key of allowedFields) {
      if (body[key] !== undefined) data[key] = body[key];
    }

    const page = await prisma.landingPage.update({
      where: { id: params.id },
      data,
    });

    return NextResponse.json(page);
  } catch (error) {
    console.error('Landing page update error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}

export async function DELETE(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  const session = await getServerSession(authOptions);
  if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

  try {
    await prisma.landingPage.delete({ where: { id: params.id } });
    return NextResponse.json({ ok: true });
  } catch (error) {
    console.error('Landing page delete error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
