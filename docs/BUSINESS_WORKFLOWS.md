# 🔄 LifeOS — End-to-End Business Workflows & Sequence Analysis

This document details the actual end-to-end operational and business workflows implemented within LifeOS based strictly on codebase trace analysis.

---

## 1. Workflow Index

1. **WF-01: User Authentication & JWT Session Security Lifecycle**
2. **WF-02: Web Content Clipping & Knowledge Graph Integration Workflow**
3. **WF-03: Document Upload, PDF Text Parsing (Apache PDFBox) & AI Extraction Workflow**
4. **WF-04: OKR Goal Breakdown to Task Execution Workflow**
5. **WF-05: Personal Financial Transaction & Net Worth Projection Workflow**
6. **WF-06: Dynamic Configuration Vault Credentials & AES Token Encryption Workflow**

---

## 2. Detailed Workflow Traces

### WF-01: User Authentication & JWT Session Security Lifecycle

* **Starting Point:** User submits credentials at `/login`.
* **Actors:** Unauthenticated Web User / Extension, AuthController, UserService, Spring Security, MySQL DB.
* **Screens Involved:** `/login`, `/register`, `/forgot-password`, `/reset-password`.
* **Final Outcome:** Valid JWT Access Token (stored in `sessionStorage`) and Refresh Token (persisted in DB).

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant React UI as React SPA / Extension
    participant AuthCtrl as AuthController
    participant UserSvc as UserService
    participant SecConf as Spring Security / JJWT
    participant RefTokenSvc as RefreshTokenService
    participant DB as MySQL DB

    User->>React UI: Submit Username & Password
    React UI->>AuthCtrl: POST /api/auth/signin
    AuthCtrl->>UserSvc: authenticateUser(loginRequest)
    UserSvc->>SecConf: Validate Password (BCrypt)
    SecConf-->>UserSvc: Authentication Success
    UserSvc->>SecConf: generateJwtToken(username)
    SecConf-->>UserSvc: Access JWT Token
    UserSvc->>RefTokenSvc: createRefreshToken(userId)
    RefTokenSvc->>DB: INSERT into refresh_tokens
    DB-->>RefTokenSvc: Saved RefreshToken Entity
    UserSvc-->>AuthCtrl: JwtResponse (Token + UserDetails)
    AuthCtrl->>DB: INSERT into activity_logs ("USER_LOGIN")
    AuthCtrl-->>React UI: 200 OK + JWT Bearer & Refresh Tokens
    React UI->>User: Store Token in sessionStorage & Redirect to Dashboard
```

---

### WF-02: Web Content Clipping & Knowledge Graph Integration Workflow

* **Starting Point:** User clips a web article using the Chrome Extension Clipper popup.
* **Actors:** Web User, Chrome Extension, NoteController, NoteService, GraphController, Canvas Renderer.
* **Screens Involved:** Extension Popup (`popup.html`), Notes Page (`/notes`), Knowledge Graph (`/graph`).
* **Final Outcome:** Web clip stored as a Note entity; dynamic physics graph computes keyword/tag nodes & links automatically.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Clipper as Chrome Extension Clipper
    participant NoteCtrl as NoteController
    participant NoteSvc as NoteService
    participant DB as MySQL DB
    participant GraphCtrl as GraphController
    participant GraphUI as Knowledge Graph (/graph)

    User->>Clipper: Click "Clip Web Page to LifeOS"
    Clipper->>NoteCtrl: POST /api/notes (Bearer Token, Title, URL, Tags)
    NoteCtrl->>NoteSvc: createNote(user, noteDto)
    NoteSvc->>DB: INSERT into notes (user_id, title, content, tags)
    DB-->>NoteSvc: Note saved
    NoteCtrl-->>Clipper: 200 OK (Note JSON)
    
    User->>GraphUI: Navigate to /graph
    GraphUI->>GraphCtrl: GET /api/graph
    GraphCtrl->>DB: Fetch all Notes, Documents, Tasks, Goals, Events
    GraphCtrl->>GraphCtrl: Extract Keywords (>3 chars) & Parse Tags
    GraphCtrl->>GraphCtrl: Compute Edges/Links (Shared Tags & Keywords)
    GraphCtrl-->>GraphUI: GraphResponse (Nodes list & Links list)
    GraphUI->>User: Render Physics Force Canvas Graph
```

---

### WF-03: Document Upload, PDF Text Parsing & AI Extraction Workflow

* **Starting Point:** User uploads a PDF file on the Documents screen.
* **Actors:** User, DocumentController, DocumentService, Apache PDFBox Parser, AIService, MySQL DB.
* **Screens Involved:** `/documents`.
* **Final Outcome:** Binary PDF persisted to server disk, metadata & extracted text stored in `documents` DB table with AI summary.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant DocUI as React Documents Page
    participant DocCtrl as DocumentController
    participant DocSvc as DocumentService
    participant PDFBox as Apache PDFBox Engine
    participant AISvc as AIService
    participant DB as MySQL DB

    User->>DocUI: Select PDF & Click "Upload Document"
    DocUI->>DocCtrl: POST /api/documents/upload (Multipart File)
    DocCtrl->>DocSvc: uploadDocument(user, file)
    DocSvc->>DocSvc: Save File to Server Disk Storage (/uploads)
    DocSvc->>PDFBox: extractTextFromPdf(file)
    PDFBox-->>DocSvc: Raw Text String
    DocSvc->>AISvc: generateSummaryAndTags(rawText)
    AISvc-->>DocSvc: AI Summary & Categorization Tags
    DocSvc->>DB: INSERT into documents (file_name, extracted_text, ai_summary, ai_tags)
    DB-->>DocSvc: Document Entity
    DocCtrl-->>DocUI: 200 OK (Document Object)
    DocUI->>User: Display Document Row with View & Summary Controls
```

---

### WF-04: OKR Goal Breakdown to Task Execution Workflow

* **Starting Point:** User defines a multi-horizon Objective on the Goals screen and creates related Tasks.
* **Actors:** User, GoalController, TaskController, MySQL DB.
* **Screens Involved:** `/goals`, `/tasks`.
* **Final Outcome:** Objective tracked with progress meter; status updated upon task completions.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant GoalUI as Goals Screen
    participant TaskUI as Tasks Screen
    participant GoalCtrl as GoalController
    participant TaskCtrl as TaskController
    participant DB as MySQL DB

    User->>GoalUI: Create Goal ("Launch App v1", Target Date, Progress 0%)
    GoalUI->>GoalCtrl: POST /api/goals
    GoalCtrl->>DB: INSERT into goals
    DB-->>GoalUI: Goal Created
    
    User->>TaskUI: Add Task ("Complete QA Testing", Priority: HIGH)
    TaskUI->>TaskCtrl: POST /api/tasks
    TaskCtrl->>DB: INSERT into tasks
    DB-->>TaskUI: Task Created
    
    User->>TaskUI: Mark Task Status = COMPLETED
    TaskUI->>TaskCtrl: PATCH /api/tasks/{id}/status
    TaskCtrl->>DB: UPDATE tasks SET status = 'COMPLETED'
    
    User->>GoalUI: Update Goal Progress to 100% (Status: ACHIEVED)
    GoalUI->>GoalCtrl: PATCH /api/goals/{id}/progress
    GoalCtrl->>DB: UPDATE goals SET progress = 100, status = 'ACHIEVED'
    GoalCtrl-->>GoalUI: Updated Goal Object
```

---

### WF-05: Personal Financial Transaction & Net Worth Projection Workflow

* **Starting Point:** User logs income/expense entries on the Finance page.
* **Actors:** User, TransactionController, TransactionService, MySQL DB.
* **Screens Involved:** `/finance`, `/` (Dashboard Summary).
* **Final Outcome:** Financial ledger updated; Net worth metrics and expense category breakdowns recalculated.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant FinUI as Finance Page
    participant TxCtrl as TransactionController
    participant TxSvc as TransactionService
    participant DB as MySQL DB

    User->>FinUI: Add Transaction (Type: INCOME / EXPENSE, Amount, Category)
    FinUI->>TxCtrl: POST /api/transactions
    TxCtrl->>TxSvc: createTransaction(user, dto)
    TxSvc->>DB: INSERT into transactions
    DB-->>TxSvc: Saved Transaction Entity
    TxCtrl-->>FinUI: 200 OK
    
    FinUI->>TxCtrl: GET /api/transactions/summary
    TxCtrl->>TxSvc: calculateSummary(user)
    TxSvc->>DB: SUM(amount) WHERE type='INCOME' vs SUM(amount) WHERE type='EXPENSE'
    DB-->>TxSvc: Aggregate Totals
    TxSvc-->>TxCtrl: Financial Summary DTO (Net Balance, Total Income, Total Expenses)
    TxCtrl-->>FinUI: Render KPI Cards & Expense Chart
```

---

### WF-06: Dynamic Configuration Vault & Credentials Encryption Workflow

* **Starting Point:** User saves custom API keys (SMTP/OAuth/AI) in the Configuration Vault.
* **Actors:** User, ConfigurationVaultController, OAuthTokenEncryptionService (AES-256), MySQL DB.
* **Screens Involved:** `/settings`.
* **Final Outcome:** Vault settings persisted; secrets stored AES-256 encrypted and returned masked (`••••••••`) to UI.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant SetUI as Settings Page
    participant VaultCtrl as ConfigurationVaultController
    participant AES as OAuthTokenEncryptionService
    participant DB as MySQL DB

    User->>SetUI: Input SMTP Password & Groq AI API Key
    SetUI->>VaultCtrl: POST /api/config-vault (DTO with plain secrets)
    VaultCtrl->>AES: encrypt(smtpPassword)
    AES-->>VaultCtrl: Base64 AES Ciphertext
    VaultCtrl->>AES: encrypt(aiApiKey)
    AES-->>VaultCtrl: Base64 AES Ciphertext
    VaultCtrl->>DB: INSERT / UPDATE user_configurations
    DB-->>VaultCtrl: Configuration Persisted
    VaultCtrl-->>SetUI: 200 OK ("Vault updated successfully")
    
    SetUI->>VaultCtrl: GET /api/config-vault
    VaultCtrl->>DB: SELECT * FROM user_configurations WHERE user_id = ?
    DB-->>VaultCtrl: Raw Configuration Entity (with AES ciphertexts)
    VaultCtrl->>VaultCtrl: Mask ciphertexts with "••••••••"
    VaultCtrl-->>SetUI: DTO with masked secrets
    SetUI->>User: Display Configuration Status (Secrets Secured)
```
