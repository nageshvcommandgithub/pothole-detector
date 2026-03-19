# API Documentation

Base URL: `http://localhost:8000/api/v1`

## Authentication

Currently, the API is open without authentication. For production, implement JWT or OAuth2.

## Endpoints

### Health Check

#### `GET /health`

Check if the API is running.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### Pothole Reports

#### `POST /potholes/`

Create a new pothole report with image upload.

**Request:**
- Content-Type: `multipart/form-data`
- Body:
  - `image` (file, required): Image of the pothole
  - `latitude` (float, required): GPS latitude (-90 to 90)
  - `longitude` (float, required): GPS longitude (-180 to 180)
  - `description` (string, optional): Description of the pothole
  - `reporter_name` (string, optional): Name of the reporter
  - `reporter_contact` (string, optional): Contact information

**Response:** `201 Created`
```json
{
  "id": 1,
  "latitude": 37.7749,
  "longitude": -122.4194,
  "image_path": "uploads/abc123.jpg",
  "thumbnail_path": "uploads/thumbnails/thumb_abc123.jpg",
  "severity": "medium",
  "confidence_score": 0.75,
  "pothole_area": 0.25,
  "status": "pending",
  "description": "Large pothole on main street",
  "reporter_name": "John Doe",
  "reporter_contact": "john@example.com",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null
}
```

#### `GET /potholes/`

Get all pothole reports with optional filtering.

**Query Parameters:**
- `skip` (int, default: 0): Number of records to skip
- `limit` (int, default: 100): Maximum number of records to return
- `status` (string, optional): Filter by status (pending, reviewed, in_progress, fixed, rejected)
- `severity` (string, optional): Filter by severity (low, medium, high, critical)

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "latitude": 37.7749,
    "longitude": -122.4194,
    "severity": "medium",
    "status": "pending",
    ...
  },
  ...
]
```

#### `GET /potholes/{report_id}`

Get a specific pothole report by ID.

**Response:** `200 OK`
```json
{
  "id": 1,
  "latitude": 37.7749,
  "longitude": -122.4194,
  ...
}
```

**Error:** `404 Not Found`
```json
{
  "detail": "Report not found"
}
```

#### `POST /potholes/nearby`

Get pothole reports near a location.

**Request Body:**
```json
{
  "latitude": 37.7749,
  "longitude": -122.4194,
  "radius_km": 5.0
}
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "latitude": 37.7750,
    "longitude": -122.4195,
    "distance": 0.15,
    ...
  },
  ...
]
```

#### `PATCH /potholes/{report_id}`

Update a pothole report (admin function).

**Request Body:**
```json
{
  "status": "in_progress",
  "severity": "high",
  "admin_notes": "Scheduled for repair next week",
  "assigned_to": "Maintenance Team A"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "status": "in_progress",
  "severity": "high",
  "admin_notes": "Scheduled for repair next week",
  "reviewed_at": "2024-01-15T14:30:00Z",
  ...
}
```

#### `DELETE /potholes/{report_id}`

Delete a pothole report.

**Response:** `204 No Content`

**Error:** `404 Not Found`

#### `GET /potholes/stats`

Get aggregate statistics.

**Response:** `200 OK`
```json
{
  "total_reports": 150,
  "pending_reports": 45,
  "in_progress_reports": 30,
  "fixed_reports": 60,
  "rejected_reports": 15,
  "critical_reports": 10,
  "high_severity_reports": 25
}
```

---

## Data Models

### PotholeReport

```typescript
{
  id: number;
  latitude: float;
  longitude: float;
  image_path: string;
  thumbnail_path: string | null;
  severity: "low" | "medium" | "high" | "critical";
  confidence_score: float | null;
  pothole_area: float | null;  // in square meters
  status: "pending" | "reviewed" | "in_progress" | "fixed" | "rejected";
  address: string | null;
  description: string | null;
  reporter_name: string | null;
  reporter_contact: string | null;
  admin_notes: string | null;
  assigned_to: string | null;
  created_at: datetime;
  updated_at: datetime | null;
  reviewed_at: datetime | null;
  fixed_at: datetime | null;
}
```

### Severity Levels

- **low**: Minor pothole, minimal impact
- **medium**: Moderate pothole, noticeable
- **high**: Significant pothole, should be addressed soon
- **critical**: Dangerous pothole, immediate attention required

### Status Values

- **pending**: Newly reported, awaiting review
- **reviewed**: Reviewed by admin, awaiting action
- **in_progress**: Repair work in progress
- **fixed**: Pothole has been repaired
- **rejected**: Report rejected (not a pothole, duplicate, etc.)

---

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message here"
}
```

**HTTP Status Codes:**
- `200`: Success
- `201`: Created
- `204`: No Content
- `400`: Bad Request
- `404`: Not Found
- `422`: Validation Error
- `500`: Internal Server Error

---

## Rate Limiting

Currently no rate limiting. For production, implement rate limiting to prevent abuse.

---

## Interactive Documentation

FastAPI provides interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

These interfaces allow you to:
- Test endpoints directly
- View request/response schemas
- See example values
- Download OpenAPI specification

---

## Example Usage

### cURL Examples

**Create a report:**
```bash
curl -X POST "http://localhost:8000/api/v1/potholes/" \
  -H "Content-Type: multipart/form-data" \
  -F "image=@pothole.jpg" \
  -F "latitude=37.7749" \
  -F "longitude=-122.4194" \
  -F "description=Large pothole"
```

**Get all reports:**
```bash
curl "http://localhost:8000/api/v1/potholes/?status=pending&limit=10"
```

**Get nearby reports:**
```bash
curl -X POST "http://localhost:8000/api/v1/potholes/nearby" \
  -H "Content-Type: application/json" \
  -d '{"latitude": 37.7749, "longitude": -122.4194, "radius_km": 5}'
```

### Python Example

```python
import requests

# Create report
files = {'image': open('pothole.jpg', 'rb')}
data = {
    'latitude': 37.7749,
    'longitude': -122.4194,
    'description': 'Large pothole'
}
response = requests.post('http://localhost:8000/api/v1/potholes/', files=files, data=data)
print(response.json())

# Get all reports
response = requests.get('http://localhost:8000/api/v1/potholes/')
reports = response.json()
```

### JavaScript Example

```javascript
// Using axios
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

// Create report
const form = new FormData();
form.append('image', fs.createReadStream('pothole.jpg'));
form.append('latitude', '37.7749');
form.append('longitude', '-122.4194');

axios.post('http://localhost:8000/api/v1/potholes/', form, {
  headers: form.getHeaders()
})
.then(response => console.log(response.data))
.catch(error => console.error(error));

// Get all reports
axios.get('http://localhost:8000/api/v1/potholes/')
.then(response => console.log(response.data))
.catch(error => console.error(error));
```
