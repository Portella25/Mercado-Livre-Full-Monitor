'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function Home() {
  const router = useRouter();

  useEffect(() => {
    // Redireciona diretamente para o dashboard
    router.push('/dashboard');
  }, [router]);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-ml-dark-blue">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4 text-ml-yellow">Mercado Livre Full Monitor</h1>
        <p className="text-xl text-white">Redirecionando para o dashboard...</p>
      </div>
    </main>
  );
}