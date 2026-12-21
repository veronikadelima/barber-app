import type { LogoutResponse } from "@/features/auth/types";

import { SessionManager } from "@/lib/auth/session";
import { isSameOrigin } from "@/lib/auth/csrf";
import { authResponse } from "@/lib/auth/response";

export async function POST(request: Request) {
  if (!isSameOrigin(request)) {
    return authResponse<LogoutResponse>(
      {
        success: false,
        message: "Origem da requisição não permitida.",
      },
      403,
    );
  }

  try {
    await SessionManager.destroy();

    return authResponse<LogoutResponse>({
      success: true,
      message: "Logout realizado com sucesso.",
    });
  } catch {
    return authResponse<LogoutResponse>(
      {
        success: false,
        message: "Não foi possível encerrar a sessão.",
      },
      500,
    );
  }
}