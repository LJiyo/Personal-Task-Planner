from planner.inbox import format_item

def test_format_item_shows_number_and_text():
    assert format_item(3, "buy milk") == "3. buy milk"
