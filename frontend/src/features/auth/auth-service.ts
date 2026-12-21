import "server-only";

import { apiRequest } from "@/lib/api/client";

import type { LoginInput } from "./schemas";
import {
  tokenResponseSchema,
  authenticatedUserSchema,
} from "./server-schemas";
import type {
  TokenResponse,
  AuthenticatedUser,
} from "./types";

export class AuthService {
  static async login(
    data: LoginInput,
  ): Promise<TokenResponse> {
    const response = await apiRequest("/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });

    const body: unknown = await response.json();

    return tokenResponseSchema.parse(body);
  }

  static async getCurrentUser(
    token: string,
  ): Promise<AuthenticatedUser> {
    const response = await apiRequest("/auth/me", {
      method: "GET",
      token,
    });

    const body: unknown = await response.json();

    return authenticatedUserSchema.parse(body);
  }
}
