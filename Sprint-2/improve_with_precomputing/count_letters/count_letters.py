def count_letters(s: str) -> int:
    """Return the number of distinct letters that occur only in upper case.

    The original implementation searched the full string for the lowercase
    version of every uppercase occurrence, taking O(n²) time in the worst
    case. Precomputing the distinct characters makes each membership check
    O(1) on average, for O(n) total time and O(n) extra space.
    """
    characters = set(s)
    only_upper = set()

    for letter in characters:
        if is_upper_case(letter):
            if letter.lower() not in characters:
                only_upper.add(letter)

    return len(only_upper)


def is_upper_case(letter: str) -> bool:
    return letter == letter.upper()
