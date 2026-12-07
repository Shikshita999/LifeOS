import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_enhanced_presentation():
    prs = Presentation()
    # 16:9 Widescreen (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette - Dark Premium Corporate Tech Theme
    DARK_BG = RGBColor(9, 13, 22)       # #090d16
    CARD_BG = RGBColor(20, 27, 45)      # #141b2d
    BORDER_COLOR = RGBColor(30, 41, 69) # #1e2945
    CYAN_ACCENT = RGBColor(6, 182, 212) # #06b6d4
    WHITE = RGBColor(255, 255, 255)
    GRAY_TEXT = RGBColor(148, 163, 184) # #94a3b8
    PURPLE_ACCENT = RGBColor(99, 102, 241) # #6366f1

    img_dir = r"C:\Users\iamco\Music\LifeOs Image"

    slides_data = [
        # Slide 1: Title Slide (No screenshot needed or intro branding)
        {
            "step": "TITLE",
            "title": "LifeOS — AI Personal Digital Brain & Command Dashboard",
            "subtitle": "Centralized Operating System for Knowledge, Tasks, Goals & Personal Growth",
            "points": [
                "Enterprise-Grade Multi-Tenant Personal Operating System",
                "Decoupled Full-Stack Architecture (React 19, Spring Boot 3.3.2, MySQL 8)",
                "AI-Driven Dynamic Knowledge Graph with Physics Force Simulation",
                "Encrypted Configuration Vault for Multi-Tenant Credentials (AES-256)"
            ],
            "kpi": "16 MODULES | 24 DB TABLES | 50+ REST APIS",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221824.png")
        },
        # Slide 2: Step 1 - Login Page
        {
            "step": "STEP 01",
            "title": "Secure User Authentication & Login Portal",
            "subtitle": "Entry Point for Multi-Tenant Digital Brain Access",
            "points": [
                "Stateless JWT Bearer token authentication with session refresh tokens",
                "BCrypt password hashing for secure credentials storage",
                "Self-service account registration, email verification, and password recovery",
                "Glassmorphism UI design featuring interactive cat mascot"
            ],
            "kpi": "BCRYPT PASSWORDS + JJWT TOKEN SECURITY",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221304.png")
        },
        # Slide 3: Step 2 - Main Dashboard
        {
            "step": "STEP 02",
            "title": "Executive Command Dashboard (Dark Mode)",
            "subtitle": "Real-Time Aggregated Overview & Productivity Score",
            "points": [
                "Real-time KPI metrics: Smart Notes count, Smart Documents count, Productivity Score (65%)",
                "Quick Add Note widget for instant idea capturing from dashboard home",
                "Brain Activity Timeline logging all system actions (logins, notes created/deleted)",
                "Quick Actions launchpad for 1-click note creation and document uploads"
            ],
            "kpi": "REAL-TIME METRIC CARDS & AUDIT TIMELINE",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221824.png")
        },
        # Slide 4: Step 3 - AI Assistant Widget
        {
            "step": "STEP 03",
            "title": "AI Assistant & Active Memory Engine",
            "subtitle": "Context-Aware AI Chatbot Powered by Groq Cloud Llama 3.3 70B",
            "points": [
                "Floating AI assistant widget accessible across all platform pages",
                "Direct indexing of user notes, documents, and tasks for natural language queries",
                "Pre-configured prompt suggestions ('Where is my resume?', 'Summarize today's work')",
                "Seamless fallback to internal heuristic parser if cloud model is offline"
            ],
            "kpi": "GROQ LLAMA 3.3 70B + VISION MULTI-MODAL AI",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221833.png")
        },
        # Slide 5: Step 4 - Light Mode Theme
        {
            "step": "STEP 04",
            "title": "Light Mode Theme Adaptability",
            "subtitle": "Sleek Glassmorphism Design System with Dual Theme Support",
            "points": [
                "Global Zustand theme store managing dynamic HTML class toggling",
                "Clean light mode palette for high-contrast daylight working environments",
                "Identical feature set and layout responsiveness across dark and light themes",
                "Persistent theme choices stored in user browser preferences"
            ],
            "kpi": "ZUSTAND THEME STORE (DARK / LIGHT TOGGLE)",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221843.png")
        },
        # Slide 6: Step 5 - AI Inbox
        {
            "step": "STEP 05",
            "title": "Digital Brain AI Inbox",
            "subtitle": "Automated Email Scanning, Categorization & Action Extraction",
            "points": [
                "Scans linked email accounts for action items, interview invites, and invoices",
                "Smart category filters: Important, Career, Interview, Finance, Documents, Travel",
                "AI-powered automated draft response generator for 1-click email replies",
                "Active classification powered by Groq Llama 3.3 70B AI model"
            ],
            "kpi": "AUTOMATED EMAIL ACTION EXTRACTION",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221901.png")
        },
        # Slide 7: Step 6 - Smart Notes
        {
            "step": "STEP 06",
            "title": "Smart Notes & Idea Vault",
            "subtitle": "Rich Note Creation with AI Enhancement & Context Links",
            "points": [
                "Category tagging (Personal, Work, Finance, Career) with comma-separated tags",
                "1-Click AI Enhance button generating automated summaries and key takeaways",
                "Quick action triggers for note pinning, favoriting, archiving, and deletion",
                "Related Context sidebar auto-discovering relevant documents and tasks"
            ],
            "kpi": "RICH MARKDOWN + AI AUTO-SUMMARIZATION",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221934.png")
        },
        # Slide 8: Step 7 - Smart Documents
        {
            "step": "STEP 07",
            "title": "Smart Documents & PDF OCR Vault",
            "subtitle": "Apache PDFBox Document Processing & Binary Storage",
            "points": [
                "Drag-and-drop file upload dropzone supporting PDF, DOCX, XLSX, TXT, images up to 20MB",
                "Apache PDFBox text extraction engine parsing raw PDF contents into searchable database text",
                "Automated AI metadata summary generation and category tagging (Career, Finance, Work)",
                "Stored brain document cards with 1-click text viewing and file download"
            ],
            "kpi": "APACHE PDFBOX PARSER + CLOUD PERSISTENCE",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221954.png")
        },
        # Slide 9: Step 8 - Calendar & Event Modal
        {
            "step": "STEP 08",
            "title": "Interactive Schedule Calendar & Event Creation",
            "subtitle": "Time-Blocking Schedule Management for Deadlines and Meetings",
            "points": [
                "Monthly and weekly interactive schedule grid displaying project milestones",
                "Modal event scheduler with start/end time pickers and category assignment",
                "Custom color label selectors (Purple, Cyan, Green, Yellow, Red)",
                "Direct API persistence saving scheduled events into the relational database"
            ],
            "kpi": "TIME-BLOCKING CALENDAR + COLOR TAGGING",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222013.png")
        },
        # Slide 10: Step 9 - Tasks Kanban Board
        {
            "step": "STEP 09",
            "title": "Tasks Kanban Execution Board",
            "subtitle": "Priority-Ranked Production Pipelines (To Do, In Progress, Completed)",
            "points": [
                "Visual Kanban board columns for managing workflow states (To Do, In Progress, Completed)",
                "Priority level indicators (HIGH, MEDIUM, LOW) with category badges",
                "1-Click arrow controls to transition task cards across pipeline stages",
                "New task creation modal with due date assignment and task descriptions"
            ],
            "kpi": "KANBAN PIPELINE + PRIORITY CLASSIFICATION",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222028.png")
        },
        # Slide 11: Step 10 - Goals & Milestones
        {
            "step": "STEP 10",
            "title": "Goals & OKR Milestone Tracker",
            "subtitle": "Multi-Horizon Objective Tracking with Completion Progress Meters",
            "points": [
                "Overview KPI cards: Active Roadmap count, Achieved Goals count, Overall Completion Rate (25%)",
                "Objective progress meters (0-100%) tracking milestones ('Master Spring Boot & React', 'Save emergency fund')",
                "Target completion date tracking with category tags (Learning, Health, Career, Finance)",
                "Status tags ('IN PROGRESS', 'ACHIEVED', 'ABANDONED') with interactive modification modals"
            ],
            "kpi": "OKR PROGRESS METERS (0-100% VISUALIZATION)",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222053.png")
        },
        # Slide 12: Step 11 - Learning Tracker
        {
            "step": "STEP 11",
            "title": "Skill & Learning Roadmap Tracker",
            "subtitle": "Catalog Course Lectures, Tutorial Documentation & Study Notes",
            "points": [
                "Skill subject roadmap tracker logging courses, courses links, and completion statuses",
                "Progress bars monitoring learning items ('React & TypeScript Frontend Styling' - 100% COMPLETED)",
                "External documentation source link bookmarking for quick reference",
                "Detailed study notes section storing code snippets and architectural patterns"
            ],
            "kpi": "SKILL ROADMAP & TUTORIAL BOOKMARKING",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222150.png")
        },
        # Slide 13: Step 12 - Job Hunt Board
        {
            "step": "STEP 12",
            "title": "Job Hunt Board & Career Manager",
            "subtitle": "Recruitment CRM Pipeline (Applied, Interviewing, Offer Received, Rejected)",
            "points": [
                "Candidate application stage tracking across 4 pipeline columns",
                "Salary range tracking ($150,000 for Stripe, $120,000 - $140,000 for Google, $130,000 for Vercel)",
                "Direct job URL link bookmarking and follow-up interview date markers",
                "Interview notes storage for logging technical screening questions"
            ],
            "kpi": "CAREER CRM PIPELINE + SALARY TRACKER",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222201.png")
        },
        # Slide 14: Step 13 - Financial Ledger
        {
            "step": "STEP 13",
            "title": "Personal Financial Ledger & Net Worth Engine",
            "subtitle": "Dual-Entry Cash Flow Logging with Real-Time Balance Calculations",
            "points": [
                "Financial summary KPI cards: Account Balance ($3,727.50), Total Income (+$4,200.00), Total Expenses (-$472.50)",
                "Transaction ledger recording income credits and expense debits with category tags",
                "Date-stamped entries (Food, Rent, Infrastructure, Salary) with transaction edit controls",
                "Automated net balance calculation directly updating executive dashboard metrics"
            ],
            "kpi": "DUAL-ENTRY CASH FLOW & NET WORTH METRICS",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222211.png")
        },
        # Slide 15: Step 14 - Knowledge Brain Graph
        {
            "step": "STEP 14",
            "title": "Interactive Physics Knowledge Brain Graph",
            "subtitle": "HTML5 Canvas Physics Force Simulation for Context Linkage",
            "points": [
                "Physics-based node force graph dynamically mapping relationships between user data",
                "Automatic edge calculation based on shared category tags and title keyword overlap (>3 chars)",
                "Color-coded legend map (Purple: Notes, Teal: Documents, Yellow: Events, Red: Tasks, Green: Goals, Blue: Learning)",
                "Interactive Node Metadata inspector displaying item details upon clicking any node"
            ],
            "kpi": "HTML5 CANVAS PHYSICS FORCE GRAPH ENGINE",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222240.png")
        },
        # Slide 16: Step 15 - Brain Analytics
        {
            "step": "STEP 15",
            "title": "Advanced Brain Analytics & Productivity Trends",
            "subtitle": "Data-Driven Intelligence, Note Velocity & Task Priority Matrices",
            "points": [
                "Total Knowledge Volume stats (6 Items), Weekly Note Velocity (1 Notes/wk), Efficiency Score (70% index)",
                "Productivity Efficiency Trend (7D) line chart tracking weekly performance curves",
                "Daily Note Creation Velocity bar charts and Category Share Breakdown progress indicators",
                "Task Priority Matrix categorizing active tasks into High, Medium, and Low buckets"
            ],
            "kpi": "RECHARTS PRODUCTIVITY TRENDS & VELOCITY",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222306.png")
        },
        # Slide 17: Step 16 - Sync Integrations
        {
            "step": "STEP 16",
            "title": "Sync Integrations Hub",
            "subtitle": "Connect External Cloud Accounts for Background Data Synchronization",
            "points": [
                "Integration status cards for Google Gmail, Google Calendar, and Google Drive",
                "Automatically scans emails for action items, standup notes, and invoice bills",
                "Background sync engine mapping professional meetings onto Calendar time-blocks",
                "OAuth 2.0 token management with secure status indicators ('Disconnected' / 'Connected')"
            ],
            "kpi": "GOOGLE OAUTH 2.0 SYNC HUB (GMAIL/CALENDAR/DRIVE)",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222314.png")
        },
        # Slide 18: Step 17 - Mobile Simulator
        {
            "step": "STEP 17",
            "title": "Mobile App Viewport Simulator",
            "subtitle": "In-App Interactive Testing Utility for Mobile Viewport Performance",
            "points": [
                "Interactive device simulator demonstrating responsive mobile layout performance",
                "Responsive Shell features: sidebars contracting into compact navigation drawers",
                "Voice Transcription simulation with integrated mobile mic for dictating notes on-the-go",
                "Fast Captures launch buttons for quick-adding notes and ticking tasks from mobile"
            ],
            "kpi": "RESPONSIVE MOBILE SHELL SIMULATOR",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222324.png")
        },
        # Slide 19: Step 18 - Control Center Settings
        {
            "step": "STEP 18",
            "title": "Control Center Settings & Configuration Vault",
            "subtitle": "User Profile Details, AI Personalization & AES-256 Vault Credentials",
            "points": [
                "User Profile Settings panel for updating username, email address, and profile bio",
                "Configuration Vault storing user SMTP credentials, Google OAuth keys, and Groq API keys",
                "AES-256-GCM token encryption securing dynamic credentials in the database",
                "AI Personalization controls for customizing AI tone ('Professional & Insightful') and focus areas"
            ],
            "kpi": "AES-256 ENCRYPTED CONFIGURATION VAULT",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 222334.png")
        },
        # Slide 20: System Architecture & Cloud Tech Stack
        {
            "step": "TECH STACK",
            "title": "Modern Decoupled System Architecture",
            "subtitle": "Scalable, Enterprise-Ready Multi-Tier Cloud Infrastructure",
            "points": [
                "Frontend: React 19 SPA + TypeScript + Vite + Tailwind CSS hosted on Render Static Cloud",
                "Backend API: Spring Boot 3.3.2 Java REST API containerized on Render Docker Web Service",
                "Database: Aiven Cloud Managed MySQL 8.0 with SSL encryption (sslmode=REQUIRED)",
                "Browser Companion: Chrome Extension Manifest V3 for 1-click web clipping to note storage"
            ],
            "kpi": "DECOUPLED CLOUD INFRASTRUCTURE (RENDER + AIVEN)",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221824.png")
        },
        # Slide 21: Conclusion & Repository Links
        {
            "step": "SUMMARY",
            "title": "Strategic Value & GitHub Repository",
            "subtitle": "State-of-the-Art Foundation for Personal Productivity & AI Growth",
            "points": [
                "Eliminates productivity silos by organizing tasks, goals, notes, and finance into one brain",
                "Complete documentation package available in repository under /docs directory",
                "GitHub Repository: https://github.com/iamcoolhimanshu/LifeOS",
                "Live Production URL: https://lifeos-frontend-qxsy.onrender.com"
            ],
            "kpi": "PROPRIETARY & CONFIDENTIAL — ALL RIGHTS RESERVED",
            "image": os.path.join(img_dir, "Screenshot 2026-08-18 221824.png")
        }
    ]

    blank_layout = prs.slide_layouts[6]

    for data in slides_data:
        slide = prs.slides.add_slide(blank_layout)

        # Background shape
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = DARK_BG
        bg.line.fill.background()

        # Header Text Frame (Left Side)
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True

        p_step = tf.paragraphs[0]
        p_step.text = data["step"]
        p_step.font.bold = True
        p_step.font.size = Pt(11)
        p_step.font.color.rgb = PURPLE_ACCENT
        p_step.font.name = "Arial"

        p1 = tf.add_paragraph()
        p1.text = data["title"]
        p1.font.bold = True
        p1.font.size = Pt(22)
        p1.font.color.rgb = WHITE
        p1.font.name = "Arial"
        p1.space_before = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = data["subtitle"]
        p2.font.size = Pt(13)
        p2.font.color.rgb = CYAN_ACCENT
        p2.font.name = "Arial"
        p2.space_before = Pt(2)

        # Left Column Card (Text Content) - Width: 5.6 inches
        card_left = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(4.5))
        card_left.fill.solid()
        card_left.fill.fore_color.rgb = CARD_BG
        card_left.line.color.rgb = BORDER_COLOR
        card_left.line.width = Pt(1.5)

        # Text Frame inside Left Card
        content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.2), Inches(4.1))
        ctf = content_box.text_frame
        ctf.word_wrap = True

        for idx, pt in enumerate(data["points"]):
            p = ctf.paragraphs[0] if idx == 0 else ctf.add_paragraph()
            p.text = f"•  {pt}"
            p.font.size = Pt(13)
            p.font.color.rgb = WHITE
            p.font.name = "Arial"
            p.space_after = Pt(10)

        # Right Column Card (Screenshot Frame) - Width: 5.9 inches
        card_right = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.6), Inches(1.6), Inches(5.933), Inches(4.5))
        card_right.fill.solid()
        card_right.fill.fore_color.rgb = CARD_BG
        card_right.line.color.rgb = BORDER_COLOR
        card_right.line.width = Pt(1.5)

        # Embed Image if present
        img_path = data.get("image")
        if img_path and os.path.exists(img_path):
            try:
                # Add picture centered inside the right frame
                slide.shapes.add_picture(
                    img_path,
                    Inches(6.7), Inches(1.7),
                    width=Inches(5.733), height=Inches(4.3)
                )
            except Exception as e:
                print(f"Error embedding image {img_path}: {e}")

        # Footer Badge Card
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.3), Inches(11.733), Inches(0.6))
        badge.fill.solid()
        badge.fill.fore_color.rgb = PURPLE_ACCENT
        badge.line.fill.background()

        btf = badge.text_frame
        bp = btf.paragraphs[0]
        bp.text = f"FEATURE HIGHLIGHT: {data['kpi']}"
        bp.font.bold = True
        bp.font.size = Pt(11)
        bp.font.color.rgb = WHITE
        bp.font.name = "Arial"
        bp.alignment = PP_ALIGN.CENTER

    # Save outputs
    out_root = r"c:\Users\iamco\Music\lifeos\APPLICATION_PRESENTATION.pptx"
    out_docs = r"c:\Users\iamco\Music\lifeos\docs\APPLICATION_PRESENTATION.pptx"
    
    prs.save(out_root)
    prs.save(out_docs)
    print(f"Successfully generated ENHANCED PowerPoint presentations with images:\n - {out_root}\n - {out_docs}")

if __name__ == "__main__":
    create_enhanced_presentation()
