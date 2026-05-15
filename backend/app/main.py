from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.leagues import router as leagues_router

app = FastAPI(title = "DinkCircle API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(leagues_router)