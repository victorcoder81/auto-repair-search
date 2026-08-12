# Source governance

Every adapter must document why collection is permitted and how the source should be treated.

## Allowed starting sources

- Public government APIs such as NHTSA, subject to their published terms and rate guidance.
- Public automotive PDFs whose redistribution or use is permitted.
- Locally hosted HTML fixtures that simulate pagination, retries, rate limits, malformed content, and blocked responses.

## Rules

- Check source terms, robots guidance, authentication boundaries, and rate limits before implementation.
- Identify the client honestly and use conservative concurrency, delays, backoff, and caching.
- Do not bypass CAPTCHAs, login, paywalls, access controls, or explicit prohibitions.
- Store the minimum necessary source data and keep provenance.
- Record fixture origin, license, checksum, and any transformation in `fixtures/README.md`.
- Prefer synthetic fixtures for adversarial cases.

An adapter is incomplete until its source-policy note, fixtures, contract tests, and data-contract impact are reviewed.
