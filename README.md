# Noodle

**An AI-powered academic workspace designed to help students organise coursework, manage deadlines and track academic progress.**

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange)]()

---

## Overview

Noodle is a web-based academic workspace designed to help students organise coursework, manage deadlines and keep track of their academic progress.

The long-term goal is to bring academic documents, coursework planning and AI-assisted study tools into one organised environment.

Noodle is being developed using Python and FastAPI, with Supabase providing authentication and database services.

## Current Features

- User registration, login and logout.
- Secure, authenticated module workspaces.
- Create, view, edit and archive modules.
- Maximum of four active modules per user.
- Deadline management using the Europe/London timezone.
- Supabase database with Row Level Security (RLS).

## Planned Features

- Coursework and assignment management.
- PDF, Word and PowerPoint document uploads.
- Document text extraction and page references.
- AI-assisted coursework planning.
- Task management and progress tracking.
- Academic progress dashboard.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, Jinja2 |
| Database | Supabase PostgreSQL |
| Authentication | Supabase Auth |
| Testing | Pytest, FastAPI TestClient |
| Hosting | Render |

## Getting Started

### Prerequisites

- Python 3.13+
- Git
- A Supabase project

### Installation

Clone the repository:

```bash
git clone https://github.com/shadbinkabirjuboraj-ctrl/Noodle.git
cd Noodle
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the project root:

```ini
SUPABASE_URL=your_supabase_url
SUPABASE_PUBLISHABLE_KEY=your_supabase_publishable_key
COOKIE_SECURE=false
```

Configure the required Supabase database table and Row Level Security policies before running the application.

Never commit your `.env` file or expose your credentials.

### Run Locally

```bash
uvicorn app.main:app --reload --port 8001
```

Open `http://127.0.0.1:8001` in your browser.

### Run Tests

```bash
python -m pytest -v
```

## Project Structure

```text
Noodle/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   │
│   ├── dependencies/
│   │   ├── __init__.py
│   │   └── auth.py
│   │
│   ├── integrations/
│   │   ├── __init__.py
│   │   └── supabase_client.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── authenticate.py
│   │   └── modules.py
│   │
│   ├── static/
│   │   ├── style_index.css
│   │   ├── style_login.css
│   │   ├── style_signup.css
│   │   ├── fonts/
│   │   │   ├── BoldPixels.ttf
│   │   │   └── Cygnito_Mono.otf
│   │   └── images/
│   │       ├── index_bg.png
│   │       ├── login_bg.jpg
│   │       └── signup_bg.jpg
│   │
│   └── templete/
│       ├── base.html
│       ├── create_modules.html
│       ├── edit_module.html
│       ├── index.html
│       ├── login.html
│       ├── modules.html
│       └── signup.html
│
├── tests/
│   └── test_app.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Development Roadmap

| Phase | Focus | Status |
|---|---|---|
| 1 | Application foundation | Completed |
| 2 | Authentication and module management | In development / verification |
| 3 | Document upload and extraction | Planned |
| 4 | AI planning and progress tracking | Planned |
| 5 | Security improvements and launch | Planned |

## Licence

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

See [LICENSE](LICENSE) for details.

---

**Noodle — A more organised approach to academic work.**
