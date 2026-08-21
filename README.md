# Bug-Fix Demo Repo 🐛🔍

A small Python project created for a **hackathon demo**, designed to be the
target for an AI agent that automatically finds and fixes logic bugs.

---

## What's Inside

| File | Purpose |
|------|---------|
| `mathutils.py` | Five pure math utility functions |
| `test_mathutils.py` | Pytest test suite (2-3 tests per function) |
| `requirements.txt` | Python dependencies (`pytest`) |

---

## The Hidden Bug

One function in `mathutils.py` contains a **deliberate logic bug**:

> **Function:** `average()`  
> **Bug type:** Off-by-one error in the denominator  
> **What it does:** divides the sum by `len(numbers) + 1` instead of `len(numbers)`, so the result is always smaller than it should be.  
> **Failing test:** `TestAverage::test_simple_average`

The goal is for an AI coding agent to:
1. Run `pytest` and see the failing test.
2. Inspect the source code.
3. Identify the off-by-one bug.
4. Apply the fix automatically.
5. Re-run `pytest` to confirm all tests pass.

---

## Quick Start

```bash
# 1. Create and activate the virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run tests (expect 1 failure before the bug is fixed)
pytest -v
```

---

## Functions in mathutils.py

| Function | Description |
|----------|-------------|
| `is_prime(n)` | Returns `True` if `n` is a prime number |
| `gcd(a, b)` | Greatest common divisor via Euclidean algorithm |
| `average(numbers)` | Arithmetic mean of a list (**contains the bug**) |
| `is_palindrome(s)` | Checks if a string is a palindrome (case-insensitive) |
| `factorial(n)` | Computes `n!` for non-negative integers |

---

*Built for the AI Bug-Fix Hackathon Demo.*
