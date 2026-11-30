# Bug reports for exercise3.py

Line: 3
Problem: The function averages a list but does not handle the case of an empty list. According to the docstring, an empty list should have an average of 0, but `len(numbers)` will be 0, leading to division by zero.
Example: average([]) -> ZeroDivisionError: division by zero
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: The function `first_word` returns the first word of the text, but if the text is empty or contains only whitespace, `split()` returns an empty list, and `split()[0]` will raise an IndexError.
Example: first_word("") -> IndexError: list index out of range
Fix: return text.split()[0] if text.split() else ""

Line: 12
Problem: The function `percent` divides by `total`, which can be zero. According to the docstring, if `total` is 0, the result should be 0, but the current code raises a ZeroDivisionError.
Example: percent(5, 0) -> ZeroDivisionError: division by zero
Fix: return part / total * 100 if total != 0 else 0
