'use client';

import dynamic from 'next/dynamic';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

const OverviewCharts = dynamic(() => import('./charts-overview-client'), {
  ssr: false,
  loading: () => <div className="h-[260px] flex items-center justify-center text-muted-foreground text-sm">Lade Charts...</div>,
});

export function ChartsOverview({ hypothesesByStatus }: { hypothesesByStatus: Array<{ status: string; count: number }> }) {
  return <OverviewCharts hypothesesByStatus={hypothesesByStatus} />;
}
