# Local Setup Instructions

## Prerequisites
- Python 3.11+
- Node.js 18+
- npm

## Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server (must be in backend directory):**
   ```bash
   uvicorn app.main:app --reload
   ```

The backend will:
- Create a SQLite database file `innovale.db` automatically
- Run on http://localhost:8000
- Auto-create all database tables on startup
- API documentation available at http://localhost:8000/docs

## Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node dependencies:**
   ```bash
   npm install
   ```

3. **Start the frontend development server:**
   ```bash
   npm run dev
   ```

The frontend will:
- Run on http://localhost:3000 (or 3001 if 3000 is in use)
- Connect to backend at http://localhost:8000

## Troubleshooting

**Backend fails to start with huggingface_hub error:**
- Update sentence-transformers: `pip install --upgrade sentence-transformers==2.3.1`

**Frontend fails to start with tailwindcss-animate error:**
- Install missing dependency: `npm install tailwindcss-animate`

## What Was Changed

### Removed:
- Docker configuration (docker folder deleted)
- Google OAuth authentication
- Redis dependency
- PostgreSQL dependency (switched to SQLite)

### Updated:
- Backend now uses SQLite database (`innovale.db`)
- Database tables auto-created on startup (no migrations needed)
- OpenRouter API is optional (works without it)
- Simplified environment configuration

## Testing

1. **Test Backend:**
   - Visit http://localhost:8000/docs
   - Try the `/health` endpoint
   - Register a new user via `/api/v1/auth/register`
   - Login via `/api/v1/auth/login`

2. **Test Frontend:**
   - Visit http://localhost:3000
   - Navigate to dashboard
   - Create new ideas

## Troubleshooting

**Backend fails to start:**
- Ensure Python 3.11+ is installed
- Check that all dependencies are installed
- Verify `.env` file exists in backend directory

**Frontend fails to start:**
- Ensure Node.js 18+ is installed
- Check that `node_modules` exists
- Verify `.env.local` file exists in frontend directory

**Database errors:**
- The SQLite database will be created automatically
- If you have issues, delete `innovale.db` and restart the backend
