"""
mathutils.py
------------
A collection of small, self-contained math utility functions.

This module is part of a hackathon demo repo designed for AI-agent
bug-fixing exercises.  One function contains a deliberate logic bug.
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, False otherwise.

    A prime number is greater than 1 and has no divisors other than 1
    and itself.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b using the Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return a


def average(numbers: list) -> float:
    """Return the arithmetic mean of a non-empty list of numbers.

    BUG: divides by len(numbers) + 1 instead of len(numbers),
         causing the result to always be slightly too small.
    """
    if not numbers:
        raise ValueError("average() requires a non-empty list")
    # ~~~ INTENTIONAL BUG: off-by-one in the denominator ~~~
    return sum(numbers) / (len(numbers) + 1)


def is_palindrome(s: str) -> bool:
    """Return True if the string s reads the same forwards and backwards.

    Comparison is case-insensitive and ignores non-alphanumeric characters.
    """
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def factorial(n: int) -> int:
    """Return n! (n factorial) for non-negative integers.

    factorial(0) == 1  by definition.
    Raises ValueError for negative inputs.
    """
    if n < 0:
        raise ValueError("factorial() not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
