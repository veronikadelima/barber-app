import { loginResponseSchema } from "./schemas";
import type { LoginInput } from "./schemas";
import type { LoginResponse } from "./types";

export async function login(
  data: LoginInput,
): Promise<LoginResponse> {
  let response: Response;

  try {
    response = await fetch((process.env.NEXT_PUBLIC_BASE_PATH || "") + "/api/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      credentials: "same-origin",
      cache: "no-store",
      body: JSON.stringify(data),
    });
  } catch {
    throw new Error("Não foi possível conectar ao sistema.");
  }

  let body: unknown;

  try {
    body = await response.json();
  } catch {
    throw new Error("O sistema retornou uma resposta inválida.");
  }

  const result = loginResponseSchema.safeParse(body);

  if (!result.success) {
    throw new Error("O sistema retornou uma resposta inesperada.");
  }

  if (!response.ok || !result.data.success) {
    throw new Error(
      result.data.success
        ? "Não foi possível realizar o login."
        : result.data.message,
    );
  }

  return result.data;
}
