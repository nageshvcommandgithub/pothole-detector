from sqlalchemy import Column, Integer, String, Float, DateTime, Enum as SQLEnum, Text
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
import enum
from app.db.base import Base


class SeverityLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ReportStatus(str, enum.Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"
    IN_PROGRESS = "in_progress"
    FIXED = "fixed"
    REJECTED = "rejected"


class PotholeReport(Base):
    __tablename__ = "pothole_reports"

    id = Column(Integer, primary_key=True, index=True)

    # Location data
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location = Column(Geometry('POINT', srid=4326), nullable=False)
    address = Column(String, nullable=True)

    # Image data
    image_path = Column(String, nullable=False)
    thumbnail_path = Column(String, nullable=True)

    # Detection data
    severity = Column(SQLEnum(SeverityLevel), default=SeverityLevel.MEDIUM)
    confidence_score = Column(Float, nullable=True)
    pothole_area = Column(Float, nullable=True)  # in square meters

    # Status
    status = Column(SQLEnum(ReportStatus), default=ReportStatus.PENDING)

    # Additional info
    description = Column(Text, nullable=True)
    reporter_name = Column(String, nullable=True)
    reporter_contact = Column(String, nullable=True)

    # Admin fields
    admin_notes = Column(Text, nullable=True)
    assigned_to = Column(String, nullable=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    fixed_at = Column(DateTime(timezone=True), nullable=True)

    def __repr__(self):
        return f"<PotholeReport(id={self.id}, severity={self.severity}, status={self.status})>"
