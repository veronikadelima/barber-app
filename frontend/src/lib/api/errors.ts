export class ApiError extends Error {
  public readonly status: number;
  public readonly details?: unknown;

  constructor(
    message: string,
    status: number,
    details?: unknown,
  ) {
    super(message);

    this.name = "ApiError";
    this.status = status;
    this.details = details;
  }
}

export async function handleApiError(
  response: Response,
): Promise<never> {
  let details: unknown;

  try {
    details = await response.json();
  } catch {
    details = undefined;
  }

  let message = `API request failed (${response.status})`;

  if (
    typeof details === "object" &&
    details !== null &&
    "detail" in details &&
    typeof details.detail === "string"
  ) {
    message = details.detail;
  }

  throw new ApiError(
    message,
    response.status,
    details,
  );
}