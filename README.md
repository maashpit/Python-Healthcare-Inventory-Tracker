# Healthcare Inventory Tracker

A Python-based inventory management tool that processes healthcare supply transactions, identifies errors, tracks available inventory, and flags low-stock supplies for a simulated community healthcare clinic.

## Business Scenario

This project focuses on a fictional community healthcare clinic where Priya, the supply coordinator, needs to monitor inventory across four categories: Equipment, Medication, PPE, and Wound Care.

Running out of supplies during an appointment can disrupt patient care. Priya needs to know which supplies are running low and when transaction records contain errors that could affect inventory counts.

The project uses a simulated dataset containing 430 transactions.

## What It Does

The program reads and processes three types of transactions:

- **ADD:** Adds new supplies or increases existing quantities.
- **REMOVE:** Subtracts supplies from inventory when enough stock is available.
- **SEARCH:** Looks up a supply and reports its current quantity.

Before processing a transaction, the program validates its information. Invalid transactions are skipped with a specific error message rather than silently changing inventory counts.

The program also:

- Tracks supplies using a custom `HealthcareSupply` class.
- Handles errors such as missing quantities, invalid commands, and insufficient stock.
- Generates an inventory summary.
- Identifies low-stock supplies by category.
- Exports inventory records to `inventory.json`.

## Findings

After processing the 430-line dataset, my program reported:

| Metric | Result |
|---|---|
| Transaction lines processed | 430 |
| Unique supplies tracked | 26 |
| Rejected transactions | 23 |
| Error categories identified | 8 |
| Rejected removals due to insufficient stock | 12 |
| Low-stock supplies | 2 |

### Supplies Requiring Attention

| Supply | Category | Remaining Quantity |
|---|---|---|
| Blood Pressure Cuffs | Equipment | 0 |
| Elastic Bandages | Wound Care | 1 |

One finding that stood out was the **12 rejected REMOVE transactions** where the requested quantity exceeded the available stock.

Rejecting these transactions prevents the program from creating negative inventory counts. However, it doesn't necessarily mean those supplies weren't physically used.

This highlights an important limitation: the program can enforce inventory rules, but the transaction records alone cannot confirm what's physically available in a clinic.

## Key Decisions

### Object-Oriented Design

I created a `HealthcareSupply` class with four attributes:

- `name`: Identifies each supply.
- `category`: Organizes supplies by type.
- `quantity`: Tracks the recorded amount available.
- `low_stock_threshold`: Defines when a supply should be flagged.

The `is_low_stock()` method checks whether an item's quantity falls below its threshold.

### Inventory Assumptions

For this project, I defined low stock as **fewer than 10 units**.

I made the threshold configurable for individual supply objects because different supplies may require different stocking levels.

I also chose to reject transactions containing incorrect information rather than guess the intended values. This helps preserve the reliability of the recorded inventory.

### Search Approach and Big-O

My `find_item()` function uses a linear search with **O(n)** time complexity.

It checks supply objects one at a time until it finds a matching name. This approach is straightforward for the 26 supplies in my dataset, but searching a much larger inventory could benefit from a dictionary lookup.

## How to Run

**Requirements:** Python 3. No external packages are required.

From the repository's root directory, run:

```bash
python3 analysis/inventory.py
```

The program prints transaction errors, the inventory summary, and low-stock supplies.

It also creates or updates `inventory.json` with the final inventory records.

## Reflection

This project helped me better understand:

- **Data validation:** A program running successfully doesn't automatically mean its data is accurate. I learned to consider what happens when information is missing or incorrect.
- **Modular programming:** Separating validation, processing, searching, and exporting into individual functions made my program easier to understand and test.
- **Future improvements:** I'd explore item-specific low-stock thresholds, more efficient searches for larger datasets, and a process for reviewing rejected transactions.

For a detailed explanation of my assumptions, edge cases, testing, and technical decisions, see [Project Reflection](analysis/REFLECTION.md).