import { AuthService } from "@/features/auth/auth-service";
import { loginSchema } from "@/features/auth/schemas";
import type { LoginResponse } from "@/features/auth/types";

import { SessionManager } from "@/lib/auth/session";
import { isSameOrigin } from "@/lib/auth/csrf";
import { authResponse } from "@/lib/auth/response";
import { ApiError } from "@/lib/api/errors";

export async function POST(request: Request) {
  if (!isSameOrigin(request)) {
    return authResponse<LoginResponse>(
      {
        success: false,
        message: "Origem da requisição não permitida.",
      },
      403,
    );
  }

  let body: unknown;

  try {
    body = await request.json();
  } catch {
    return authResponse<LoginResponse>(
      {
        success: false,
        message: "Requisição inválida.",
      },
      400,
    );
  }

  const result = loginSchema.safeParse(body);

  if (!result.success) {
    return authResponse<LoginResponse>(
      {
        success: false,
        message: "Verifique os dados informados.",
      },
      422,
    );
  }

  try {
    const token = await AuthService.login(result.data);

    await SessionManager.create(
      token.access_token,
      token.expires_in,
    );

    return authResponse<LoginResponse>({
      success: true,
      message: "Login realizado com sucesso.",
    });
  } catch (error) {
    if (error instanceof ApiError) {
      if (error.status === 401) {
        return authResponse<LoginResponse>(
          {
            success: false,
            message: "E-mail ou senha inválidos.",
          },
          401,
        );
      }

      if (error.status === 422) {
        return authResponse<LoginResponse>(
          {
            success: false,
            message: "Verifique os dados informados.",
          },
          422,
        );
      }

      if (error.status === 503) {
        return authResponse<LoginResponse>(
          {
            success: false,
            message: "Sistema temporariamente indisponível.",
          },
          503,
        );
      }
    }

    return authResponse<LoginResponse>(
      {
        success: false,
        message: "Não foi possível realizar o login.",
      },
      500,
    );
  }
}