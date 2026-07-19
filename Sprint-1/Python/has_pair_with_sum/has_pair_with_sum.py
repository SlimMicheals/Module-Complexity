from typing import List, TypeVar

Number = TypeVar("Number", int, float)


def has_pair_with_sum(numbers: List[Number], target_sum: Number) -> bool:
    """
    Find if there is a pair of numbers that sum to a target value.

    Time Complexity: O(n), using average O(1) set lookups.
    Space Complexity: O(n), for previously seen numbers.
    Optimal Time Complexity: O(n), because every number may need to be checked.
    """
    seen_numbers = set()

    for number in numbers:
        if target_sum - number in seen_numbers:
            return True
        seen_numbers.add(number)

    return False
