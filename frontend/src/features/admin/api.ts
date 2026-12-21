import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";

export type Resource = "customers" | "users" | "services" | "business-hours";
type Entity = { id: string; is_active: boolean };
export type Person = Entity & {
  name: string;
  email: string;
  phone_number: string | null;
};
export type Service = Entity & {
  name: string;
  description: string | null;
  duration_minutes: number;
  price: string;
};
export type Period = Entity & {
  day_of_week: number;
  opening_time: string;
  closing_time: string;
};
export type Appointment = {
  id: string;
  customer_id: string;
  service_id: string;
  start_at: string;
  end_at: string;
  price: string;
  notes: string | null;
  cancelled_at: string | null;
  source: "CHATBOT" | "MANUAL" | "WEB";
  status: "SCHEDULED" | "CANCELLED" | "COMPLETED" | "NO_SHOW";
};

async function request<T>(
  path: string,
  method = "GET",
  data?: unknown,
): Promise<T> {
  const base = process.env.NEXT_PUBLIC_BASE_PATH || "";
  const response = await fetch(base + "/api/admin/" + path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (response.status === 401) window.location.replace(base + "/login");
  if (!response.ok) {
    const error = await response.json().catch(() => null);
    throw new Error(error?.message || "Não foi possível concluir a operação.");
  }
  return response.json();
}

export function useData<T>(path: string, enabled = true) {
  return useQuery({
    queryKey: ["admin", path],
    queryFn: () => request<T>(path),
    enabled,
    retry: false,
    staleTime: 0,
  });
}

type Change = {
  path: string;
  method: "POST" | "PATCH" | "DELETE";
  data?: unknown;
};
export function useSave() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: ({ path, method, data }: Change) => request(path, method, data),
    retry: false,
    onSuccess: async () => {
      toast.success("Alterações salvas.");
      await client.invalidateQueries({ queryKey: ["admin"] });
    },
    onError: (error) => {
      toast.error(error.message);
      void client.invalidateQueries({ queryKey: ["admin"] });
    },
  });
}

export const money = (value: string) =>
  Number(value).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
