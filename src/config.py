from dataclasses import dataclass, field


@dataclass(frozen=True)
class QualityConfig:
    model_path: str = "yolov8n.pt"
    confidence_threshold: float = 0.50
    expected_classes: tuple[str, ...] = ("grain",)
    forbidden_classes: tuple[str, ...] = ("defect", "foreign_object")
