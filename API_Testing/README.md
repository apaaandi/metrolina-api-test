# API Testing Project

This is an automated API testing suite for the Metrolina Greenhouses API. It provides comprehensive test coverage for item management operations including creating, reading, editing, and deleting items.

## Project Overview

The project uses **pytest** to test REST API endpoints with the following capabilities:
- Health check endpoint validation
- Item creation and validation
- Item list retrieval and filtering
- Item editing with dynamic descriptions
- Item deletion and verification

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Environment variables configured (API Key)

## Installation

### 1. Clone or navigate to the project directory
```bash
cd C:\Users\MVP\Downloads\API_Testing
```

### 2. Install required dependencies
```bash
pip install -r requirements.txt
```

Or manually install:
```bash
pip install pytest requests python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory:
```env
API_KEY=your_api_key_here
```

## Project Structure

```
API_Testing/
├── tests/
│   ├── conftest.py              # Pytest fixtures and setup
│   └── test_item_list.py        # Test cases for API operations
├── utils/
│   └── api_helper.py            # API helper functions and utilities
├── .env                         # Environment variables (not committed)
├── README.md                    # Project documentation
└── requirements.txt             # Python dependencies
```

## API Endpoints

### Base URL
`https://api.metrolinagreenhouses.com/Test/`

### Endpoints Tested

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/TestEndpoint` | GET | Health check endpoint |
| `/GetItemList` | GET | Retrieve all items |
| `/CreateItem` | POST | Create a new item |
| `/EditItem` | POST | Update an existing item |
| `/DeleteItem` | DELETE/POST | Delete an item |

## Running Tests

### Run All Tests
```bash
py -m pytest tests/ -v -s
```

### Run Specific Test
```bash
py -m pytest tests/test_item_list.py::test_delete_item -v -s
```

### Run with Coverage
```bash
py -m pytest tests/ --cov=utils --cov-report=html
```

### Flags Explanation
- `-v` : Verbose mode (shows detailed test names and results)
- `-s` : Disable output capture (shows print statements and logs)
- `--tb=short` : Shorter traceback format
- `-x` : Stop on first failure

## Test Cases

### 1. test_health_check_endpoint
- **Purpose**: Validates the health check endpoint is operational
- **Status Code Expected**: 200
- **Validates**: Current datetime response

### 2. test_create_item
- **Purpose**: Creates a new item with sample data
- **Item Number**: TEST-234
- **Item Description**: Automated TEST234
- **Status Code Expected**: 200
- **Output**: raw_response with confirmation message

### 3. test_item_list_and_exact_match
- **Purpose**: Retrieves item list and verifies exact match
- **Validates**: 
  - Item list retrieval (status 200)
  - Exact item match by itemNumber and itemDesc
  - itemKey is present and correct
- **Output**: itemKey of the created item

### 4. test_edit_item
- **Purpose**: Updates an existing item with a new description
- **Validates**:
  - Edit status is 200
  - Success message in response
  - itemKey is preserved
- **Output**: itemKey and raw_response with confirmation message

### 5. test_delete_item
- **Purpose**: Deletes an item and verifies it no longer exists
- **Validates**:
  - Delete status is 200
  - Item no longer appears in item list
  - Comparison using itemKey (not itemNumber)
- **Output**: Confirmation message with itemKey

## API Helper Functions

### `get_item_list()`
Retrieves all items from the API.
- **Returns**: `(status_code, response_json)`

### `create_item(item_number, item_desc)`
Creates a new item.
- **Parameters**: item_number (str), item_desc (str)
- **Returns**: `(status_code, response_json)`

### `delete_item(item_key)`
Deletes an item by its key.
- **Parameters**: item_key (int)
- **Returns**: `(status_code, response_json)`

### `edit_item(item_key, item_number, item_desc)`
Edits an existing item.
- **Parameters**: item_key (int), item_number (str), item_desc (str)
- **Returns**: `(status_code, response_json)`

### `filter_items(data, item_number, item_desc)`
Filters items by number and description.
- **Parameters**: data (list), item_number (str), item_desc (str)
- **Returns**: List of matching items

### `get_exact_item(item_number, item_desc)`
Gets a single exact match item.
- **Parameters**: item_number (str), item_desc (str)
- **Returns**: First matching item dict or None

## Test Execution Flow

The tests follow this sequence:

1. **Fixture Setup** (`conftest.py`):
   - Creates an item before tests run
   - Returns item details (itemNumber, itemDesc, itemKey)

2. **Health Check**: Validates API is accessible

3. **Create Item**: Creates a test item

4. **List & Match**: Retrieves item list and confirms item exists

5. **Edit Item**: Updates the item description

6. **Delete Item**: Removes the item and verifies deletion

## Key Points

- **Fixture Scope**: `session` - Creates item once for all tests
- **Field Names**: 
  - `itemKey`: Unique identifier for the item in the database
  - `itemNumber`: User-provided item number (e.g., "TEST-234")
  - `itemDesc`: Item description
- **Delete Verification**: Uses `itemKey` comparison to verify item was truly deleted

## Troubleshooting

### "Python was not found" error
Use the `py` launcher instead:
```bash
py -m pytest tests/ -v -s
```

### API Key issues
Ensure `.env` file exists in the project root with valid API_KEY:
```env
API_KEY=your_valid_api_key
```

### Connection errors
Verify the API base URL is accessible:
```bash
py -c "import requests; print(requests.get('https://api.metrolinagreenhouses.com/Test/TestEndpoint').status_code)"
```

## Sample Test Output

```
===== test session starts =====
platform win32 -- Python 3.11.5, pytest-9.0.3

tests/test_item_list.py::test_health_check_endpoint PASSED
tests/test_item_list.py::test_create_item PASSED
tests/test_item_list.py::test_item_list_and_exact_match PASSED
tests/test_item_list.py::test_edit_item PASSED
tests/test_item_list.py::test_delete_item PASSED

===== 5 passed in 10.07s =====
```

## Contributing

When adding new tests:
1. Follow the existing naming convention: `test_<functionality>`
2. Use the `created_item_details` fixture for accessing test item data
3. Add appropriate assertions and error messages
4. Include print statements for debugging
5. Document the test purpose and expected behavior

## License

This project is for internal testing purposes.

## Contact

For issues or questions about this API testing project, please contact the development team.
