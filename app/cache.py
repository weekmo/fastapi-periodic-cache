import asyncio
from datetime import datetime, timedelta
from typing import List, NamedTuple
from app.models import Item, CalculatedData, DataResponse
from app.database import get_items
from app.config import settings

class CacheState(NamedTuple):
    items: List[Item]
    last_updated: datetime
    next_update: datetime

class Cache:
    def __init__(self):
        self._state = CacheState(
            items=[],
            last_updated=datetime.min,
            next_update=datetime.min
        )
        self._lock = asyncio.Lock()  # Only for updates

    async def update(self):
        """Update the cache with fresh data from the database"""
        async with self._lock:
            try:
                items = get_items()
                now = datetime.utcnow()
                # Create a new immutable state
                self._state = CacheState(
                    items=items,
                    last_updated=now,
                    next_update=now + timedelta(days=settings.update_interval_days)
                )
                print(f"Cache updated at {now}, next update at {self._state.next_update}")
            except Exception as e:
                print(f"Error updating cache: {e}")

    async def get_calculated_data(self) -> DataResponse:
        """Get the cached data with calculations"""
        # Get current state (atomic read)
        state = self._state
        
        # Check if cache needs update
        if not state.items or datetime.utcnow() >= state.next_update:
            # Update in background (non-blocking)
            asyncio.create_task(self.update())
        
        # Prepare the response with calculated fields
        calculated_items = []
        total_value = 0.0
        for item in state.items:
            calculated_value = item.value * 2
            calculated_items.append(CalculatedData(
                id=item.id,
                name=item.name,
                description=item.description,
                value=item.value,
                calculated_field=calculated_value
            ))
            total_value += item.value

        summary = {
            "total_items": len(state.items),
            "total_value": total_value,
            "average_value": total_value / len(state.items) if state.items else 0
        }

        return DataResponse(
            items=calculated_items,
            last_updated=state.last_updated,
            next_update=state.next_update,
            summary=summary
        )

# Global cache instance
cache = Cache()
