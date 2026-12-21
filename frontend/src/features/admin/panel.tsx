"use client";

import { useState } from "react";
import {
  CalendarDays,
  Clock,
  LogOut,
  Scissors,
  Users,
  Shield,
  List,
} from "lucide-react";
import { toast } from "sonner";
import { Button } from "@/components/ui/button";
import { ThemeToggle } from "@/components/shared/theme-toggle";
import { Agenda } from "./agenda";
import { Records } from "./records";
import type { Resource } from "./api";

const sections = [
  ["agenda", "Agenda", CalendarDays],
  ["customers", "Clientes", Users],
  ["services", "Serviços", List],
  ["business-hours", "Funcionamento", Clock],
  ["users", "Administradores", Shield],
] as const;

export function Panel({ name, userId }: { name: string; userId: string }) {
  const [section, setSection] = useState<Resource | "agenda">("agenda");
  async function logout() {
    try {
      const base = process.env.NEXT_PUBLIC_BASE_PATH || "";
      const response = await fetch(base + "/api/auth/logout", { method: "POST" });
      if (!response.ok) throw new Error();
      window.location.replace(base + "/login");
    } catch {
      toast.error("Não foi possível sair. Tente novamente.");
    }
  }
  return (
    <>
      <header className="bg-zinc-950 text-white">
        <div className="mx-auto max-w-6xl px-4 sm:px-8">
          <div className="flex items-center gap-3 py-5">
            <Scissors className="bg-brand rounded-xl p-2 size-10 text-brand-foreground" />
            <strong className="text-xl tracking-tight">Barber App</strong>
            <span className="ml-auto hidden sm:block text-sm text-zinc-300">
              {name}
            </span>
            <div className="ml-auto sm:ml-1 text-foreground">
              <ThemeToggle />
            </div>
            <Button variant="ghost" onClick={logout}>
              <LogOut />
              Sair
            </Button>
          </div>
          <nav className="flex gap-x-5 overflow-x-auto" aria-label="Painel">
            {sections.map(([id, label, Icon]) => (
              <button
                key={id}
                aria-current={section === id ? "page" : undefined}
                onClick={() => setSection(id)}
                className="flex shrink-0 cursor-pointer items-center gap-2 py-3 border-b-2 border-transparent text-sm text-zinc-300 hover:text-white aria-current:border-brand aria-current:text-brand"
              >
                <Icon size={16} />
                {label}
              </button>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl w-full px-4 sm:px-8 py-8 space-y-5 [&_label]:grid [&_label]:gap-2 [&_label]:text-sm [&_label]:min-w-0 [&_select]:w-full [&_select]:border [&_select]:rounded-md [&_select]:bg-background [&_select]:h-9 [&_select]:px-2">
        <h1 className="text-3xl font-bold tracking-tight">
          {sections.find(([id]) => id === section)?.[1]}
        </h1>
        {section === "agenda" ? (
          <Agenda />
        ) : (
          <Records key={section} resource={section} userId={userId} />
        )}
      </main>
    </>
  );
}
