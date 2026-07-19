"""FastAPI Application Entry Point"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from .config import settings
from .database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="VSS - Shareholder & Folio Management CRM"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
from .api import shareholders, companies, folios, cases, documents, dashboard

app.include_router(
    shareholders.router,
    prefix=f"{settings.api_prefix}/shareholders",
    tags=["Shareholders"]
)
app.include_router(
    companies.router,
    prefix=f"{settings.api_prefix}/companies",
    tags=["Companies"]
)
app.include_router(
    folios.router,
    prefix=f"{settings.api_prefix}/folios",
    tags=["Folios"]
)
app.include_router(
    cases.router,
    prefix=f"{settings.api_prefix}/cases",
    tags=["Cases"]
)
app.include_router(
    documents.router,
    prefix=f"{settings.api_prefix}/documents",
    tags=["Documents"]
)
app.include_router(
    dashboard.router,
    prefix=f"{settings.api_prefix}/dashboard",
    tags=["Dashboard"]
)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "VSS CRM API",
        "version": settings.api_version,
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "VSS CRM"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )
