'use client';

import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Legend, RadarChart, PolarGrid, PolarAngleAxis, Radar, PolarRadiusAxis } from 'recharts';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

export default function ValidationCharts({ results }: { results: any[] }) {
  const safeResults = results ?? [];

  // Extract metrics for bar chart
  const metricsData = safeResults.map((r: any) => {
    const metrics = r?.metrics ?? {};
    return {
      name: (r?.experiment?.hypothesis?.title ?? 'Unbekannt')?.substring(0, 20) + '...',
      conversionRate: Number(metrics?.conversionRate ?? 0) * 100,
      userEngagement: Number(metrics?.userEngagement ?? metrics?.completionRate ?? 0) * 100,
      score: Number(r?.score ?? 0) * 10,
    };
  });

  // Radar data from latest result
  const latestResult = safeResults?.[0];
  const latestMetrics = latestResult?.metrics ?? {};
  const radarData = Object.entries(latestMetrics ?? {}).slice(0, 6).map(([key, val]: [string, any]) => ({
    metric: key?.replace(/([A-Z])/g, ' $1')?.trim() ?? '',
    wert: typeof val === 'number' ? (val < 1 ? val * 100 : val) : 0,
  }));

  if (safeResults.length === 0) return null;

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium text-muted-foreground">Metriken-Vergleich</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-[280px]">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={metricsData} margin={{ top: 5, right: 10, left: -10, bottom: 40 }}>
                <XAxis dataKey="name" tickLine={false} tick={{ fontSize: 9 }} angle={-30} textAnchor="end" height={60} />
                <YAxis tickLine={false} tick={{ fontSize: 10 }} />
                <Tooltip contentStyle={{ fontSize: 11, backgroundColor: 'hsl(var(--card))', borderColor: 'hsl(var(--border))' }} />
                <Legend verticalAlign="top" wrapperStyle={{ fontSize: 11 }} />
                <Bar dataKey="conversionRate" name="Conversion %" fill="#60B5FF" radius={[4, 4, 0, 0]} />
                <Bar dataKey="userEngagement" name="Engagement %" fill="#80D8C3" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {radarData?.length > 0 && (
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Metriken-Radar (Neueste)</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-[280px]">
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart data={radarData} cx="50%" cy="50%" outerRadius={90}>
                  <PolarGrid stroke="hsl(var(--border))" />
                  <PolarAngleAxis dataKey="metric" tick={{ fontSize: 9 }} />
                  <PolarRadiusAxis tick={{ fontSize: 9 }} />
                  <Radar name="Wert" dataKey="wert" stroke="#60B5FF" fill="#60B5FF" fillOpacity={0.3} />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
