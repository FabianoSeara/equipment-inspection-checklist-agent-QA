import datetime

import pytest

import database
from operations import (
    generate_hash,
    get_current_time,
    list_inspections,
    register_inspection,
)


# Fixture to set up the database tables before running the tests
@pytest.fixture(autouse=True)
def setup_database():
    database.create_inspections_table()
    database.create_inspection_items_table()
    database.create_inspectors_table()
    yield
    # Clean up could happen here if needed


def test_generate_hash_returns_64_char_string():
    result = generate_hash("12345")
    assert len(result) == 64
    assert isinstance(result, str)


def test_get_current_time_returns_correct_format():
    date_str = get_current_time()
    # Verifica se a data pode ser lida no formato esperado
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M")
    except ValueError:
        pytest.fail(f"Data em formato inválido: {date_str}")


def test_register_and_list_inspection():
    # Arrange
    test_checklist = [{"item_name": "Tires", "status": "OK", "observation": ""}]

    # Act
    inspection_id = register_inspection(
        "Forklift", "FL-01", "John Doe", "Approved", test_checklist
    )
    results = list_inspections(equipment_number="FL-01")

    # Assert
    assert inspection_id is not None
    assert len(results) >= 1
    assert results[0]["machine_type"] == "Forklift"
    assert results[0]["equipment_number"] == "FL-01"
