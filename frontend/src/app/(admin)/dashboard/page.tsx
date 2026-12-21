import { Panel } from "@/features/admin/panel";
import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { getCurrentUser } from "@/lib/auth/current-user";

export const metadata: Metadata = {
  title: "Dashboard | Barber App",
  description: "Painel administrativo do Barber App.",
};

export default async function DashboardPage() {
  const user = await getCurrentUser();

  if (!user) {
    redirect("/login");
  }

  return <Panel userId={user.id} name={user.name} />;
}
