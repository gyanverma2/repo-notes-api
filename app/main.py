from fastapi import FastAPI

from app.routers import health, repos, weather

app = FastAPI(title="Repo Notes")
app.include_router(health.router)
app.include_router(repos.router)
app.include_router(weather.router)
