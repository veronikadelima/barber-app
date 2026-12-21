import "server-only";

export const authConfig = {
  cookieName: "barber_app_session",

  cookieOptions: {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
  },
} as const;