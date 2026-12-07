# 📡 LifeOS — Complete API Documentation Reference

## 1. API Architecture Overview

The LifeOS REST API is built on **Spring Boot 3.3.2**. All endpoints operate on JSON payloads (`Content-Type: application/json`), except multipart file uploads which use `multipart/form-data`.

### Base URL
* **Development:** `http://localhost:8080/api`
* **Production:** `https://lifeos-backend-sh92.onrender.com/api`

### Authentication Security
Except for public authentication endpoints (`/api/auth/*`), all API requests **MUST** include a valid JWT Bearer Token in the HTTP Request Header:
```http
Authorization: Bearer <jwt_token>
```

---

## 2. API Endpoint Catalog

### 🔐 Auth & Identity (`/api/auth`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/signup` | Register new user account | Public | `SignupRequest` | `MessageResponse` |
| `POST` | `/api/auth/signin` | Authenticate user & issue JWT | Public | `LoginRequest` | `JwtResponse` |
| `POST` | `/api/auth/refreshtoken` | Exchange refresh token for new JWT | Public | `TokenRefreshRequest` | `TokenRefreshResponse` |
| `POST` | `/api/auth/signout` | Revoke session refresh token | JWT Bearer | None | `MessageResponse` |
| `GET` | `/api/auth/verify` | Verify email address token | Public | Query Param: `token` | `MessageResponse` |
| `POST` | `/api/auth/resend-verification` | Resend email verification link | Public | Query Param: `email` | `MessageResponse` |
| `POST` | `/api/auth/forgot-password` | Request password reset email | Public | Query Param: `email` | `MessageResponse` |
| `POST` | `/api/auth/reset-password` | Reset password using token | Public | `PasswordResetRequest` | `MessageResponse` |

---

### 📊 Dashboard & Metrics (`/api/dashboard`, `/api/analytics`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/dashboard/summary` | Aggregate dashboard stats | JWT Bearer | None | `DashboardSummary` |
| `GET` | `/api/dashboard/activity-logs` | Fetch user activity audit log | JWT Bearer | None | `List<ActivityLog>` |
| `GET` | `/api/analytics` | Fetch habit & productivity analytics | JWT Bearer | None | `Map<String, Object>` |
| `GET` | `/api/recommendations` | Get AI productivity recommendations | JWT Bearer | None | `List<RecommendationDTO>` |

---

### 📝 Notes & AI Knowledge (`/api/notes`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/notes` | Fetch active user notes | JWT Bearer | None | `List<Note>` |
| `POST` | `/api/notes` | Create a new note | JWT Bearer | `NoteDTO` | `Note` |
| `GET` | `/api/notes/{id}` | Fetch note by ID | JWT Bearer | None | `Note` |
| `PUT` | `/api/notes/{id}` | Update existing note | JWT Bearer | `NoteDTO` | `Note` |
| `DELETE` | `/api/notes/{id}` | Delete note by ID | JWT Bearer | None | `MessageResponse` |
| `PATCH` | `/api/notes/{id}/favorite` | Toggle favorite flag | JWT Bearer | None | `Note` |
| `PATCH` | `/api/notes/{id}/pin` | Toggle pin flag | JWT Bearer | None | `Note` |
| `PATCH` | `/api/notes/{id}/archive` | Toggle archive flag | JWT Bearer | None | `Note` |
| `POST` | `/api/notes/generate-ai-summary` | Generate AI summary for note | JWT Bearer | Map (`content`) | Map (`summary`) |
| `POST` | `/api/notes/extract-tasks` | Auto-extract tasks from note | JWT Bearer | Map (`content`) | `List<Task>` |

---

### 📄 Documents & PDF OCR (`/api/documents`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/documents` | Fetch all user documents | JWT Bearer | None | `List<Document>` |
| `POST` | `/api/documents/upload` | Upload PDF file for OCR/parsing | JWT Bearer | Multipart `file` | `Document` |
| `GET` | `/api/documents/{id}` | Get document metadata by ID | JWT Bearer | None | `Document` |
| `GET` | `/api/documents/{id}/download` | Download binary file resource | JWT Bearer | None | File Resource Stream |
| `DELETE` | `/api/documents/{id}` | Delete document and file | JWT Bearer | None | `MessageResponse` |

---

### 📅 Calendar & Schedule Events (`/api/events`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/events` | Fetch all scheduled events | JWT Bearer | None | `List<Event>` |
| `POST` | `/api/events` | Create new scheduled event | JWT Bearer | `EventDTO` | `Event` |
| `PUT` | `/api/events/{id}` | Update event details | JWT Bearer | `EventDTO` | `Event` |
| `DELETE` | `/api/events/{id}` | Delete scheduled event | JWT Bearer | None | `MessageResponse` |

---

### ✅ Tasks & Priority Management (`/api/tasks`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/tasks` | Fetch user task list | JWT Bearer | None | `List<Task>` |
| `POST` | `/api/tasks` | Create new task item | JWT Bearer | `TaskDTO` | `Task` |
| `PUT` | `/api/tasks/{id}` | Update task details | JWT Bearer | `TaskDTO` | `Task` |
| `DELETE` | `/api/tasks/{id}` | Delete task | JWT Bearer | None | `MessageResponse` |
| `PATCH` | `/api/tasks/{id}/status` | Update task status | JWT Bearer | Map (`status`) | `Task` |

---

### 🎯 OKR Goals (`/api/goals`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/goals` | Fetch all user goals | JWT Bearer | None | `List<Goal>` |
| `POST` | `/api/goals` | Create objective goal | JWT Bearer | `GoalDTO` | `Goal` |
| `PUT` | `/api/goals/{id}` | Update goal details | JWT Bearer | `GoalDTO` | `Goal` |
| `DELETE` | `/api/goals/{id}` | Delete goal | JWT Bearer | None | `MessageResponse` |
| `PATCH` | `/api/goals/{id}/progress` | Update goal progress meter | JWT Bearer | Map (`progress`, `status`) | `Goal` |

---

### 📚 Skill Learning & Career (`/api/learnings`, `/api/job-applications`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/learnings` | Fetch learning roadmap items | JWT Bearer | None | `List<Learning>` |
| `POST` | `/api/learnings` | Create skill learning item | JWT Bearer | `LearningDTO` | `Learning` |
| `PUT` | `/api/learnings/{id}` | Update learning progress | JWT Bearer | `LearningDTO` | `Learning` |
| `DELETE` | `/api/learnings/{id}` | Delete learning item | JWT Bearer | None | `MessageResponse` |
| `GET` | `/api/job-applications` | Fetch job application tracker | JWT Bearer | None | `List<JobApplication>` |
| `POST` | `/api/job-applications` | Log new job application | JWT Bearer | `JobApplicationDTO` | `JobApplication` |
| `PUT` | `/api/job-applications/{id}` | Update job application status | JWT Bearer | `JobApplicationDTO` | `JobApplication` |
| `DELETE` | `/api/job-applications/{id}` | Delete job application record | JWT Bearer | None | `MessageResponse` |

---

### 📈 Finance & Net Worth (`/api/transactions`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/transactions` | Fetch financial transactions | JWT Bearer | None | `List<Transaction>` |
| `POST` | `/api/transactions` | Create income/expense entry | JWT Bearer | `TransactionDTO` | `Transaction` |
| `DELETE` | `/api/transactions/{id}` | Delete financial transaction | JWT Bearer | None | `MessageResponse` |
| `GET` | `/api/transactions/summary` | Get financial totals & metrics | JWT Bearer | None | Map (`totalIncome`, `totalExpense`, `netBalance`) |

---

### 🕸️ Knowledge Graph & Search (`/api/graph`, `/api/search`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/graph` | Fetch graph nodes & link edges | JWT Bearer | None | `GraphResponse` |
| `GET` | `/api/search` | Universal global search | JWT Bearer | Query Param: `q` | `UniversalSearchResult` |

---

### 🔐 Configuration Vault & Settings (`/api/config-vault`, `/api/settings`)

| Method | Endpoint | Description | Auth Required | Request Body | Response DTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/config-vault` | Get configuration settings | JWT Bearer | None | `UserConfigurationDTO` |
| `POST` | `/api/config-vault` | Save configuration settings | JWT Bearer | `UserConfigurationDTO` | `MessageResponse` |
| `GET` | `/api/settings/profile` | Get user profile settings | JWT Bearer | None | `UserProfileResponse` |
| `PUT` | `/api/settings/profile` | Update profile settings | JWT Bearer | Map | `UserProfileResponse` |
| `PUT` | `/api/settings/password` | Change user password | JWT Bearer | Map | `MessageResponse` |
| `GET` | `/api/integrations/status` | Get integration connectivity status | JWT Bearer | None | Map (`database`, `aiProvider`, `smtp`, `gmail`) |
