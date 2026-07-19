from typing import List


def find_longest_common_prefix(strings: List[str]):
    """Return the longest prefix shared by any two strings.

    The original implementation compared every pair of strings, taking
    O(n² * m) time for n strings of maximum length m. Precomputing their
    sorted order places strings with common prefixes next to each other, so
    only adjacent pairs need to be compared.

    Sorting takes O(n log n * m) time in the worst case, the adjacent scans
    take O(n * m) time, and the sorted list uses O(n) extra space.

    An empty list, a single string, or strings without a shared prefix produce
    an empty string.
    """
    if len(strings) < 2:
        return ""

    sorted_strings = sorted(strings)
    longest = ""

    for index in range(len(sorted_strings) - 1):
        common = find_common_prefix(
            sorted_strings[index], sorted_strings[index + 1]
        )
        if len(common) > len(longest):
            longest = common

    if not longest:
        return ""

    # Preserve the original tie behaviour: if several prefixes have the same
    # maximum length, return the one whose first matching string appeared
    # earliest in the input.
    prefix_length = len(longest)
    prefix_counts = {}
    for string in strings:
        if len(string) >= prefix_length:
            prefix = string[:prefix_length]
            prefix_counts[prefix] = prefix_counts.get(prefix, 0) + 1

    for string in strings:
        prefix = string[:prefix_length]
        if prefix_counts.get(prefix, 0) > 1:
            return prefix

    return longest


def find_common_prefix(left: str, right: str) -> str:
    min_length = min(len(left), len(right))
    for i in range(min_length):
        if left[i] != right[i]:
            return left[:i]
    return left[:min_length]
