from typing import Dict, List


def calculate_sum_and_product(input_numbers: List[int]) -> Dict[str, int]:
    """
    Calculate the sum and product of integers in a list.

    Note: the sum is every number added together
    and the product is every number multiplied together
    so for example: [2, 3, 5] would return
    {
        "sum": 10, // 2 + 3 + 5
        "product": 30 // 2 * 3 * 5
    }
    Time Complexity: O(n), because every number is visited once.
    Space Complexity: O(1), because only two running totals are stored.
    Optimal Time Complexity: O(n), because every input value must be read.
    """
    total = 0
    product = 1

    for current_number in input_numbers:
        total += current_number
        product *= current_number

    return {"sum": total, "product": product}
