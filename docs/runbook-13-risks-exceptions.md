# terms-service-v6 — Known risks and security exceptions

## Operational risk

A user returning from a signing session can precede receipt of the completion callback. Compare the envelope, member-term mapping and receiver transaction before modifying acceptance.

## Exception status

Formal acceptance requires the restricted Security exception register. No approval identifier, expiry or residual-risk sign-off for this scenario was established by this source review.

## Accountability

The service owner tracks mitigation and closure evidence. Security maintains any formal acceptance, affected environment and artifact, compensating control, review date and expiry. Confirm current status in that register for the audit period.

## References and evidence

- [src/terms.service.ts](../src/terms.service.ts) · [src/docusign.service.ts](../src/docusign.service.ts)
- [README.md](../README.md)
- [Vulnerability and patch management](runbook-12-vulnerability-patch-management.md)
