from contextlib import asynccontextmanager
from fastapi import FastAPI, BackgroundTasks
from datetime import datetime, timedelta
from app.cache import cache
from app.models import DataResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    await cache.update()
    yield
    # Shutdown code (if needed)

app = FastAPI(
    title="Periodic Data Cache API",
    description="An API that periodically fetches data from a database and returns it with calculations",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    state = cache._state
    return {
        "message": "Periodic Data Cache API",
        "last_updated": state.last_updated,
        "next_update": state.next_update,
        "item_count": len(state.items)
    }

@app.get("/data", response_model=DataResponse)
async def get_data(background_tasks: BackgroundTasks):
    """Get the cached data with calculations"""
    data = await cache.get_calculated_data()
    
    # If the cache is about to expire, trigger a background update
    if datetime.utcnow() >= data.next_update - timedelta(minutes=5):
        background_tasks.add_task(cache.update)
    
    return data

@app.post("/refresh")
async def refresh_data(background_tasks: BackgroundTasks):
    """Manually trigger a cache refresh"""
    background_tasks.add_task(cache.update)
    return {"message": "Cache refresh initiated"}
