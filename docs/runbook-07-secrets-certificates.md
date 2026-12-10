# terms-service-v6 — Secrets and certificate management

Keep DocuSign integration credentials, JWT trust and database credentials separately scoped. Verify a test signing session and a read of its mapped terms when changing DocuSign credentials.

## Rotation and verification

ECS resolves configured Parameter Store or Secrets Manager references using the execution role at task launch. The task role governs AWS requests made by application code. Review the binding and custodian of each value before rotation. A replacement task resolves launch-time secret bindings. Stage compatible key or CA overlap where the protocol supports it, deploy through the normal workflow, verify the affected dependency and only then retire the old version.

For TLS, identify the termination point for each affected connection. Record the certificate identifier, expiry, issuer or CA version and renewal owner. Validate a fresh handshake after rotation. Keep private keys, parameter values and connection strings in their managed stores.

Attach the approved rotation record, UTC change time and post-change verification to the restricted audit case. The rotation interval and next due date require the custodian’s current record.

## References and evidence

- [deploy/README.md](../deploy/README.md) · [scripts/deploy.py](../scripts/deploy.py)
- [src/terms.controller.ts](../src/terms.controller.ts)
- [Production target selection](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/prod.json)
- [Restricted infrastructure evidence](https://github.com/topcoder-platform/v6-services-iac/blob/dee28e8a34b08f5c049c863f49560f96f01b7ae7/services/terms-service-v6/deploy/prod-runtime.json)
