from fastapi import APIRouter

router = APIRouter()


# Simulates pinging all system components
@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
