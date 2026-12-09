"""Règles métier pures, testables sans modèle d'IA."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Detection:
    class_name: str
    confidence: float
    bbox: tuple[float, float, float, float]

    @classmethod
    def from_dict(cls, data: dict) -> "Detection":
        bbox = tuple(float(value) for value in data["bbox"])
        if len(bbox) != 4:
            raise ValueError("bbox doit contenir quatre coordonnées")
        return cls(str(data["class_name"]), float(data["confidence"]), bbox)  # type: ignore[arg-type]


def evaluate_detections(
    detections: list[Detection],
    expected_classes: tuple[str, ...] = ("grain",),
    forbidden_classes: tuple[str, ...] = ("defect", "foreign_object"),
    confidence_threshold: float = 0.50,
) -> dict:
    reliable = [d for d in detections if d.confidence >= confidence_threshold]
    reasons: list[str] = []
    present = {d.class_name for d in reliable}

    for class_name in expected_classes:
        if class_name not in present:
            reasons.append(f"Classe attendue absente : {class_name}")
    for detection in reliable:
        if detection.class_name in forbidden_classes:
            reasons.append(f"Classe interdite détectée : {detection.class_name}")
    if detections and not reliable:
        reasons.append("Aucune détection au-dessus du seuil de confiance")

    return {
        "decision": "OK" if not reasons else "À VÉRIFIER",
        "detections_retenues": len(reliable),
        "raisons": reasons,
        "detections": [asdict(d) for d in reliable],
    }
