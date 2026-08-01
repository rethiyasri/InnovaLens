# InnovaLens - Software Architecture

## System Overview

InnovaLens is a microservices-inspired monolithic application with clear separation of concerns. The system consists of:

- **Frontend**: Next.js 14 with TypeScript, React Server Components, and Tailwind CSS
- **Backend**: FastAPI with Python, following clean architecture principles
- **Database**: PostgreSQL for relational data, Redis for caching
- **Vector Database**: ChromaDB for semantic search and similarity analysis
- **File Storage**: Local filesystem with S3-ready architecture
- **AI/ML**: OpenAI API for LLM reasoning, sentence-transformers for embeddings

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Client Layer                         │
│                    (Next.js Frontend)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Public     │  │   User       │  │    Admin     │      │
│  │   Pages      │  │   Dashboard  │  │    Panel     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTPS
                              │
┌─────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                       │
│                    (Nginx / Next.js API)                     │
│              - Rate Limiting                                 │
│              - Request Validation                            │
│              - Authentication Middleware                     │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer (FastAPI)                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Auth       │  │   Ideas      │  │   Search     │      │
│  │  Service     │  │  Service     │  │  Service     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Analysis   │  │   Reports    │  │    Admin     │      │
│  │  Service     │  │  Service     │  │  Service     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  PostgreSQL   │    │    Redis      │    │   ChromaDB    │
│  (Primary DB) │    │   (Cache)     │    │ (Vector DB)   │
└───────────────┘    └───────────────┘    └───────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │   External APIs   │
                    │  - OpenRouter     │
                    │  - Patent APIs    │
                    │  - Product APIs   │
                    └───────────────────┘
```

## Technology Stack Details

### Frontend Stack
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript 5.3+
- **Styling**: Tailwind CSS 3.4+
- **UI Components**: shadcn/ui (Radix UI primitives)
- **Animations**: Framer Motion
- **State Management**: React Query (TanStack Query)
- **Forms**: React Hook Form + Zod validation
- **Charts**: Recharts
- **PDF Generation**: react-pdf / jsPDF
- **Icons**: Lucide React

### Backend Stack
- **Framework**: FastAPI 0.104+
- **Language**: Python 3.11+
- **Validation**: Pydantic v2
- **ORM**: SQLAlchemy 2.0+ (async)
- **Authentication**: JWT (python-jose)
- **OAuth**: Authlib for Google OAuth
- **Password Hashing**: bcrypt
- **Rate Limiting**: slowapi
- **CORS**: fastapi-cors

### Database & Storage
- **Primary DB**: PostgreSQL 15+
- **Caching**: Redis 7+
- **Vector DB**: ChromaDB (persistent)
- **File Storage**: Local filesystem (S3-compatible API)

### AI/ML Stack
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **LLM**: OpenRouter API (supports multiple models including GPT-4, Claude, etc.)
- **Vector Operations**: ChromaDB client
- **PDF Generation**: ReportLab (Python)

### DevOps & Deployment
- **Containerization**: Docker & Docker Compose
- **Reverse Proxy**: Nginx
- **CI/CD**: GitHub Actions
- **Process Management**: Gunicorn (Uvicorn workers)

## Core Services

### 1. Authentication Service
- User registration and login
- JWT token generation and validation
- Google OAuth integration
- Password reset flow
- Email verification
- Session management

### 2. Idea Management Service
- Idea CRUD operations
- Draft saving
- File uploads (PDF, images)
- Category management
- Idea history tracking

### 3. Search Service
- Patent search integration
- Product search integration
- Semantic search using embeddings
- Vector similarity queries
- Result ranking and filtering

### 4. Analysis Service
- Innovation score calculation
- Market gap analysis
- Technology recommendation
- Feature overlap detection
- Complexity assessment

### 5. AI Reasoning Service
- LLM-powered suggestions
- Feature recommendations
- Business model suggestions
- Improvement ideas
- Cost reduction strategies

### 6. Report Service
- PDF report generation
- Report templates
- Export functionality (CSV, PDF)
- Report history

### 7. Admin Service
- User management
- System analytics
- Content moderation
- Configuration management
- Log viewing

## Data Flow

### Idea Analysis Pipeline

```
User submits idea
    ↓
Idea stored in PostgreSQL
    ↓
Generate embedding using sentence-transformers
    ↓
Store embedding in ChromaDB
    ↓
Query ChromaDB for similar patents
    ↓
Query ChromaDB for similar products
    ↓
Calculate similarity scores
    ↓
Send data to LLM for analysis
    ↓
Generate innovation score
    ↓
Perform market gap analysis
    ↓
Generate technology recommendations
    ↓
Create AI suggestions
    ↓
Generate comprehensive report
    ↓
Store results in PostgreSQL
    ↓
Return to frontend
```

## Security Architecture

### Authentication & Authorization
- JWT-based stateless authentication
- Role-based access control (RBAC)
- Admin, user, and public roles
- Protected routes and endpoints

### Security Measures
- Password hashing with bcrypt (cost factor 12)
- Rate limiting on all endpoints
- Input validation with Pydantic/Zod
- SQL injection prevention (ORM parameterized queries)
- XSS protection (React auto-escaping)
- CSRF protection (Next.js built-in)
- CORS configuration
- Secure headers (Helmet middleware)
- File upload validation
- Environment variable management

### API Security
- API key management for external services
- Request signing for sensitive operations
- Audit logging for admin actions
- IP-based restrictions for admin panel

## Scalability Considerations

### Horizontal Scaling
- Stateless API design enables horizontal scaling
- Redis for shared session state
- Database connection pooling
- CDN-ready static assets

### Performance Optimization
- Redis caching for frequent queries
- Database indexing on critical fields
- Vector database for fast similarity search
- Async I/O throughout the stack
- Lazy loading and code splitting in frontend
- Image optimization (Next.js Image component)

### Monitoring & Observability
- Structured logging (JSON format)
- Error tracking (Sentry-ready)
- Performance monitoring
- Health check endpoints
- Metrics collection (Prometheus-ready)

## Deployment Architecture

### Development Environment
- Docker Compose for local development
- Hot reload for both frontend and backend
- Local PostgreSQL and Redis
- Mock data for testing

### Production Environment
- Multi-stage Docker builds
- Nginx reverse proxy
- Gunicorn with Uvicorn workers
- Managed PostgreSQL (RDS-ready)
- Managed Redis (ElastiCache-ready)
- S3 or compatible storage for files
- SSL/TLS termination
- Auto-scaling capability

## Module Dependencies

```
Frontend (Next.js)
    ↓ depends on
Backend API (FastAPI)
    ↓ depends on
PostgreSQL + Redis + ChromaDB
    ↓ integrates with
OpenAI API + External Patent/Product APIs
```

## Clean Architecture Principles

### Backend Layer Structure
```
app/
├── api/              # API routes and controllers
├── core/             # Core business logic
├── models/           # Database models (SQLAlchemy)
├── schemas/          # Pydantic schemas for validation
├── services/         # Business services
├── repositories/     # Data access layer
├── utils/            # Utilities and helpers
└── config/           # Configuration management
```

### Frontend Layer Structure
```
src/
├── app/              # Next.js app router pages
├── components/       # Reusable UI components
├── lib/             # Utilities and configurations
├── hooks/           # Custom React hooks
├── services/        # API client services
├── types/           # TypeScript types
└── styles/          # Global styles
```

## Error Handling Strategy

### Backend
- Global exception handlers
- Custom exception classes
- Detailed error logging
- User-friendly error messages
- HTTP status code compliance

### Frontend
- Error boundaries
- Global error handler
- Toast notifications for errors
- Retry mechanisms for failed requests
- Graceful degradation

## Testing Strategy

### Backend Tests
- Unit tests for business logic
- Integration tests for API endpoints
- Database tests with fixtures
- Mock external API calls

### Frontend Tests
- Component tests with React Testing Library
- E2E tests with Playwright
- Visual regression tests
- Accessibility tests

## Environment Configuration

### Required Environment Variables

**Backend (.env)**
```
DATABASE_URL=postgresql://user:pass@localhost:5432/innovale
REDIS_URL=redis://localhost:6379/0
CHROMADB_PATH=./chroma_db
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=30
OPENAI_API_KEY=your-openai-key
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
FRONTEND_URL=http://localhost:3000
UPLOAD_DIR=./uploads
MAX_FILE_SIZE=10485760
```

**Frontend (.env.local)**
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_GOOGLE_CLIENT_ID=your-google-client-id
```

## Migration Strategy

### Database Migrations
- Alembic for PostgreSQL migrations
- Version-controlled schema changes
- Rollback capability
- Data preservation during migrations

### Vector Database Migrations
- ChromaDB collection management
- Embedding model versioning
- Data re-indexing when needed
