import { Scissors } from "lucide-react";

import { Button } from "@/components/ui/button";
import { ThemeToggle } from "@/components/shared/theme-toggle";

export default function Home() {
  return (
    <main className="relative flex min-h-screen flex-col items-center justify-center gap-8 bg-background p-6">
      <div className="absolute right-6 top-6">
        <ThemeToggle />
      </div>

      <div className="flex size-20 items-center justify-center rounded-2xl bg-brand text-brand-foreground">
        <Scissors className="size-10" />
      </div>

      <div className="space-y-2 text-center">
        <h1 className="text-4xl font-bold tracking-tight">Barber App</h1>

        <p className="text-muted-foreground">
          Sistema de gerenciamento e agendamento para barbearias.
        </p>
      </div>

      <div className="flex flex-wrap justify-center gap-4">
        <Button>Primário</Button>

        <Button variant="secondary">Secundário</Button>

        <Button variant="outline">Contorno</Button>

        <Button variant="ghost">Ghost</Button>

        <Button variant="destructive">Excluir</Button>

        <Button disabled>Desabilitado</Button>
      </div>

      <div className="flex flex-wrap justify-center gap-4">
        <Button className="bg-brand text-brand-foreground hover:bg-brand/90">
          Agendar horário
        </Button>

        <Button className="bg-success text-success-foreground hover:bg-success/90">
          Confirmado
        </Button>
      </div>
    </main>
  );
}
