---
name: prepare-ad-audience
description: "Prepare a customer list for ad matching. Get an upload file in the format your ad platform accepts, with a count of the customers left out and why."
---

# Prepare a customer list for ad matching

Get an upload file in the format your ad platform accepts, with a count of the customers left out and why.

## Audience records and destination

The approved customer segment, permitted advertising use, suppression list and current destination template.

Establish the exact destination, permitted purpose, eligible source records and accepted identifier types from its current import template. Use only first-party or otherwise explicitly authorized identifiers for this audience and destination. If authorization or specifications are missing, return a schema and exclusion counts and keep the file on hold. Apply opt-outs before transforming identifiers.

## Upload file and exclusions

Normalize each supported identifier according to the destination’s instructions. Hash locally with the specified algorithm when required. Keep pre-hashed SHA-256 values identified as such to avoid hashing twice. An MD5 digest cannot be converted into the original email’s SHA-256. Mobile ad identifiers (such as IDFA or AAID) require their own supported field and authorized source. Never fabricate a cross-device or personal-email match. Preserve the provenance of any permitted provider mapping from profile or email.

Deduplicate by the platform upload key while retaining a private source-ID crosswalk. Output only destination columns. Keep raw identities out of examples and summaries. Reconcile input rows to suppressed, unresolved and usable rows. Report distinct people only when the source can identify them. Count unique upload keys after comparing the actual values, including supplied digests. Validate format and length and check a known normalization fixture. Ask for explicit approval before upload. Report actual matched audience only when the destination returns it.

The file reconciles to eligible customers. The platform supplies the audience match rate after upload.

[Try the sample and compare your result](examples/practice.md).

## Try it on your work

The approved customer segment, permitted advertising use, suppression list and current destination template.

> Prepare this approved segment for the named ad platform and show which rows were excluded.
