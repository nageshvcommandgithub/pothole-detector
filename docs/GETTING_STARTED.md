# Getting Started with Pothole Detection System

This guide will help you set up and run the complete pothole detection system.

## System Overview

The system consists of three main components:

1. **Backend API** (Python + FastAPI): Handles data storage, ML processing, and API endpoints
2. **Mobile App** (React Native + Expo): Captures pothole images with GPS location
3. **Admin Dashboard** (React): Web interface for reviewing and managing reports (coming soon)

## Prerequisites

Before you begin, ensure you have:

- **macOS, Linux, or Windows** with admin privileges
- **Python 3.9+**: `python --version`
- **Node.js 18+**: `node --version`
- **PostgreSQL 14+** with PostGIS extension
- **Git**: `git --version`

Optional but recommended:
- iOS Simulator (Mac only) or Android Studio
- Physical mobile device for testing camera/GPS

## Step-by-Step Setup

### 1. Backend Setup (15 minutes)

#### Install PostgreSQL and PostGIS

**macOS:**
```bash
brew install postgresql postgis
brew services start postgresql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib postgis
sudo systemctl start postgresql
```

**Windows:**
- Download from https://www.postgresql.org/download/windows/
- Install PostGIS via Stack Builder during installation

#### Create Database

```bash
# Create database
createdb pothole_db

# Enable PostGIS extension
psql pothole_db -c "CREATE EXTENSION postgis;"
```

#### Configure Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

Edit `.env` file with your database credentials:
```
DATABASE_URL=postgresql://username:password@localhost:5432/pothole_db
SECRET_KEY=your-secret-key-change-this
```

Generate a secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

#### Initialize Database

```bash
python -m app.db.init_db
```

#### Run Backend Server

```bash
uvicorn app.main:app --reload
```

The API should now be running at `http://localhost:8000`

Test it: Open `http://localhost:8000/docs` in your browser to see the API documentation.

### 2. Mobile App Setup (10 minutes)

Open a new terminal window:

```bash
cd mobile

# Install dependencies
npm install

# Install Expo CLI globally (if not already installed)
npm install -g expo-cli
```

#### Configure API Endpoint

Edit `mobile/config.js`:

```javascript
// For simulator/emulator
BASE_URL: 'http://localhost:8000',

// For physical device, use your computer's IP address
// Find your IP:
//   Mac/Linux: ifconfig | grep "inet "
//   Windows: ipconfig
BASE_URL: 'http://192.168.1.XXX:8000',  // Replace XXX
```

#### Run Mobile App

```bash
npm start
```

This will:
1. Start the Expo development server
2. Open a browser with QR code
3. Show options to run on iOS/Android

**To test on physical device:**
1. Install "Expo Go" app on your phone
2. Scan the QR code
3. App will load on your phone

**To test on simulator/emulator:**
```bash
npm run ios      # Mac only
npm run android  # Requires Android Studio
```

### 3. Test the System

#### Test Backend API

1. Open `http://localhost:8000/docs`
2. Try the `/health` endpoint
3. Check `/api/v1/potholes/stats` endpoint

#### Test Mobile App

1. Open the app on your device/simulator
2. Grant camera and location permissions
3. Navigate to "Report Pothole"
4. Take a photo of any road surface
5. Submit the report
6. Check if it appears in the home screen

#### Verify Data Flow

1. In browser, check `http://localhost:8000/api/v1/potholes/`
2. You should see your submitted report with detection results

## Common Issues and Solutions

### Backend Issues

**Problem**: `ModuleNotFoundError`
```bash
# Solution: Ensure virtual environment is activated
source venv/bin/activate
pip install -r requirements.txt
```

**Problem**: `psycopg2` installation fails
```bash
# Mac: Install PostgreSQL
brew install postgresql

# Linux: Install dev packages
sudo apt install libpq-dev python3-dev
```

**Problem**: Database connection error
```bash
# Check PostgreSQL is running
brew services list | grep postgresql  # Mac
sudo systemctl status postgresql      # Linux

# Verify connection string in .env
```

### Mobile App Issues

**Problem**: "Network request failed"
- Check backend is running (`http://localhost:8000/health`)
- If on physical device, use computer's IP instead of localhost
- Ensure phone and computer are on same WiFi network
- Check firewall settings

**Problem**: Camera permission denied
- Go to phone Settings → App Permissions
- Grant Camera and Location permissions
- Restart the app

**Problem**: "Unable to resolve module"
```bash
# Clear cache and reinstall
rm -rf node_modules
npm install
expo start --clear
```

## Next Steps

### 1. Integrate a Real ML Model

The system currently uses placeholder detection. To add real pothole detection:

1. See `ml-models/README.md` for options
2. Download or train a YOLOv8 model
3. Place in `ml-models/pretrained/`
4. Update `backend/.env` with model path
5. Uncomment YOLOv8 code in `backend/app/ml/detector.py`

### 2. Deploy to Production

- **Backend**: Deploy to AWS, Google Cloud, or Heroku
- **Database**: Use managed PostgreSQL (AWS RDS, Google Cloud SQL)
- **Mobile**: Build and publish to App Store / Play Store
- **Storage**: Use S3 or Google Cloud Storage for images

### 3. Add Admin Dashboard

Create a React web app for administrators to:
- View all reports on a map
- Filter by status/severity
- Update report status
- Assign reports to workers
- Generate analytics

### 4. Enhance Features

- Push notifications for nearby potholes
- Offline mode with sync
- Report history and user accounts
- Navigation to pothole locations
- Before/after photos for fixed potholes
- Community voting on severity

## Architecture Diagram

```
┌─────────────────┐
│  Mobile App     │
│  (React Native) │
└────────┬────────┘
         │ HTTP/JSON
         ↓
┌─────────────────┐      ┌──────────────┐
│  Backend API    │◄────►│  PostgreSQL  │
│  (FastAPI)      │      │  + PostGIS   │
└────────┬────────┘      └──────────────┘
         │
         ↓
┌─────────────────┐
│  ML Model       │
│  (YOLOv8)       │
└─────────────────┘
```

## Support

If you encounter issues:

1. Check the component-specific README files
2. Review error messages carefully
3. Verify all prerequisites are installed
4. Check that all services are running

## Development Workflow

```bash
# Terminal 1: Backend
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 2: Mobile
cd mobile
npm start

# Terminal 3: Database (if needed)
psql pothole_db
```

Happy coding!
