export const dynamic = 'force-dynamic';

import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';

export async function GET(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });

    const insight = await prisma.marketInsight.findUnique({ where: { id: params.id } });
    if (!insight) return NextResponse.json({ error: 'Nicht gefunden' }, { status: 404 });
    return NextResponse.json(insight);
  } catch (error: any) {
    console.error('Market insight GET error:', error);
    return NextResponse.json({ error: 'Serverfehler' }, { status: 500 });
  }
}

export async function DELETE(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const session = await getServerSession(authOptions);
    if (!session) return NextResponse.json({ error: 'Nicht autorisiert' }, { status: 401 });

    await prisma.marketInsight.delete({ where: { id: params.id } });
    return NextResponse.json({ message: 'Gelöscht' });
  } catch (error: any) {
    console.error('Market insight DELETE error:', error);
    return NextResponse.json({ error: 'Löschen fehlgeschlagen' }, { status: 500 });
  }
}
