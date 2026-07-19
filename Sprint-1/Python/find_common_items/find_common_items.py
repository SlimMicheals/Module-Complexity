from typing import List, Sequence, TypeVar

ItemType = TypeVar("ItemType")


def find_common_items(
    first_sequence: Sequence[ItemType], second_sequence: Sequence[ItemType]
) -> List[ItemType]:
    """
    Find common items between two arrays.

    Time Complexity: O(n + m) for hashable items, using average O(1) set
    lookups. It falls back to the original O(n * m * k) approach for
    unhashable items, where k is the number of unique matches.
    Space Complexity: O(m + k), for the lookup set and up to k results.
    Optimal Time Complexity: O(n + m), because both inputs may need to be read.
    """
    try:
        second_items = set(second_sequence)
    except TypeError:
        # Lists and other unhashable values cannot be put in a set. Retain the
        # original equality-based behaviour for those valid sequence values.
        common_items: List[ItemType] = []
        for item in first_sequence:
            for candidate in second_sequence:
                if item == candidate and item not in common_items:
                    common_items.append(item)
        return common_items

    seen_items = set()
    common_items: List[ItemType] = []

    for item in first_sequence:
        try:
            is_common = item in second_items
        except TypeError:
            # The second sequence may be hashable even when this item is not.
            is_common = item in second_sequence

        try:
            is_seen = item in seen_items
        except TypeError:
            is_seen = item in common_items

        if is_common and not is_seen:
            common_items.append(item)
            try:
                seen_items.add(item)
            except TypeError:
                pass

    return common_items
