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
assert quick("PERCENT 15 240") == "36"
assert quick("WHATPERCENT 30 120") == "25%"
assert quick("CHANGE 80 60") == "-25%"
assert quick("DISCOUNT 200 15") == "170"
assert quick("TIP 100 20 4") == "total 120, each 30"
assert quick("CONVERT 100 c f") == "212 f"
assert quick("UPPER hello there") == "HELLO THERE"
assert quick("TRIM   a   b ") == "a b"
assert quick("COUNT hi there") == "8 characters, 2 words, 1 lines"
assert quick("just normal text") is None and quick("PROMPT: hi") is None
print("ok")
