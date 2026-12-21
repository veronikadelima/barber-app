import "server-only";

import { cookies } from "next/headers";

import { authConfig } from "@/config/auth";

export class SessionManager {
  static async create(
    token: string,
    expiresIn: number,
  ): Promise<void> {
    const cookieStore = await cookies();

    cookieStore.set(authConfig.cookieName, token, {
      ...authConfig.cookieOptions,
      maxAge: expiresIn,
    });
  }

  static async getToken(): Promise<string | null> {
    const cookieStore = await cookies();

    return cookieStore.get(authConfig.cookieName)?.value ?? null;
  }

  static async destroy(): Promise<void> {
    const cookieStore = await cookies();

    cookieStore.set(authConfig.cookieName, "", {
      ...authConfig.cookieOptions,
      maxAge: 0,
    });
  }
}