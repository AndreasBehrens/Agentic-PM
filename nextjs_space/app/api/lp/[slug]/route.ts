import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/db';

export const dynamic = 'force-dynamic';

export async function GET(
  request: NextRequest,
  { params }: { params: { slug: string } }
) {
  try {
    const page = await prisma.landingPage.findUnique({
      where: { slug: params.slug, published: true },
      include: {
        experiment: {
          select: {
            id: true,
            type: true,
            hypothesis: {
              select: { title: true, targetAudience: true },
            },
          },
        },
      },
    });

    if (!page) {
      return NextResponse.json({ error: 'Not found' }, { status: 404 });
    }

    return NextResponse.json(page);
  } catch (error) {
    console.error('Landing page fetch error:', error);
    return NextResponse.json({ error: 'Internal error' }, { status: 500 });
  }
}
