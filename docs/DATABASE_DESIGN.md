# 💾 LifeOS — Database Design & Entity Relationship Documentation

## 1. Overview

LifeOS uses a relational database model implemented on **MySQL 8.0** (Aiven Cloud Managed with SSL). The database schema contains **24 domain entities** mapped via Spring Data JPA / Hibernate.

All user data tables enforce strong multi-tenant data isolation using a foreign key constraint referencing `users(id)`.

---

## 2. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    users ||--o{ notes : "owns"
    users ||--o{ documents : "owns"
    users ||--o{ events : "owns"
    users ||--o{ tasks : "owns"
    users ||--o{ goals : "owns"
    users ||--o{ learnings : "owns"
    users ||--o{ job_applications : "owns"
    users ||--o{ transactions : "owns"
    users ||--o{ activity_logs : "owns"
    users ||--o| user_configurations : "configures"
    users ||--o{ refresh_tokens : "authenticates"
    users ||--o{ password_reset_tokens : "requests"
    users ||--o{ email_verification_tokens : "verifies"
    users ||--o{ connected_email_accounts : "links"
    connected_email_accounts ||--o{ email_messages : "fetches"
    email_messages ||--o{ email_attachments : "contains"
    email_messages ||--o{ email_ai_analyses : "analyzes"

    users {
        bigint id PK
        varchar username UK
        varchar email UK
        varchar password_hash
        enum role
        boolean email_verified
    }

    user_configurations {
        bigint id PK
        bigint user_id FK, UK
        varchar smtp_host
        varchar encrypted_smtp_password
        varchar encrypted_google_client_id
        varchar encrypted_ai_api_key
    }

    notes {
        bigint id PK
        bigint user_id FK
        varchar title
        text content
        boolean is_pinned
        boolean is_favorite
        text ai_summary
    }

    documents {
        bigint id PK
        bigint user_id FK
        varchar file_name
        varchar file_path
        text extracted_text
        text ai_summary
    }

    tasks {
        bigint id PK
        bigint user_id FK
        varchar title
        varchar priority
        varchar status
        datetime due_date
    }

    goals {
        bigint id PK
        bigint user_id FK
        varchar title
        int progress
        varchar status
        date target_date
    }

    transactions {
        bigint id PK
        bigint user_id FK
        varchar description
        decimal amount
        varchar type
        date date
    }

    job_applications {
        bigint id PK
        bigint user_id FK
        varchar company
        varchar role
        varchar status
        varchar salary
    }

    learnings {
        bigint id PK
        bigint user_id FK
        varchar topic
        varchar status
        int progress
    }

    events {
        bigint id PK
        bigint user_id FK
        varchar title
        datetime start_time
        datetime end_time
    }
```

---

## 3. Detailed Entity Schema Catalog (24 Tables)

### 1. `users`
* **Purpose:** Core user account and preference entity.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Unique Constraints:** `username` (VARCHAR 50), `email` (VARCHAR 100).
* **Fields:** `password_hash`, `role` (ENUM: `USER`, `ADMIN`), `email_verified` (BOOLEAN), `email_verified_at` (DATETIME), `bio`, `ai_tone`, `auto_extract_tasks`, `ai_focus_area`, `email_summaries`, `push_alerts`, `sms_reminders`, `allow_note_analysis`, `allow_search_indexing`, `telemetry_level`, `created_at`, `updated_at`.

### 2. `user_configurations`
* **Purpose:** Encrypted configuration vault for dynamic credentials.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)` (`UNIQUE`, 1-to-1)
* **Fields:** `smtp_host`, `smtp_port`, `smtp_username`, `encrypted_smtp_password` (VARCHAR 1000), `smtp_from_address`, `smtp_from_name`, `encrypted_google_client_id`, `encrypted_google_client_secret`, `google_redirect_uri`, `ai_provider`, `encrypted_ai_api_key`.

### 3. `notes`
* **Purpose:** Personal markdown note storage.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `title` (VARCHAR 255), `content` (TEXT), `is_pinned` (BOOLEAN), `is_archived` (BOOLEAN), `is_favorite` (BOOLEAN), `category`, `tags`, `ai_summary` (TEXT), `version` (INT), `created_at`, `updated_at`.

### 4. `documents`
* **Purpose:** PDF & uploaded document storage metadata and OCR text.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `file_name` (VARCHAR 255), `file_type` (VARCHAR 100), `file_path` (VARCHAR 512), `file_size` (BIGINT), `extracted_text` (TEXT), `ai_summary` (TEXT), `ai_tags`, `ai_category`, `created_at`, `updated_at`.

### 5. `tasks`
* **Purpose:** Daily and project task execution items.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `title` (VARCHAR 255), `description` (TEXT), `due_date` (DATETIME), `priority` (`LOW`, `MEDIUM`, `HIGH`), `status` (`TODO`, `IN_PROGRESS`, `COMPLETED`), `category`, `created_at`.

### 6. `goals`
* **Purpose:** OKR multi-horizon goals tracking.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `title` (VARCHAR 255), `description` (TEXT), `target_date` (DATE), `progress` (INT 0-100), `status` (`IN_PROGRESS`, `ACHIEVED`, `ABANDONED`), `category`, `created_at`.

### 7. `transactions`
* **Purpose:** Personal income and expense ledger entries.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `description` (VARCHAR 255), `amount` (DECIMAL 12,2), `type` (`INCOME`, `EXPENSE`), `category`, `date` (DATE), `created_at`.

### 8. `job_applications`
* **Purpose:** Career application & recruitment stage tracking.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `company` (VARCHAR 255), `role` (VARCHAR 255), `status` (`APPLIED`, `INTERVIEWING`, `OFFER`, `REJECTED`), `salary`, `url`, `notes` (TEXT), `applied_date` (DATE), `created_at`.

### 9. `learnings`
* **Purpose:** Educational roadmap and study tracker.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `topic` (VARCHAR 255), `source`, `status` (`TO_LEARN`, `LEARNING`, `COMPLETED`), `progress` (INT 0-100), `notes` (TEXT), `created_at`.

### 10. `events`
* **Purpose:** Calendar schedule time-blocking entries.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `title` (VARCHAR 255), `description` (TEXT), `start_time` (DATETIME), `end_time` (DATETIME), `all_day` (BOOLEAN), `color`, `category`.

### 11. `activity_logs`
* **Purpose:** Audit logging of user system actions.
* **Primary Key:** `id` (`BIGINT AUTO_INCREMENT`)
* **Foreign Key:** `user_id` -> `users(id)`
* **Fields:** `action` (VARCHAR 100), `details` (TEXT), `created_at`.

### 12–24. Auxiliary & Email Persistence Entities
* `connected_email_accounts`: OAuth email connection tokens and sync timestamps.
* `email_messages`: Cached email message bodies, subjects, senders.
* `email_attachments`: Attachment filenames, MIME types, and path links.
* `email_drafts`: AI-generated and saved draft responses.
* `email_ai_analyses`: AI classification, urgency scores, and email summaries.
* `email_actions`: Extracted actionable tasks derived from email bodies.
* `email_extracted_data`: Extracted metadata key-values (e.g. flight numbers, dates).
* `email_delivery_logs`: Transactional system email logs.
* `email_sync_histories`: Operational logs of background synchronization runs.
* `oauth_states`: CSRF state tokens for Google OAuth initiation.
* `password_reset_tokens`: Security reset tokens with expiration timestamps.
* `refresh_tokens`: Session refresh tokens with expiry checks.
* `email_verification_tokens`: User account email verification tokens.
