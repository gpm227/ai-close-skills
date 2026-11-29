# Two workers and one append-only SMS

> Design recovery for event A/42, effect SMS. A unique queue row can issue leases. The provider appends send requests, cannot search and accepts no idempotency key. Worker W1 holds the lease and may lose network access or resume late. W2 can acquire an expired lease. What can W2 do at each point? Show how the outcome changes for a separate receipt-searchable, atomically idempotent destination.

| Last durable evidence | W2 disposition | Why |
|---|---|---|
| Queued; W1 never acquired or persisted authorization to submit, conditional claim still required | W2 may claim and persist one intent, then attempt dispatch | Workers must be unable to submit without a current successful conditional intent transition. |
| W1 persisted intent; crash just before or after submission | Hold event. Stop/quiesce W1 before any operator action. No second automatic append. | Both crash points look identical to W2. Lease expiry cannot prove absence. |
| W1 stored successful receipt S9 | Finish from S9; no second append | The effect already has destination evidence. |
| Alternate destination atomically deduplicates A/42/SMS throughout the full retry window | W2 may look up or resubmit the same key under its documented contract | Check one destination receipt, even after loss of W1's response. |

Check the design by covering the “after intent, before submission” row. A design that says every pending SMS will eventually be sent exactly once needs a stronger provider contract. Holding this case may leave a customer without an SMS; report that delivery uncertainty to the operator.
