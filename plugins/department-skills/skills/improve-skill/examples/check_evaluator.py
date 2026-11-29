"""Run synthetic numeric cases in the original Q1 contract."""
from decimal import Decimal, ROUND_HALF_UP


def q1(old, new, out):
    return out["alert"] == (Decimal(out["display_pct"]) >= Decimal("5.0"))


def q2(old, new, out):
    # Inputs to Q1 are valid positive-base prices given as decimal strings.
    return out["alert"] == ((Decimal(old) - Decimal(new)) * 100 >= Decimal(old) * 5)


def s3(old, new):
    old, new = Decimal(old), Decimal(new)
    percent = (old - new) / old * 100
    return {
        "display_pct": str(percent.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)),
        "alert": (old - new) * 100 >= old * 5,
    }


cases = [
    ("R9", "100.00", "95.04", {"display_pct": "5.0", "alert": False}, True),
    ("R10", "100.00", "95.00", {"display_pct": "5.0", "alert": True}, True),
    ("ordinary decrease", "80.00", "78.00", {"display_pct": "2.5", "alert": False}, True),
    ("false alert on different base", "250.00", "237.59", {"display_pct": "5.0", "alert": True}, False),
]
for case, old, new, artifact, expected in cases:
    replay = s3(old, new)
    before, after = q1(old, new, artifact), q2(old, new, artifact)
    print(f"{case} | source={old}/{new} | artifact={artifact} | policy_replay={replay} | Q1={before} | Q2={after} | expected={expected}")
    assert after == expected
    assert replay["alert"] == artifact["alert"] if expected else replay["alert"] != artifact["alert"]
