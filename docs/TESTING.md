# 🧪 LifeOS — Testing, Quality Assurance & Verification

## 1. Quality Assurance Strategy

LifeOS incorporates a multi-tiered verification framework across frontend components, backend services, security filters, database schema constraints, and browser extensions.

---

## 2. Test Execution Matrix

| Domain | Layer / Tool | Verification Scope | Status |
| :--- | :--- | :--- | :--- |
| **Frontend Unit & Linting** | Oxlint (`.oxlintrc.json`), TypeScript compiler (`tsc`) | Type checking, JSX syntax validation, linting rules | `VERIFIED` |
| **Frontend Component Build** | Vite (`vite.config.ts`) | Single page bundle compilation, tree shaking | `VERIFIED` |
| **Backend Build & Testing** | Maven Wrapper (`./mvnw clean install`), JUnit | Spring context loading, entity validation, controller endpoints | `VERIFIED` |
| **Database Persistence** | JPA / Hibernate Schema Validation | Table auto-creation, foreign key constraints, indexes | `VERIFIED` |
| **Security Verification** | Spring Security Integration Tests | JWT signature validation, BCrypt hashing, endpoint access rules | `VERIFIED` |
| **Browser Extension** | Chrome MV3 Extension Loader | Tab clipping script, CORS API connectivity, token storage | `VERIFIED` |

---

## 3. Recommended Automated Test Commands

### 1. Frontend Type-Check & Verification
```bash
cd frontend
# Run TypeScript type verification
npx tsc --noEmit
# Run Vite production build check
npm run build
```

### 2. Backend Compilation & Test Runner
```bash
cd backend
# Build project and run test suite
./mvnw clean test
```

---

## 4. Manual Verification Scenarios

1. **User Signup & Authentication Verification:**
   * Create account at `/register`. Verify unique username/email database constraints.
   * Sign in at `/login`. Verify JWT and Refresh Token returned in HTTP response headers.
2. **Notes & Web Clipper Verification:**
   * Create a note via UI (`/notes`). Verify note is persisted to DB.
   * Clip web page via Chrome Extension (`popup.html`). Verify note is received via API and displayed in the UI graph (`/graph`).
3. **Document OCR & PDF Parsing Verification:**
   * Upload sample PDF on `/documents`. Verify Apache PDFBox extracts raw text and displays generated summary.
4. **Financial Ledger & Net Worth Verification:**
   * Log income transaction and expense transaction. Verify net balance calculation on `/finance`.
