    # BuildStack Construction, EPC & Real Estate Builder ERP

    > Full-Stack Construction & Developer ERP — Sites, BOQ Estimation, Contractor RA Bills & Material GRN

    ![Stack](https://img.shields.io/badge/Stack-React%20%2B%20FastAPI%20%2B%20Frappe-0f172a?style=flat-square)
    ![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Tailwind%20CSS-2563eb?style=flat-square)
    ![License](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)

    ## Architecture Overview

    ```mermaid
    flowchart LR
        UI["React 18 + Vite + Tailwind Dashboard"] -->|REST JSON| API["FastAPI + SQLAlchemy Backend"]
        API --> DB["Persistent Database / Seed Engine"]
        API -.->|Optional Sync| FRAPPE[Frappe / ERPNext App DocTypes]
    ```

    ## Core Modules Included

    - **Construction Sites** (`/api/projects`): Manage Site Project records with real-time search, creation modal, status workflows, and deletion.
- **Contractor RA Billing** (`/api/ra_bills`): Manage RA Bill records with real-time search, creation modal, status workflows, and deletion.
- **Site Inventory & GRN** (`/api/materials`): Manage Material GRN records with real-time search, creation modal, status workflows, and deletion.
- **BOQ & Estimation** (`/api/boq`): Manage BOQ Item records with real-time search, creation modal, status workflows, and deletion.

    ## REST API Reference

    | Methods | Endpoint | Description |
    | --- | --- | --- |
    | `GET` | `/health` | Service health check |
    | `GET` | `/api/dashboard` | Real-time KPI & record count summary |
    | `GET / POST / DELETE` | `/api/projects` | Full CRUD for Construction Sites |
| `GET / POST / DELETE` | `/api/ra_bills` | Full CRUD for Contractor RA Billing |
| `GET / POST / DELETE` | `/api/materials` | Full CRUD for Site Inventory & GRN |
| `GET / POST / DELETE` | `/api/boq` | Full CRUD for BOQ & Estimation |

    ## Quick Start

    ### 1. Run Backend API
    ```bash
    cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8004
    ```

    ### 2. Run React Frontend
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

    ### 3. Run with Docker Compose
    ```bash
    docker compose up --build
    ```

    ### Frappe / ERPNext Bench Installation
    ```bash
    bench get-app https://github.com/shyampandey1104/construction-builder-erp
    bench --site your-site.local install-app buildstack_erp
    ```

    ## Project Structure

    ```text
    construction-builder-erp/
    ├── backend/          # FastAPI + SQLAlchemy REST API, models, seed data & tests
    ├── frontend/         # React 18 + Vite + Tailwind CSS + Recharts Dashboard
    ├── frappe_app/       # Frappe / ERPNext custom DocTypes & whitelisted APIs
    ├── docker-compose.yml
    └── README.md
    ```

    ## Author

    Built by **Shyamkumar Pandey** ([@shyampandey1104](https://github.com/shyampandey1104)).
