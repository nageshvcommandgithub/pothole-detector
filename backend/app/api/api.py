from fastapi import APIRouter
from app.api.endpoints import potholes_router

api_router = APIRouter()

api_router.include_router(potholes_router, prefix="/potholes", tags=["potholes"])
