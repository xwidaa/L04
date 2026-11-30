def average(numbers):
    """Average of a list. An empty list has average 0"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def first_word(text):
    """The first word of the text, or "" if the text is empty"""
    if not text.split():
        return ""
    return text.split()[0]


def percent(part, total):
    """part as a percentage of total. If total is 0, the result is 0"""
    if total == 0:
        return 0
    return part / total * 100
