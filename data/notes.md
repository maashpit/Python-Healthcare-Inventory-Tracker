

FIGURE OUT HOW TO FIND ALL THE EDGE CASES AUTOMATICALLY WITH CODE, NOT JUST MANUALLY.

## CREATING THE CLASS

Class: MedicalSupply

Attributes:
- name: name of the medical supply
- quantity: how many units are available
- category: PPE, Wound Care, Equipment, or Medication
- low_stock_threshold: 10 units

Methods:
- `__init__`: initializes the attributes of each medical supply.
- `is_low_stock`: checks if the quantity is less than 10.

## First Three Lines — Manual Trace

**Starting inventory:** Empty

| Line | Item | Quantity | Valid? | Result |
|---|---|---|---|---|
| 1 | Nitrile Exam Gloves (M) | 48 | Yes | Create item with 48 units |
| 2 | Nitrile Exam Gloves (L) | 15 | Yes | Create item with 15 units |
| 3 | Surgical Face Masks | 9 | Yes | Create item with 9 units; flag low stock |

**Conclusion:**

All three ADD transactions are valid. Each creates a new MedicalSupply object. Surgical Face Masks are low stock because their quantity is below 10.

What makes an ADD line valid is when it follows the expected structure of the transaction. The pattern is a recognized command, a medical supply name, a positive integer for quantity, and a recognized category. If one of those fields is missing or incorrectly formatted and cannot be safely corrected, the line will return invalid.

This is specifically for the ADD command. REMOVE and SEARCH have different requirements.

- ADD requires four fields and either creates a new item or increases the quantity of an existing item.
- REMOVE requires three fields and decreases the quantity of an existing item, as long as enough stock is available.
- SEARCH requires two fields and retrieves information about an item without changing the inventory.

## Assumptions

I am assuming that any medical supply with fewer than 10 units should be flagged as low stock. The risk is that certain medical supplies may be more essential or used more frequently than others, meaning a universal threshold may not accurately reflect the needs of a healthcare facility.

## Next Steps

Instead of manually searching through the entire dataset for edge cases, I want to create a validation function that automatically identifies invalid transactions, reports their line numbers, and explains why they are invalid without crashing the program.


## Overall Misc. Notes 
- 430 lines
- 26 unique items 
- 4 categories: Equipment, Medication, PPE, and Wound Care
- 11 Different edge cases 