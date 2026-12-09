"""Adaptateur optionnel vers Ultralytics YOLOv8."""

from __future__ import annotations

from pathlib import Path

from quality_rules import Detection


def detect_with_yolov8(image_path: Path, model_path: str, confidence: float) -> list[Detection]:
    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise RuntimeError(
            "Ultralytics n'est pas installé. Installez requirements-optional.txt "
            "ou utilisez l'option --demo."
        ) from exc

    model = YOLO(model_path)
    results = model.predict(source=str(image_path), conf=confidence, verbose=False)
    detections: list[Detection] = []
    for result in results:
        names = result.names
        for box in result.boxes:
            class_id = int(box.cls[0])
            detections.append(
                Detection(
                    class_name=str(names[class_id]),
                    confidence=float(box.conf[0]),
                    bbox=tuple(float(v) for v in box.xyxy[0].tolist()),  # type: ignore[arg-type]
                )
            )
    return detections
