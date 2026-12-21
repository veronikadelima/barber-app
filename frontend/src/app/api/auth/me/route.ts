import { AuthService } from "@/features/auth/auth-service";
import type { CurrentUserResponse } from "@/features/auth/types";
import { SessionManager } from "@/lib/auth/session";
import { authResponse } from "@/lib/auth/response";
import { ApiError } from "@/lib/api/errors";

export async function GET() {
  try {
    const token = await SessionManager.getToken();

    if (!token) {
      return authResponse<CurrentUserResponse>(
        {
          success: false,
          message: "Sessão não encontrada.",
        },
        401,
      );
    }

    const user = await AuthService.getCurrentUser(token);

    return authResponse<CurrentUserResponse>({
      success: true,
      user,
    });
  } catch (error) {
    if (error instanceof ApiError) {
      if (error.status === 401) {
        try {
          await SessionManager.destroy();
        } catch {
        return authResponse<CurrentUserResponse>(
          {
            success: false,
            message: "Não foi possível remover a sessão inválida.",
          },
          500,
          );
        }

        return authResponse<CurrentUserResponse>(
          {
            success: false,
            message: "Sessão inválida ou expirada.",
          },
          401,
        );
      }

      if (error.status === 503) {
        return authResponse<CurrentUserResponse>(
          {
            success: false,
            message: "Sistema temporariamente indisponível.",
          },
          503,
        );
      }
    }

    return authResponse<CurrentUserResponse>(
      {
        success: false,
        message: "Não foi possível identificar o usuário.",
      },
      500,
    );
  }
}