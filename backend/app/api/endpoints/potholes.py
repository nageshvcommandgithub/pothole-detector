from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session
from typing import List, Optional
from pathlib import Path
import shutil
import uuid
from PIL import Image

from app.db.base import get_db
from app.schemas.pothole import (
    PotholeReportCreate,
    PotholeReportUpdate,
    PotholeReportResponse,
    PotholeStats,
    LocationSearch
)
from app.services.pothole_service import PotholeService
from app.models.pothole import ReportStatus, SeverityLevel
from app.core.config import settings

router = APIRouter()


def save_upload_file(upload_file: UploadFile) -> tuple[str, str]:
    """Save uploaded file and create thumbnail"""
    # Create upload directory if it doesn't exist
    upload_dir = Path(settings.UPLOAD_DIR)
    upload_dir.mkdir(parents=True, exist_ok=True)

    thumbnails_dir = upload_dir / "thumbnails"
    thumbnails_dir.mkdir(exist_ok=True)

    # Generate unique filename
    file_extension = Path(upload_file.filename).suffix
    unique_filename = f"{uuid.uuid4()}{file_extension}"

    # Save original file
    file_path = upload_dir / unique_filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    # Create thumbnail
    try:
        thumbnail_filename = f"thumb_{unique_filename}"
        thumbnail_path = thumbnails_dir / thumbnail_filename

        img = Image.open(file_path)
        img.thumbnail((300, 300))
        img.save(thumbnail_path)

        return str(file_path), str(thumbnail_path)
    except Exception as e:
        print(f"Error creating thumbnail: {e}")
        return str(file_path), None


@router.post("/", response_model=PotholeReportResponse, status_code=status.HTTP_201_CREATED)
async def create_pothole_report(
    latitude: float = Form(...),
    longitude: float = Form(...),
    description: Optional[str] = Form(None),
    reporter_name: Optional[str] = Form(None),
    reporter_contact: Optional[str] = Form(None),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Create a new pothole report with image upload
    """
    # Validate image
    if not image.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an image"
        )

    # Save image and create thumbnail
    image_path, thumbnail_path = save_upload_file(image)

    # Create report data
    report_data = PotholeReportCreate(
        latitude=latitude,
        longitude=longitude,
        description=description,
        reporter_name=reporter_name,
        reporter_contact=reporter_contact
    )

    # Create report with ML detection
    report = PotholeService.create_report(db, report_data, image_path, thumbnail_path)

    return report


@router.get("/", response_model=List[PotholeReportResponse])
async def get_pothole_reports(
    skip: int = 0,
    limit: int = 100,
    status: Optional[ReportStatus] = None,
    severity: Optional[SeverityLevel] = None,
    db: Session = Depends(get_db)
):
    """
    Get all pothole reports with optional filtering
    """
    reports = PotholeService.get_all_reports(db, skip, limit, status, severity)
    return reports


@router.get("/stats", response_model=PotholeStats)
async def get_statistics(db: Session = Depends(get_db)):
    """
    Get aggregate statistics
    """
    return PotholeService.get_statistics(db)


@router.get("/{report_id}", response_model=PotholeReportResponse)
async def get_pothole_report(report_id: int, db: Session = Depends(get_db)):
    """
    Get a specific pothole report by ID
    """
    report = PotholeService.get_report(db, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    return report


@router.post("/nearby", response_model=List[PotholeReportResponse])
async def get_nearby_reports(
    search: LocationSearch,
    db: Session = Depends(get_db)
):
    """
    Get pothole reports near a location
    """
    reports = PotholeService.get_nearby_reports(
        db,
        search.latitude,
        search.longitude,
        search.radius_km
    )
    return reports


@router.patch("/{report_id}", response_model=PotholeReportResponse)
async def update_pothole_report(
    report_id: int,
    update_data: PotholeReportUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a pothole report (admin function)
    """
    report = PotholeService.update_report(db, report_id, update_data)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    return report


@router.delete("/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_pothole_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a pothole report
    """
    success = PotholeService.delete_report(db, report_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    return None
