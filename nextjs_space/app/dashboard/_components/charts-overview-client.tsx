'use client';

import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend, BarChart, Bar, XAxis, YAxis } from 'recharts';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

const COLORS: Record<string, string> = {
  ENTWURF: '#64748b',
  AKTIV: '#60B5FF',
  VALIDIERT: '#80D8C3',
  VERWORFEN: '#FF6363',
};

const statusLabels: Record<string, string> = {
  ENTWURF: 'Entwurf',
  AKTIV: 'Aktiv',
  VALIDIERT: 'Validiert',
  VERWORFEN: 'Verworfen',
};

export default function OverviewCharts({ hypothesesByStatus }: { hypothesesByStatus: Array<{ status: string; count: number }> }) {
  const pieData = (hypothesesByStatus ?? []).map((item: any) => ({
    name: statusLabels[item?.status] ?? item?.status ?? '',
    value: item?.count ?? 0,
    color: COLORS[item?.status] ?? '#A19AD3',
  }));

  const barData = [
    { name: 'KW 20', experimente: 3, validiert: 1 },
    { name: 'KW 21', experimente: 5, validiert: 2 },
    { name: 'KW 22', experimente: 4, validiert: 1 },
    { name: 'KW 23', experimente: 6, validiert: 3 },
    { name: 'KW 24', experimente: 4, validiert: 2 },
  ];

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium text-muted-foreground">Hypothesen nach Status</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-[240px]">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={pieData}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  innerRadius={55}
                  outerRadius={85}
                  paddingAngle={3}
                  strokeWidth={0}
                >
                  {pieData?.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={entry?.color ?? '#A19AD3'} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ fontSize: 11, backgroundColor: 'hsl(var(--card))', borderColor: 'hsl(var(--border))' }} />
                <Legend verticalAlign="top" wrapperStyle={{ fontSize: 11 }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium text-muted-foreground">Wöchentliche Aktivität</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-[240px]">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={barData} margin={{ top: 5, right: 10, left: -10, bottom: 5 }}>
                <XAxis dataKey="name" tickLine={false} tick={{ fontSize: 10 }} />
                <YAxis tickLine={false} tick={{ fontSize: 10 }} />
                <Tooltip contentStyle={{ fontSize: 11, backgroundColor: 'hsl(var(--card))', borderColor: 'hsl(var(--border))' }} />
                <Legend verticalAlign="top" wrapperStyle={{ fontSize: 11 }} />
                <Bar dataKey="experimente" name="Experimente" fill="#60B5FF" radius={[4, 4, 0, 0]} />
                <Bar dataKey="validiert" name="Validiert" fill="#80D8C3" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
