import logging
from itertools import combinations

logger = logging.getLogger(__name__)

def get_signature(record: dict) -> tuple | None:
    if record.get('component_type') is None or record.get('diameter_mm') is None or record.get('length_mm') is None or record.get('material') is None or record.get('grade') is None:
        return None
    else:
        return (record.get('component_type'), record.get('diameter_mm'), record.get('length_mm'), record.get('material'), record.get('grade'))
    
def find_exact_matches(records: list[dict]) -> list[tuple]:
    result = []
    unique_pairs = combinations(records, 2)
    for recordA, recordB in unique_pairs:
        if (recordA.get("description_normalized") == recordB.get("description_normalized") and (recordA.get("description_normalized"))) or (get_signature(recordA) is not None and (get_signature(recordA) == get_signature(recordB))):
            result.append((recordA.get('record_id'), recordB.get('record_id')))
    logger.debug("No. of exact pairs: %d", len(result))
    return result