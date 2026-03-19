# Pothole Detector Mobile App

React Native mobile application for capturing and reporting potholes with GPS location.

## Setup

### Prerequisites

- Node.js 18+
- npm or yarn
- Expo CLI: `npm install -g expo-cli`
- iOS Simulator (Mac) or Android Studio (for Android development)
- Physical device for testing camera and GPS features

### Installation

1. Install dependencies:

```bash
npm install
```

2. Update API configuration:

Edit `config.js` and update the `BASE_URL`:

```javascript
// For testing on simulator/emulator
BASE_URL: 'http://localhost:8000',

// For testing on physical device, use your computer's IP
BASE_URL: 'http://192.168.1.xxx:8000',
```

### Running the App

```bash
# Start Expo development server
npm start

# Run on iOS simulator (Mac only)
npm run ios

# Run on Android emulator
npm run android

# Run on web browser (limited functionality)
npm run web
```

### Testing on Physical Device

1. Install Expo Go app on your phone:
   - iOS: Download from App Store
   - Android: Download from Play Store

2. Scan the QR code shown in terminal/browser

3. Make sure your phone and computer are on the same network

4. Update `BASE_URL` in `config.js` to use your computer's local IP

## Features

### Home Screen
- View recent pothole reports
- Statistics dashboard
- Quick access to camera and map

### Camera Screen
- Capture pothole images
- Auto-capture GPS location
- Add optional description and contact info
- Submit reports to backend

### Map View
- Interactive map showing all reported potholes
- Color-coded markers by severity
- Tap markers to view details

### Report Details
- View full report information
- Image display
- Detection results (severity, confidence)
- Status tracking

## Permissions Required

- **Camera**: To capture pothole images
- **Location**: To tag reports with GPS coordinates
- **Photo Library**: To select existing images

## Configuration

### API Endpoints

The app connects to the FastAPI backend. Endpoints are configured in `config.js`:

- `POST /api/v1/potholes/` - Submit new report
- `GET /api/v1/potholes/` - Get all reports
- `GET /api/v1/potholes/{id}` - Get report details
- `POST /api/v1/potholes/nearby` - Get nearby reports
- `GET /api/v1/potholes/stats` - Get statistics

## Building for Production

### iOS

```bash
expo build:ios
```

### Android

```bash
expo build:android
```

## Troubleshooting

### Camera not working
- Ensure permissions are granted in Settings
- Restart the app after granting permissions

### Location not updating
- Enable location services
- Grant "Always" or "While Using" permission

### Cannot connect to backend
- Verify backend is running
- Check BASE_URL in config.js
- Ensure devices are on same network
- Check firewall settings

## Project Structure

```
mobile/
├── src/
│   └── screens/         # App screens
│       ├── HomeScreen.js
│       ├── CameraScreen.js
│       ├── ReportDetailsScreen.js
│       └── MapViewScreen.js
├── App.js               # Main app component
├── config.js            # API configuration
├── package.json         # Dependencies
└── app.json            # Expo configuration
```
