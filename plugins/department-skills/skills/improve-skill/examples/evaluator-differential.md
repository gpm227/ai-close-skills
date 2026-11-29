# Run the original and corrected evaluator

> Owner policy P4 alerts at an unrounded decline of at least 5%; only the displayed percentage is rounded to one decimal, half-up. The old reviewer tests the displayed value. For numeric strings and a positive old price, identify the component to change and show the effect on both false acceptance and false rejection. Keep the skill release unchanged if the checker is the cause.

From the skill directory, run `python3 examples/check_evaluator.py`. Python standard library only. Each line shows the submitted artifact, the decision derived from P4, the two checker verdicts and the expected verdict. The script exits nonzero on a regression.

| Prices | Artifact | Old checker | Corrected checker |
|---|---|---|---|
| 100.00 → 95.04 | false, display 5.0 | reject | accept |
| 100.00 → 95.00 | true, display 5.0 | accept | accept |
| 80.00 → 78.00 | false, display 2.5 | accept | accept |
| 250.00 → 237.59 | wrong true, display 5.0 | accept | reject |

For ordinary positive inputs cross-multiply to avoid display rounding: `(old − new) × 100 >= old × 5`. This exercised check tests the alert field. Unknown prices, currencies and formatting require independently specified checks. A successful local run records no release or business outcome.
