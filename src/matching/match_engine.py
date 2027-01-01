import logging
from src.matching.exact_matcher import find_exact_matches
from src.matching.candidate_generator import generate_candidates
from src.matching.fuzzy_matcher import calculate_fuzzy_score
from src.validation.specification_rules import check_conflicts
from src.validation.result_categorizer import categorize_match

logger = logging.getLogger(__name__)
def run_matching(records: list[dict]) -> list[dict]:
    record_registry = {}
    for record in records:
        record_registry[record['record_id']] = record
    exact_pairs = set(find_exact_matches(records))
    candidate_pairs = set(generate_candidates(records))
    all_pairs = exact_pairs | candidate_pairs
    logger.debug("No. of pairs: %d", len(all_pairs))
    result = []
    for id_a, id_b in sorted(all_pairs):
        pair = (id_a, id_b)
        record_a = record_registry[id_a]
        record_b = record_registry[id_b]
        check = check_conflicts(record_a, record_b)
        if pair in exact_pairs:
            exact_score = 100.0
        else:
            exact_score = 0.0
        fuzzy_score = calculate_fuzzy_score(record_a.get('description_normalized'), record_b.get('description_normalized'))
        match = categorize_match(check, exact_score, fuzzy_score)
        result.append({
            'record_id_a': id_a,
            'record_id_b': id_b,
            'category': match,
            'reasons': check['reasons'],
            'conflicting_fields': check['conflicting_fields'],
            'missing_fields': check['missing_fields'],
            'exact_score': exact_score,
            'fuzzy_score': fuzzy_score,
            'semantic_score': None,
            'review_status': "pending"
        })
    return result
