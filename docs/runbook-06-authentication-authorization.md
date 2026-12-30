# terms-service-v6 — Authentication and authorization

## Trust decision

The controller declares access metadata per operation. For example, terms reference search declares administrator access for humans and read:terms for machine callers. Agreement routes have their own policies.

## Verification

For an authorized test identity, compare the requested operation, caller class and target resource with the policy in the linked implementation. Verify an allowed case and the corresponding denial in a controlled environment. Retain the policy revision and outcome. Omit credentials, raw claims and personal identifiers from audit evidence.

## References and evidence

- [src/terms.controller.ts](../src/terms.controller.ts) · [src/auth.ts](../src/auth.ts)
- [Data flow and classification](runbook-04-data-classification.md)
