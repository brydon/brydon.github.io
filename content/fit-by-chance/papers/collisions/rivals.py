"""Rule out the remaining two-prime rivals in the one-sided theorem.

Place radii.py alongside this file. This is separate from the check
of radicals through one million. Only integer bounds certify signs.
"""
from math import gcd
from radii import UNIT, power, bracket, polynomial, radicals


def certify():
    cases = [(a, b) for a in range(1, 7) for b in range(a + 1, 41)
             if a * b <= 40 and gcd(a, b) == 1]
    count = 0
    for m, ps in radicals(6000):
        if len(ps) < 4:
            continue
        lo, hi = bracket(m, polynomial(ps))[:2]
        w = power(hi, 1000) + 999
        for a, b in cases:
            low = UNIT - power(hi, a) - power(hi, b) - (a + b - 2)
            high = UNIT - power(lo, a) - power(lo, b) + w
            if not (low > 0 or high < 0):
                raise ArithmeticError(("unresolved", m, a, b))
        count += 1
    print("Radicals", count, "ordered exponent pairs", len(cases),
          "verified comparisons", count * len(cases))


if __name__ == "__main__":
    certify()
