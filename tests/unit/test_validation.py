from src.validation.specification_rules import check_conflicts, Record


record_a : Record = {
    'component_type' : 'hex_bolt',
    'diameter_mm' : 8.0,
    'length_mm' : 30.0,
    'thread_pitch_mm' : 1.25,
    'material' : 'stainless_steel',
    'grade' : 'SS304',
    'coating' : 'zinc',
    'standard' : 'ISO 4017'
}

def test_all_fields_filled():
    record_b : Record = {
        'component_type' : 'hex_bolt',
        'diameter_mm' : 8.0,
        'length_mm' : 30.0,
        'thread_pitch_mm' : 1.25,
        'material' : 'stainless_steel',
        'grade' : 'SS304',
        'coating' : 'zinc',
        'standard' : 'ISO 4017'
    }
    result = check_conflicts(record_a, record_b)
    assert len(result["conflicting_fields"]) == 0
    assert len(result["missing_fields"]) == 0
    assert len(result["reasons"]) == 8