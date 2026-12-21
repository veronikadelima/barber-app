import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { Scissors } from "lucide-react";

import { getCurrentUser } from "@/lib/auth/current-user";
import { ApiError } from "@/lib/api/errors";
import { ServiceUnavailable } from "@/components/shared/service-unavailable";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { LoginForm } from "@/features/auth/components/login-form";

export const metadata: Metadata = {
  title: "Login | Barber App",
  description: "Acesse o painel administrativo do Barber App.",
};

export default async function LoginPage() {
  const user = await getCurrentUser().catch((error: unknown) => {
    if (error instanceof ApiError && error.status === 503) {
      return undefined;
    }

    throw error;
  });

  if (user === undefined) {
    return <ServiceUnavailable />;
  }

  if (user) {
    redirect("/dashboard");
  }

  return (
    <div className="w-full max-w-md space-y-8">
      <div className="flex flex-col items-center space-y-3 text-center">
        <div className="flex size-16 items-center justify-center rounded-2xl bg-brand text-brand-foreground">
          <Scissors className="size-8" />
        </div>

        <h1 className="text-3xl font-bold tracking-tight">Barber App</h1>

        <p className="text-sm text-muted-foreground">
          Gestão inteligente para sua barbearia.
        </p>
      </div>

      <Card>
        <CardHeader className="space-y-1">
          <CardTitle className="text-xl">Bem-vindo de volta</CardTitle>

          <CardDescription>
            Informe suas credenciais para acessar o painel.
          </CardDescription>
        </CardHeader>

        <CardContent>
          <LoginForm />
        </CardContent>
      </Card>
    </div>
  );
}
