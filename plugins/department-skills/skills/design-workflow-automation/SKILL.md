---
name: design-workflow-automation
description: "Design a sales or marketing automation with source-to-destination mapping, replay-safe writes, failure routes, tests and a cutover plan. Use for CRM syncs, lead routing, form handoffs, n8n, Zapier or Make."
---

# Design a GTM automation

Start with a plain-language description of what happens today and what should happen next. Identify who owns the source and destination, the expected volume and timing, and which destinations are authorized. If the requester lacks a schema or platform version, use the field labels visible in one redacted example, or mark proposed field names as provisional. Return a flow the operator can review on paper and the exact sample or platform detail its implementer needs to verify each unresolved mapping. A platform export and credentials are unnecessary for that first pass. Distinguish the authority to design or test a flow from approval to activate it. Credentials appear only as references to the platform's credential store.

1. Describe the event sequence and the exact success condition including which side effects belong to the job. Give each field its source, type, normalization, required/default behavior and destination. Record validation failures before destination writes. Route missing required identities, conflicting IDs and unsupported schema versions to review.
2. Separate identities. A stable source **event ID** follows the same event through retries. A stable **business object ID** locates the destination record. Each side effect has its own deduplication key (e.g. source event ID + effect name). A fresh attempt ID is for logs only. Prefer immutable provider IDs over mutable email addresses. Scope IDs to the tenant or source that issued them. At intake, atomically store the first event's canonical business payload or its fingerprint alongside its identity. Exclude retry metadata such as arrival time. A redelivery with the same identity and content can resume. If its business content differs, retain both versions, hold outstanding effects and ask the source owner to resolve the collision. Inventory any effects already applied before releasing the hold.
3. Specify the destination's unique constraint, atomic upsert or idempotency support and what happens when simultaneous workers see the same key. If multiple effects are required, record each completion durably. For a timeout after submission, check destination receipts or use its idempotency guarantee. When acceptance is unknown and duplicate effects would matter, hold for reconciliation. A boolean set before or after an external call alone cannot guarantee exactly-once delivery.
4. Distinguish transient throttling/timeouts (bounded backoff and retry), permanent invalid inputs (review), and authorization/configuration failures (pause and alert the owner). Record attempt ID, event ID, step, status and destination receipt, with appropriate data minimization. Specify replay boundary, failure queue, incident owner, and how to stop unattended writes.
5. Deliver node-by-node spec or importable workflow plus a field map and acceptance table. Produce importable JSON only for a known installed platform/version, verify import in an isolated environment if available and state whether tested. Cover duplicate/concurrent delivery, changed record, out-of-order update, malformed input and lost acknowledgment after a write. Model expected counts with fixture IDs. Live activation requires the system owner's decision and monitoring destination.

### Dispatch after a worker loses its lease

Specify what another worker may do when a lease expires. A new lease proves who owns the queue now; it cannot prove the previous worker never submitted an external write. For an append-only effect, persist send intent before dispatch. Expiration after intent routes the event to reconciliation unless the destination safely deduplicates or provides proof of absence. If a paused worker could resume, fence it at the destination when supported or require an operator to quiesce the old worker before a manual retry. Test the state at each crash point, including the interval between intent and the call. [Use the crash-point drill](examples/crash-points.md).

[Design and check a two-effect CRM handoff](examples/practice.md).

## Try it on your work

A description or screenshot of the handoff you want to automate. Add a sample record if available.

> Design this workflow so the team can build and test it. Map the fields and show what should happen on a retry, duplicate or partial failure.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `design-workflow-automation.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
