# 📦 LifeOS — Application Module Catalog & Inventory

This document provides a complete inventory of every module in the LifeOS application ecosystem based strictly on codebase analysis.

---

## 📊 Summary Module Inventory Matrix

| Module ID | Module Name | Implementation Status | Primary Tech Stack | Database Entities | Key APIs |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOD-01** | Authentication & Session Management | `IMPLEMENTED` | Spring Security, JJWT, React | `User`, `RefreshToken`, `PasswordResetToken`, `EmailVerificationToken` | `/api/auth/*` |
| **MOD-02** | Executive Command Dashboard | `IMPLEMENTED` | React 19, Recharts, Spring Boot | `ActivityLog`, `Task`, `Goal`, `Transaction` | `/api/dashboard/*`, `/api/analytics` |
| **MOD-03** | Notes & Brain Knowledge Storage | `IMPLEMENTED` | React, Spring Boot, Heuristic AI | `Note` | `/api/notes/*` |
| **MOD-04** | Physics Knowledge Graph | `IMPLEMENTED` | HTML5 Canvas, React, Spring Boot | `Note`, `Document`, `Task`, `Goal`, `Event`, `Learning` | `/api/graph` |
| **MOD-05** | Document OCR & PDF Vault | `IMPLEMENTED` | Apache PDFBox, Spring Boot | `Document` | `/api/documents/*` |
| **MOD-06** | Time-Blocking Schedule Calendar | `IMPLEMENTED` | React, Spring Boot | `Event` | `/api/events/*` |
| **MOD-07** | Task & Priority Execution | `IMPLEMENTED` | React, Zustand, Spring Boot | `Task` | `/api/tasks/*` |
| **MOD-08** | OKR Goal & Milestone Tracker | `IMPLEMENTED` | React, Spring Boot | `Goal` | `/api/goals/*` |
| **MOD-09** | Skill & Learning Roadmap | `IMPLEMENTED` | React, Spring Boot | `Learning` | `/api/learnings/*` |
| **MOD-10** | Career & Job Application Manager | `IMPLEMENTED` | React, Spring Boot | `JobApplication` | `/api/job-applications/*` |
| **MOD-11** | Personal Finance & Net Worth Manager | `IMPLEMENTED` | React, Spring Boot | `Transaction` | `/api/transactions/*` |
| **MOD-12** | Chrome Extension Brain Clipper | `IMPLEMENTED` | Chrome MV3 JS, REST API | N/A (Consumes Note API) | `/api/auth/signin`, `/api/notes` |
| **MOD-13** | Encrypted Configuration Vault | `IMPLEMENTED` | Java AES-256, React | `UserConfiguration` | `/api/config-vault/*` |
| **MOD-14** | Email Sync & Gmail Integration | `PARTIALLY IMPLEMENTED` | Java Gmail API, React | `ConnectedEmailAccount`, `EmailMessage`, `EmailDraft`, `EmailAction` | `/api/email/*`, `/api/auth/google/*` |
| **MOD-15** | Mobile Layout Simulator | `IMPLEMENTED` | React 19, iFrame Simulator | N/A (Frontend Only Tool) | N/A |
| **MOD-16** | System Integration Hub | `IMPLEMENTED` | React, Spring Boot | `UserConfiguration`, `ConnectedEmailAccount` | `/api/integrations/status` |

---

## 🔍 Detailed Module Specifications

### MOD-01: Authentication & Session Management
* **Purpose:** Provides user signup, login, JWT token issuance, session refresh, email verification, password reset workflows, and security entry points.
* **Screens / Pages:** `/login`, `/register`, `/forgot-password`, `/reset-password`, `/verify-email`, `/resend-verification`.
* **User Roles:** `USER`, `ADMIN`.
* **Frontend Implementation:** `Login.tsx`, `Register.tsx`, `ForgotPassword.tsx`, `ResetPassword.tsx`, `VerifyEmail.tsx`, `ResendVerification.tsx`, `useAuthStore.ts`, `api.ts` axios interceptor.
* **Backend Implementation:** `AuthController.java`, `UserService.java`, `RefreshTokenService.java`, `WebSecurityConfig.java`, `JwtUtils.java`, `AuthTokenFilter.java`.
* **Database Entities:** `User` (`users`), `RefreshToken` (`refresh_tokens`), `PasswordResetToken` (`password_reset_tokens`), `EmailVerificationToken` (`email_verification_tokens`).
* **APIs:** `POST /api/auth/signup`, `POST /api/auth/signin`, `POST /api/auth/refreshtoken`, `POST /api/auth/signout`, `GET /api/auth/verify`, `POST /api/auth/resend-verification`, `POST /api/auth/forgot-password`, `POST /api/auth/reset-password`.
* **Business Rules:** Username and email must be unique. Password stored via BCrypt. Access JWT expires after configured period; Refresh Token enables seamless session continuation.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-02: Executive Command Dashboard
* **Purpose:** Centralized operational overview presenting aggregated productivity metrics, habit progress, urgent tasks, and financial balance.
* **Screens / Pages:** `/`.
* **Frontend Implementation:** `Dashboard.tsx`, `AIChatWidget.tsx`, `Navbar.tsx`, `Sidebar.tsx`.
* **Backend Implementation:** `DashboardController.java`, `AnalyticsController.java`, `RecommendationController.java`.
* **Database Entities:** Aggregates data from `Task`, `Goal`, `Transaction`, `Note`, `ActivityLog`.
* **APIs:** `GET /api/dashboard/summary`, `GET /api/dashboard/activity-logs`, `GET /api/analytics`, `GET /api/recommendations`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-03: Notes & Brain Knowledge Storage
* **Purpose:** Personal note management with markdown content, categorization, tagging, pinning, favoriting, archiving, AI summary generation, and task extraction.
* **Screens / Pages:** `/notes`.
* **Frontend Implementation:** `Notes.tsx`, `useNoteStore.ts`.
* **Backend Implementation:** `NoteController.java`, `NoteService.java`, `AIService.java`.
* **Database Entities:** `Note` (`notes`).
* **APIs:** `GET /api/notes`, `POST /api/notes`, `GET /api/notes/{id}`, `PUT /api/notes/{id}`, `DELETE /api/notes/{id}`, `PATCH /api/notes/{id}/favorite`, `PATCH /api/notes/{id}/pin`, `PATCH /api/notes/{id}/archive`, `POST /api/notes/generate-ai-summary`, `POST /api/notes/extract-tasks`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-04: Interactive Physics Knowledge Graph
* **Purpose:** Renders an interactive 2D physics-based force canvas map illustrating relationships between notes, documents, tasks, goals, and learning modules based on keyword overlap and tag matching.
* **Screens / Pages:** `/graph`.
* **Frontend Implementation:** `KnowledgeGraph.tsx`, HTML5 Canvas API renderer.
* **Backend Implementation:** `GraphController.java` (computes nodes and keyword/tag link edges dynamically).
* **Database Entities:** `Note`, `Document`, `Task`, `Goal`, `Event`, `Learning`.
* **APIs:** `GET /api/graph`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-05: Document OCR & PDF Vault
* **Purpose:** Handles document uploads, extracts raw text from PDF files using Apache PDFBox, performs AI classification/tagging, generates summaries, and provides secure download endpoints.
* **Screens / Pages:** `/documents`.
* **Frontend Implementation:** `Documents.tsx`, `useDocStore.ts`.
* **Backend Implementation:** `DocumentController.java`, `DocumentService.java` (PDFBox integration), file storage manager.
* **Database Entities:** `Document` (`documents`).
* **APIs:** `GET /api/documents`, `POST /api/documents/upload`, `GET /api/documents/{id}`, `DELETE /api/documents/{id}`, `GET /api/documents/{id}/download`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-06: Time-Blocking Schedule Calendar
* **Purpose:** Time management calendar allowing creation and management of scheduled events with color tags and category breakdowns.
* **Screens / Pages:** `/calendar`.
* **Frontend Implementation:** `Calendar.tsx`, `useEventStore.ts`.
* **Backend Implementation:** `EventController.java`, `EventService.java`.
* **Database Entities:** `Event` (`events`).
* **APIs:** `GET /api/events`, `POST /api/events`, `PUT /api/events/{id}`, `DELETE /api/events/{id}`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-07: Task & Priority Execution
* **Purpose:** Priority task management system supporting priority categories (Low, Medium, High) and status workflow states (Todo, In Progress, Completed).
* **Screens / Pages:** `/tasks`.
* **Frontend Implementation:** `Tasks.tsx`, `useTaskStore.ts`.
* **Backend Implementation:** `TaskController.java`, `TaskService.java`.
* **Database Entities:** `Task` (`tasks`).
* **APIs:** `GET /api/tasks`, `POST /api/tasks`, `PUT /api/tasks/{id}`, `DELETE /api/tasks/{id}`, `PATCH /api/tasks/{id}/status`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-08: OKR Goal & Milestone Tracker
* **Purpose:** Objective & Key Results tracking platform supporting multi-horizon goals, target dates, progress meters (0-100%), and milestone statuses.
* **Screens / Pages:** `/goals`.
* **Frontend Implementation:** `Goals.tsx`, `useGoalStore.ts`.
* **Backend Implementation:** `GoalController.java`, `GoalService.java`.
* **Database Entities:** `Goal` (`goals`).
* **APIs:** `GET /api/goals`, `POST /api/goals`, `PUT /api/goals/{id}`, `DELETE /api/goals/{id}`, `PATCH /api/goals/{id}/progress`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-09: Skill & Learning Roadmap
* **Purpose:** Educational skill roadmap and knowledge tracker for monitoring study subjects, documentation links, completion progress, and notes.
* **Screens / Pages:** `/learning`.
* **Frontend Implementation:** `Learning.tsx`, `useLearningStore.ts`.
* **Backend Implementation:** `LearningController.java`, `LearningService.java`.
* **Database Entities:** `Learning` (`learnings`).
* **APIs:** `GET /api/learnings`, `POST /api/learnings`, `PUT /api/learnings/{id}`, `DELETE /api/learnings/{id}`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-10: Career & Job Application Manager
* **Purpose:** CRM-style tracker for candidate job applications, interviewing stages, salary expectations, link bookmarks, and follow-up notes.
* **Screens / Pages:** `/career`.
* **Frontend Implementation:** `Career.tsx`, `useCareerStore.ts`.
* **Backend Implementation:** `JobApplicationController.java`, `JobApplicationService.java`.
* **Database Entities:** `JobApplication` (`job_applications`).
* **APIs:** `GET /api/job-applications`, `POST /api/job-applications`, `PUT /api/job-applications/{id}`, `DELETE /api/job-applications/{id}`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-11: Personal Finance & Net Worth Manager
* **Purpose:** Personal ledger system for recording income and expenses, running category breakdowns, calculating current net worth, and tracking savings progress.
* **Screens / Pages:** `/finance`.
* **Frontend Implementation:** `Finance.tsx`, `useFinanceStore.ts`.
* **Backend Implementation:** `TransactionController.java`, `TransactionService.java`.
* **Database Entities:** `Transaction` (`transactions`).
* **APIs:** `GET /api/transactions`, `POST /api/transactions`, `DELETE /api/transactions/{id}`, `GET /api/transactions/summary`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-12: Chrome Extension Brain Clipper
* **Purpose:** Standalone Chrome extension (Manifest V3) that clips current browser tab title and URL directly into LifeOS note storage via REST API.
* **Screens / Pages:** Chrome Extension popup modal (`popup.html`).
* **Frontend Implementation:** `extension/manifest.json`, `extension/popup.html`, `extension/popup.js`.
* **Backend Implementation:** Consumes `NoteController.java` (`POST /api/notes`) & `AuthController.java` (`POST /api/auth/signin`).
* **Database Entities:** Saves directly to `Note` table.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-13: Encrypted Configuration Vault
* **Purpose:** Security management settings allowing users to store custom SMTP email credentials, Google OAuth keys, and AI provider API keys. Sensitive keys are stored AES-256 encrypted in the database.
* **Screens / Pages:** `/settings` (Configuration Vault section).
* **Frontend Implementation:** `Settings.tsx`.
* **Backend Implementation:** `ConfigurationVaultController.java`, `UserConfigurationRepository.java`, `OAuthTokenEncryptionService.java`.
* **Database Entities:** `UserConfiguration` (`user_configurations`).
* **APIs:** `GET /api/config-vault`, `POST /api/config-vault`.
* **Implementation Status:** `IMPLEMENTED`.

---

### MOD-14: Email Sync & Gmail Integration
* **Purpose:** Gmail OAuth synchronization, inbox message caching, AI email analysis, and automated draft reply creation.
* **Screens / Pages:** `/email`.
* **Frontend Implementation:** `EmailInbox.tsx`.
* **Backend Implementation:** `EmailController.java`, `GoogleOAuthController.java`, `GmailSyncService.java`, `EmailAiService.java`.
* **Database Entities:** `ConnectedEmailAccount`, `EmailMessage`, `EmailAttachment`, `EmailDraft`, `EmailAiAnalysis`, `EmailAction`, `EmailExtractedData`, `EmailDeliveryLog`, `EmailSyncHistory`, `OAuthState`.
* **APIs:** `/api/email/*`, `/api/auth/google/*`.
* **Implementation Status:** `PARTIALLY IMPLEMENTED` (Backend engine and database entities exist; frontend page exists; requires user Google OAuth credentials in Vault).

---

### MOD-15: Mobile Layout Simulator
* **Purpose:** In-app viewport testing utility that embeds the application shell inside responsive device frames (iPhone, Pixel, iPad) to verify mobile UI responsiveness.
* **Screens / Pages:** `/mobile-simulator`.
* **Frontend Implementation:** `MobileSimulator.tsx` (Frontend-only simulation framing).
* **Backend Implementation:** None required (pure presentation tool).
* **Implementation Status:** `IMPLEMENTED` (Frontend Only).

---

### MOD-16: System Integration Hub
* **Purpose:** Real-time health check dashboard displaying status of database connection, AI provider availability, SMTP mailer setup, and Gmail OAuth status.
* **Screens / Pages:** `/integrations`.
* **Frontend Implementation:** `Integrations.tsx`.
* **Backend Implementation:** `IntegrationController.java`.
* **Database Entities:** Queries `UserConfiguration` and `ConnectedEmailAccount`.
* **APIs:** `GET /api/integrations/status`.
* **Implementation Status:** `IMPLEMENTED`.
