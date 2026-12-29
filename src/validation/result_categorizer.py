import logging


logger = logging.getLogger(__name__)
def categorize_match(conflict_result: dict) -> str:
    conflict = True if len(conflict_result["conflicting_fields"]) > 0 else False
    crit_field = ['diameter_mm', 'length_mm', 'material', 'grade']
    crit_miss = False
    for field in conflict_result["missing_fields"]:
        if field in crit_field:
            logger.warning("Critical Field missing: %s", field)
            crit_miss = True
    result = ''
    if conflict:
        result = 'specification_conflict'
    elif crit_miss:
        result = 'insufficient_information'
    elif not conflict_result["missing_fields"]:
        result ='exact_duplicate'
    else:
        result = 'potential_match'
    return result