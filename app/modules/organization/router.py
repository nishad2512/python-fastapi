from fastapi import APIRouter

router = APIRouter(prefix="/org")

orgs = []

@router.get("/")
async def get_orgs():
    return orgs