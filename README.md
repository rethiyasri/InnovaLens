# InnovaLens - AI Innovation Intelligence Platform

A production-quality SaaS platform that helps startups, researchers, and inventors analyze their innovation ideas using AI-powered patent and product research.

## 🚀 Features

- **Idea Submission**: Submit and manage innovation ideas with file uploads
- **Patent Search**: Search millions of patents with semantic similarity analysis
- **Product Search**: Find similar products in the market
- **Semantic Analysis**: Use embeddings and vector database for intelligent matching
- **Innovation Scoring**: AI-powered innovation score (0-100) with detailed breakdown
- **Market Gap Analysis**: Identify missing solutions and business opportunities
- **AI Suggestions**: Get recommendations for features, technologies, and business models
- **Technology Recommendations**: Get tech stack suggestions for implementation
- **PDF Reports**: Generate comprehensive innovation reports
- **Dashboard**: Analytics and insights for your innovation journey
- **Admin Panel**: Complete admin management system

## 🏗️ Architecture

- **Frontend**: Next.js 14, TypeScript, Tailwind CSS, shadcn/ui, Framer Motion
- **Backend**: FastAPI, Python 3.11, SQLAlchemy, Pydantic
- **Database**: SQLite (local development)
- **Vector Database**: ChromaDB for semantic search
- **AI/ML**: sentence-transformers (all-MiniLM-L6-v2), OpenRouter API (optional)

## 📋 Prerequisites

- Node.js 18+
- Python 3.11+
- npm

## 🛠️ Installation

### Quick Start (Local Development)

1. Clone the repository:
```bash
git clone https://github.com/yourusername/innovale.git
cd innovale
```

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
```

Edit `.env` with your configuration (optional for local development):
- `JWT_SECRET`: Change to a strong secret key
- `OPENROUTER_API_KEY`: Add your OpenRouter API key (optional)

5. Start the backend server:
```bash
uvicorn app.main:app --reload
```

The backend will:
- Create a SQLite database file `innovale.db` automatically
- Run on http://localhost:8000
- Auto-create all database tables on startup
- API documentation available at http://localhost:8000/docs

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment:
```bash
cp .env.example .env.local
```

4. Start the development server:
```bash
npm run dev
```

The frontend will:
- Run on http://localhost:3000 (or 3001 if 3000 is in use)
- Connect to backend at http://localhost:8000

## 📁 Project Structure

```
innovale/
├── frontend/                 # Next.js frontend
│   ├── src/
│   │   ├── app/             # App Router pages
│   │   ├── components/      # Reusable components
│   │   ├── lib/             # Utilities and API client
│   │   ├── hooks/           # Custom React hooks
│   │   └── types/           # TypeScript types
│   ├── package.json
│   └── tsconfig.json
│
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── api/             # API routes
│   │   ├── core/            # Core business logic
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── services/        # Business services
│   │   └── repositories/    # Data access layer
│   ├── alembic/             # Database migrations
│   ├── requirements.txt
│   └── main.py
│
└── README.md
```

## 🔧 Configuration

### Backend Environment Variables

See `backend/.env.example` for all available environment variables:

```env
DATABASE_URL=sqlite+aiosqlite:///./innovale.db
CHROMADB_PATH=./chroma_db
JWT_SECRET=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=30
REFRESH_TOKEN_EXPIRATION_DAYS=7
OPENROUTER_API_KEY=  # Optional - for AI features
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
FRONTEND_URL=http://localhost:3000
UPLOAD_DIR=./uploads
MAX_FILE_SIZE=10485760
RATE_LIMIT_PER_MINUTE=60
ENVIRONMENT=development
DEBUG=true
```

### Frontend Environment Variables

See `frontend/.env.example` for all available environment variables:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

##  Security

- JWT-based authentication
- Password hashing with bcrypt
- Rate limiting on all endpoints
- Input validation with Pydantic
- SQL injection prevention (ORM)
- XSS protection (React auto-escaping)
- CORS configuration
- Secure headers

### Security Best Practices

- Never commit `.env` files to version control
- Use strong, unique JWT secrets in production
- Keep dependencies updated
- Enable HTTPS in production
- Use environment-specific configurations

## 📝 API Documentation

API documentation is available at `/docs` when the backend is running.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Built with FastAPI and Next.js
- UI components from shadcn/ui
- Icons from Lucide
- Embeddings from sentence-transformers
- LLM integration via OpenRouter

## 📧 Support

For support, email support@innovale.com or open an issue on GitHub.
