# Pothole Detection Backend

FastAPI backend for the pothole detection system with ML integration.

## Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

Install PostgreSQL with PostGIS extension:

```bash
# macOS
brew install postgresql postgis

# Start PostgreSQL
brew services start postgresql

# Create database
createdb pothole_db

# Enable PostGIS
psql pothole_db -c "CREATE EXTENSION postgis;"
```

### 4. Environment Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

Edit `.env` with your database credentials and other settings.

### 5. Initialize Database

```bash
python -m app.db.init_db
```

### 6. Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

## API Endpoints

### Potholes

- `POST /api/v1/potholes/` - Create a new pothole report (with image upload)
- `GET /api/v1/potholes/` - Get all reports (with optional filters)
- `GET /api/v1/potholes/{id}` - Get a specific report
- `POST /api/v1/potholes/nearby` - Get reports near a location
- `PATCH /api/v1/potholes/{id}` - Update a report (admin)
- `DELETE /api/v1/potholes/{id}` - Delete a report
- `GET /api/v1/potholes/stats` - Get statistics

## ML Model Integration

The system uses a placeholder detection algorithm until you integrate a real ML model.

### Option 1: Use Pre-trained YOLOv8 Model

Download a pothole detection model and place it in `../ml-models/pretrained/`:

```bash
# Example with Ultralytics YOLOv8
# You can train your own or find a pre-trained model
```

Update `MODEL_PATH` in `.env` to point to your model.

### Option 2: Train Your Own Model

See the `ml-models/training` directory for training scripts.

## Project Structure

```
backend/
├── app/
│   ├── api/              # API endpoints
│   ├── core/             # Core configuration
│   ├── db/               # Database setup
│   ├── ml/               # ML detection logic
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   └── main.py           # FastAPI application
├── requirements.txt      # Python dependencies
└── .env.example         # Environment variables template
```

## Development

### Run Tests

```bash
pytest
```

### Code Formatting

```bash
black app/
isort app/
```
