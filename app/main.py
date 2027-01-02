from fastapi import FastAPI
from modules.organization.router import router as org_routes

app = FastAPI()


@app.get("/")
def home():
    return {"page": "Home", "status": "ok"}


app.include_router(org_routes)
