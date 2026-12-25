# Noodle

**An AI-powered academic workspace designed to help students organise coursework, manage deadlines and track academic progress.**

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange)]()

---

## Overview

Noodle is a personal academic workspace being developed to help students manage coursework more effectively.

The goal is to bring academic documents, coursework planning, deadlines and progress tracking into one organised environment.

Rather than simply generating coursework answers, Noodle aims to help students understand their workload, break assignments into manageable tasks and maintain a structured study plan.

The application will use AI to analyse uploaded academic documents and generate traceable coursework plans, with references to the relevant pages or sections of the original material.

Noodle is being developed as a modular Python web application, with an emphasis on maintainability, security, privacy and accessibility.

## Core Objectives

- **Academic organisation:** Keep coursework, documents and deadlines organised in one workspace.
- **Document intelligence:** Extract and process academic documents while preserving page references.
- **AI-assisted planning:** Generate structured coursework plans using assignment briefs and marking criteria.
- **Progress tracking:** Monitor task completion and overall coursework progress.
- **Traceability:** Link generated plan items back to their supporting document pages or sections.
- **Student control:** Allow students to review and edit AI-generated plans before saving them.

## Current Development Status

Noodle is currently in its foundation development stage.

### Implemented

- FastAPI application and local development server.
- Homepage rendered using Jinja2 templates.
- Static file serving and custom CSS styling.
- Health-check endpoint.
- Automated endpoint tests using Pytest and FastAPI TestClient.
- Python virtual environment and dependency management.

### Planned for Version 1

- User registration and authentication.
- A maximum of four active module workspaces.
- Coursework and assignment management.
- PDF, Word and PowerPoint document uploads.
- Text extraction with page or section references.
- AI-generated coursework plans.
- Task management and deadline tracking.
- Progress dashboard.
- Data deletion and security controls.

Features such as group work, reminders, resource recommendations, OCR and WhatsApp/Teams integrations are outside the initial launch scope.

## Technology Stack

The project uses Python and FastAPI as its foundation. The following is the proposed technology stack for Version 1.

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python, FastAPI | Application logic and API routes |
| Frontend | Jinja2, HTMX, Tailwind CSS | Server-rendered interactive interface |
| Database | Supabase PostgreSQL | Relational application data |
| Authentication | Supabase Auth | User authentication |
| File storage | Supabase Storage | Uploaded academic documents |
| Document processing | pypdf, python-docx, python-pptx | Text extraction |
| AI integration | Groq API | AI-assisted coursework planning |
| AI model | gpt-oss-120b | Structured plan generation |
| Hosting | Render | Application deployment |
| Testing | Pytest, HTTPX | Automated testing |
| CI | GitHub Actions | Automated checks |

The AI provider will be accessed through a separate integration interface so that the underlying provider can be changed without restructuring the application.

## System Architecture

Noodle follows a **modular monolith architecture**.

The application will run as one Python service, with responsibilities separated into distinct modules. This keeps development and deployment manageable while allowing the codebase to grow.

The architecture is divided into four main layers:

1. **Routes:** Handle incoming HTTP requests and responses.
2. **Services:** Contain application logic, including document ingestion, planning and progress calculations.
3. **Repositories:** Handle database queries and data access.
4. **Integrations:** Communicate with external systems such as the AI provider and file storage.

### Proposed Architecture

```text
              Browser
                 |
                HTTPS
                 |
           FastAPI App
                 |
          +------+------+
          |      |      |
        Routes  Config  Templates
          |
       Services
          |
     +----+----------+
     |       |       |
 Repositories AI   Storage
     |       |       |
 Postgres  Groq   Supabase
```

Routes handle requests, services enforce application rules, and integrations isolate communication with external providers.

## Planned Application Workflow

### 1. Document Processing

Students upload coursework documents.

The application will:

1. Validate the file type and size.
2. Store the uploaded document.
3. Extract text page by page or by document section.
4. Store the extracted content and references.
5. Update the document processing status.

PDF pages and PowerPoint slides provide reliable numbering. Word documents will use headings as references rather than assuming fixed page numbers.

Scanned PDFs will not be supported in the initial release because OCR is planned for a later stage.

### 2. AI Coursework Planning

Students select an assignment brief and its marking criteria.

The planning workflow will:

1. Identify relevant document pages or sections.
2. Split the extracted content to fit the model's token limits.
3. Request structured JSON output from the AI model.
4. Validate the generated structure and document references.
5. Allow students to review and edit the proposed plan.
6. Save the approved plan, tasks and deadlines.

Every generated plan step should be traceable to its supporting source material.

### 3. Progress Tracking

Students mark individual tasks as complete.

The application will update task statuses, recalculate overall completion percentages and update the dashboard.

## Data Model

The proposed database structure includes:

| Table | Purpose |
|---|---|
| `profiles` | Student profile information |
| `modules` | Academic module workspaces |
| `courseworks` | Coursework and assignment details |
| `documents` | Uploaded document metadata |
| `pages` | Extracted document content and references |
| `plans` | Generated coursework plans |
| `tasks` | Individual plan tasks |
| `task_sources` | Links tasks to their supporting document pages |

The data model will use relational ownership and references to keep student data organised and isolated.

## Security and Privacy

Security and privacy are important design requirements.

Planned safeguards include:

- User-specific database queries and Row Level Security (RLS).
- Environment variables for sensitive configuration and API credentials.
- File type and size validation.
- Per-user limits on document uploads and AI generation.
- Validation of AI-generated output before saving.
- Treating uploaded document content as untrusted input.
- User-controlled deletion of stored information.
- Clear disclosure when document text is sent to an external AI provider.

Uploaded documents may contain malicious or misleading instructions. Their contents must be treated as data, not trusted instructions to the AI system.

Noodle is designed to support academic organisation and planning. It is not intended to generate coursework answers on behalf of students.

## Project Structure

The current foundation structure:

```text
noodle/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── templete/
│   │   ├── base.html
│   │   └── index.html
│   └── static/
│       ├── style.css
│       └── fonts/
│
├── tests/
│   └── test_app.py
│
├── .gitignore
├── .python-version
├── requirements.txt
├── README.md
└── LICENSE
```

As development progresses, the application will be organised into additional modules:

```text
app/
├── main.py
├── config.py
├── routes/
├── services/
├── repositories/
├── integrations/
├── models/
├── schemas/
├── templete/
└── static/
```

## Getting Started

### Prerequisites

- Python 3.13 or a compatible supported version.
- Git.
- A code editor such as PyCharm.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/noodle.git
cd noodle
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

- Homepage: http://127.0.0.1:8000
- Health check: http://127.0.0.1:8000/health
- API documentation: http://127.0.0.1:8000/docs

## Running Tests

Noodle uses Pytest and FastAPI TestClient for automated testing.

Run the test suite:

```bash
python -m pytest
```

The tests currently cover the homepage and health-check endpoint.

## Development Roadmap

The initial development plan is divided into five phases.

| Phase | Focus | Planned Dates |
|---|---|---|
| 1 | Foundation: FastAPI, templates, testing and deployment | 28 Dec – 3 Jan |
| 2 | Accounts and module workspaces | 4 – 17 Jan |
| 3 | Document upload and text extraction | 18 Jan – 7 Feb |
| 4 | AI planning, tasks and progress tracking | 8 Feb – 7 Mar |
| 5 | Security, privacy and public launch | 8 – 21 Mar |
| Buffer | Testing, fixes and final improvements | 22 – 28 Mar |

Group work and other additional features will be considered after the initial release.

## Known Limitations and Risks

The proposed architecture has several constraints:

- **AI usage limits:** Model-provider quotas may restrict the number of plans generated.
- **Background processing:** In-memory background tasks may be interrupted by server restarts.
- **Free-tier availability:** Third-party free-tier limits and availability can change.
- **Database backups:** Free database plans may not include automatic backups.
- **Cold starts:** Free hosting may introduce delays after periods of inactivity.

These limitations will be considered during implementation and deployment.

## Licence

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

See the [LICENSE](LICENSE) file for details.

---

**Noodle — A more organised approach to academic work.**
