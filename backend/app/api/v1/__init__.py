from fastapi import APIRouter

from app.api.v1 import auth, users, ideas, reports, search, bookmarks, admin, analytics

api_router = APIRouter()
