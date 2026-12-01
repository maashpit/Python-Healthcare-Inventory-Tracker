# Healthcare Inventory Tracker — Reflection

## Assumptions

### QAR 1: Inventory Accuracy

**Question:** How should the system handle incorrect transactions while keeping inventory records reliable?

**Assumption:** I'll reject transactions that contain invalid information, keep the existing inventory counts unchanged, and report why each transaction was rejected.

**Risk:** Just because a transaction contains an error doesn't mean the supplies weren't actually used. If the program rejects a removal that represents real usage, the recorded inventory could be higher than what's actually available.

**How I'd check:** I'll review the rejected transactions in the dataset and test whether any of them change the inventory. I can verify that my code follows its rules, but I can't confirm whether the recorded quantities reflect a clinic's actual supplies because this is a fictional dataset.

### QAR 2: Low-Stock Thresholds

**Question:** Should every healthcare supply have the same low-stock threshold, or should that depend on how frequently it's used?

**Assumption:** For this project, I'll consider anything below 10 units to be low stock. I've also designed my class to support different thresholds for individual supplies.

**Risk:** Not every supply is used at the same rate. Having 10 gloves available could be a more immediate concern than having 10 of a supply that's rarely needed. Using one threshold for everything could cause the program to overlook shortages or flag items unnecessarily.

**How I'd check:** I'll compare the quantities being removed across different supplies and look at how often they are used in the dataset. This could help me evaluate the rule for the simulated inventory, but it wouldn't establish what a real clinic needs.

## The 3+ edge cases you found and handled

While processing 430 transactions, my program reported **23 rejected transactions across 8 error categories**. I chose to skip invalid transactions rather than guess what their missing or incorrect information should be.

### 1. Blank Line — Line 25

- **Exact line:** *(Empty line)*
- **Issue:** There is no transaction information to process.
- **Action:** **Skipped.** `validate_line()` returns `"Blank line"`, and `process_transactions()` prints the reason and continues to the next line.

### 2. Insufficient Stock — Line 74

- **Exact line:** `REMOVE,Elastic Bandages,2`
- **Issue:** The requested removal exceeds the recorded stock at that point in the batch.
- **Action:** **Skipped.** The program prints `"Not enough stock"` and leaves the quantity unchanged rather than allowing negative inventory.

### 3. Missing Quantity — Line 141

- **Exact line:** `ADD,Gauze Pads 4x4,,Wound Care`
- **Issue:** The transaction doesn't say how many gauze pads to add.
- **Action:** **Skipped.** The program prints `"Missing quantity"` because it cannot update the stock without a number.

### 4. Invalid Quantity — Line 147

- **Exact line:** `ADD,Saline Solution 500mL,five,Medication`
- **Issue:** `five` cannot be converted into an integer.
- **Action:** **Skipped.** `try/except ValueError` catches the conversion error, and the program prints `"Invalid quantity"`.

### 5. Unknown Supply — Line 221

- **Exact line:** `REMOVE,Nonexistent Item Nobody Ever Added,3`
- **Issue:** The item hasn't been added to the inventory.
- **Action:** **Skipped.** `find_item()` returns `None`, so the program prints `"Item not found"` instead of creating or changing a supply record.

### 6. Invalid Command — Line 328

- **Exact line:** `ADDD,Blood Pressure Cuffs,5,Equipment`
- **Issue:** `ADDD` is not a supported command.
- **Action:** **Skipped.** The program prints `"Invalid command"` instead of assuming the user meant `ADD`.

**What stood out:** Twelve rejected transactions involved attempts to remove more stock than the system had recorded. That's why I think error reporting matters as much as keeping the program running. The program can protect its records, but it can't tell us whether rejected transactions represented real supplies used. I also chose to normalize harmless formatting differences, such as command capitalization and extra spaces, instead of rejecting those automatically.

## Function scope

A local variable belongs to the function where it was created. Other functions can't use that variable directly unless the information is passed to them or returned.

In `validate_line()`, I use local variables such as `parts`, `command`, and `quantity` to inspect one transaction. `process_transactions()` doesn't need access to `parts`; it receives the parsed transaction and error returned by `validate_line()`:

```python
data, error = validate_line(line)
```

If a line is invalid, `validate_line()` returns an error that the processing function can report and skip. If it's valid, the processing function can unpack the returned data and decide whether to add, remove, or search for an item.

This helped when I tested validation on its own. For example, the quantity `five` on line 147 produced an `"Invalid quantity"` result instead of crashing the whole program. I could inspect the returned result without depending on variables that only exist inside `validate_line()`. Keeping those jobs separate made it easier to find where an error was happening.

## Big-O

My `find_item(items, name)` uses a **linear search, O(n)**. It loops through the list of `HealthcareSupply` objects and compares each item's name with the requested name. The `.lower()` and `.strip()` checks help it match names even if capitalization or spacing differs.

If the item is at the start of the list, it finds it quickly. If the item is at the end or doesn't exist, the function may have to check every item. That's why the amount of work grows with the number of supplies, **n**.

For this project, the inventory contains 26 distinct supplies, so a linear search is straightforward and manageable. But `process_transactions()` calls `find_item()` for each valid transaction, meaning a much larger inventory would make those repeated searches more expensive. A dictionary keyed by normalized item name could offer **O(1) average lookup time** in a future version. I haven't implemented or timed that alternative in this project.

## AI-assisted edge-case discovery

I used AI to think through possible edge cases and the tradeoffs involved in rejecting or correcting a transaction. I treated those discussions as ideas to investigate, then checked the details against my dataset, code, and program output.

**A focused prompt I would use for further discovery (not sent):**

> I'm building a Python healthcare inventory tracker that reads ADD, REMOVE, and SEARCH transactions from a text file. Suggest at least five different edge-case input lines, including missing fields, invalid quantities, and unsupported commands. For each, explain whether the program should skip or correct it and why. Don't rewrite my code.

**How I'd verify suggestions before using them:** I'd compare each suggested case with `data/SOURCE.md`, test a sample through `validate_line()`, and check the returned data or error. Then I'd run the entire 430-line file and confirm that the program keeps processing, prints the appropriate reason, and doesn't update stock for rejected ADD or REMOVE transactions.

**A concrete check from this sprint:** In the data file, line 147 is `ADD,Saline Solution 500mL,five,Medication`. My validation catches the failed integer conversion with `except ValueError`; the full run reported `SKIPPED line 147: Invalid quantity`. This confirms that this type of bad quantity doesn't crash the program.

## One real AI prompt, checked

**My actual prompt, word for word:**

> can you format this for md

**Prompting technique:** I specified the output format with `md` (Markdown) and referred to the edge-case explanations we had already discussed. I used the response to organize those findings for `REFLECTION.md`, not to establish whether the program worked.

**AI response (verbatim excerpt, not reworded):**

> ### 4. Invalid Quantity — Line 147
>
> - **Original line:** `ADD,Saline Solution 500mL,five,Medication`
> - **Issue:** The quantity contains text instead of a number.
> - **Action:** **Skipped.** `try/except ValueError` catches the failed integer conversion and reports `"Invalid quantity"`.

**How I checked it:** I compared the quoted transaction with line 147 from the actual data file using `nl -ba` and checked it against the error from my program's full run. The original line matched, and the program reported `"Invalid quantity"`, consistent with the `try/except ValueError` in `validate_line()`.

**What the check showed:** The AI formatted that example correctly, but the evidence came from the data file and my program, not from the AI's description alone. That matters because a well-written explanation can still be wrong if I don't verify it.
