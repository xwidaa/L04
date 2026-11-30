# Bug reports for homework.py

Line: 3
Problem: The function calculates the square of n as n + n, which is equivalent to 2*n, not n². This is a logical error in the implementation.
Example: square(5) → 10, expected → 25
Fix: return n * n

Line: 8
Problem: The function returns True if age > 18, but the docstring says "at least 18 years old", which means age >= 18. The condition should include equality.
Example: is_eligible(18) → False, expected → True
Fix: return age >= 18

Line: 13
Problem: The function divides the sum by len(numbers), but if the list is empty, len(numbers) is 0, leading to a division by zero error. The docstring specifies returning 0 for an empty list.
Example: calculate_average([]) → ZeroDivisionError, expected → 0
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 18
Problem: The function uses sorted(set(items)), which removes duplicates and sorts the items. This violates the requirement to preserve the original order.
Example: remove_duplicates([1, 2, 1, 3]) → [1, 2, 3], expected → [1, 2, 3] (same), but order is lost in [3, 1, 1, 2] → [1, 2, 3]
Example: remove_duplicates([3, 1, 1, 2]) → [1, 2, 3], expected → [3, 1, 2]
Fix: seen = set(); result = []; for item in items: if item not in seen: seen.add(item); result.append(item); return result

Line: 26
Problem: The while loop condition is low < high, which excludes the case when low == high. When the list has only one element, the loop never runs, and the function returns -1 even when the target is present. Also, the loop should continue until low <= high, and the binary search logic is flawed when low == high.
Example: binary_search([5], 5) → -1, expected → 0
Example: binary_search([1, 2, 3], 2) → 1 (correct), but binary_search([1, 2, 3], 4) → -1 (correct), but binary_search([1], 1) → -1 (incorrect)
Fix: while low <= high: mid = (low + high) // 2; if numbers[mid] == target: return mid; elif numbers[mid] < target: low = mid + 1; else: high = mid - 1; return -1
