import pytest
from planner.inbox import format_item, clean_text

def test_format_item_shows_number_and_text():
    assert format_item(3, "buy milk") == "3. buy milk"

def test_passing_text():
    assert clean_text("  buy milk  ") == "buy milk"

def test_empty_text1():
    with pytest.raises(ValueError): # Test that an error occurs with a blank text
        clean_text("")

def test_empty_text2():
    with pytest.raises(ValueError): # Test that an error occurs with a blank text
        clean_text("   ")
