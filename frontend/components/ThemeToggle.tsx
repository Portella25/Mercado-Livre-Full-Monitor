'use client';

import { FaSun, FaMoon } from 'react-icons/fa';
import { useTheme } from './ThemeProvider';

export default function ThemeToggle() {
  const { theme, toggleTheme } = useTheme();

  return (
    <button
      onClick={toggleTheme}
      className="p-2 rounded-full bg-ml-yellow text-ml-dark-blue dark:bg-ml-dark-blue dark:text-ml-yellow hover:bg-yellow-400 dark:hover:bg-blue-800 transition-colors duration-300"
      aria-label={`Alternar para modo ${theme === 'light' ? 'escuro' : 'claro'}`}
    >
      {theme === 'light' ? <FaMoon size={18} /> : <FaSun size={18} />}
    </button>
  );
}