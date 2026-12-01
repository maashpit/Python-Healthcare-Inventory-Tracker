# Transaction Processing — Healthcare Inventory Tracker

## 1. Purpose

`process_transactions()` takes the 430 lines from my healthcare dataset and processes each transaction.

It uses `validate_line()` to check the data before making changes to inventory.

The goal is to update inventory accurately while identifying and reporting incorrect transactions.

## 2. How My Code Works

### find_item() — Function

- Uses a linear search to find a healthcare supply.
- Loops through the existing `HealthcareSupply` objects.
- Returns the matching object or `None` if the item isn't found.
- Uses `.lower()` to make name comparisons case-insensitive.

### process_transactions() — Function

- Creates `items = []` to store inventory objects.
- Creates `issues = []` to store error reasons.
- Uses `enumerate()` to track transaction line numbers.
- Calls `validate_line()` to check each transaction.
- Uses `continue` to skip invalid transactions.

### Processing Commands

**ADD**
- Creates a new `HealthcareSupply` object if the item doesn't exist.
- Increases the quantity if the item already exists.
- Rejects conflicting categories.

**REMOVE**
- Finds the existing supply.
- Checks whether enough inventory is available.
- Subtracts the requested quantity if valid.
- Rejects removals that exceed available stock.

**SEARCH**
- Looks up an existing supply.
- Prints its current quantity.
- Does not change inventory.

## 3. Connecting to Counter

`process_transactions()` collects error reasons in the `issues` list.

```python
issues.append(error)
```

The function returns:

```python
return items, issues
```

Then `summarize_errors()` uses `Counter` to count how frequently each error appears.

This separates processing transactions from analyzing errors.

## 4. My Actual Findings

After running the complete healthcare dataset:

- Total transactions: 430
- Unique supplies: 26
- Skipped transactions: 23
- Different reported error categories: 8

### Error Breakdown

| Error | Count |
|---|---:|
| Not enough stock | 12 |
| Blank line | 2 |
| Invalid quantity | 2 |
| Item not found | 2 |
| Incorrect number of fields | 2 |
| Missing quantity | 1 |
| Invalid command | 1 |
| Missing item name | 1 |
| **Total** | **23** |

These results come from my first complete transaction-processing run. I still need to verify the final inventory counts.

## 5. Connection to My QAR

My QAR examines how rejecting incorrect transactions protects inventory data while potentially overlooking real supply usage.

The most important finding was 12 transactions attempting to remove more supplies than were recorded as available.

My program rejected these transactions instead of allowing negative inventory quantities.

However, rejecting them doesn't prove the physical inventory is correct. These discrepancies would need to be investigated by Priya.

## 6. Next Steps

- Implement `print_summary()` to display supplies and low-stock items.
- Implement `export_to_json()` to save inventory results.
- Verify final quantities and review the output.
- Document the final findings in `REFLECTION.md`.

## Key Takeaway

My program now separates three responsibilities:

- **Validation:** Determine whether a transaction contains usable data.
- **Processing:** Apply valid transactions according to inventory rules.
- **Error reporting:** Identify patterns in rejected transactions.

This design makes the inventory tracker easier to explain, test, and maintain.