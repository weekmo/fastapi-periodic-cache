from sqlmodel import create_engine, Session, select
from app.models import Item
from app.config import settings

# Create engine for Azure SQL Server
engine = create_engine(settings.database_url)

def get_items() -> list[Item]:
    """Fetch all items from the database (read-only)"""
    with Session(engine) as session:
        statement = select(Item)
        results = session.exec(statement).all()
        return list(results)
