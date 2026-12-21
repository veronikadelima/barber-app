import "server-only";

import { cache } from "react";

import { AuthService } from "@/features/auth/auth-service";
import type { AuthenticatedUser } from "@/features/auth/types";
import { ApiError } from "@/lib/api/errors";
import { SessionManager } from "./session";

export const getCurrentUser = cache(
  async (): Promise<AuthenticatedUser | null> => {
    const token = await SessionManager.getToken();

    if (!token) {
      return null;
    }

    try {
      return await AuthService.getCurrentUser(token);
    } catch (error) {
      if (error instanceof ApiError && error.status === 401) {
        return null;
      }

      throw error;
    }
  },
);