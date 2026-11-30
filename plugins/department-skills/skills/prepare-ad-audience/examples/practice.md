# Prepare a customer list for ad matching

## Sample input

The template wants lowercase trimmed email hashed once with SHA-256. A and B are two eligible rows with the same email in different case. C opted out. D has only an MD5 of a different email. E has a documented pre-hashed SHA-256 in the required format that differs from the A/B digest.

## Expected handoff

A and B yield one upload identifier. Exclude C and hold D. Preserve E’s digest unchanged. Three eligible usable rows produce two distinct upload identifiers. If the platform requests raw email instead, obtain eligible raw values and rebuild using that specification.
