from fastapi import APIRouter

health_router = APIRouter()

@health_router.get("/health")
def read_health():
    return {"status": "ok"}
