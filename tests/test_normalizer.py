import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normalizer import normalize_text

def test_normalize_empty_text():
    assert normalize_text("") == ""
    assert normalize_text(None) is None
    
def test_fallback_normalize():
    # In absence of API key, should strip whitespace
    assert normalize_text("  hello world  ") == "hello world"
