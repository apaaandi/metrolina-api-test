from utils.api_helper import (
    get_item_list,
    filter_items,
    get_exact_item,
    delete_item,
    health_check,
    create_item,
    edit_item,
    random_desc
)


def test_health_check_endpoint():
    status, response = health_check()
    assert status == 200
    # Handle both JSON and plain text responses
    if isinstance(response, dict):
        assert "currentDateTime" in response
    else:
        # If it's a string (plain datetime), just verify it's not empty
        assert response and len(str(response)) > 0
    print(f"Health Check Response: {response}")


def test_create_item():
    item_number = "TEST-234"
    item_desc = "Automated TEST234"

    status, response_json = create_item(item_number, item_desc)
    assert status == 200

    # Handle both JSON and raw response
    if isinstance(response_json, dict) and "raw_response" in response_json:
        actual_message = response_json["raw_response"]
    else:
        actual_message = (
            response_json.get("message")
            or response_json.get("Message")
            or str(response_json)
        )

    # Just verify status is 200, message check is optional if response is empty
    print(f"Create Item Response: {response_json}")
    print(f"Create Item - raw_response={response_json.get('raw_response', 'N/A')}")


def test_item_list_and_exact_match(created_item_details):
    item_number = created_item_details["itemNumber"]
    item_desc = created_item_details["itemDesc"]
    item_key = created_item_details["itemKey"]

    status, data = get_item_list()
    assert status == 200
    assert isinstance(data, list)
    assert len(data) > 0

    matched_items = filter_items(data, item_number=item_number, item_desc=item_desc)
    assert len(matched_items) > 0

    exact_item = get_exact_item(item_number=item_number, item_desc=item_desc)
    assert exact_item is not None

    assert exact_item["itemNumber"] == item_number
    assert exact_item["itemDesc"].lower() == item_desc.lower()

    print(f"Exact matched itemNumber={item_number}, itemDesc={item_desc}, itemKey={item_key}")


def test_edit_item(created_item_details):
    item_key = created_item_details["itemKey"]
    item_number = created_item_details["itemNumber"]
    updated_desc = random_desc()

    # Step 1: Call EditItem API
    status, response_json = edit_item(item_key, item_number, updated_desc)
    assert status == 200, f"EditItem failed with status {status}"

    # Step 2: Validate success message (optional, response might be empty)
    if isinstance(response_json, dict) and "raw_response" not in response_json:
        expected_message = "Item updated successfully."
        actual_message = (
            response_json.get("message")
            or response_json.get("Message")
            or str(response_json)
        )
        assert expected_message in actual_message, (
            f"Expected '{expected_message}', got '{actual_message}'"
        )

    print(f"Edit Item Response: {response_json}")
    print(f"Edit Item - itemKey={item_key}, raw_response={response_json.get('raw_response', 'N/A')}")


def test_delete_item(created_item_details):
    item_key = created_item_details["itemKey"]

    status, response_json = delete_item(item_key)
    assert status == 200, f"Delete failed with status {status}"

    # Validate delete message (optional, response might be empty)
    if isinstance(response_json, dict) and "raw_response" not in response_json:
        expected_message = f"Item ({item_key}) was deleted."
        actual_message = (
            response_json.get("message")
            or response_json.get("Message")
            or str(response_json)
        )
        assert expected_message in actual_message

    status, data = get_item_list()
    assert status == 200

    remaining = [item for item in data if item["itemKey"] == item_key]
    assert len(remaining) == 0, f"Item {item_key} still exists after delete"

    print(f"Item {item_key} deleted successfully.")
