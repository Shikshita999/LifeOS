# 🔐 LifeOS — Security Architecture & Data Protection

## 1. Security Overview

LifeOS follows strict enterprise security standards to guarantee confidentiality, data integrity, multi-tenant user isolation, and protection against web vulnerabilities.

```mermaid
graph TD
    Client[🌐 Client SPA / Extension] -->|HTTPS + Bearer JWT| CORS[🛡️ CORS Security Filter]
    CORS --> AuthFilter[🔐 AuthTokenFilter]
    AuthFilter --> ValidateJWT[🔑 JwtUtils Token Verification]
    ValidateJWT -->|Valid Signature & Unexpired| SecurityContext[👤 Spring Security Context]
    SecurityContext --> RBAC[🛡️ Role-Based Access Control @PreAuthorize]
    RBAC --> Controller[🎮 Controller Layer]
    Controller --> EncryptService[🔐 AES-256 Token Encryption Service]
    EncryptService --> DB[(💾 MySQL Database - AES Encrypted Vault)]
```

---

## 2. Authentication Architecture

### JWT Token Lifecycles & Verification
* **Library:** Java JWT (`io.jsonwebtoken:jjwt-api:0.11.5`).
* **Secret Key:** HMAC-SHA512 256-bit secret key supplied via environment variable `JWT_SECRET`.
* **Stateless Authentication:** Server maintains no session state (`SessionCreationPolicy.STATELESS`).
* **Token Rotation:** Authenticated users receive an Access JWT Token and a persistent Refresh Token (`refresh_tokens` table) stored upon login.
* **Automatic Refresh:** The frontend Axios client interceptor automatically catches `401 Unauthorized` responses and transparently issues a refresh token request to `/api/auth/refreshtoken`.

---

## 3. Password Security & Hashing

* **Algorithm:** BCrypt Password Hashing (`BCryptPasswordEncoder` with default strength 10).
* **Storage:** Plaintext passwords are never stored or logged. Password hashes are stored in `users.password_hash`.
* **Password Reset Protocol:** Secure single-use `PasswordResetToken` generated with SHA-256 randomness, set with expiration timestamps, and transmitted via system SMTP email.

---

## 4. Encryption Service (Configuration Vault Secrets)

* **Service Class:** `OAuthTokenEncryptionService.java`.
* **Algorithm:** AES-256-GCM symmetric encryption using a 256-bit derived key.
* **Target Credentials:**
  1. Dynamic SMTP Password (`user_configurations.encrypted_smtp_password`)
  2. Google OAuth Client Secret (`user_configurations.encrypted_google_client_secret`)
  3. Groq AI API Key (`user_configurations.encrypted_ai_api_key`)
  4. Gmail OAuth Refresh Tokens (`connected_email_accounts.encrypted_refresh_token`)
* **Masking:** API endpoints masking encrypted secrets with `••••••••` placeholders when returned to the UI.

---

## 5. Authorization & Multi-Tenant Data Isolation

* **Role-Based Access Control (RBAC):**
  * `ROLE_USER`: Standard access to personal notes, tasks, goals, finance, calendar, and vault settings.
  * `ROLE_ADMIN`: Administrative override permissions.
* **Row-Level Tenant Isolation:** Every repository query filters records explicitly by the authenticated user entity (`user_id`). Users cannot view, modify, or delete records belonging to other user accounts.

---

## 6. Protection Against Common Web Attacks

1. **SQL Injection Prevention:** All database operations utilize Spring Data JPA / Hibernate parameterized Object-Relational Mapping (ORM) queries. No raw SQL string concatenation is used.
2. **Cross-Origin Resource Sharing (CORS):** Strict CORS source whitelist (`CorsConfigurationSource`) supporting explicitly declared frontend domains (`localhost`, `chrome-extension://*`, Vercel, Render static apps).
3. **Cross-Site Scripting (XSS):** React automatically escapes text content prior to DOM rendering.
4. **CSRF Protection:** CSRF is disabled in favor of stateless JWT tokens transmitted via `Authorization` HTTP headers.
