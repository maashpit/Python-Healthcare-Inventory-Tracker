# 08 — Supply Priority System

## Why I Added It

Not every healthcare supply shortage has the same impact. I updated my tracker so each item has a **priority** and its own **low-stock threshold** instead of relying only on the original 10-unit rule.

| Priority | Meaning |
|---|---|
| **Critical** | A shortage could affect the response to a serious patient need. |
| **High** | Important for regular care or protection. |
| **Routine** | Needs monitoring but is generally less urgent to restock. |

These are example policies for a fictional clinic, not medical standards.

## How the Code Works

**1. `SUPPLY_POLICIES`** is a dictionary that assigns a priority and threshold:

```python
"gauze pads 4x4": ("Critical", 50),
"nitrile exam gloves (m)": ("High", 75),
"ibuprofen 200mg": ("Routine", 50)
```

In `process_transactions()`, I use:

```python
priority, threshold = SUPPLY_POLICIES.get(
    name.lower(), ("Routine", 10)
)
```

`.get()` finds the item's policy or uses the default. The two values are then passed into a new `HealthcareSupply` object.

**2. The class** now stores `self.priority` alongside each item's name, category, quantity, and threshold.

- `is_low_stock()` checks whether `quantity < low_stock_threshold`.
- `alert_status()` returns `OK`, `CRITICAL - LOW STOCK`, `HIGH PRIORITY - LOW STOCK`, or `ROUTINE - LOW STOCK`.

**3. Reporting:** `print_summary()` displays `item.alert_status()` next to low-stock supplies. `export_to_json()` saves both `priority` and `alert_status` for every item.

## Results and Testing

My updated run flagged **8 supplies**: **1 Critical** (gauze pads), **4 High** (blood pressure cuffs, two glove sizes, surgical masks), and **3 Routine** (ibuprofen, acetaminophen, elastic bandages).

The program still tracks **26 supplies** and rejects **23 invalid transactions**. The count of low-stock supplies changed because the thresholds changed, not the inventory quantities.

I reran `python3 analysis/inventory.py` and checked the JSON: all 26 records include the new priority fields.

## Main Takeaway

**Priority describes the impact of running out; low-stock status describes the quantity remaining relative to a threshold.** A Critical item can be fully stocked, while a Routine item can be low.
