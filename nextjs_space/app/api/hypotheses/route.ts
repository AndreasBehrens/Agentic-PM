export const dynamic = 'force-dynamic';

import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';

export async function GET(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    const { searchParams } = new URL(request.url);
    const status = searchParams.get('status');
    const search = searchParams.get('search');

    const where: any = {};
    if (status && status !== 'ALLE') {
      where.status = status;
    }
    if (search) {
      where.OR = [
        { title: { contains: search } },
        { description: { contains: search } },
      ];
    }

    const hypotheses = await prisma.hypothesis.findMany({
      where,
      orderBy: { createdAt: 'desc' },
      include: {
        experiments: { select: { id: true, status: true, type: true } },
      },
    });

    return NextResponse.json(hypotheses ?? []);
  } catch (error: any) {
    console.error('Hypotheses GET error:', error);
    return NextResponse.json({ error: 'Serverfehler' }, { status: 500 });
  }
}

export async function POST(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    const body = await request.json();
    const { title, description, targetAudience, successCriteria, priority } = body ?? {};

    if (!title || !description) {
      return NextResponse.json({ error: 'Titel und Beschreibung sind erforderlich' }, { status: 400 });
    }

    const hypothesis = await prisma.hypothesis.create({
      data: {
        title,
        description,
        targetAudience: targetAudience ?? '',
        successCriteria: successCriteria ?? '',
        priority: priority ?? 'MITTEL',
        status: 'ENTWURF',
      },
    });

    return NextResponse.json(hypothesis, { status: 201 });
  } catch (error: any) {
    console.error('Hypotheses POST error:', error);
    return NextResponse.json({ error: 'Erstellen fehlgeschlagen' }, { status: 500 });
  }
}
