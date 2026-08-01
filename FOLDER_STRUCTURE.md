# InnovaLens - Folder Structure

## Root Directory Structure

```
innovale/
├── frontend/                 # Next.js frontend application
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── next.config.js
│   └── .env.local
│
├── backend/                  # FastAPI backend application
│   ├── app/
│   ├── tests/
│   ├── alembic/
│   ├── uploads/
│   ├── chroma_db/
│   ├── requirements.txt
│   ├── pyproject.toml
│   ├── .env
│   └── alembic.ini
│
├── docker/                   # Docker configurations
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
│
├── docs/                     # Documentation
│   ├── api/
│   ├── deployment/
│   └── development/
│
├── scripts/                  # Utility scripts
│   ├── seed_data.py
│   ├── backup.sh
│   └── migrate.sh
│
├── .github/                  # GitHub Actions workflows
│   └── workflows/
│
├── .gitignore
├── README.md
└── ARCHITECTURE.md
```

## Frontend Folder Structure (Next.js)

```
frontend/
├── src/
│   ├── app/                          # Next.js App Router
│   │   ├── (auth)/                   # Auth route group
│   │   │   ├── login/
│   │   │   │   └── page.tsx
│   │   │   ├── signup/
│   │   │   │   └── page.tsx
│   │   │   ├── forgot-password/
│   │   │   │   └── page.tsx
│   │   │   └── layout.tsx
│   │   │
│   │   ├── (dashboard)/              # Dashboard route group
│   │   │   ├── dashboard/
│   │   │   │   └── page.tsx
│   │   │   ├── ideas/
│   │   │   │   ├── page.tsx
│   │   │   │   ├── [id]/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── new/
│   │   │   │       └── page.tsx
│   │   │   ├── reports/
│   │   │   │   ├── page.tsx
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx
│   │   │   ├── search/
│   │   │   │   ├── patents/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── products/
│   │   │   │       └── page.tsx
│   │   │   ├── bookmarks/
│   │   │   │   └── page.tsx
│   │   │   ├── compare/
│   │   │   │   └── page.tsx
│   │   │   ├── settings/
│   │   │   │   └── page.tsx
│   │   │   └── layout.tsx
│   │   │
│   │   ├── (admin)/                  # Admin route group
│   │   │   ├── admin/
│   │   │   │   ├── page.tsx
│   │   │   │   ├── users/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── reports/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── patents/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── products/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── analytics/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── logs/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── settings/
│   │   │   │       └── page.tsx
│   │   │   └── layout.tsx
│   │   │
│   │   ├── api/                      # API routes (if needed)
│   │   │   └── webhooks/
│   │   │       └── route.ts
│   │   │
│   │   ├── layout.tsx                # Root layout
│   │   ├── page.tsx                  # Landing page
│   │   ├── globals.css               # Global styles
│   │   └── not-found.tsx             # 404 page
│   │
│   ├── components/                   # Reusable components
│   │   ├── ui/                       # shadcn/ui components
│   │   │   ├── button.tsx
│   │   │   ├── input.tsx
│   │   │   ├── card.tsx
│   │   │   ├── dialog.tsx
│   │   │   ├── dropdown-menu.tsx
│   │   │   ├── form.tsx
│   │   │   ├── select.tsx
│   │   │   ├── tabs.tsx
│   │   │   ├── table.tsx
│   │   │   ├── badge.tsx
│   │   │   ├── avatar.tsx
│   │   │   ├── toast.tsx
│   │   │   ├── skeleton.tsx
│   │   │   ├── progress.tsx
│   │   │   └── ...
│   │   │
│   │   ├── layout/                   # Layout components
│   │   │   ├── header.tsx
│   │   │   ├── sidebar.tsx
│   │   │   ├── footer.tsx
│   │   │   ├── navigation.tsx
│   │   │   └── mobile-nav.tsx
│   │   │
│   │   ├── auth/                     # Auth components
│   │   │   ├── login-form.tsx
│   │   │   ├── signup-form.tsx
│   │   │   ├── forgot-password-form.tsx
│   │   │   ├── google-login-button.tsx
│   │   │   └── auth-provider.tsx
│   │   │
│   │   ├── ideas/                    # Idea components
│   │   │   ├── idea-card.tsx
│   │   │   ├── idea-form.tsx
│   │   │   ├── idea-list.tsx
│   │   │   ├── idea-uploader.tsx
│   │   │   ├── idea-status-badge.tsx
│   │   │   └── idea-compare.tsx
│   │   │
│   │   ├── reports/                  # Report components
│   │   │   ├── report-card.tsx
│   │   │   ├── report-viewer.tsx
│   │   │   ├── report-download.tsx
│   │   │   ├── innovation-score.tsx
│   │   │   └── report-summary.tsx
│   │   │
│   │   ├── search/                   # Search components
│   │   │   ├── search-bar.tsx
│   │   │   ├── patent-card.tsx
│   │   │   ├── product-card.tsx
│   │   │   ├── search-filters.tsx
│   │   │   └── similarity-badge.tsx
│   │   │
│   │   ├── dashboard/                # Dashboard components
│   │   │   ├── stats-card.tsx
│   │   │   ├── chart-container.tsx
│   │   │   ├── activity-feed.tsx
│   │   │   ├── recent-ideas.tsx
│   │   │   └── score-history.tsx
│   │   │
│   │   ├── admin/                    # Admin components
│   │   │   ├── user-table.tsx
│   │   │   ├── report-table.tsx
│   │   │   ├── analytics-chart.tsx
│   │   │   └── log-viewer.tsx
│   │   │
│   │   └── shared/                   # Shared components
│   │       ├── loading-spinner.tsx
│   │       ├── error-boundary.tsx
│   │       ├── empty-state.tsx
│   │       ├── page-header.tsx
│   │       └── confirm-dialog.tsx
│   │
│   ├── lib/                          # Utilities and configurations
│   │   ├── api/                      # API client
│   │   │   ├── client.ts
│   │   │   ├── auth.ts
│   │   │   ├── ideas.ts
│   │   │   ├── reports.ts
│   │   │   ├── search.ts
│   │   │   └── admin.ts
│   │   │
│   │   ├── hooks/                    # Custom hooks
│   │   │   ├── use-auth.ts
│   │   │   ├── use-ideas.ts
│   │   │   ├── use-reports.ts
│   │   │   ├── use-search.ts
│   │   │   └── use-debounce.ts
│   │   │
│   │   ├── utils/                    # Utility functions
│   │   │   ├── cn.ts                 # Class names utility
│   │   │   ├── format.ts             # Formatting functions
│   │   │   ├── validation.ts         # Validation helpers
│   │   │   └── constants.ts          # Constants
│   │   │
│   │   ├── store/                    # State management
│   │   │   ├── auth-store.ts
│   │   │   ├── ui-store.ts
│   │   │   └── idea-store.ts
│   │   │
│   │   └── config.ts                 # App configuration
│   │
│   ├── types/                        # TypeScript types
│   │   ├── auth.ts
│   │   ├── idea.ts
│   │   ├── report.ts
│   │   ├── patent.ts
│   │   ├── product.ts
│   │   ├── user.ts
│   │   └── api.ts
│   │
│   └── styles/                       # Additional styles
│       └── components.css
│
├── public/                           # Static assets
│   ├── images/
│   ├── icons/
│   └── favicon.ico
│
├── package.json
├── tsconfig.json
├── tailwind.config.ts
├── next.config.js
├── postcss.config.js
├── components.json                   # shadcn/ui config
└── .env.local
```

## Backend Folder Structure (FastAPI)

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                       # FastAPI application entry
│   ├── config.py                     # Configuration management
│   │
│   ├── api/                          # API routes
│   │   ├── __init__.py
│   │   ├── deps.py                   # Dependencies (auth, db, etc.)
│   │   │
│   │   ├── v1/                       # API version 1
│   │   │   ├── __init__.py
│   │   │   ├── auth.py               # Auth endpoints
│   │   │   ├── users.py               # User endpoints
│   │   │   ├── ideas.py              # Idea endpoints
│   │   │   ├── reports.py            # Report endpoints
│   │   │   ├── search.py             # Search endpoints
│   │   │   ├── patents.py            # Patent endpoints
│   │   │   ├── products.py           # Product endpoints
│   │   │   ├── bookmarks.py          # Bookmark endpoints
│   │   │   ├── admin.py              # Admin endpoints
│   │   │   └── analytics.py          # Analytics endpoints
│   │   │
│   │   └── webhooks/                 # Webhook endpoints
│   │       └── __init__.py
│   │
│   ├── core/                         # Core business logic
│   │   ├── __init__.py
│   │   ├── security.py               # Security utilities (JWT, password)
│   │   ├── config.py                 # Core config
│   │   └── exceptions.py             # Custom exceptions
│   │
│   ├── models/                       # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── base.py                   # Base model
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── category.py
│   │   ├── idea.py
│   │   ├── idea_file.py
│   │   ├── patent.py
│   │   ├── product.py
│   │   ├── report.py
│   │   ├── report_patent.py
│   │   ├── bookmark.py
│   │   ├── search_history.py
│   │   ├── feedback.py
│   │   ├── notification.py
│   │   └── audit_log.py
│   │
│   ├── schemas/                      # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── auth.py
│   │   ├── idea.py
│   │   ├── report.py
│   │   ├── patent.py
│   │   ├── product.py
│   │   ├── search.py
│   │   ├── bookmark.py
│   │   ├── feedback.py
│   │   ├── notification.py
│   │   └── common.py                 # Common schemas
│   │
│   ├── services/                     # Business services
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── user_service.py
│   │   ├── idea_service.py
│   │   ├── report_service.py
│   │   ├── search_service.py
│   │   ├── patent_service.py
│   │   ├── product_service.py
│   │   ├── analysis_service.py       # Innovation analysis
│   │   ├── embedding_service.py      # Embedding generation
│   │   ├── similarity_service.py    # Similarity calculation
│   │   ├── llm_service.py           # LLM integration
│   │   ├── report_generation_service.py
│   │   ├── bookmark_service.py
│   │   ├── notification_service.py
│   │   └── admin_service.py
│   │
│   ├── repositories/                 # Data access layer
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── user_repository.py
│   │   ├── idea_repository.py
│   │   ├── report_repository.py
│   │   ├── patent_repository.py
│   │   ├── product_repository.py
│   │   ├── bookmark_repository.py
│   │   ├── search_history_repository.py
│   │   ├── feedback_repository.py
│   │   ├── notification_repository.py
│   │   └── audit_log_repository.py
│   │
│   ├── db/                           # Database setup
│   │   ├── __init__.py
│   │   ├── session.py                # Database session
│   │   ├── base.py                   # Base class for models
│   │   └── init_db.py                # Database initialization
│   │
│   ├── utils/                        # Utilities
│   │   ├── __init__.py
│   │   ├── file_utils.py            # File handling
│   │   ├── pdf_utils.py             # PDF generation
│   │   ├── cache_utils.py           # Redis caching
│   │   ├── logger.py                # Logging configuration
│   │   ├── validators.py            # Custom validators
│   │   └── helpers.py               # Helper functions
│   │
│   ├── ml/                           # ML/AI components
│   │   ├── __init__.py
│   │   ├── embeddings.py            # Embedding generation
│   │   ├── vector_db.py             # ChromaDB client
│   │   ├── similarity.py            # Similarity calculations
│   │   └── llm_client.py            # OpenAI client
│   │
│   ├── middleware/                   # Custom middleware
│   │   ├── __init__.py
│   │   ├── auth_middleware.py
│   │   ├── rate_limit.py
│   │   ├── cors.py
│   │   └── logging.py
│   │
│   └── tasks/                        # Background tasks
│       ├── __init__.py
│       ├── analysis_task.py         # Async analysis tasks
│       ├── report_task.py           # Report generation
│       └── notification_task.py     # Notification tasks
│
├── tests/                           # Test suite
│   ├── __init__.py
│   ├── conftest.py                  # Pytest configuration
│   ├── test_api/
│   │   ├── test_auth.py
│   │   ├── test_ideas.py
│   │   ├── test_reports.py
│   │   └── test_search.py
│   ├── test_services/
│   │   ├── test_analysis_service.py
│   │   └── test_embedding_service.py
│   └── test_utils/
│       └── test_helpers.py
│
├── alembic/                         # Database migrations
│   ├── versions/
│   │   └── *.py                     # Migration files
│   ├── env.py
│   └── script.py.mako
│
├── uploads/                         # File uploads directory
│   ├── ideas/
│   └── reports/
│
├── chroma_db/                       # ChromaDB storage
│
├── scripts/                         # Utility scripts
│   ├── seed_data.py
│   ├── init_chroma.py
│   └── migrate_embeddings.py
│
├── requirements.txt                 # Python dependencies
├── pyproject.toml                  # Poetry/PEP 518 config
├── .env                            # Environment variables
├── .env.example                    # Environment template
├── alembic.ini                     # Alembic configuration
├── pytest.ini                      # Pytest configuration
└── README.md                       # Backend README
```

## Docker Folder Structure

```
docker/
├── Dockerfile.frontend             # Multi-stage frontend build
├── Dockerfile.backend              # Backend Dockerfile
├── nginx.conf                      # Nginx configuration
└── docker-compose.yml              # Compose configuration
```

## Documentation Folder Structure

```
docs/
├── api/
│   ├── authentication.md
│   ├── ideas.md
│   ├── reports.md
│   ├── search.md
│   └── admin.md
├── deployment/
│   ├── docker.md
│   ├── production.md
│   └── monitoring.md
└── development/
    ├── setup.md
    ├── testing.md
    └── contributing.md
```

## GitHub Actions Folder Structure

```
.github/
└── workflows/
    ├── ci.yml                      # Continuous Integration
    ├── cd.yml                      # Continuous Deployment
    └── test.yml                    # Test automation
```

## File Naming Conventions

### Frontend
- Components: PascalCase (e.g., `IdeaCard.tsx`)
- Utilities: camelCase (e.g., `formatDate.ts`)
- Hooks: camelCase with `use-` prefix (e.g., `useAuth.ts`)
- Types: PascalCase (e.g., `Idea.ts`)
- Pages: `page.tsx` (App Router convention)
- Layouts: `layout.tsx` (App Router convention)

### Backend
- Modules: snake_case (e.g., `auth_service.py`)
- Classes: PascalCase (e.g., `AuthService`)
- Functions: snake_case (e.g., `generate_report()`)
- Constants: UPPER_SNAKE_CASE (e.g., `MAX_FILE_SIZE`)

## Import Organization

### Frontend
```typescript
// 1. External libraries
import React from 'react';
import { motion } from 'framer-motion';

// 2. Internal components
import { Button } from '@/components/ui/button';
import { IdeaCard } from '@/components/ideas/idea-card';

// 3. Utilities and hooks
import { useAuth } from '@/lib/hooks/use-auth';
import { formatDate } from '@/lib/utils/format';

// 4. Types
import { Idea } from '@/types/idea';
```

### Backend
```python
# 1. Standard library
from typing import Optional
from datetime import datetime

# 2. Third-party libraries
from fastapi import Depends
from sqlalchemy.orm import Session

# 3. Internal modules
from app.models.user import User
from app.schemas.user import UserCreate
from app.services.auth_service import AuthService
```

## Configuration Files

### Frontend Configuration Files
- `package.json` - Dependencies and scripts
- `tsconfig.json` - TypeScript configuration
- `tailwind.config.ts` - Tailwind CSS configuration
- `next.config.js` - Next.js configuration
- `postcss.config.js` - PostCSS configuration
- `components.json` - shadcn/ui configuration

### Backend Configuration Files
- `requirements.txt` - Python dependencies
- `pyproject.toml` - Project metadata and build config
- `alembic.ini` - Database migration configuration
- `pytest.ini` - Test configuration
- `.env` - Environment variables

## Static Assets Organization

### Frontend Public Folder
```
public/
├── images/
│   ├── logo.svg
│   ├── hero-bg.png
│   └── placeholder.svg
├── icons/
│   └── favicon.ico
└── robots.txt
```

## Environment Variable Files

### Development
- Frontend: `.env.local`
- Backend: `.env`

### Production
- Frontend: Environment variables set in deployment
- Backend: Environment variables set in deployment or secrets manager

## Logging Structure

### Backend Logs
```
logs/
├── app.log                    # Application logs
├── error.log                  # Error logs
└── access.log                 # Access logs
```

## Test Data Structure

### Fixtures
```
tests/
└── fixtures/
    ├── users.json
    ├── ideas.json
    └── patents.json
```

## Temporary Files

### Backend Temp Directory
```
backend/
└── tmp/
    ├── uploads/               # Temporary upload location
    └── processing/           # Processing files
```
