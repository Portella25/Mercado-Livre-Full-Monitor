import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';
import { ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import { ThemeProvider } from '@/components/ThemeProvider';

const inter = Inter({ subsets: ['latin'], variable: '--font-inter' });

export const metadata: Metadata = {
  title: 'Mercado Livre Full Monitor',
  description: 'Aplicação para monitoramento de produtos Mercado Envios Full',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="pt-BR">
      <body className={`${inter.variable} font-sans flex flex-col min-h-screen`}>
        <ThemeProvider>
          <div className="flex-grow">
            {children}
            <ToastContainer position="top-right" autoClose={5000} theme="colored" />
          </div>
          <footer className="py-4 text-center text-sm text-gray-600 dark:text-gray-400 border-t border-gray-200 dark:border-gray-800">
            <div className="container mx-auto">
              <p>© {new Date().getFullYear()} - Desenvolvido por Adriano Portella</p>
            </div>
          </footer>
        </ThemeProvider>
      </body>
    </html>
  );
}