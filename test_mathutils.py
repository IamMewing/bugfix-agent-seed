"""
test_mathutils.py
-----------------
Pytest test suite for mathutils.py.

Each function has 2-3 test cases.  Exactly one test is expected to FAIL
because of the deliberate bug in average().
"""

import pytest
from mathutils import is_prime, gcd, average, is_palindrome, factorial


# ── is_prime ────────────────────────────────────────────────────────────────

class TestIsPrime:
    def test_small_primes(self):
        """2, 3, 5, 7 are all prime."""
        assert is_prime(2)
        assert is_prime(3)
        assert is_prime(5)
        assert is_prime(7)

    def test_non_primes(self):
        """0, 1, 4, 9, 15 are not prime."""
        assert not is_prime(0)
        assert not is_prime(1)
        assert not is_prime(4)
        assert not is_prime(9)
        assert not is_prime(15)

    def test_larger_prime(self):
        """97 is prime; 100 is not."""
        assert is_prime(97)
        assert not is_prime(100)


# ── gcd ─────────────────────────────────────────────────────────────────────

class TestGcd:
    def test_basic_cases(self):
        assert gcd(12, 8) == 4
        assert gcd(100, 75) == 25

    def test_coprime_numbers(self):
        """gcd of coprime numbers is 1."""
        assert gcd(13, 7) == 1

    def test_one_is_zero(self):
        """gcd(n, 0) == n by convention."""
        assert gcd(9, 0) == 9
        assert gcd(0, 5) == 5


# ── average ─────────────────────────────────────────────────────────────────

class TestAverage:
    def test_simple_average(self):
        """average([1, 2, 3]) should be 2.0  — THIS TEST WILL FAIL."""
        assert average([1, 2, 3]) == pytest.approx(2.0)

    def test_single_element(self):
        """average([0]) should be 0.0; passes even with the bug (0/2 == 0)."""
        assert average([0]) == pytest.approx(0.0)

    def test_empty_raises(self):
        """Passing an empty list must raise ValueError."""
        with pytest.raises(ValueError):
            average([])


# ── is_palindrome ────────────────────────────────────────────────────────────

class TestIsPalindrome:
    def test_simple_palindromes(self):
        assert is_palindrome("racecar")
        assert is_palindrome("level")
        assert is_palindrome("madam")

    def test_non_palindromes(self):
        assert not is_palindrome("hello")
        assert not is_palindrome("world")

    def test_case_and_punctuation(self):
        """Checks ignore-case and ignore-non-alnum behaviour."""
        assert is_palindrome("A man a plan a canal Panama")
        assert is_palindrome("Was it a car or a cat I saw?")


# ── factorial ────────────────────────────────────────────────────────────────

class TestFactorial:
    def test_base_cases(self):
        assert factorial(0) == 1
        assert factorial(1) == 1

    def test_small_factorials(self):
        assert factorial(5) == 120
        assert factorial(6) == 720

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-3)
