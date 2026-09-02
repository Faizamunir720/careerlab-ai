# CAREERLAB.AI

Constraint-aware career planning: Flask engines + Next.js UI.

## Architecture

- **Backend** (`app.py`): Prolog / CSP / GA / side-hustle logic + JSON API on port **5000**
- **Frontend** (`web/`): Next.js + Tailwind + Framer Motion + React Three Fiber on port **3000**

Legacy Jinja templates remain as a fallback at `http://127.0.0.1:5000`.

## Run locally

### 1. Flask API

```bash
cd /path/to/CAREERLAB-AI-2
python3 -m venv .venv
.venv/bin/pip install flask
.venv/bin/python app.py
```

API base: `http://127.0.0.1:5000`  
Key routes: `/api/meta`, `/api/planner`, `/api/recommend`, `/api/compare`, `/api/simulator`, `/api/pivot`, `/api/side-hustle/*`, `/api/chat`

### 2. Next.js UI

```bash
cd web
npm install
npm run dev
```

Open **http://localhost:3000**

`NEXT_PUBLIC_API_URL` defaults to `http://127.0.0.1:5000` (see `web/.env.local`).

## Stack

| Layer | Tech |
|-------|------|
| UI | Next.js 16, React 19, Tailwind 4, Framer Motion, R3F / Three.js |
| API | Flask |
| Engines | Custom Prolog interpreter, CSP solver, genetic optimizer |
