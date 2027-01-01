import pytest, sqlite3
import planner.storage as storage

# Check that an added idea appears in the list.
def test_item_in_list(tmp_path):
    path = tmp_path / "test.db" # PyTest autofills tmp_path for testing
    conn = storage.connect(path)
    storage.add_item(conn, "xyz", "2026-12-30") # Add an idea to the list

    assert storage.list_items(conn) == [(1, "xyz", "2026-12-30")]
    conn.close() # Close the file

# Failure test of wrong expected output
def test_wrong_text_output(tmp_path):
    path = tmp_path / "test.db"
    conn = storage.connect(path)
    storage.add_item(conn, "  abc  ", "1234-56-78") 

    assert storage.list_items(conn) == [(1, "abc", "1234-56-78")] # Fails if 'cleaned_text' is not used instead of 'text' in storage.py
    conn.close() # Close the file

# Empty text raises a ValueError and nothing is saved in the list.
def test_empty_text(tmp_path):
    path = tmp_path / "test.db"
    conn = storage.connect(path)
    with pytest.raises(ValueError):
        storage.add_item(conn, "", "2026-12-31")

    # Check that nothing was saved in the list
    assert storage.list_items(conn) == []
    conn.close()

# Ideas are still there after closing and reopening i.e. data persistence
def test_saved_ideas(tmp_path):
    path = tmp_path / "test.db"
    conn = storage.connect(path)
    # Add an idea
    storage.add_item(conn, "Cook some dinner", "2026-12-31")
    
    # Close the inbox
    conn.close()
    
    # Reconnect and check that it's still there, tests passes if it is.
    conn = storage.connect(path)
    assert storage.list_items(conn) == [(1,"Cook some dinner","2026-12-31")]
    
    conn.close() # Close the file and complete the test