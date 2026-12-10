# terms-service-v6 — Service flow

## Processing sequence

1. Resolve the requested terms and validate access for the target operation. For agreement operations, resolve the member, applicable terms and constraints.
2. Persist agreement state or initiate the DocuSign flow as applicable. Completion of an external signing session is reconciled through Terms Receiver.

## Failure at the boundary

A user returning from a signing session can precede receipt of the completion callback. Compare the envelope, member-term mapping and receiver transaction before modifying acceptance.

Correlate agreement, term version and envelope state with the receiver. Keep signer identities, session URLs and acceptance records in the restricted case.

## References and evidence

- [src/terms.service.ts](../src/terms.service.ts) · [src/docusign.service.ts](../src/docusign.service.ts) · [prisma/schema.prisma](../prisma/schema.prisma)
- [L1 troubleshooting guide](runbook-09-l1-troubleshooting.md)
