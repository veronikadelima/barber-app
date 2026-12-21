import "server-only";

import { env } from "@/config/env";
import { ApiError, handleApiError } from "@/lib/api/errors";

interface ApiRequestOptions extends RequestInit {
  token?: string;
}

export async function apiRequest(
  endpoint: string,
  options: ApiRequestOptions = {},
): Promise<Response> {
  const { token, ...requestOptions } = options;

  const headers = new Headers(requestOptions.headers);

  headers.set("Accept", "application/json");

  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  const path = endpoint.replace(/^\/+/, "");

  let response: Response;

  try {
    response = await fetch(`${env.API_URL}/${path}`, {
      ...requestOptions,
      headers,
      cache: "no-store",
      redirect: "error",
    });
  } catch {
    throw new ApiError(
      "Unable to communicate with the backend.",
      503,
    );
  }

  if (!response.ok) {
    await handleApiError(response);
  }

  return response;
}