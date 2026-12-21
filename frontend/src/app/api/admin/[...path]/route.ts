import { apiRequest } from "@/lib/api/client";
import { ApiError } from "@/lib/api/errors";
import { isSameOrigin } from "@/lib/auth/csrf";
import { SessionManager } from "@/lib/auth/session";

const allowed: Record<string, RegExp> = {
  GET: /^(customers|business-hours|users|services\/all|appointments(\/all)?|availability)$/,
  POST: /^(customers|business-hours|users|services|appointments(\/book)?)$/,
  PATCH:
    /^(customers|business-hours|users|services)\/[a-f0-9-]{36}(\/(activate|deactivate))?$/,
  DELETE: /^appointments\/[a-f0-9-]{36}$/,
};

async function handle(
  request: Request,
  context: RouteContext<"/api/admin/[...path]">,
) {
  const { method } = request;
  const path = (await context.params).path.join("/");
  if (!allowed[method]?.test(path)) return new Response(null, { status: 404 });
  if (method !== "GET" && !isSameOrigin(request)) {
    return new Response(null, { status: 403 });
  }
  const token = await SessionManager.getToken();
  if (!token) return new Response(null, { status: 401 });

  const endpoint = path.includes("/") ? path : path + "/";
  const search = path === "availability" ? new URL(request.url).search : "";
  try {
    const response = await apiRequest(endpoint + search, {
      token,
      method,
      headers: { "Content-Type": "application/json" },
      body: request.body ? await request.text() : undefined,
    });
    return Response.json(await response.json(), {
      status: response.status,
      headers: { "Cache-Control": "private, no-store" },
    });
  } catch (error) {
    if (!(error instanceof ApiError)) throw error;
    const message =
      error.status === 503
        ? "Servidor indisponível. Tente novamente."
        : error.status === 422
          ? "Confira os campos informados."
          : error.status < 500
            ? error.message
            : "Erro ao processar a solicitação.";
    return Response.json({ message }, { status: error.status });
  }
}

export { handle as GET, handle as POST, handle as PATCH, handle as DELETE };
