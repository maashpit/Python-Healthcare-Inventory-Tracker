# Healthcare Inventory Tracker

A Python-based inventory management tool that processes healthcare supply transactions, tracks inventory, identifies errors, and prioritizes low-stock supplies for a simulated community clinic.

## Business Scenario

This project focuses on a fictional community healthcare clinic where Priya, the supply coordinator, needs to monitor medical supplies across four categories: Equipment, Medication, PPE, and Wound Care.

Running out of supplies during appointments can disrupt patient care. Priya needs to identify shortages and catch incorrect transactions before they affect inventory records.

The project uses a simulated dataset containing 430 transaction lines.

## What It Does

The program processes three types of transactions:

- **ADD:** Adds new supplies or increases existing quantities.
- **REMOVE:** Subtracts supplies when sufficient stock is available.
- **SEARCH:** Finds supplies and reports their current quantities.

The program also:

- Validates transactions and reports errors.
- Tracks supplies using a `HealthcareSupply` class.
- Identifies low-stock supplies by category.
- Assigns restocking priorities based on configurable policies.
- Exports inventory data and alerts to `inventory.json`.

## Findings

After processing the dataset, my program reported:

| Metric | Result |
|---|---|
| Transaction lines processed | 430 |
| Unique supplies tracked | 26 |
| Rejected transactions | 23 |
| Error categories identified | 8 |
| Rejected removals due to insufficient stock | 12 |
| Low-stock supplies | 8 |

### Low-Stock Supplies

| Supply | Remaining | Priority |
|---|---:|---|
| Gauze Pads 4x4 | 42 | Critical |
| Blood Pressure Cuffs | 0 | High |
| Nitrile Exam Gloves (M) | 60 | High |
| Nitrile Exam Gloves (L) | 58 | High |
| Surgical Face Masks | 63 | High |
| Ibuprofen 200mg | 29 | Routine |
| Acetaminophen 500mg | 45 | Routine |
| Elastic Bandages | 1 | Routine |

One finding that stood out was the 12 rejected transactions that attempted to remove more stock than was recorded as available.

Rejecting these transactions prevents negative inventory counts, but it doesn't necessarily mean those supplies weren't physically used. The system reports these errors so they can be investigated rather than silently changing inventory.

## Key Decisions

### Object-Oriented Design

I created a `HealthcareSupply` class to store each supply's name, category, quantity, low-stock threshold, and priority.

The class contains two important methods:

- `is_low_stock()` determines whether a supply is below its threshold.
- `alert_status()` determines which warning to display based on its priority.

### Supply Priority System

I originally used a default low-stock threshold of 10 units. However, I realized that different supplies have different uses and that running out of certain supplies could have greater consequences for patient care.

I introduced three restocking priority levels:

- **Critical:** A shortage could interfere with responding to serious medical situations.
- **High:** Important supplies for regular patient assessments and care.
- **Routine:** Supplies that still need monitoring but are generally less urgent to restock.

The `SUPPLY_POLICIES` dictionary assigns selected supplies individual thresholds and priorities. Unlisted supplies default to Routine with a threshold of 10 units.

These policies are assumptions for the simulated clinic, not medically validated classifications.

### Search Approach and Big-O

My `find_item()` function uses a linear search with **O(n)** time complexity.

It checks supply objects one at a time until it finds a matching name. This works for the project's 26 supplies, although a dictionary lookup could improve efficiency with larger inventories.

## How to Run

**Requirements:** Python 3. No external packages required.

From the repository's root directory, run:

```bash
python3 analysis/inventory.py
```

The program prints transaction errors, the inventory summary, and low-stock alerts. It also generates `inventory.json` with the final inventory data and priority information.

## Reflection

This project helped me understand:

- **Data validation:** Handling invalid transactions is important for maintaining reliable inventory records.
- **Object-oriented programming:** Using a class allowed me to organize supply information and add behavior specific to the clinic's needs.
- **Business decisions:** The consequences of a shortage matter just as much as the quantity remaining. A future version could use actual usage rates and clinic-approved priorities to improve restocking decisions.

For more detail about my assumptions, edge cases, and technical decisions, see [Project Reflection](analysis/REFLECTION.md).