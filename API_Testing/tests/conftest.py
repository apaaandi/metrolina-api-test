import pytest
from utils.api_helper import create_item, get_exact_item


@pytest.fixture(scope="session")
def created_item_details():
    """
    Create an item before tests and return its details.
    """
    item_number = "TEST-234"
    item_desc = "Automated TEST234"

    # Create item
    status, response_json = create_item(item_number, item_desc)
    assert status == 200, f"CreateItem failed with status {status}"

    # Get itemKey
    exact_item = get_exact_item(item_number=item_number, item_desc=item_desc)
    assert exact_item is not None, "Created item not found in list"

    return {
        "itemNumber": item_number,
        "itemDesc": item_desc,
        "itemKey": exact_item["itemKey"]
    }
