"""Point d'entrée du démonstrateur de contrôle qualité."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from config import QualityConfig
from detector import detect_with_yolov8
from quality_rules import Detection, evaluate_detections


def main() -> None:
    parser = argparse.ArgumentParser(description="Contrôle qualité visuel YOLOv8")
    parser.add_argument("--demo", action="store_true", help="Utiliser les détections fictives")
    parser.add_argument("--image", type=Path, help="Image à analyser avec YOLOv8")
    parser.add_argument("--model", default="yolov8n.pt", help="Chemin des poids YOLOv8")
    parser.add_argument("--confidence", type=float, default=0.50)
    args = parser.parse_args()

    config = QualityConfig(model_path=args.model, confidence_threshold=args.confidence)
    if args.demo:
        sample = Path(__file__).resolve().parents[1] / "data" / "sample_detections.json"
        detections = [Detection.from_dict(item) for item in json.loads(sample.read_text(encoding="utf-8"))]
    elif args.image:
        detections = detect_with_yolov8(args.image, config.model_path, config.confidence_threshold)
    else:
        parser.error("Choisissez --demo ou --image CHEMIN")

    report = evaluate_detections(
        detections,
        expected_classes=config.expected_classes,
        forbidden_classes=config.forbidden_classes,
        confidence_threshold=config.confidence_threshold,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
