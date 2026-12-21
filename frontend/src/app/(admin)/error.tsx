"use client";

import { AlertCircle } from "lucide-react";

import { Button } from "@/components/ui/button";

interface AdminErrorProps {
  error: Error & { digest?: string };
  reset: () => void;
}

export default function AdminError({ reset }: AdminErrorProps) {
  return (
    <main className="flex min-h-dvh items-center justify-center px-6">
      <div className="w-full max-w-md space-y-6 text-center">
        <div className="mx-auto flex size-16 items-center justify-center rounded-full bg-destructive/10 text-destructive">
          <AlertCircle className="size-8" />
        </div>

        <div className="space-y-2">
          <h1 className="text-2xl font-bold">
            Não foi possível carregar a página
          </h1>

          <p className="text-sm text-muted-foreground">
            Ocorreu um problema inesperado. Por favor, tente novamente.
          </p>
        </div>

        <Button onClick={reset}>
          Tentar novamente
        </Button>
      </div>
    </main>
  );
}