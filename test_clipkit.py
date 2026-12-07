"""Run: python3 test_clipkit.py"""
from clipkit import *

near = lambda a, b: abs(a - b) < 1e-6
assert near(pct_of(15, 240), 36)
assert near(what_pct(30, 120), 25)
assert near(pct_change(50, 75), 50) and near(pct_change(80, 60), -25)
assert near(discount(200, 15), 170)
assert tip(100, 20, 4) == (120, 30)
assert near(convert(1, "mi", "km"), 1.609344)
assert near(convert(100, "c", "f"), 212) and near(convert(32, "f", "c"), 0)
assert near(convert(2, "lb", "kg"), 0.90718474)
try: convert(1, "kg", "m"); raise SystemExit("should fail")
except ValueError: pass
assert trim("  a   b \n\n c  ") == "a b\n\nc"
assert count("hi there\nyou") == "12 characters, 3 words, 2 lines"
assert CASES["sentence"]("hELLO wORLD") == "Hello world"
print("ok")
