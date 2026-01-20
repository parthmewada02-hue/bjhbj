# AI Insurance Creative Generation Platform - Backend

A production-ready FastAPI backend for generating AI-powered insurance marketing creatives.

## Overview

This backend service provides REST APIs for:
- Campaign management
- Insurance premium calculations
- AI-powered image generation
- Creative composition and assembly

## Tech Stack

- **Framework**: FastAPI 0.109.0
- **Server**: Uvicorn 0.27.0
- **Database**: PostgreSQL with SQLAlchemy 2.0.23
- **ORM**: SQLAlchemy
- **Validation**: Pydantic 2.5.0
- **AI Integration**: Google Gemini API 0.3.0
- **Image Processing**: Pillow 10.1.0
- **HTTP Client**: httpx 0.25.2

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/                    # API route handlers
│   │   ├── campaign.py         # Campaign endpoints
│   │   ├── calculation.py      # Premium calculation endpoints
│   │   ├── image.py           # Image generation endpoints
│   │   └── creative.py        # Creative composition endpoints
│   ├── services/              # Business logic layer
│   │   ├── calculation_service.py
│   │   ├── image_service.py
│   │   └── composition_service.py
│   ├── models/                # Pydantic models (request/response)
│   │   ├── campaign.py
│   │   ├── calculation.py
│   │   └── creative.py
│   ├── db/                    # Database configuration
│   │   ├── session.py         # Database session management
│   │   └── schemas.py         # SQLAlchemy ORM models
│   └── core/                  # Core configurations
│       ├── config.py          # Environment configuration
│       ├── exceptions.py      # Custom exceptions
│       └── constants.py       # Application constants
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   
   Create a `.env` file in the `backend` directory with the following variables:
   
   ```env
   # Database
   DATABASE_URL=postgresql://postgres:postgres@localhost:5432/insurance_creative
   
   # AI Service
   GEMINI_API_KEY=your_gemini_api_key_here
   
   # Application
   ENVIRONMENT=development
   LOG_LEVEL=INFO
   DEBUG=False
   
   # CORS
   ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
   ```

5. **Database Setup**
   
   Create the PostgreSQL database:
   ```bash
   createdb insurance_creative
   ```

### Running the Application

**Development mode with auto-reload:**
```bash
uvicorn app.main:app --reload
```

**Production mode:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at:
- Local: http://localhost:8000
- Health check: http://localhost:8000/health
- API docs (Swagger): http://localhost:8000/docs
- API docs (ReDoc): http://localhost:8000/redoc

## API Endpoints

### Health Check
- `GET /health` - Application health status

### Campaigns
- `GET /api/campaigns` - List all campaigns
- `POST /api/campaigns` - Create a new campaign
- `GET /api/campaigns/{id}` - Get campaign by ID

### Calculation
- `POST /api/calculate` - Calculate insurance premium

### Image Generation
- `POST /api/generate-image` - Generate AI image

### Creative Composition
- `POST /api/compose-creative` - Compose final creative
- `GET /api/creatives/{id}` - Get creative by ID

## Development

### Code Structure

- **API Routes** (`app/api/`): Define HTTP endpoints and request/response handling
- **Services** (`app/services/`): Implement business logic and external service integration
- **Models** (`app/models/`): Pydantic models for data validation
- **DB** (`app/db/`): Database session management and ORM models
- **Core** (`app/core/`): Configuration, exceptions, and constants

### Error Handling

Custom exceptions are defined in `app/core/exceptions.py`:
- `ValidationError` (422) - Input validation failures
- `NotFoundError` (404) - Resource not found
- `ExternalAPIError` (502) - External API failures
- `DatabaseError` (500) - Database operation failures
- `ImageProcessingError` (500) - Image processing failures
- `AIGenerationError` (500) - AI generation failures

### Logging

Logs are configured in `app/main.py`:
- Console output for all environments
- File output (`logs/app.log`) for production
- Configurable log level via `LOG_LEVEL` environment variable

## Configuration

All configuration is managed through environment variables in `app/core/config.py`:

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | postgresql://postgres:postgres@localhost:5432/insurance_creative |
| GEMINI_API_KEY | Google Gemini API key | (empty) |
| ENVIRONMENT | Environment name | development |
| LOG_LEVEL | Logging level | INFO |
| DEBUG | Debug mode | False |
| ALLOWED_ORIGINS | CORS allowed origins | http://localhost:3000,http://localhost:8000 |

## Dependencies

See `requirements.txt` for the complete list of dependencies.

Key packages:
- **fastapi**: Modern web framework
- **uvicorn**: ASGI server
- **sqlalchemy**: SQL ORM
- **pydantic**: Data validation
- **google-generativeai**: Gemini AI integration
- **pillow**: Image processing
- **httpx**: Async HTTP client

## License

Proprietary - All rights reserved

## Support

For questions or issues, please contact the development team.
