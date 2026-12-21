import "server-only";

export const authConfig = {
  cookieName: "barber_app_session",

  cookieOptions: {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: process.env.NEXT_PUBLIC_BASE_PATH || "/",
  },
} as const;
