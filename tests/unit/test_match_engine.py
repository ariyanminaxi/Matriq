import pytest
from src.matching.match_engine import run_matching


@pytest.fixture
def record():
    def _record(record_id: int) -> dict:
        return {
            'record_id': record_id,
            'description_normalized': "hex bolt m8 x 30 ss304",
            'component_type': "hex_bolt",
            'diameter_mm': 8.0,
            'length_mm': 30.0,
            'thread_pitch_mm': 1.25,
            'material': "stainless_steel",
            'grade': "SS304",
            'coating': "zinc",
            'standard': "ISO 4017"
        }
    return _record

class Test_run_matching:
    def test_identical(self, record):
        localA = record(101)
        localB = record(102)
        result = run_matching([localA, localB])
        assert result[0]['category'] == 'exact_duplicate'
        assert result[0]['exact_score'] == 100.0
        assert result[0]['fuzzy_score'] == 100.0

    def test_different_length(self, record):
        localA = record(101)
        localB = {**record(102), 'length_mm': 40.0, 'description_normalized': "hex bolt m8 x 40 ss304"}
        result = run_matching([localA, localB])
        assert result[0]['category'] == 'specification_conflict'
        assert result[0]['conflicting_fields'] == ['length_mm']
        
    def test_missing_grade(self, record):
        localA = record(101)
        localB = {**record(102), 'grade': None}
        result = run_matching([localA, localB])
        assert result[0]['category'] == 'insufficient_information'
        assert result[0]['missing_fields'] == ['grade']

    def test_potential_match(self, record):
        localA = record(101)
        localB = {**record(102), 'component_type': None, 'description_normalized': "hex bolt m8 x 30 ss 304"}
        result = run_matching([localA, localB])
        assert result[0]['category'] == 'potential_match'

    def test_blocked_pair(self, record):
        localA = record(101)
        localB = {**record(102), 'diameter_mm': 10.0, 'description_normalized': "hex bolt m10 x 30 ss304"}
        result = run_matching([localA, localB])
        assert result == []

    def test_same_text_different_diameter(self, record):
        localA = record(101)
        localB = {**record(102), 'diameter_mm': 10.0}
        result = run_matching([localA, localB])
        assert result[0]['category'] == 'specification_conflict'

    def test_output_contract(self, record):
        localA = record(101)
        localB = record(102)
        result = run_matching([localA, localB])
        match_set = set(['record_id_a', 'record_id_b', 'exact_score', 'fuzzy_score', 'semantic_score', 'category', 'reasons', 'conflicting_fields', 'missing_fields', 'review_status'])
        assert set(result[0].keys()) == match_set

    def test_empty_list(self):
        result = run_matching([])
        assert result == []
    