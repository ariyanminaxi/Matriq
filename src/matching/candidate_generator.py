import logging
from itertools import combinations

logger = logging.getLogger(__name__)

def generate_candidates(records: list[dict]) -> list[tuple]:
    pairs = combinations(records, 2)
    out = []
    for recA, recB in pairs:
        if (recA.get('component_type') is not None and recB.get('component_type') is not None) and recA.get('component_type') != recB.get('component_type'):
            continue
        if (recA.get('diameter_mm') is not None and recB.get('diameter_mm') is not None) and recA.get('diameter_mm') != recB.get('diameter_mm'):
            continue
        out.append((recA['record_id'], recB['record_id']))
    logger.debug("No. of candidate pairs: %d", len(out))
    return out 