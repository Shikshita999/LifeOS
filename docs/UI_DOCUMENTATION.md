# 🎨 LifeOS — UI/UX Documentation & Screen Specifications

## 1. Overview & Design System

The LifeOS user interface is designed as an interactive, dark/light mode adaptable enterprise digital brain dashboard built using **React 19**, **TypeScript**, and **Tailwind CSS**.

### Key Styling & Design Patterns
* **Theme Support:** Global Zustand theme store (`useThemeStore`) controlling dynamic HTML root dark/light class toggling.
* **Component Palette:** Glassmorphic translucent containers (`GlassCard.tsx`), neon accent highlights (`#06b6d4`, `#6366f1`, `#10b981`), high-contrast dark backgrounds (`#090d16`).
* **Icons & Micro-Interactions:** Lucide React Icon suite with subtle hover state transitions and interactive modal triggers.

---

## 2. Screen Specifications Catalog

### 1. Dashboard (`/`)
* **Purpose:** Executive command center displaying real-time metrics, active checklist items, expense summaries, habit trackers, and AI assistant widget.
* **User Role:** `USER`, `ADMIN`.
* **UI Sections:** Top Navbar with Universal Search trigger, Quick Metric KPI Cards (Notes Count, Active Tasks, OKR Goals, Net Worth), Active Task Checklist, Habit Heatmap Widget, Recent Activity Feed, Floating AI Chat Widget (`AIChatWidget.tsx`).
* **Buttons / Actions:** "Create Note", "Add Task", "Log Transaction", "Toggle AI Chat".
* **API Dependencies:** `GET /api/dashboard/summary`, `GET /api/dashboard/activity-logs`, `GET /api/analytics`, `GET /api/recommendations`.

---

### 2. Notes & Brain Vault (`/notes`)
* **Purpose:** Rich note creation, category filtering, search, note favoriting, pinning, archiving, AI summary generation, and task extraction.
* **UI Sections:** Note Category Sidebar Filter, Search Bar, Note Card Grid / List, Full Note Editor Modal, AI Action Bar.
* **Fields:** Note Title, Category, Tag Input (Comma-separated), Markdown Content Area.
* **Buttons / Actions:** "New Note", "Pin", "Favorite", "Archive", "Generate AI Summary", "Extract Tasks", "Delete Note".
* **API Dependencies:** `GET /api/notes`, `POST /api/notes`, `PUT /api/notes/{id}`, `DELETE /api/notes/{id}`, `PATCH /api/notes/{id}/favorite`, `PATCH /api/notes/{id}/pin`, `PATCH /api/notes/{id}/archive`, `POST /api/notes/generate-ai-summary`, `POST /api/notes/extract-tasks`.

---

### 3. Physics Knowledge Graph (`/graph`)
* **Purpose:** 2D interactive force-directed graph illustrating semantic connections between notes, tasks, goals, documents, and learnings.
* **UI Sections:** HTML5 Physics Canvas Viewport, Node Type Legend, Filter Toggle Controls, Node Detail Modal Drawer.
* **Buttons / Actions:** "Reset Zoom / Center", "Filter Nodes by Type" (Notes, Documents, Tasks, Goals, Events, Learnings).
* **API Dependencies:** `GET /api/graph`.

---

### 4. Document OCR & PDF Vault (`/documents`)
* **Purpose:** Upload binary PDF files, view extracted text via PDFBox, generate AI summaries, and download original files.
* **UI Sections:** Drag-and-Drop File Upload Dropzone, Document Table / Grid, PDF Text Viewer Drawer, AI Insights Panel.
* **Buttons / Actions:** "Upload Document", "View Extracted Text", "Download File", "Delete Document".
* **API Dependencies:** `GET /api/documents`, `POST /api/documents/upload`, `GET /api/documents/{id}/download`, `DELETE /api/documents/{id}`.

---

### 5. Time-Blocking Calendar (`/calendar`)
* **Purpose:** Interactive monthly and weekly time-blocking calendar grid for schedule management.
* **UI Sections:** Calendar Navigation Header (Month/Week/Day), Time-Block Schedule Grid, Event Creation Modal.
* **Fields:** Event Title, Description, Start Time, End Time, All-Day Checkbox, Category, Color Tag.
* **Buttons / Actions:** "Add Event", "Next Month", "Previous Month", "Today", "Delete Event".
* **API Dependencies:** `GET /api/events`, `POST /api/events`, `PUT /api/events/{id}`, `DELETE /api/events/{id}`.

---

### 6. Tasks & Priority Execution (`/tasks`)
* **Purpose:** Task list with priority filtering and status execution workflow states (Todo, In Progress, Completed).
* **UI Sections:** Task Filter Tabs (All, Todo, In Progress, Completed), Task Item Cards, New Task Modal.
* **Fields:** Task Title, Description, Priority Selector (Low, Medium, High), Category, Due Date.
* **Buttons / Actions:** "Add Task", "Toggle Status", "Edit Task", "Delete Task".
* **API Dependencies:** `GET /api/tasks`, `POST /api/tasks`, `PUT /api/tasks/{id}`, `DELETE /api/tasks/{id}`, `PATCH /api/tasks/{id}/status`.

---

### 7. Goals & OKR Tracker (`/goals`)
* **Purpose:** Multi-horizon goal setting with target dates, status tracking, and percentage progress bars.
* **UI Sections:** Objectives Summary Grid, Target Date Markers, Status Badges, Goal Creation Modal.
* **Fields:** Goal Title, Description, Target Date, Category, Progress Slider (0-100%), Status Selector.
* **Buttons / Actions:** "New Objective", "Update Progress", "Mark Achieved", "Delete Goal".
* **API Dependencies:** `GET /api/goals`, `POST /api/goals`, `PUT /api/goals/{id}`, `DELETE /api/goals/{id}`, `PATCH /api/goals/{id}/progress`.

---

### 8. Skill & Learning Matrix (`/learning`)
* **Purpose:** Roadmap logger for study subjects, learning resources, and progress tracking.
* **UI Sections:** Skill Card Grid, Resource Bookmarks, Study Notes Panel.
* **Fields:** Topic Title, Source Link, Status (To Learn, Learning, Completed), Progress Meter, Study Notes.
* **Buttons / Actions:** "Add Skill Topic", "Update Progress", "Delete Topic".
* **API Dependencies:** `GET /api/learnings`, `POST /api/learnings`, `PUT /api/learnings/{id}`, `DELETE /api/learnings/{id}`.

---

### 9. Career & Job Search Manager (`/career`)
* **Purpose:** Application stage tracking (Applied, Interviewing, Offer, Rejected), salary range tracking, and interview notes.
* **UI Sections:** Stage Pipeline Columns / Cards, Salary Metrics Header, Application Modal.
* **Fields:** Company Name, Role Title, Status, Salary Range, Application URL, Interview Notes, Applied Date.
* **Buttons / Actions:** "Log Application", "Update Pipeline Stage", "Delete Application".
* **API Dependencies:** `GET /api/job-applications`, `POST /api/job-applications`, `PUT /api/job-applications/{id}`, `DELETE /api/job-applications/{id}`.

---

### 10. Personal Finance Ledger (`/finance`)
* **Purpose:** Ledger tracking for income and expense transactions with net worth projection.
* **UI Sections:** Financial Summary KPI Cards (Total Income, Total Expense, Net Balance), Expense Category Breakdown Chart, Transaction Table.
* **Fields:** Description, Amount (Decimal), Type (Income / Expense), Category, Date.
* **Buttons / Actions:** "Log Transaction", "Filter by Date Range", "Delete Transaction".
* **API Dependencies:** `GET /api/transactions`, `POST /api/transactions`, `DELETE /api/transactions/{id}`, `GET /api/transactions/summary`.

---

### 11. Configuration Vault & Settings (`/settings`)
* **Purpose:** Encrypted configuration manager for custom SMTP mail server credentials, Google OAuth client keys, and Groq AI API keys.
* **UI Sections:** Configuration Vault Panel, Profile Settings Panel, Security & Password Change Panel, Preference Toggles.
* **Fields:** SMTP Host/Port/User/Pass, Google Client ID/Secret, Groq AI API Key, User Bio, AI Tone.
* **Buttons / Actions:** "Save Configuration Vault", "Update Profile", "Change Password".
* **API Dependencies:** `GET /api/config-vault`, `POST /api/config-vault`, `GET /api/settings/profile`, `PUT /api/settings/profile`, `PUT /api/settings/password`.

---

### 12. Email Inbox & Gmail Reader (`/email`)
* **Purpose:** Gmail sync status manager, email inbox view, AI summary, and reply draft generator.
* **UI Sections:** Email Account Status Header, Inbox List View, Message Reader Drawer, AI Action Generator.
* **Buttons / Actions:** "Sync Gmail", "Generate AI Reply Draft", "Connect Google Account".
* **API Dependencies:** `/api/email/*`, `/api/auth/google/*`.

---

### 13. System Integrations Hub (`/integrations`)
* **Purpose:** Live connection status monitor for database, AI provider, SMTP mailer, and Gmail OAuth.
* **UI Sections:** Integration Service Cards, Ping Status Badges, System Diagnostics.
* **Buttons / Actions:** "Test Connectivity", "Refresh Integration Status".
* **API Dependencies:** `GET /api/integrations/status`.

---

### 14. Mobile Layout Simulator (`/mobile-simulator`)
* **Purpose:** Viewport testing utility framing the application inside mobile/tablet device frames.
* **UI Sections:** Device Selector Toolbar (iPhone 15, Pixel 8, iPad Air, Desktop), Viewport Frame Container.
* **Buttons / Actions:** "Select Device", "Rotate Viewport".
* **API Dependencies:** Pure frontend presentation component.

---

### 15. Chrome Extension Clipper (`popup.html` / `popup.js`)
* **Purpose:** Browser extension popup that clips active tab titles and URLs directly into LifeOS note storage.
* **UI Sections:** Server Connection Badge & Settings (⚙️), Login Form View, Note Clipper View.
* **Fields:** Server URL Input, Username/Password, Note Title, Category Selector, Content Area.
* **Buttons / Actions:** "Save Server Settings", "Log In", "Clip Web Page to LifeOS", "Log Out".
* **API Dependencies:** `POST /api/auth/signin`, `POST /api/notes`.
