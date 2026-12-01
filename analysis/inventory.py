"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 analysis/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json
from collections import Counter



SUPPLY_POLICIES = {
    # Critical - Important for responding to serious conditions
    "gauze pads 4x4": ("Critical", 50),
    "pulse oximeters": ("Critical", 5),

    # High - Important for patient care and regular assessments
    "blood pressure cuffs": ("High", 2),
    "nitrile exam gloves (m)": ("High", 75),
    "nitrile exam gloves (l)": ("High", 75),
    "surgical face masks": ("High", 75),

    # Routine - Monitored, but typically less urgent to restock
    "ibuprofen 200mg": ("Routine", 50),
    "acetaminophen 500mg": ("Routine", 50),
    "disposable gowns": ("Routine", 50),
    "face shields": ("Routine", 20),
    "hand sanitizer 8oz": ("Routine", 40)
}

## CREATING THE CLASS


class HealthcareSupply:
    """Represent a clinic supply and track its inventory."""

    def __init__(self, name, category, quantity,
                 low_stock_threshold=10, priority="Routine"):
        """Store the supply's information and restocking policy."""
        self.name = name
        self.category = category
        self.quantity = quantity
        self.low_stock_threshold = low_stock_threshold
        self.priority = priority

    def is_low_stock(self):
        """Return True if quantity is below the stock threshold."""
        return self.quantity < self.low_stock_threshold

    def alert_status(self):
        """Return an inventory alert based on stock and priority."""

        if not self.is_low_stock():
            return "OK"

        if self.priority == "Critical":
            return "CRITICAL - LOW STOCK"

        if self.priority == "High":
            return "HIGH PRIORITY - LOW STOCK"

        return "ROUTINE - LOW STOCK"



def read_batch_file(filepath):
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns.
    """
    with open(filepath, "r") as file:
        lines = file.read().splitlines()

    return lines


## VALIDATING

def validate_line(line):
    """Return valid transaction data or a specific error reason."""

    if not line.strip():
        return None, "Blank line"

    parts = line.split(",")
    command = parts[0].strip().upper()

    if command not in ["ADD", "REMOVE", "SEARCH"]:
        return None, "Invalid command"

    expected = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}

    if len(parts) != expected[command]:
        return None, "Incorrect number of fields"

    name = parts[1].strip()

    if not name:
        return None, "Missing item name"

    if command == "SEARCH":
        return (command, name, None, None), None

    if not parts[2].strip():
        return None, "Missing quantity"

    try:
        quantity = int(parts[2].strip())
    except ValueError:
        return None, "Invalid quantity"

    if quantity <= 0:
        return None, "Quantity must be positive"

    category = None

    if command == "ADD":
        category = parts[3].strip()
        if not category:
            return None, "Missing category"

    return (command, name, quantity, category), None


## PROCESSING


def process_transactions(lines):
    """Process transactions and record errors."""

    items = []
    issues = []

    for line_number, line in enumerate(lines, start=1):
        data, error = validate_line(line)

        if error:
            issues.append(error)
            print(f"SKIPPED line {line_number}: {error}")
            continue

        command, name, quantity, category = data
        item = find_item(items, name)

        if command == "ADD":
            if item is None:
                priority, threshold = SUPPLY_POLICIES.get(
                    name.lower(), ("Routine", 10)
                )

                items.append(
                    HealthcareSupply(name, category, quantity, threshold, priority)
                )

            elif item.category.lower() != category.lower():
                error = "Conflicting category"

            else:
                item.quantity += quantity

        elif command == "REMOVE":
            if item is None:
                error = "Item not found"
            elif quantity > item.quantity:
                error = "Not enough stock"
            else:
                item.quantity -= quantity

        elif command == "SEARCH":
            if item is None:
                print(f"SEARCH: {name} not found")
            else:
                print(f"SEARCH: {item.name}, {item.quantity} units")

        if error:
            issues.append(error)
            print(f"SKIPPED line {line_number}: {error}")

    return items, issues


## EXPORTING

def export_to_json(items, filepath="inventory.json"):
    """Save healthcare inventory data to a JSON file."""

    records = []

    for item in items:
        records.append({
            "name": item.name,
            "category": item.category,
            "quantity": item.quantity,
            "low_stock_threshold": item.low_stock_threshold,
            "low_stock": item.is_low_stock(),
            "priority": item.priority,
            "alert_status": item.alert_status()
        })

    with open(filepath, "w") as file:
        json.dump(records, file, indent=4)




def print_summary(items):
    """Display all supplies and low-stock items by category."""

    print("\n--- ALL SUPPLIES ---")

    for item in items:
        print(f"{item.name}: {item.quantity} ({item.category})")

    print("\n--- LOW STOCK BY CATEGORY ---")

    for category in ["Equipment", "Medication", "PPE", "Wound Care"]:
        print(f"\n{category}:")

        for item in items:
            if item.category == category and item.is_low_stock():
                print(f"{item.name}: {item.quantity} ({item.alert_status()})")

# ERROR/EDGECASE COUNTER
def summarize_errors(issues):
    """Count and display each type of transaction error."""

    counts = Counter(issues)

    for reason, count in counts.items():
        print(f"{reason}: {count}")

def find_item(items, name):
    """Find a healthcare supply item by name."""

    for item in items:
        if item.name.lower() == name.strip().lower():
            return item

    return None

## PROCESSING - RUN BLOCK

lines = read_batch_file("data/healthcare_transactions.txt")

items, issues = process_transactions(lines)

print("Total unique supplies:", len(items))

summarize_errors(issues)

print_summary(items)
export_to_json(items)

