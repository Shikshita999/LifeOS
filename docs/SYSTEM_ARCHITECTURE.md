# 🏗️ LifeOS — System Architecture Documentation

## 1. High-Level Technical Architecture

**LifeOS** features a decoupled multi-tier architecture designed for high availability, security, and responsive performance.

```mermaid
graph TD
    subgraph Client Layer
        WebSPA[🌐 React 19 SPA - Render Static Host]
        Extension[✂️ Chrome Extension Manifest V3]
    end

    subgraph API & Gateway Security Layer
        CORS[🛡️ Cross-Origin Resource Sharing Filter]
        JWTFilter[🔐 AuthTokenFilter - JJWT Security]
        SecConfig[⚙️ WebSecurityConfig - Stateless Session]
    end

    subgraph Backend Application Layer
        Controllers[🎮 Spring Boot REST Controllers]
        Services[⚙️ Core Service Layer]
        AIParser[🤖 AI Engine & Fallback Heuristic]
        PDFEngine[📄 Apache PDFBox Document Processor]
    end

    subgraph Data & Integration Layer
        JPA[💾 Spring Data JPA / Hibernate]
        AivenDB[(💾 Aiven Cloud Managed MySQL 8.0 SSL)]
        GroqCloud[🤖 Groq Cloud AI API]
        SystemSMTP[📧 Multi-Tenant SMTP Mail Server]
    end

    WebSPA -->|HTTPS / REST API| CORS
    Extension -->|CORS / REST API| CORS
    CORS --> JWTFilter
    JWTFilter --> SecConfig
    SecConfig --> Controllers
    Controllers --> Services
    Services --> AIParser
    Services --> PDFEngine
    Services --> JPA
    AIParser --> GroqCloud
    Services --> SystemSMTP
    JPA -->|JDBC SSL| AivenDB
```

---

## 2. Layer Breakdown

### Layer A: Client / Presentation Layer
* **Technology:** React 19, TypeScript 5.5, Vite 5.4, Tailwind CSS 3.4.
* **State Management:** Zustand 4.5 client stores (`useAuthStore`, `useNoteStore`, `useTaskStore`, `useGoalStore`, `useFinanceStore`, `useDocStore`, `useEventStore`, `useCareerStore`, `useLearningStore`, `useSearchStore`, `useThemeStore`).
* **UI Controls & Visualizations:** Lucide React Icons, HTML5 Canvas API (Physics-based Knowledge Graph), Recharts (Analytics).
* **HTTP Client:** Axios with request/response interceptors for JWT injection and auto token refresh on `401 Unauthorized`.

### Layer B: Browser Companion Extension
* **Technology:** Chrome Extension Manifest V3.
* **Functionality:** Authenticates with backend REST API, extracts tab title/URL, and posts formatted notes directly to `/api/notes`.

### Layer C: Security & Gateway Layer
* **Security Filter:** `AuthTokenFilter` intercepts incoming HTTP requests, extracts `Authorization: Bearer <jwt>`, validates signature using `JwtUtils`, and populates `SecurityContextHolder`.
* **CORS Policy:** Permissive CORS handling configured via `CorsConfigurationSource` supporting `localhost`, `chrome-extension://*`, Vercel, and Render production static origins.

### Layer D: Backend Application Layer
* **Framework:** Spring Boot 3.3.2 running on Java 17.
* **Architecture Pattern:** Controller -> Service -> Repository -> Entity architecture.
* **Document Processing:** Apache PDFBox 3.0.2 for parsing binary PDF uploads and extracting raw text streams.
* **AI Provider Routing:** `AIService` checks user configuration for Groq API keys; falls back gracefully to internal heuristic algorithms if Groq cloud is unreachable.

### Layer E: Data Persistence Layer
* **Database Management System:** Aiven Cloud Managed MySQL 8.0.
* **ORM Framework:** Spring Data JPA with Hibernate.
* **SSL Security:** Configured with `sslmode=REQUIRED` over SSL socket factory.
* **Database Connection Pool:** HikariCP connection pool with automatic validation and reconnect policies.

---

## 3. Frontend Architecture

### Directory Architecture Overview
```
frontend/src/
├── assets/          # Static assets and icons
├── components/      # Shared presentation UI (Layout, Navbar, Sidebar, GlassCard, AIChatWidget, SearchOverlay)
├── pages/           # Screen controllers (21 page views)
├── stores/          # Zustand global state modules (11 stores)
├── types/           # TypeScript interfaces & DTO definitions
├── utils/           # Axios instance & HTTP request interceptor logic (api.ts)
├── App.tsx          # React Router v6 routing & Route Guards
└── main.tsx         # Application root renderer
```

### Route Guard Model
* **`ProtectedRoute`**: Verifies `isAuthenticated` state from `useAuthStore`. Wraps authenticated pages in `<Layout>`. Redirects unauthenticated requests to `/login`.
* **`AnonymousRoute`**: Ensures logged-in users cannot access `/login` or `/register`, auto-redirecting to `/`.

---

## 4. Backend Architecture

### Class Architecture Overview
```
backend/src/main/java/com/lifeos/api/
├── config/          # Spring beans & Jackson ObjectMapper proxy configuration
├── controller/      # 19 Spring REST Controllers (@RestController)
├── dto/             # 21 Data Transfer Objects
├── model/           # 24 JPA Domain Model Entities (@Entity)
├── repository/      # 24 Spring Data JPA Repositories (@Repository)
├── security/        # Spring Security, JWT utilities, UserDetailsService
└── service/         # 19 Core Business Logic Services (@Service)
```

### Exception Handling & Security Protocols
* **`AuthEntryPointJwt`**: Catches unauthenticated requests and returns clean HTTP 401 Unauthorized JSON error messages.
* **Global Controller Error Trapping:** Controller endpoints catch `RuntimeException` and return standard `MessageResponse` JSON DTOs with HTTP 400 Bad Request or HTTP 500 Internal Server Error status codes.
