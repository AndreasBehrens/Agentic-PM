import type { Metadata } from 'next';
import { prisma } from '@/lib/db';

export const dynamic = 'force-dynamic';

interface Props {
  params: { slug: string };
  children: React.ReactNode;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  try {
    const page = await prisma.landingPage.findUnique({
      where: { slug: params.slug, published: true },
      select: { title: true, headline: true, subheadline: true },
    });
    if (!page) return { title: 'Nicht gefunden' };
    return {
      title: page.headline || page.title,
      description: page.subheadline || page.headline,
    };
  } catch {
    return { title: 'Landing Page' };
  }
}

export default function LandingPageLayout({ children }: Props) {
  return <>{children}</>;
}
