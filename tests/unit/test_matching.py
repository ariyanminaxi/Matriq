import pytest
from src.matching.exact_matcher import find_exact_matches


@pytest.fixture 
def record():
    def _record(num: int) -> dict:
        return {
            'record_id': num,
            'description_normalized': "hex bolt m8 x 30 ss304",
            'component_type': "hex_bolt",
            'diameter_mm': 8.0,
            'length_mm': 30.0,
            'material': "stainless_steel",
            'grade': "SS304"
        }
    return _record

class Test_find_exact_matches:
    def test_identical_records(self, record):
        local_a = record(101)
        local_b = record(102)
        result =  find_exact_matches([local_a, local_b])
        assert result == [(101,102)]
    
    def test_same_description_missing_grade(self, record):
        local_a = {**record(101), 'grade': None}
        local_b = {**record(102), 'grade': None}
        result = find_exact_matches([local_a, local_b])
        assert result == [(101,102)]
    
    def test_same_signature(self, record):
        local_a = record(101)
        local_b = {**record(102), 'description_normalized': "hexagon bolt m8 30mm ss304"}
        result = find_exact_matches([local_a, local_b])
        assert result == [(101, 102)]
    
    def test_different_length(self, record):
        local_a = record(101)
        local_b = {**record(102), 'description_normalized': "hex bolt m8 x 40 ss304", 'length_mm': 40.0}
        result = find_exact_matches([local_a, local_b])
        assert result == []
    
    def test_missing_everything(self, record):
        local_a = {**record(101), 'grade': None, 'description_normalized': None}
        local_b = {**record(102), 'grade': None, 'description_normalized': None}
        result = find_exact_matches([local_a, local_b])
        assert result == []

    def test_empty_description(self, record):
        local_a = {**record(101), 'grade': None, 'description_normalized': ""}
        local_b = {**record(102), 'grade': None, 'description_normalized': ""}
        result = find_exact_matches([local_a, local_b])
        assert result == []