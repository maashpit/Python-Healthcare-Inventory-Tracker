# Python Notes: Counter in My Healthcare Project

## 1. Why I'm using Counter

My dataset has 430 transactions, and I want to know how often different edge cases occur.

My approach:
1. Identify errors using conditionals.
2. Store them in a list.
3. Use `Counter` to count each error type.
4. Print the results.

I put the counter at the bottom of the inventory.py file starting at line 89-95

## 2. Importing Counter

```python
from collections import Counter
```

- `collections` is a built-in Python module.
- `Counter` automatically counts how often something appears.

## 3. Recording errors

```python
issues = []

def flag(line_number, reason, line):
    """Record an issue with its line number and reason."""
    issues.append((line_number, reason, line))
```

- `issues` stores the errors.
- `flag()` adds an error to the list.
- Each error is stored as a tuple with its line number, reason, and original transaction.

## 4. Counting the errors

```python
counts = Counter(reason for _, reason, _ in issues)
```

- The `for` goes through each error in `issues`.
- `reason` extracts the error category.
- `_` represents information I don't need right now.
- `Counter` counts how often each reason appears.

For example, if `"Blank line"` appears twice, Counter records a count of 2.

## 5. Printing my findings

```python
for reason, count in counts.items():
    print(f"{reason}: {count}")
```

- `.items()` gives me each error type and its count.
- The loop prints each result.


## 6. Total errors

```python
print(f"Total flagged occurrences: {len(issues)}")
```

`len(issues)` tells me how many error records were collected.

One transaction could have multiple flags, so this isn't necessarily the number of unique invalid lines.

## Key takeaway

**Counter doesn't identify errors it counts errors I've already identified.**

My conditionals detect the problems, my list stores them, and Counter summarizes how frequently they occur.

This helps me identify patterns in the healthcare transaction data and understand which issues could affect inventory accuracy.