export interface TokenResponse {
  access_token: string;
  token_type: string;
  expires_in: number;
}

export interface AuthenticatedUser {
  id: string;
  name: string;
  email: string;
  phone_number: string | null;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface LoginResponse {
  success: boolean;
  message: string;
}

export interface LogoutResponse {
  success: boolean;
  message: string;
}

export type CurrentUserResponse =
  | {
      success: true;
      user: AuthenticatedUser;
    }
  | {
      success: false;
      message: string;
    };