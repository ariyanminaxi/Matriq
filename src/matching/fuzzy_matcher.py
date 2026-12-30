import logging
from rapidfuzz import fuzz

logger = logging.getLogger(__name__)

def calculate_fuzzy_score(a: str | None , b: str | None) -> float:
    if not a or not b:
        return 0.0
    score  = fuzz.token_sort_ratio(a,b)
    print(score)
    logger.debug("Fuzzy matching score: %.2f", score)
    return score  