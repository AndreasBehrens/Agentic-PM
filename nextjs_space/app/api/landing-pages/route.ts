import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/db';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function GET() {
  const session = await getServerSession(authOptions);
  if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

  try {
    const pages = await prisma.landingPage.findMany({
      orderBy: { createdAt: 'desc' },
      include: {
        experiment: {
          select: {
            id: true,
            type: true,
            status: true,
            hypothesis: {
              select: { id: true, title: true, status: true },
            },
          },
        },
        _count: { select: { leads: true } },
      },
    });

    return NextResponse.json(pages);
  } catch (error) {
    console.error('Landing pages fetch error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}

export async function POST(request: NextRequest) {
  const session = await getServerSession(authOptions);
  if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

  try {
    const body = await request.json();
    const { experimentId, title, headline, subheadline, bodyHtml, ctaText, brandColor, heroImage, features, testimonial, published,
      transparencyMode, experimentStage, valueProposition, nextSteps, leadMagnetTitle, leadMagnetUrl, waitlistEnabled, waitlistBase,
      ctaMode, pricingTiers, bookingUrl } = body;

    if (!experimentId || !title || !headline || !bodyHtml) {
      return NextResponse.json({ error: 'Missing required fields' }, { status: 400 });
    }

    // Generate slug from title
    const baseSlug = title
      .toLowerCase()
      .replace(/[äÄ]/g, 'ae').replace(/[öÖ]/g, 'oe').replace(/[üÜ]/g, 'ue').replace(/[ß]/g, 'ss')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-|-$/g, '')
      .substring(0, 60);

    // Ensure unique slug
    let slug = baseSlug;
    let counter = 1;
    while (await prisma.landingPage.findUnique({ where: { slug } })) {
      slug = `${baseSlug}-${counter}`;
      counter++;
    }

    const page = await prisma.landingPage.create({
      data: {
        slug,
        experimentId,
        title,
        headline,
        subheadline: subheadline || null,
        bodyHtml,
        ctaText: ctaText || 'Jetzt starten',
        brandColor: brandColor || '#6366f1',
        heroImage: heroImage || null,
        features: features || null,
        testimonial: testimonial || null,
        published: published ?? false,
        transparencyMode: transparencyMode ?? true,
        experimentStage: experimentStage || null,
        valueProposition: valueProposition || null,
        nextSteps: nextSteps || null,
        leadMagnetTitle: leadMagnetTitle || null,
        leadMagnetUrl: leadMagnetUrl || null,
        waitlistEnabled: waitlistEnabled ?? true,
        waitlistBase: typeof waitlistBase === 'number' ? waitlistBase : 0,
        ctaMode: ctaMode || null,
        pricingTiers: pricingTiers || null,
        bookingUrl: bookingUrl || null,
      },
    });

    return NextResponse.json(page, { status: 201 });
  } catch (error) {
    console.error('Landing page create error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
