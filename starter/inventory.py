"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json
from collections import Counter



class HealthcareSupply:
    """Represent a clinic supply and track its inventory."""

    def __init__(self, name, category, quantity, low_stock_threshold=10):
        self.name = name
        self.category = category
        self.quantity = quantity
        self.low_stock_threshold = low_stock_threshold

    def is_low_stock(self):
        """Return True if the supply quantity is below its threshold."""
        return self.quantity < self.low_stock_threshold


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



def process_transactions(lines):
    """TODO: write your own docstring."""
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """TODO: write your own docstring."""
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass

# ERROR/EDGECASE COUNTER
def summarize_errors(issues):
    """Count and display each type of transaction error."""

    counts = Counter(issues)

    for reason, count in counts.items():
        print(f"{reason}: {count}")

# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/healthcare_transactions.txt")

print("Total transactions:", len(lines))
print("First three lines:", lines[:3])

items = process_transactions(lines)
print_summary(items)
export_to_json(items)

