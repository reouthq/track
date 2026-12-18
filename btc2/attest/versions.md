# Program versions

Every deployed version of the program, in order. The sealed configuration of each version is
hashed and anchored before deployment (Methodology, section 7). The record is one series across
versions; no metric is reset on a change of version. Version 1.0 was deployed before record inception,
before this rule applied, and its sealed configuration is anchored before record inception.

A version number says the class of the change that made it. A renewal raises the last place
(1.0 to 1.0.1) and a logic change the second (1.0 to 1.1). A change of Program is not a version: it
closes the record and opens a new one under a new name (Methodology, section 7).

Renewals and logic changes are made on the operator's own schedule. Each is tested against an
acceptance test declared before its results are known. One that passes is announced in this register
and deployed no earlier than seven days later.

| # | Version | Deployed (UTC) | Class | Sealed configuration hash | Anchor |
|---|---|---|---|---|---|
| 1 | 1.0 | 2026-12-16 | initial | `b60b2cfdb99276a2933e71c9b7de591c922d98760f852d853b2296460a9fb0ae` | `attest/2026-12-18-preregistration.md.ots` |
