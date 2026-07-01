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

    const where: any = {};
    if (status && status !== 'ALLE') {
      where.status = status;
    }

    const experiments = await prisma.experiment.findMany({
      where,
      orderBy: { createdAt: 'desc' },
      include: {
        hypothesis: { select: { id: true, title: true, status: true, priority: true } },
        validationResults: true,
      },
    });

    return NextResponse.json(experiments ?? []);
  } catch (error: any) {
    console.error('Experiments GET error:', error);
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
    const { hypothesisId, type, description } = body ?? {};

    if (!hypothesisId || !type) {
      return NextResponse.json({ error: 'Hypothese und Typ sind erforderlich' }, { status: 400 });
    }

    const experiment = await prisma.experiment.create({
      data: {
        hypothesisId,
        type,
        description: description ?? null,
        status: 'GEPLANT',
      },
    });

    return NextResponse.json(experiment, { status: 201 });
  } catch (error: any) {
    console.error('Experiments POST error:', error);
    return NextResponse.json({ error: 'Erstellen fehlgeschlagen' }, { status: 500 });
  }
}
