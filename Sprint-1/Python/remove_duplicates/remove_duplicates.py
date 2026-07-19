from typing import List, Sequence, TypeVar

ItemType = TypeVar("ItemType")


def remove_duplicates(values: Sequence[ItemType]) -> List[ItemType]:
    """
    Remove duplicate values from a sequence, preserving the order of the first occurrence of each value.

    Time Complexity: O(n) for hashable items, using average O(1) set lookups.
    It falls back to O(n²) for unhashable items.
    Space Complexity: O(n), for the result and seen-values set.
    Optimal Time Complexity: O(n), because every input value must be read.
    """
    seen_items = set()
    unique_items: List[ItemType] = []

    for value in values:
        try:
            is_duplicate = value in seen_items
        except TypeError:
            # Preserve support for unhashable values from the original code.
            is_duplicate = value in unique_items

        if not is_duplicate:
            try:
                seen_items.add(value)
            except TypeError:
                pass
            unique_items.append(value)

    return unique_items
