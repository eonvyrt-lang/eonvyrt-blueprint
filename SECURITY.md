# Security policy and reporting

This repository is a planning proposal. It does not ship a compiler, runtime, scheduler, or deployable security control. Statements in its specifications and risk register are proposed requirements, not implemented protections or security guarantees.

## Reporting a concern

- Do not post exploit details, credentials, personal data, or other sensitive material in a public issue.
- For a confidential report about this repository, open its [Security/Advisories page](https://github.com/eonvyrt-lang/eonvyrt-blueprint/security/advisories) and select **Report a vulnerability**. GitHub private vulnerability reporting is enabled for this repository; the setting was verified on 2026-11-29 (`GET /repos/eonvyrt-lang/eonvyrt-blueprint/private-vulnerability-reporting` returned `enabled: true`).
- Use the [GitHub Issues page](https://github.com/eonvyrt-lang/eonvyrt-blueprint/issues) only for non-sensitive reports and discussion.
- This document does not provide a reporting channel for the separate private Eonvyrt implementation project. No private reporting route for that project is verified here; do not send its sensitive details to the public Blueprint issue tracker.

Include the affected file or component, impact, reproduction details safe to share, and any proposed mitigation. Do not assume that a proposal or issue has changed execution policy; changes to gates and controls require review and recorded evidence.

## Current limits

No security response SLA or supported-version policy is established. G0–G6 and all associated controls are proposals until implemented and independently verified. Do not deploy examples or treat them as executable artifacts.
