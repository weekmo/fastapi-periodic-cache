# FastAPI Periodic Cache

A FastAPI application that periodically fetches data from an Azure SQL Server database, caches it in memory, and returns it with calculated fields.

## Features

- Periodic data caching with configurable refresh interval
- Atomic state management for thread-safe operations
- Azure SQL Server integration
- FastAPI with modern lifespan management
- Calculated fields in API responses
- Optimized for small datasets (~60 records)
- Background cache updates

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -e .
   ```

## Configuration

Update the `.env` file with your Azure SQL Server credentials:

```env
# Azure SQL Server configuration
DATABASE_SERVER=your-server-name.database.windows.net
DATABASE_NAME=your-database-name
DATABASE_USER=your-username
DATABASE_PASSWORD=your-password
DATABASE_DRIVER=ODBC+Driver+17+for+SQL+Server

# Cache update interval in days
UPDATE_INTERVAL_DAYS=1
```

## Usage

Run the application:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Endpoints

### GET /
Basic API information including cache status.

**Response:**
```json
{
  "message": "Periodic Data Cache API",
  "last_updated": "2023-11-15T12:30:45.123456",
  "next_update": "2023-11-16T12:30:45.123456",
  "item_count": 60
}
```

### GET /data
Get the cached data with calculations.

**Response:**
```json
{
  "items": [
    {
      "id": 1,
      "name": "Item 1",
      "description": "Description 1",
      "value": 10.5,
      "calculated_field": 21.0
    },
    {
      "id": 2,
      "name": "Item 2",
      "description": "Description 2",
      "value": 20.0,
      "calculated_field": 40.0
    }
  ],
  "last_updated": "2023-11-15T12:30:45.123456",
  "next_update": "2023-11-16T12:30:45.123456",
  "summary": {
    "total_items": 60,
    "total_value": 1234.5,
    "average_value": 20.575
  }
}
```

### POST /refresh
Manually trigger a cache refresh.

**Response:**
```json
{
  "message": "Cache refresh initiated"
}
```

## Project Structure

```
fastapi-periodic-cache/
├── pyproject.toml           # Project dependencies
├── .env                     # Environment variables
├── README.md               # This file
└── app/
    ├── __init__.py
    ├── main.py              # FastAPI app and routes
    ├── config.py            # Configuration management
    ├── models.py            # Data models (SQLModel)
    ├── database.py          # Database connection
    └── cache.py             # Cache management
```

## License

This project is licensed under the MIT License.
