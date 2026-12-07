# 🌐 LifeOS — Application Overview & Business Architecture

## 1. Executive Summary

**LifeOS** is an enterprise-grade, multi-tenant AI personal digital brain, knowledge management ecosystem, and personal productivity dashboard. It is engineered as a decoupled single-page application (SPA) backed by a high-performance Java REST API and relational database persistence.

The platform addresses information overload and fragmented productivity tools by unifying daily task execution, multi-horizon goal setting (OKRs), calendar scheduling, note taking, PDF document OCR/parsing, personal financial ledger tracking, skill roadmap management, career application tracking, and dynamic multi-modal AI intelligence into a single interactive command center.

---

## 2. Core Value Proposition

1. **Centralized Knowledge Graph:** Converts notes, documents, tasks, calendar events, goals, and learning items into interconnected graph nodes using physics-based force simulation.
2. **AI-Powered Automated Insights:** Integrates Groq Cloud (Llama 3.3 70B & Vision Multi-modal AI) with fallback heuristic parsing to auto-summarize notes, extract actionable tasks from content, and synthesize document insights.
3. **Enterprise Dynamic Configuration Vault:** Empowers users to configure custom SMTP servers, Google OAuth Client credentials, and Groq AI API keys directly from the UI, encrypted using AES-256 in the database.
4. **Browser Integration via Clipper:** Features a custom Chrome Extension (Manifest V3) that enables 1-click web page clipping directly into the user's LifeOS notes repository.
5. **Decoupled Modern Stack:** Built using React 19, TypeScript, Tailwind CSS, Zustand, Spring Boot 3.3.2 (Java 17), JPA/Hibernate, and Aiven Cloud Managed MySQL 8.0.

---

## 3. High-Level Project Inspection Matrix

| Inspection Area | Summary Findings |
| :--- | :--- |
| **Project Structure** | Decoupled monorepo containing `/frontend` (Vite SPA), `/backend` (Spring Boot), `/extension` (Chrome Manifest V3). |
| **Frontend Framework** | React 19.0.0, TypeScript 5.5, Vite 5.4, Tailwind CSS 3.4, Lucide Icons, Zustand 4.5 state stores. |
| **Backend Framework** | Spring Boot 3.3.2, Java 17, Spring Security 6.3, JJWT 0.11.5, Apache PDFBox 3.0.2. |
| **Database Persistence** | Aiven Cloud Managed MySQL 8.0 with SSL (`sslmode=REQUIRED`), 24 JPA entities. |
| **Authentication** | JWT Bearer Authentication (`JJWT`), Refresh Tokens stored in DB, BCrypt password hashing. |
| **Authorization** | Role-Based Access Control (`ROLE_USER`, `ROLE_ADMIN`), User-isolated row-level database filtering (`user_id`). |
| **External Integrations** | Groq Cloud Llama 3.3 API, Google OAuth 2.0 / Gmail Sync, SMTP Emailer, Chrome Extension Clipper. |

---

## 4. Key Functional Modules Overview

```mermaid
graph TD
    User([👤 User / Client]) --> Dashboard[📊 Dashboard & Analytics]
    User --> Brain[🕸️ AI Knowledge Brain & Notes]
    User --> Productivity[📅 Calendar, Tasks & OKR Goals]
    User --> Operations[💼 Career Tracker & Finance Ledger]
    User --> DocumentCenter[📄 PDF Document Parsing & OCR]
    User --> ConfigVault[🔐 Configuration Vault & Settings]
    
    Clipper([✂️ Chrome Clipper]) --> Brain
```

### Module Breakdown:
1. **Dashboard & Executive Command Center (`/`)**: Real-time KPI summaries, active task checklists, habit heatmaps, expense metrics, and quick action launchpads.
2. **Notes & Idea Vault (`/notes`)**: Rich note creation, category tagging, pinning, archiving, favoriting, AI summary generation, and task auto-extraction.
3. **Interactive Knowledge Graph (`/graph`)**: Physics-based HTML5 Canvas force graph visualizing cross-module semantic relationships based on shared tags and keywords.
4. **Document OCR & PDF Processing (`/documents`)**: Multipart PDF upload, Apache PDFBox text extraction, AI category tagging, summary generation, and document download.
5. **Time-Blocking Calendar (`/calendar`)**: Full interactive monthly/weekly calendar grid, custom color-coded categories, event modals, and time-block management.
6. **Task & Todo Manager (`/tasks`)**: Priority-ranked task manager (Low, Medium, High) with state toggling (Todo, In Progress, Completed).
7. **Goal & OKR Progress Tracker (`/goals`)**: Multi-horizon objective tracker with target dates, status tracking (In Progress, Achieved, Abandoned), and progress meters (0-100%).
8. **Skill & Learning Matrix (`/learning`)**: Skill roadmap logger, resource bookmarking, study notes, and completion tracking.
9. **Career & Job Search Manager (`/career`)**: Job application tracker (Applied, Interviewing, Offer, Rejected), salary range tracking, application links, and interview logs.
10. **Personal Finance Ledger (`/finance`)**: Dual-entry income & expense ledger, category tagging, date filtering, net worth projection, and total savings calculation.
11. **Configuration Vault (`/settings`)**: Encrypted credential manager for user-supplied SMTP credentials, Google OAuth client keys, and Groq AI API keys.
12. **Email Inbox & Sync (`/email`)**: Gmail OAuth sync status manager, email inbox reader, AI draft generation, and email action tracking.
13. **Mobile Responsive Simulator (`/mobile-simulator`)**: Interactive screen viewport tester supporting Mobile (iPhone/Pixel), Tablet (iPad), and Desktop viewports.
