# Pothole Detection & Tracking System

A comprehensive system for detecting, tracking, and managing pothole reports using mobile capture, GPS tracking, and automated detection. Designed for Indian roads and can be adapted for any region.

## Architecture

- **Mobile App** (React Native): Field workers capture pothole images with GPS location
- **Backend API** (Python + FastAPI): Processes images, manages data, ML inference
- **Admin Dashboard** (React): Web interface for reviewing and managing reports
- **Database** (PostgreSQL + PostGIS): Stores reports with geospatial data

## Project Structure

```
Project2_PotholeDetector/
├── mobile/                 # React Native mobile app
├── backend/               # Python FastAPI backend
├── admin-dashboard/       # React web dashboard
├── ml-models/            # ML model files and training scripts
└── docs/                 # Documentation
```

## Quick Start

### Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.9+
- PostgreSQL 14+ with PostGIS extension
- React Native development environment (Expo CLI or React Native CLI)

### Setup Instructions

1. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   # Configure database in .env
   python -m app.db.init_db
   uvicorn app.main:app --reload
   ```

2. **Mobile App Setup**
   ```bash
   cd mobile
   npm install
   # Update API endpoint in config
   npm start  # or: npx expo start
   ```

3. **Admin Dashboard Setup**
   ```bash
   cd admin-dashboard
   npm install
   # Update API endpoint in .env
   npm start
   ```

## Key Features

- Camera integration for pothole capture
- GPS location tracking
- ML-based pothole detection
- Interactive map view of reported potholes
- Admin review and status management
- Analytics and reporting
- Email notifications (optional)

## Development Status

- [x] Project initialization
- [ ] Backend API setup
- [ ] Database schema
- [ ] Mobile app setup
- [ ] ML model integration
- [ ] Admin dashboard
- [ ] Testing & deployment

## License

MIT
