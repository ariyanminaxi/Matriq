import pytest
from src.matching.fuzzy_matcher import calculate_fuzzy_score


class Test_calculate_fuzzy_score:
    def test_identical_strings(self):
        a = "hex bolt m8 x 30 ss304"
        b = "hex bolt m8 x 30 ss304"
        score = calculate_fuzzy_score(a, b)
        assert score == 100.0
    
    def test_same_words_different_order(self):
        a = "hex bolt m8 x 30 ss304"
        b = "30 ss304 x hex bolt m8"
        score = calculate_fuzzy_score(a, b)
        assert score == 100.0
    
    def test_one_side_is_empty(self):
        a = "hex bolt m8 x 30 ss304"
        b = None
        score = calculate_fuzzy_score(a, b)
        assert score == 0.0
    
    def test_both_side_is_empty(self):
        a = ""
        b = ""
        score = calculate_fuzzy_score(a, b)
        assert score == 0.0
    
    def test_almost_identical(self):
        a = "hex bolt m8 x 30 ss304"
        b = "hex bolt m8 x 40 ss304"
        score = calculate_fuzzy_score(a, b)
        assert score > 50.0 and score < 100.0