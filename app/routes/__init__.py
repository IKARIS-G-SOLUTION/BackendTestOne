from fastapi import APIRouter

from app.routes import products, categories

api_router = APIRouter()

api_router.include_router(products.router)
api_router.include_router(categories.router)