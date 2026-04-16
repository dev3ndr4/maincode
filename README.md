# Real-World Full-Stack Showcase

Building real-world full-stack applications to demonstrate practical UI and backend development skills. This repository focuses on scalable architecture, clean code, and API integration. It was created to strengthen core concepts and showcase production-level work following interview experiences.

## Tech Stack

- **Backend:** FastAPI (Python) with `uv` for package management and `ruff` for linting/formatting.
- **Database:** MongoDB (Async Motor)
- **Frontend:** React (TypeScript) with `pnpm` for package management, `Vite`, and `Bulletproof Architecture`.
- **Formatting/Linting:** `pre-commit` hooks with `ruff`, `eslint`, and `prettier`.
- **Containerization:** Docker & Docker Compose.

## Project Architecture

To ensure scalability and maintainability, this project adopts a feature-driven approach across both the backend and frontend.

### Backend Structure (Feature-Driven)
The backend groups code by domain features rather than technical roles, minimizing context switching and isolating logic. It also includes shared core components for application-wide configurations and database connections.

```text
backend/
├── app/
│   ├── api/            # API-wide dependencies (middlewares, exceptions, security)
│   ├── core/           # App-wide configurations (settings, env vars)
│   ├── db/             # Database connection setup, base models
│   ├── features/       # Domain Logic & Modules
│   │   ├── auth/
│   │   │   ├── router.py   # API endpoints (FastAPI routers)
│   │   │   ├── schemas.py  # Pydantic models (validation/serialization)
│   │   │   ├── models.py   # Database models (Motor/ODM)
│   │   │   ├── service.py  # Business logic
│   │   │   └── deps.py     # Feature-specific dependencies
│   │   └── users/
│   │       ├── router.py
│   │       ├── schemas.py
│   │       ├── models.py
│   │       └── service.py
│   └── main.py         # Application entry point
├── tests/              # Pytest test cases
├── requirements.txt    # Python dependencies
└── Dockerfile          # Backend containerization
```

### Frontend Structure (Bulletproof Architecture)
The frontend treats each feature as a self-contained module, ensuring the codebase remains organized and scalable as it grows.

```text
frontend/src/
├── assets/            # Static files (images, svg)
├── components/        # Global UI components (Button, Input, Modal)
├── config/            # Environment variables, constants
├── features/          # Domain Logic & Modules
│   └── [feature-name]/
│       ├── api/       # API requests for this feature
│       ├── components/# Feature-specific UI components
│       ├── hooks/     # Feature-specific logic
│       ├── types/     # TypeScript definitions
│       └── index.ts   # Public API for the feature
├── hooks/             # Global reusable hooks (useAuth, useTheme)
├── lib/               # Pre-configured libraries (axios, react-query)
├── providers/         # Global Context Providers
├── routes/            # App routing logic
├── stores/            # Global state (Zustand/Redux)
└── utils/             # Global utility functions
```

## Getting Started

### Prerequisites

- [Docker](https://www.docker.com/get-started) and Docker Compose.
- [VS Code](https://code.visualstudio.com/) (recommended) with the **Dev Containers** extension.

### Using Dev Containers (Recommended)

1. Open the project in VS Code.
2. Click "Reopen in Container" when prompted (or use the Command Palette: `Dev Containers: Reopen in Container`).
3. The environment will be automatically set up with all dependencies and extensions.

### Manual Setup (Using Docker Compose)

1. Clone the repository.
2. Run `docker-compose up --build`.
3. Access the services:
   - **Frontend:** [http://localhost:3000](http://localhost:3000)
   - **Backend API:** [http://localhost:8000](http://localhost:8000)
   - **API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
   - **MongoDB:** `localhost:27017`

### Local Development

- **Backend:** `cd backend && uv sync`
- **Frontend:** `cd frontend && pnpm install`
- **Pre-commit:** `pre-commit install`
