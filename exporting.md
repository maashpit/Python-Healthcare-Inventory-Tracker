# JSON Export — Healthcare Inventory Tracker

## 1. Purpose

I added `export_to_json()` to save the clinic's inventory in `inventory.json`.

This lets me use the final inventory data outside of the Python program.

## 2. How My Code Works

```python
def export_to_json(items, filepath="inventory.json"):
    """Save healthcare inventory data to a JSON file."""

    records = []

    for item in items:
        records.append({
            "name": item.name,
            "category": item.category,
            "quantity": item.quantity,
            "low_stock_threshold": item.low_stock_threshold,
            "low_stock": item.is_low_stock()
        })

    with open(filepath, "w") as file:
        json.dump(records, file, indent=4)
```

- `records = []` creates an empty list for the exported data.
- `for item in items` loops through my `HealthcareSupply` objects.
- `records.append({...})` puts each supply's attributes into a dictionary.
- `item.is_low_stock()` calculates whether that supply is below its threshold.
- `open(filepath, "w")` opens the output file for writing.
- `json.dump(records, file, indent=4)` saves the list as JSON; `indent=4` makes it easier to read without changing the data.

## 3. Why I Used Dictionaries

My inventory uses custom objects, but `json.dump()` cannot directly save those objects.

I converted each object into a dictionary containing simple values that JSON can store.

## 4. How I Will Test It

From the top of my repository:

```bash
python3 starter/inventory.py
python3 -c "import json; print(len(json.load(open('inventory.json'))))"
```

I expect **26 supplies**, based on my earlier inventory summary.

I'll also open `inventory.json` to check that **Blood Pressure Cuffs** has quantity `0` and **Elastic Bandages** has quantity `1`, both with `"low_stock": true`.

**Status:** JSON export code drafted; full export verification is still pending.

## 5. Connection to My QAR

My QAR is about preventing invalid transactions from silently changing clinic inventory counts.

The JSON export gives me a readable record of the **processed** inventory, but it does not prove that the recorded counts match physical supplies.

Rejected transactions still need review by Priya.

## Key Takeaway

I used what I've learned about **lists, loops, dictionaries, objects, and file handling** to export data that other programs can read.