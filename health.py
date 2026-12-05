from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check():
    """Verify the FastAPI backend is running."""
    return {
        "status": "ok",
        "service": "NutriKids Backend API",
        "database": "sqlite",
    }
