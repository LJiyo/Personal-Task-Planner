import pytest
import planner.storage as storage
from planner.inbox import clean_text

# Check that an added idea appears in the list.
def test_item_in_list(tmp_path):
    path = tmp_path / "test.db"
    conn = storage.connect(path)
    storage.add_item(conn, "xyz", "2026-12-30") # Add an idea to the list

    assert storage.list_items(conn) == [(1, "xyz", "2026-12-30")]

# Failure test of wrong expected output
def test_wrong_text_output(tmp_path):
    path = tmp_path / "test.db"
    conn = storage.connect(path)
    storage.add_item(conn, "  abc  ", "1234-56-78") 

    assert storage.list_items(conn) == [(1, "abc", "1234-56-78")] # Fails if 'cleaned_text' is not used instead of 'text' in storage.py