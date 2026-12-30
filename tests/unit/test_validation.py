import pytest
from src.validation.specification_rules import check_conflicts, Record
from src.validation.result_categorizer import categorize_match

@pytest.fixture
def record_a():
    record : Record = {
    'component_type' : 'hex_bolt',
    'diameter_mm' : 8.0,
    'length_mm' : 30.0,
    'thread_pitch_mm' : 1.25,
    'material' : 'stainless_steel',
    'grade' : 'SS304',
    'coating' : 'zinc',
    'standard' : 'ISO 4017'
}
    return record

class Test_specification_rules:
    def test_all_fields_filled(self,record_a):
        local_b = record_a
        result = check_conflicts(record_a, local_b)
        assert len(result["conflicting_fields"]) == 0
        assert len(result["missing_fields"]) == 0
        assert len(result["reasons"]) == 8

    def test_different_length_mm(self,record_a):
        local_b = {**record_a, "length_mm": 40.0}
        result = check_conflicts(record_a, local_b)
        assert len(result["conflicting_fields"]) == 1
        assert result["conflicting_fields"][0] == "length_mm"
        assert len(result["reasons"]) == 8

    def test_different_grade(self, record_a):
        local_b = {**record_a, "grade": "SS316"}
        result = check_conflicts(record_a, local_b)
        assert len(result["conflicting_fields"]) == 1
        assert result["conflicting_fields"][0] == "grade"
        assert len(result["reasons"]) == 8

    def test_missing_field_in_one(self, record_a):
        local_b = {**record_a, "coating": None}
        result = check_conflicts(record_a, local_b)
        assert len(result.get("missing_fields")) == 1
        assert result.get("missing_fields")[0] == "coating"
        assert len(result["conflicting_fields"]) == 0
        assert len(result["reasons"]) == 8

    def test_missing_field_in_both(self, record_a):
        local_b = {**record_a, "coating": None}
        local_a = {**record_a, "coating": None}
        result = check_conflicts(local_a, local_b)
        assert len(result.get("missing_fields")) == 1
        assert result.get("missing_fields")[0] == "coating"
        assert len(result["conflicting_fields"]) == 0
        assert len(result["reasons"]) == 8

class Test_result_categorizer:
    def test_different_length_mm(self, record_a):
        local_b = {**record_a, "length_mm": 40.0}
        result = check_conflicts(record_a, local_b)
        fre = categorize_match(result)
        assert fre == 'specification_conflict'
        
    def test_different_length_mm_and_grade_missing(self, record_a):
        local_b = {**record_a, "length_mm": 40.0, "grade": None}
        result = check_conflicts(record_a, local_b)
        fre = categorize_match(result)
        assert fre == 'specification_conflict'

    def test_grade_missing(self, record_a):
        local_b = {**record_a, "grade": None}
        result = check_conflicts(record_a, local_b)
        fre = categorize_match(result)
        assert fre == 'insufficient_information'

    def test_coating_missing(self, record_a):
        local_b = {**record_a, "coating": None}
        result = check_conflicts(record_a, local_b)
        fre = categorize_match(result, 0.0, 90.0)
        assert fre == 'potential_match'

    def test_all_fields_match(self, record_a):
        local_b = {**record_a}
        result = check_conflicts(record_a, local_b)
        fre = categorize_match(result)
        assert fre == 'exact_duplicate'

