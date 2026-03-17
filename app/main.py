from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import Base, engine
from app.routes import auth

# Create database tables (optional - will fail if database not available)
try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    print(f"⚠️  Database connection not available: {e}")
    print("   Start PostgreSQL and restart the server to enable database features")

# Initialize FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Training Data Management System API",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Training Data Management System"}


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Training Data Management System",
        "docs": "/docs",
        "openapi_schema": "/openapi.json"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
