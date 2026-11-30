def square(n):
    """Return the square of n."""
    return n * n


def is_eligible(age):
    """Return True if the person is at least 18 years old."""
    return age >= 18


def calculate_average(numbers):
    """Return the average of numbers, or 0 for an empty list."""
    return sum(numbers) / len(numbers) if numbers else 0


def remove_duplicates(items):
    """Remove duplicates while preserving the original order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def binary_search(numbers, target):
    """Return the index of target in a sorted list, or -1 if absent."""
    low = 0
    high = len(numbers) - 1

    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1
