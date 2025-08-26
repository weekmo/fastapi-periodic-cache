from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

# Database model (read-only)
class Item(SQLModel, table=True):
    __tablename__ = "items"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None
    value: float
    created_at: datetime
    updated_at: datetime

# Response model with calculated fields
class CalculatedData(SQLModel):
    id: int
    name: str
    description: Optional[str] = None
    value: float
    calculated_field: float  # Example of a calculated field

# Final response model
class DataResponse(SQLModel):
    items: list[CalculatedData]
    last_updated: datetime
    next_update: datetime
    summary: dict  # Example of summary data
    