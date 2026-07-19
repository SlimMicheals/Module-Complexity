from typing import List

COINS = [200, 100, 50, 20, 10, 5, 2, 1]
change_cache = {}


def ways_to_make_change(total: int) -> int:
    """
    Given access to coins with the values 1, 2, 5, 10, 20, 50, 100, 200, returns a count of all of the ways to make the passed total value.

    For instance, there are two ways to make a value of 3: with 3x 1 coins, or with 1x 1 coin and 1x 2 coin.
    """
    return ways_to_make_change_helper(total, COINS)


def ways_to_make_change_helper(total: int, coins: List[int]) -> int:
    """Count combinations using cached results for smaller subproblems.

    The original recursive solution recalculated the same totals and coin
    choices many times. In the worst case its nested branching takes O(T^C)
    time, where T is the total and C is the number of coin values. This
    bottom-up cache calculates each coin/subtotal combination once, taking
    O(T * C) time and O(T) working space.

    The saved-result key contains both ``total`` and ``coins`` because either
    input can change the answer. A repeated identical call therefore takes
    O(1) time.
    """
    if total <= 0 or len(coins) == 0:
        return 0

    cache_key = (total, tuple(coins))
    if cache_key in change_cache:
        return change_cache[cache_key]

    # ways_by_total[subtotal] stores the number of combinations found so far.
    ways_by_total = [0] * (total + 1)
    ways_by_total[0] = 1

    for coin in coins:
        for subtotal in range(coin, total + 1):
            ways_by_total[subtotal] += ways_by_total[subtotal - coin]

    result = ways_by_total[total]
    change_cache[cache_key] = result
    return result
