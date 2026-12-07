# 📘 LifeOS — Unified Master Technical Documentation

---

## 📑 Master Table of Contents

1. [Executive Summary & System Intent](#1-executive-summary--system-intent)
2. [Complete Application Module Inventory](#2-complete-application-module-inventory)
3. [End-to-End Business Workflows](#3-end-to-end-business-workflows)
4. [System Architecture & Layer Breakdown](#4-system-architecture--layer-breakdown)
5. [Database Design & 24 Entity Schemas](#5-database-design--24-entity-schemas)
6. [Complete REST API Specification](#6-complete-rest-api-specification)
7. [UI/UX & Screen Catalog](#7-uiux--screen-catalog)
8. [Security & Encryption Architecture](#8-security--encryption-architecture)
9. [DevOps & Cloud Deployment Guide](#9-devops--cloud-deployment-guide)
10. [Verification Audit & Metrics Tally](#10-verification-audit--metrics-tally)

---

## 1. Executive Summary & System Intent

**LifeOS** is an enterprise-grade AI personal digital brain, productivity command center, and knowledge management ecosystem. It unifies daily task execution, multi-horizon goal setting (OKRs), calendar scheduling, note taking, PDF document OCR/parsing, personal financial ledger tracking, skill roadmap management, career application tracking, and dynamic multi-modal AI intelligence into a single interactive command center.

### Core Stack Summary:
* **Frontend:** React 19, TypeScript 5.5, Vite 5.4, Tailwind CSS 3.4, Zustand 4.5, Lucide Icons.
* **Backend:** Spring Boot 3.3.2, Java 17, Spring Security 6.3, JJWT 0.11.5, Apache PDFBox 3.0.2.
* **Database:** Aiven Cloud Managed MySQL 8.0 (`sslmode=REQUIRED`), 24 JPA Domain Entities.
* **Browser Companion:** Chrome Extension Manifest V3 (Brain Clipper).
* **AI Provider Routing:** Groq Cloud Llama 3.3 70B & Vision Multi-modal AI + Fallback Heuristic Parsing.
* **Security & Encryption:** AES-256 Configuration Vault Encryption, BCrypt Passwords, JWT Stateless Sessions.

---

## 2. Complete Application Module Inventory

| Module Name | Implementation Status | Tech Stack | DB Entity | Primary APIs |
| :--- | :--- | :--- | :--- | :--- |
| **Authentication & Identity** | `IMPLEMENTED` | Spring Security, JJWT | `User`, `RefreshToken` | `/api/auth/*` |
| **Executive Command Dashboard** | `IMPLEMENTED` | React 19, Recharts | `ActivityLog`, Aggregate | `/api/dashboard/*` |
| **Notes & Knowledge Storage** | `IMPLEMENTED` | React, Spring Boot | `Note` | `/api/notes/*` |
| **Physics Knowledge Graph** | `IMPLEMENTED` | Canvas 2D, Java | All Entities | `/api/graph` |
| **Document OCR & PDF Vault** | `IMPLEMENTED` | Apache PDFBox | `Document` | `/api/documents/*` |
| **Time-Blocking Calendar** | `IMPLEMENTED` | React, Java | `Event` | `/api/events/*` |
| **Task & Priority Execution** | `IMPLEMENTED` | React, Zustand | `Task` | `/api/tasks/*` |
| **OKR Goal Tracker** | `IMPLEMENTED` | React, Java | `Goal` | `/api/goals/*` |
| **Skill Learning Matrix** | `IMPLEMENTED` | React, Java | `Learning` | `/api/learnings/*` |
| **Career & Job Tracker** | `IMPLEMENTED` | React, Java | `JobApplication` | `/api/job-applications/*` |
| **Personal Finance Ledger** | `IMPLEMENTED` | React, Java | `Transaction` | `/api/transactions/*` |
| **Chrome Extension Clipper** | `IMPLEMENTED` | Chrome MV3 JS | N/A (`Note`) | `/api/notes` |
| **Configuration Vault** | `IMPLEMENTED` | Java AES-256 | `UserConfiguration` | `/api/config-vault` |
| **Email Sync & Gmail** | `PARTIALLY IMPLEMENTED` | Java Gmail API | `ConnectedEmailAccount` | `/api/email/*` |
| **Mobile Simulator** | `IMPLEMENTED` | React 19 | N/A (Frontend Tool) | N/A |
| **System Integration Hub** | `IMPLEMENTED` | React, Java | Configuration | `/api/integrations/status` |

---

## 3. End-to-End Business Workflows

### Primary System Workflows:
1. **User Auth Lifecycle:** Signup -> Password Hash -> Signin -> JWT Generation -> Refresh Token DB Store -> Authenticated Request Authorization.
2. **Web Clipping to Knowledge Graph:** Chrome Extension Click -> POST `/api/notes` -> Database Persistence -> Graph Keywords & Tag Indexing -> 2D Canvas Physics Node Connection.
3. **PDF Upload & Text Extraction:** Multipart PDF Upload -> Apache PDFBox Text Stream Extraction -> AI Summarizer -> File Storage (`/uploads`) + DB Document Record Creation.
4. **OKR Goal Execution:** Create Goal (Progress 0%) -> Assign High Priority Task -> Complete Task -> Update Goal Progress (100% Achieved).
5. **Financial Ledger & Net Worth:** Log Income/Expense Entries -> Calculate Net Worth Aggregate -> Expense Category Chart Update.

---

## 4. System Architecture & Layer Breakdown

```mermaid
graph TD
    User([🌐 Web User / Extension]) --> CorsFilter[🛡️ CORS Security Filter]
    CorsFilter --> AuthFilter[🔐 AuthTokenFilter]
    AuthFilter --> Controllers[🎮 REST Controllers]
    Controllers --> Services[⚙️ Business Logic Services]
    Services --> PDFBox[📄 Apache PDFBox Parser]
    Services --> AIService[🤖 Groq AI / Heuristic Provider]
    Services --> JPA[💾 Spring Data JPA]
    JPA --> AivenDB[(💾 Aiven Cloud Managed MySQL 8.0)]
```

---

## 5. Database Design & 24 Entity Schemas

LifeOS utilizes 24 database tables:
`users`, `user_configurations`, `notes`, `documents`, `tasks`, `goals`, `transactions`, `job_applications`, `learnings`, `events`, `activity_logs`, `connected_email_accounts`, `email_messages`, `email_attachments`, `email_drafts`, `email_ai_analyses`, `email_actions`, `email_extracted_data`, `email_delivery_logs`, `email_sync_histories`, `oauth_states`, `password_reset_tokens`, `refresh_tokens`, `email_verification_tokens`.

---

## 6. Complete REST API Specification

Covering 50+ endpoints across 19 controllers:
- `/api/auth/*` (Signup, Signin, RefreshToken, Verify, ForgotPassword, ResetPassword)
- `/api/dashboard/*` (Summary, ActivityLogs)
- `/api/notes/*` (CRUD, Favorite, Pin, Archive, AI Summary, Extract Tasks)
- `/api/documents/*` (Upload, Download, CRUD)
- `/api/events/*`, `/api/tasks/*`, `/api/goals/*`, `/api/learnings/*`, `/api/job-applications/*`, `/api/transactions/*`
- `/api/graph`, `/api/search`, `/api/config-vault`, `/api/integrations/status`

---

## 7. UI/UX & Screen Catalog

21 Frontend pages + Chrome Extension popup interface:
`/login`, `/register`, `/forgot-password`, `/reset-password`, `/verify-email`, `/resend-verification`, `/`, `/notes`, `/documents`, `/calendar`, `/tasks`, `/goals`, `/learning`, `/career`, `/finance`, `/graph`, `/analytics`, `/integrations`, `/mobile-simulator`, `/email`, `/settings`.

---

## 8. Security & Encryption Architecture

* **Authentication:** JJWT Stateless Tokens + Persistent Refresh Tokens.
* **Password Hashing:** BCrypt Strength 10.
* **Vault Encryption:** AES-256-GCM token encryption for SMTP credentials, Google OAuth secrets, Groq AI keys.
* **Data Isolation:** User row-level query filtering (`user_id`).

---

## 9. DevOps & Cloud Deployment Guide

* **Frontend:** Hosted on Render Static Site at `https://lifeos-frontend-qxsy.onrender.com`.
* **Backend:** Hosted on Render Docker Web Service at `https://lifeos-backend-sh92.onrender.com`.
* **Database:** Hosted on Aiven Cloud Managed MySQL 8.0.

---

## 10. Verification Audit & Metrics Tally

* **Total Database Entities:** 24
* **Total Frontend Screens:** 22 (21 pages + Chrome Extension Popup)
* **Total API Operations:** 50+ across 19 Spring Controller classes
* **Total Implemented Modules:** 14 fully implemented, 1 partially implemented (Email OAuth Live Sync), 1 frontend-only simulator.
