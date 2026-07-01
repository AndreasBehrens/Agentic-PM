export const dynamic = 'force-dynamic';

import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';

export async function GET() {
  try {
    const session = await getServerSession(authOptions);
    if (!session) return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });

    const results = await prisma.validationResult.findMany({
      orderBy: { createdAt: 'desc' },
      include: {
        experiment: {
          include: {
            hypothesis: { select: { id: true, title: true } },
          },
        },
      },
    });

    return NextResponse.json(results ?? []);
  } catch (error: any) {
    console.error('Validation results GET error:', error);
    return NextResponse.json({ error: 'Serverfehler' }, { status: 500 });
  }
}

export async function POST(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });

    const body = await request.json();
    const { experimentId, metrics, conclusion, validated, score } = body ?? {};

    if (!experimentId || !metrics || !conclusion) {
      return NextResponse.json({ error: 'Experiment, Metriken und Fazit sind erforderlich' }, { status: 400 });
    }

    const result = await prisma.validationResult.create({
      data: { experimentId, metrics, conclusion, validated: validated ?? false, score: score ?? null },
    });

    return NextResponse.json(result, { status: 201 });
  } catch (error: any) {
    console.error('Validation results POST error:', error);
    return NextResponse.json({ error: 'Erstellen fehlgeschlagen' }, { status: 500 });
  }
}
