# Healthcare Inventory Tracker — Code Components

| Component | Type | What it does |
|---|---|---|
| `HealthcareSupply` | Class | Blueprint for creating individual healthcare supply objects. |
| `__init__()` | Method (Constructor) | Initializes each supply object's attributes, like name, category, and quantity. |
| `is_low_stock()` | Method | Checks whether a supply's quantity is below its low-stock threshold. |
| `read_batch_file()` | Function | Reads transaction data from the file. |
| `validate_line()` | Function | Checks whether a transaction is valid before processing it. |
| `process_transactions()` | Function | Loops through transactions, updates inventory objects, and records errors. |
| `find_item()` | Function | Searches the inventory for a specific supply using a linear search. |
| `print_summary()` | Function | Displays the inventory and identifies low-stock supplies. |
| `summarize_errors()` | Function | Uses `Counter` to count and display how often each error occurs. |
| `export_to_json()` | Function | Saves the inventory data into a JSON file. |
| `Counter` | Built-in library class | Automatically counts occurrences of different error types. |

## Key Differences

**Class:** A blueprint that defines the attributes and behaviors of an object.

**Object:** An individual instance created from a class. For example, `gloves` could be an object created from `HealthcareSupply`.

**Method:** A function defined inside a class that describes behavior associated with its objects.

**Function:** A reusable block of code that performs a specific task. Standalone functions are defined outside a class.

**Module:** A Python file or library containing reusable code. For example, `json` and `collections`.

## How Everything Connects

1. `read_batch_file()` retrieves the transactions.
2. `validate_line()` checks the data for errors.
3. `process_transactions()` updates the inventory using `HealthcareSupply` objects.
4. `find_item()` locates specific supplies.
5. `print_summary()` displays inventory levels.
6. `summarize_errors()` uses `Counter` to analyze errors.
7. `export_to_json()` saves the inventory results.

**Key takeaway:** Classes organize related data and behavior, objects represent individual supplies, and functions handle the different steps of processing and analyzing the inventory.