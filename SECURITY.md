# Security policy and reporting

This repository is a planning proposal. It does not ship a compiler, runtime, scheduler, or deployable security control. Statements in its specifications and risk register are proposed requirements, not implemented protections or security guarantees.

## Reporting a concern

- Do not post exploit details, credentials, personal data, or other sensitive material in a public issue.
- The Blueprint issue tracker is enabled at [GitHub Issues](https://github.com/eonvyrt-lang/eonvyrt-blueprint/issues); use it only for non-sensitive reports and discussion.
- GitHub private vulnerability reporting for this repository is **not active**. It was checked on 2026-11-29 and GitHub returned `enabled: false`. There is currently no verified private route for a confidential report about this Blueprint. Do not disclose sensitive details publicly; maintainers must enable GitHub private vulnerability reporting or establish and verify another private channel before confidential reports can be accepted.
- This document does not provide a reporting channel for the separate private Eonvyrt implementation project. No private reporting route for that project is verified here; do not send its sensitive details to the public Blueprint issue tracker.

Include the affected file or component, impact, reproduction details safe to share, and any proposed mitigation. Do not assume that a proposal or issue has changed execution policy; changes to gates and controls require review and recorded evidence.

## Current limits

No security response SLA or supported-version policy is established. G0–G6 and all associated controls are proposals until implemented and independently verified. Do not deploy examples or treat them as executable artifacts.
