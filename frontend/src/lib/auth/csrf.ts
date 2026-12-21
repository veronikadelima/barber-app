import "server-only";

import { env } from "@/config/env";

export function isSameOrigin(request: Request): boolean {
  const origin = request.headers.get("origin");

  if (!origin) {
    return false;
  }

  return origin === env.APP_ORIGIN;
}