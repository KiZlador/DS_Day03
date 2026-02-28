#!/usr/bin/env python3
import pytest
from financial import get_data

def test_total_revenue():
    result = get_data('MSFT', 'Total Revenue')
    assert isinstance(result, tuple), "Return type is not a tuple"
    assert result[0] == 'Total Revenue', "First element is not 'Total Revenue'"
    assert len(result) > 1, "No revenue data found"

def test_invalid_field():
    with pytest.raises(Exception, match="not found"):
        get_data('MSFT', 'Invalid Field')

def test_status_code_error(monkeypatch):
    def mock_get(*args, **kwargs):
        class MockResponse:
            status_code = 404
            text = "Not Found"
        return MockResponse()

    monkeypatch.setattr("requests.get", mock_get)

    with pytest.raises(Exception, match="URL does not opened"):
        get_data('MSFT', 'Total Revenue')