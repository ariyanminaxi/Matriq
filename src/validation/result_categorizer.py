import logging
from src.config import FUZZY_THRESHOLD

logger = logging.getLogger(__name__)
def categorize_match(conflict_result: dict, exact_score: float = 0.0, fuzzy_score: float = 0.0) -> str:
    conflict = len(conflict_result["conflicting_fields"]) > 0
    crit_field = ['diameter_mm', 'length_mm', 'material', 'grade']
    crit_miss = False
    for field in conflict_result["missing_fields"]:
        if field in crit_field:
            logger.warning("Critical Field missing: %s", field)
            crit_miss = True
    if conflict:
        result = 'specification_conflict'
    elif crit_miss:
        result = 'insufficient_information'
    elif not conflict_result["missing_fields"] or exact_score==100:
        result ='exact_duplicate'
    elif fuzzy_score >= FUZZY_THRESHOLD:
        result = 'potential_match'
    else:
        result = 'insufficient_information'
    return result