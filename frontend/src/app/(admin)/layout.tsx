import type { ReactNode } from "react";
import { redirect } from "next/navigation";

import { ServiceUnavailable } from "@/components/shared/service-unavailable";
import type { AuthenticatedUser } from "@/features/auth/types";
import { getCurrentUser } from "@/lib/auth/current-user";
import { ApiError } from "@/lib/api/errors";

interface AdminLayoutProps {
  children: ReactNode;
}

export default async function AdminLayout({ children }: AdminLayoutProps) {
  let user: AuthenticatedUser | null;

  try {
    user = await getCurrentUser();
  } catch (error) {
    if (error instanceof ApiError && error.status === 503) {
      return (
        <main className="flex min-h-dvh items-center justify-center">
          <ServiceUnavailable />
        </main>
      );
    }

    throw error;
  }

  if (!user) {
    redirect("/login");
  }

  return <>{children}</>;
}
