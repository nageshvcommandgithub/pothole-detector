from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.models.pothole import SeverityLevel, ReportStatus


class PotholeReportBase(BaseModel):
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")
    description: Optional[str] = None
    reporter_name: Optional[str] = None
    reporter_contact: Optional[str] = None


class PotholeReportCreate(PotholeReportBase):
    pass


class PotholeReportUpdate(BaseModel):
    severity: Optional[SeverityLevel] = None
    status: Optional[ReportStatus] = None
    admin_notes: Optional[str] = None
    assigned_to: Optional[str] = None


class PotholeReportResponse(PotholeReportBase):
    id: int
    image_path: str
    thumbnail_path: Optional[str]
    severity: SeverityLevel
    confidence_score: Optional[float]
    pothole_area: Optional[float]
    status: ReportStatus
    address: Optional[str]
    admin_notes: Optional[str]
    assigned_to: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]
    reviewed_at: Optional[datetime]
    fixed_at: Optional[datetime]

    class Config:
        from_attributes = True


class PotholeStats(BaseModel):
    total_reports: int
    pending_reports: int
    in_progress_reports: int
    fixed_reports: int
    rejected_reports: int
    critical_reports: int
    high_severity_reports: int


class LocationSearch(BaseModel):
    latitude: float
    longitude: float
    radius_km: float = Field(default=5.0, ge=0.1, le=100)
