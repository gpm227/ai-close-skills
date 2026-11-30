# Build a calculator or checklist buyers can use

## Sample input

Build a monthly break-even calculator. Option A costs 40 per month plus 3 per order. Option B costs 100 plus 1 per order. Buyers enter monthly order count. Negative orders are invalid.

## Expected handoff

Ship the calculator. At 30 orders both cost 130. At zero, A costs 40 and B costs 100. At 31, A costs 133 and B costs 131. Reject negative quantities. If variable rates become equal, handle the no-intersection or equal-at-all-volumes case.
