
import pytest
import json

from readers import JSONReader

@pytest.fixture
def test_data():
    return {
        "name": "Dillon",
        "age": 19,
        "active": True
    }

@pytest.fixture
def json_file(tmp_path, test_data):
    filename = tmp_path / "test_data.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(test_data, file)

    return filename

@pytest.fixture
def reader(json_file):
    return JSONReader(json_file)

def test_read(reader, test_data):
    assert reader.read() == test_data

def test_read_returns_dictionary(reader):
    assert isinstance(reader.read(), dict)

def test_filename(reader, json_file):
    assert reader.filename == json_file