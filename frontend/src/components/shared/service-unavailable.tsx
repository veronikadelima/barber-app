"use client";

import { ServerOff } from "lucide-react";

import { Button } from "@/components/ui/button";

export function ServiceUnavailable() {
  return (
    <div className="flex w-full flex-1 items-center justify-center px-6 py-8">
      <div className="w-full max-w-md space-y-6 text-center">
        <div className="mx-auto flex size-16 items-center justify-center rounded-full bg-destructive/10 text-destructive">
          <ServerOff className="size-8" />
        </div>

        <div className="space-y-2">
          <h1 className="text-2xl font-bold">
            Sistema temporariamente indisponível
          </h1>

          <p className="text-sm text-muted-foreground">
            Não foi possível estabelecer comunicação com o servidor. Por favor,
            tente novamente em alguns instantes.
          </p>
        </div>

        <Button onClick={() => window.location.reload()}>
          Tentar novamente
        </Button>
      </div>
    </div>
  );
}
