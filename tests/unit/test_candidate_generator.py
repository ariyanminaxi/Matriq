import pytest 
from src.matching.candidate_generator import generate_candidates

@pytest.fixture
def record():
    def _record(record_id: int) -> dict:
        return {
            'record_id': record_id,
            'component_type': "hex_bolt",
            'diameter_mm': 8.0,
            'length_mm': 30.0
        }
    return _record
class Test_generate_candidates:
    def test_matching_records(self, record):
        local_a = record(101)
        local_b = record(102)
        result = generate_candidates([local_a, local_b])
        assert result == [(101, 102)]
    
    def test_different_diameter(self, record):
        local_a = record(101)
        local_b = {**record(102), 'diameter_mm': 10.0}
        result = generate_candidates([local_a, local_b])
        assert result == []

    def test_different_component_type(self, record):
        local_a = record(101)
        local_b = {**record(102), 'component_type': "hex_nut"}
        result = generate_candidates([local_a, local_b])
        assert result == []

    def test_missing_diameter(self, record):
        local_a = record(101)
        local_b = {**record(102), 'diameter_mm': None}
        result = generate_candidates([local_a, local_b])
        assert result == [(101, 102)]

    def test_different_length(self, record):
        local_a = record(101)
        local_b = {**record(102), 'length_mm': 40.0}
        result = generate_candidates([local_a, local_b])
        assert result == [(101, 102)]

    def test_one_record(self, record):
        local_a = record(101)
        result = generate_candidates([local_a])
        assert result == []

    def test_empty_list(self):
        result = generate_candidates([])
        assert result == []
    
    def test_two_similar_one_unique(self, record):
        local_a = record(101)
        local_b = record(102)
        local_c = {**record(103), 'diameter_mm': 10.0}
        result = generate_candidates([local_a, local_b, local_c])
        assert result == [(101, 102)]