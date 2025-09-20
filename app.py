from fastapi import FastAPI
from routes import onboarding, mood_check, route_engine

app = FastAPI(title="Youth Mental Wellness Engine")

# Include routers
app.include_router(onboarding.router, prefix="/api")
app.include_router(mood_check.router, prefix="/api")
app.include_router(route_engine.router, prefix="/api")