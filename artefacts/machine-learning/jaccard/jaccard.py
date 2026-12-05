"""Jaccard distance for the pathological test results (ML e-Portfolio activity).

Gender is a symmetric binary attribute, so it is left out. The other six
attributes are asymmetric: Y and P (yes, positive) are coded 1, N is coded 0.
The table also uses A, which the task does not define, so both readings are
computed: A as absent (0) and A as a positive finding (1).
"""
from itertools import combinations

from scipy.spatial.distance import jaccard

ATTRS = ["Fever", "Cough", "Test-1", "Test-2", "Test-3", "Test-4"]
PATIENTS = {
    "Jack": ["Y", "N", "P", "N", "N", "A"],
    "Mary": ["Y", "N", "P", "A", "P", "N"],
    "Jim":  ["Y", "P", "N", "N", "N", "A"],
}
PAIRS = [("Jack", "Mary"), ("Jack", "Jim"), ("Jim", "Mary")]


def encode(values, a_value):
    code = {"Y": 1, "P": 1, "N": 0, "A": a_value}
    return [code[v] for v in values]


def by_hand(x, y):
    q = sum(a == 1 and b == 1 for a, b in zip(x, y))
    r = sum(a == 1 and b == 0 for a, b in zip(x, y))
    s = sum(a == 0 and b == 1 for a, b in zip(x, y))
    return q, r, s, (r + s) / (q + r + s)


for label, a_value in [("A = absent (0)", 0), ("A = positive (1)", 1)]:
    print(f"\n{label}")
    coded = {n: encode(v, a_value) for n, v in PATIENTS.items()}
    for n, v in coded.items():
        print(f"  {n:<5}{v}")
    for p1, p2 in PAIRS:
        q, r, s, d = by_hand(coded[p1], coded[p2])
        assert abs(d - jaccard(coded[p1], coded[p2])) < 1e-12
        print(f"  d({p1}, {p2}) = ({r} + {s}) / ({q} + {r} + {s}) = {d:.2f}")
