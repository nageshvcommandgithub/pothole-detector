from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from geoalchemy2.functions import ST_DWithin, ST_MakePoint
from typing import List, Optional
from datetime import datetime
from app.models.pothole import PotholeReport, ReportStatus, SeverityLevel
from app.schemas.pothole import PotholeReportCreate, PotholeReportUpdate, PotholeStats
from app.ml.detector import detector


class PotholeService:
    @staticmethod
    def create_report(
        db: Session,
        report_data: PotholeReportCreate,
        image_path: str,
        thumbnail_path: Optional[str] = None
    ) -> PotholeReport:
        """Create a new pothole report with ML detection"""

        # Run ML detection on the image
        has_pothole, confidence, severity, area = detector.detect(image_path)

        # Create the report
        report = PotholeReport(
            latitude=report_data.latitude,
            longitude=report_data.longitude,
            location=f"SRID=4326;POINT({report_data.longitude} {report_data.latitude})",
            image_path=image_path,
            thumbnail_path=thumbnail_path,
            description=report_data.description,
            reporter_name=report_data.reporter_name,
            reporter_contact=report_data.reporter_contact,
            severity=severity or SeverityLevel.MEDIUM,
            confidence_score=confidence if has_pothole else None,
            pothole_area=area if has_pothole else None,
            status=ReportStatus.PENDING
        )

        db.add(report)
        db.commit()
        db.refresh(report)

        return report

    @staticmethod
    def get_report(db: Session, report_id: int) -> Optional[PotholeReport]:
        """Get a report by ID"""
        return db.query(PotholeReport).filter(PotholeReport.id == report_id).first()

    @staticmethod
    def get_all_reports(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        status: Optional[ReportStatus] = None,
        severity: Optional[SeverityLevel] = None
    ) -> List[PotholeReport]:
        """Get all reports with optional filtering"""
        query = db.query(PotholeReport)

        if status:
            query = query.filter(PotholeReport.status == status)
        if severity:
            query = query.filter(PotholeReport.severity == severity)

        return query.order_by(PotholeReport.created_at.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def get_nearby_reports(
        db: Session,
        latitude: float,
        longitude: float,
        radius_km: float = 5.0
    ) -> List[PotholeReport]:
        """Get reports within a radius of a location"""
        # Convert km to meters
        radius_m = radius_km * 1000

        # Create point for the search location
        point = ST_MakePoint(longitude, latitude)

        # Query reports within radius
        reports = db.query(PotholeReport).filter(
            ST_DWithin(
                PotholeReport.location,
                point,
                radius_m
            )
        ).order_by(PotholeReport.created_at.desc()).all()

        return reports

    @staticmethod
    def update_report(
        db: Session,
        report_id: int,
        update_data: PotholeReportUpdate
    ) -> Optional[PotholeReport]:
        """Update a report (typically by admin)"""
        report = db.query(PotholeReport).filter(PotholeReport.id == report_id).first()

        if not report:
            return None

        # Update fields
        if update_data.severity is not None:
            report.severity = update_data.severity
        if update_data.status is not None:
            report.status = update_data.status

            # Update timestamp based on status
            if update_data.status == ReportStatus.REVIEWED:
                report.reviewed_at = datetime.utcnow()
            elif update_data.status == ReportStatus.FIXED:
                report.fixed_at = datetime.utcnow()

        if update_data.admin_notes is not None:
            report.admin_notes = update_data.admin_notes
        if update_data.assigned_to is not None:
            report.assigned_to = update_data.assigned_to

        db.commit()
        db.refresh(report)

        return report

    @staticmethod
    def delete_report(db: Session, report_id: int) -> bool:
        """Delete a report"""
        report = db.query(PotholeReport).filter(PotholeReport.id == report_id).first()

        if not report:
            return False

        db.delete(report)
        db.commit()
        return True

    @staticmethod
    def get_statistics(db: Session) -> PotholeStats:
        """Get aggregate statistics"""
        total = db.query(func.count(PotholeReport.id)).scalar()
        pending = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.status == ReportStatus.PENDING
        ).scalar()
        in_progress = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.status == ReportStatus.IN_PROGRESS
        ).scalar()
        fixed = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.status == ReportStatus.FIXED
        ).scalar()
        rejected = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.status == ReportStatus.REJECTED
        ).scalar()
        critical = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.severity == SeverityLevel.CRITICAL
        ).scalar()
        high = db.query(func.count(PotholeReport.id)).filter(
            PotholeReport.severity == SeverityLevel.HIGH
        ).scalar()

        return PotholeStats(
            total_reports=total,
            pending_reports=pending,
            in_progress_reports=in_progress,
            fixed_reports=fixed,
            rejected_reports=rejected,
            critical_reports=critical,
            high_severity_reports=high
        )
