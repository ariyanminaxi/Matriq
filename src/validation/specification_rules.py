import logging
from typing import TypedDict

logger = logging.getLogger(__name__)

class Record(TypedDict):
    component_type: str | None
    diameter_mm: float | None
    length_mm: float | None
    thread_pitch_mm: float | None
    material: str | None
    grade : str | None
    coating: str | None
    standard: str | None

def check_conflicts(record_a:dict, record_b:dict) -> dict:
    conflicting_fields = []
    missing_fields = []
    reasons = []
    for field in Record.__annotations__.keys():
        if record_a.get(field) is None or record_b.get(field) is None:
            missing_fields.append(field)
            reasons.append(f"Missing field: {field}")
        elif record_a[field] != record_b[field]:
            conflicting_fields.append(field)
            reasons.append({"record_a":record_a[field], "record_b": record_b[field]})
        else:
            reasons.append(f"Matches")
    logger.debug("conflicts=%s missing=%s reasons=%d", conflicting_fields, missing_fields, len(reasons))
    return {
        "conflicting_fields": conflicting_fields,
        "missing_fields": missing_fields,
        "reasons": reasons
        }