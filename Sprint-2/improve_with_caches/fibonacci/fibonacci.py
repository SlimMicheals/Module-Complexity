fibonacci_cache = {0: 0, 1: 1}


def fibonacci(n):
    """Return the nth Fibonacci number.

    The original recursion calculated the same Fibonacci numbers repeatedly,
    taking O(2^n) time. Memoising each result reduces this to O(n) time and
    O(n) space for the cache and recursion stack.
    """
    if n in fibonacci_cache:
        return fibonacci_cache[n]

    # Preserve the original behaviour for values below zero.
    if n <= 1:
        return n

    result = fibonacci(n - 1) + fibonacci(n - 2)
    fibonacci_cache[n] = result
    return result
