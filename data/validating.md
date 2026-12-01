# Validation Testing — Healthcare Inventory Tracker

## 1. Purpose of Validation

My healthcare dataset contains 430 transactions, including intentionally incorrect data.

I created `validate_line()` to check transactions before they can affect inventory counts.

The function has two possible outcomes:
- **Valid:** Return the transaction information.
- **Invalid:** Return `None` and a specific error reason.

This allows the program to identify unreliable data rather than silently accepting it.

## 2. How validate_line() Works

### Step 1 — Check for blank lines

```python
if not line.strip():
    return None, "Blank line"
```

- `.strip()` removes surrounding spaces.
- `not` checks whether anything remains.
- `None` indicates there's no valid transaction.

### Step 2 — Separate and standardize data

```python
parts = line.split(",")
command = parts[0].strip().upper()
```

- `.split(",")` separates the transaction into a list.
- `parts[0]` retrieves the command.
- `.strip()` removes extra spaces.
- `.upper()` converts lowercase commands to uppercase.

Example: `add,Gloves,5,PPE` is recognized as an ADD command.

### Step 3 — Check commands and fields

```python
if command not in ["ADD", "REMOVE", "SEARCH"]:
    return None, "Invalid command"

expected = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}

if len(parts) != expected[command]:
    return None, "Incorrect number of fields"
```

The dictionary stores the required number of fields for each command.

- ADD requires 4.
- REMOVE requires 3.
- SEARCH requires 2.

`len(parts)` checks the actual number against the expected number.

### Step 4 — Validate item names

```python
name = parts[1].strip()

if not name:
    return None, "Missing item name"
```

Each transaction must identify which healthcare supply it refers to.

### Step 5 — Handle SEARCH

```python
if command == "SEARCH":
    return (command, name, None, None), None
```

SEARCH only requires a command and item name.

No quantity or category is needed.

### Step 6 — Validate quantities

```python
if not parts[2].strip():
    return None, "Missing quantity"

try:
    quantity = int(parts[2].strip())
except ValueError:
    return None, "Invalid quantity"

if quantity <= 0:
    return None, "Quantity must be positive"
```

- `int()` converts the quantity into an integer.
- `try/except` catches nonnumeric values.
- The condition rejects zero or negative quantities.

This prevents the program from accepting quantities it cannot safely use.

### Step 7 — Validate categories

```python
category = None

if command == "ADD":
    category = parts[3].strip()
    if not category:
        return None, "Missing category"
```

ADD requires a category so supplies can be organized for Priya.

Our healthcare categories are Equipment, Medication, PPE, and Wound Care.

This code checks that a category is present, but does not yet verify that it matches one of those four categories.

### Step 8 — Return the results

```python
return (command, name, quantity, category), None
```

When validation succeeds, the function returns the transaction data and