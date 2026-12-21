import "server-only";

const apiUrl = process.env.API_URL;
const appOrigin = process.env.APP_ORIGIN;

if (!apiUrl) {
  throw new Error("API_URL environment variable is not configured.");
}

if (!appOrigin) {
  throw new Error("APP_ORIGIN environment variable is not configured.");
}

export const env = {
  API_URL: apiUrl.replace(/\/+$/, ""),
  APP_ORIGIN: new URL(appOrigin).origin,
} as const;