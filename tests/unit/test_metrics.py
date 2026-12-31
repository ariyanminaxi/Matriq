import pytest
from src.evaluation.metrics import calculate_metrics

# predictions
ED = 'exact_duplicate'; PM = 'potential_match'; SC = 'specification_conflict'; II = 'insufficient_information'
# labels
D = 'duplicate'; C = 'conflict';  U = 'uncertain'
class Test_calculate_metrics: 
    def test_all_correct(self):
        result = calculate_metrics([ED, PM], [D, PM])
        assert list(result.values()) == [1.0, 1.0, 1.0, 0.0]

    def test_one_of_each(self):
        result = calculate_metrics([ED, PM, SC, II], [D, C, D, U])
        assert list(result.values()) == [0.5, 0.5, 0.5, 0.5]

    def test_uneven_mix(self):
        result = calculate_metrics([ED, ED, ED, SC], [D, D, C, C])
        assert list(result.values()) == [pytest.approx(2/3), 1.0, pytest.approx(0.8), 0.5]

    def test_all_false_positives(self):
        result = calculate_metrics([ED, PM], [C, U])
        assert list(result.values()) == [0.0, 0.0, 0.0, 1.0]

    def test__all_missed(self):
        result = calculate_metrics([SC, II], [D, D])
        assert list(result.values()) == [0.0, 0.0, 0.0, 0.0]

    def test_empty_lists(self):
        result = calculate_metrics([], [])
        assert list(result.values()) == [0.0, 0.0, 0.0, 0.0]

    def test_length_mismatch(self):
        with pytest.raises(ValueError): 
            result = calculate_metrics([ED], [])        