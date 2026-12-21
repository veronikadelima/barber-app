import type { ReactNode } from "react";

import { ThemeToggle } from "@/components/shared/theme-toggle";

interface AuthLayoutProps {
  children: ReactNode;
}

export default function AuthLayout({ children }: AuthLayoutProps) {
  return (
    <div className="flex min-h-dvh flex-col bg-background">
      <header className="flex items-center justify-end px-6 py-4">
        <ThemeToggle />
      </header>

      <main className="flex flex-1 items-center justify-center px-6 py-2">
        {children}
      </main>

      <footer className="px-6 py-3 text-center text-sm text-muted-foreground">
        © {new Date().getFullYear()} Barber App. Todos os direitos reservados.
      </footer>
    </div>
  );
}
