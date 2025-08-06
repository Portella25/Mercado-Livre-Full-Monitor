import Image from 'next/image';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import ThemeToggle from './ThemeToggle';

export default function Header() {
  const pathname = usePathname();
  
  return (
    <header className="bg-ml-dark-blue text-white shadow-md">
      <div className="container mx-auto px-4 py-3 flex justify-between items-center">
        <div className="flex items-center">
          <Image 
            src="/mercado-envios-logo.svg" 
            alt="Mercado Envios Full Logo" 
            width={180} 
            height={50} 
            priority
          />
          <div className="ml-4 pl-4 border-l border-ml-yellow">
            <h1 className="text-xl font-bold text-ml-yellow">Monitor de Produtos Full</h1>
          </div>
        </div>
        
        <div className="flex items-center">
          <nav className="mr-6">
            <ul className="flex space-x-6">
              <li>
                <Link 
                  href="/dashboard" 
                  className={`text-sm font-medium hover:text-ml-yellow transition-colors ${pathname === '/dashboard' ? 'text-ml-yellow' : 'text-white'}`}
                >
                  Dashboard
                </Link>
              </li>
              <li>
                <Link 
                  href="/tokens" 
                  className={`text-sm font-medium hover:text-ml-yellow transition-colors ${pathname === '/tokens' ? 'text-ml-yellow' : 'text-white'}`}
                >
                  Gerenciar Tokens
                </Link>
              </li>
            </ul>
          </nav>
          <ThemeToggle />
        </div>
      </div>
    </header>
  );
}