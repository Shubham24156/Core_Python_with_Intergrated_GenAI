# pytest discovers files named test_*.py and functions named test_*.
import pytest
from app import get_operation

def test_get_operation():
    assert get_operation('https://example.com') == 'GET https://example.com'

def test_empty_url_raises():
    with pytest.raises(ValueError):
        get_operation('')
