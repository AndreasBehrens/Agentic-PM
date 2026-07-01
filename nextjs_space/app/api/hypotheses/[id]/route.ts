export const dynamic = 'force-dynamic';

import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';

export async function GET(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    const hypothesis = await prisma.hypothesis.findUnique({
      where: { id: params.id },
      include: {
        experiments: {
          include: {
            validationResults: true,
          },
          orderBy: { createdAt: 'desc' },
        },
      },
    });

    if (!hypothesis) {
      return NextResponse.json({ error: 'Nicht gefunden' }, { status: 404 });
    }

    return NextResponse.json(hypothesis);
  } catch (error: any) {
    console.error('Hypothesis GET error:', error);
    return NextResponse.json({ error: 'Serverfehler' }, { status: 500 });
  }
}

export async function PUT(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    const body = await request.json();
    const hypothesis = await prisma.hypothesis.update({
      where: { id: params.id },
      data: body ?? {},
    });

    return NextResponse.json(hypothesis);
  } catch (error: any) {
    console.error('Hypothesis PUT error:', error);
    return NextResponse.json({ error: 'Aktualisierung fehlgeschlagen' }, { status: 500 });
  }
}

export async function DELETE(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) {
      return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });
    }

    await prisma.hypothesis.delete({ where: { id: params.id } });
    return NextResponse.json({ message: 'Gelöscht' });
  } catch (error: any) {
    console.error('Hypothesis DELETE error:', error);
    return NextResponse.json({ error: 'Löschen fehlgeschlagen' }, { status: 500 });
  }
}
