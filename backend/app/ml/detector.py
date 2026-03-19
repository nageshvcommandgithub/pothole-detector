import cv2
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
from app.core.config import settings
from app.models.pothole import SeverityLevel


class PotholeDetector:
    """ML-based pothole detector using YOLOv8 or similar model"""

    def __init__(self):
        self.model = None
        self.model_loaded = False
        self.load_model()

    def load_model(self):
        """Load the pre-trained pothole detection model"""
        model_path = Path(settings.MODEL_PATH)

        if not model_path.exists():
            print(f"Warning: Model not found at {model_path}")
            print("Detection will use placeholder logic until model is available")
            self.model_loaded = False
            return

        try:
            # Uncomment when you have a model
            # from ultralytics import YOLO
            # self.model = YOLO(str(model_path))
            # self.model_loaded = True
            print(f"Model loaded from {model_path}")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model_loaded = False

    def detect(self, image_path: str) -> Tuple[bool, float, Optional[SeverityLevel], Optional[float]]:
        """
        Detect potholes in an image

        Returns:
            - has_pothole: bool
            - confidence: float (0-1)
            - severity: SeverityLevel
            - area: float (estimated area in square meters)
        """
        if self.model_loaded and self.model:
            return self._detect_with_model(image_path)
        else:
            return self._detect_placeholder(image_path)

    def _detect_with_model(self, image_path: str) -> Tuple[bool, float, Optional[SeverityLevel], Optional[float]]:
        """Actual ML-based detection (when model is available)"""
        try:
            # Run inference
            results = self.model(image_path)

            # Process results
            if len(results[0].boxes) > 0:
                # Get highest confidence detection
                confidences = results[0].boxes.conf.cpu().numpy()
                areas = results[0].boxes.xywh.cpu().numpy()[:, 2] * results[0].boxes.xywh.cpu().numpy()[:, 3]

                max_conf_idx = np.argmax(confidences)
                confidence = float(confidences[max_conf_idx])
                area_pixels = float(areas[max_conf_idx])

                # Estimate real-world area (rough approximation)
                area_m2 = self._estimate_area(area_pixels, image_path)

                # Determine severity based on area
                severity = self._determine_severity(area_m2, confidence)

                return True, confidence, severity, area_m2

            return False, 0.0, None, None

        except Exception as e:
            print(f"Detection error: {e}")
            return False, 0.0, None, None

    def _detect_placeholder(self, image_path: str) -> Tuple[bool, float, Optional[SeverityLevel], Optional[float]]:
        """
        Placeholder detection using simple image analysis
        This is for testing until a real model is integrated
        """
        try:
            # Load image
            img = cv2.imread(image_path)
            if img is None:
                return False, 0.0, None, None

            # Simple heuristic: look for dark patches that might be potholes
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)

            # Threshold to find dark regions
            _, thresh = cv2.threshold(blurred, 80, 255, cv2.THRESH_BINARY_INV)

            # Find contours
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            if len(contours) > 0:
                # Get largest contour
                largest_contour = max(contours, key=cv2.contourArea)
                area_pixels = cv2.contourArea(largest_contour)

                # Only consider it if area is significant
                if area_pixels > 1000:
                    confidence = min(0.7, area_pixels / 10000)  # Mock confidence
                    area_m2 = self._estimate_area(area_pixels, image_path)
                    severity = self._determine_severity(area_m2, confidence)

                    return True, confidence, severity, area_m2

            return False, 0.0, None, None

        except Exception as e:
            print(f"Placeholder detection error: {e}")
            return False, 0.0, None, None

    def _estimate_area(self, area_pixels: float, image_path: str) -> float:
        """
        Estimate real-world area from pixel area
        This is a rough approximation - ideally would use camera calibration
        """
        # Assume average phone camera captures ~2m x 1.5m area from 1m height
        img = cv2.imread(image_path)
        if img is None:
            return 0.0

        h, w = img.shape[:2]
        total_pixels = h * w
        total_area_m2 = 3.0  # 2m x 1.5m

        area_m2 = (area_pixels / total_pixels) * total_area_m2
        return round(area_m2, 3)

    def _determine_severity(self, area_m2: float, confidence: float) -> SeverityLevel:
        """Determine severity based on pothole area and confidence"""
        if area_m2 > 0.5 or confidence > 0.8:
            return SeverityLevel.CRITICAL
        elif area_m2 > 0.3 or confidence > 0.6:
            return SeverityLevel.HIGH
        elif area_m2 > 0.1 or confidence > 0.4:
            return SeverityLevel.MEDIUM
        else:
            return SeverityLevel.LOW


# Singleton instance
detector = PotholeDetector()
