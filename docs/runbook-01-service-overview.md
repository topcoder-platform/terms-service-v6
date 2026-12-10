# terms-service-v6 — Service overview

Manages terms definitions, resource mappings and member agreements while preserving legacy /v5 contracts. DocuSign-backed terms also involve the callback receiver.

CircleCI promotes an image digest to ECS. The production manifest identifies the service, task family and container-to-image mapping.

Reviewed against [`develop@eae8e5b6`](https://github.com/topcoder-platform/terms-service-v6/tree/eae8e5b60d44bccac78cf8d6f21b7597f840e4aa) and [`master@89fb7ced`](https://github.com/topcoder-platform/terms-service-v6/tree/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1) on 10 December 2026. The release job identifies the artifact deployed for a particular run.

## Runbook

- [Architecture diagram](runbook-02-architecture.md)
- [Service flow](runbook-03-service-flow.md)
- [Data flow and classification](runbook-04-data-classification.md)
- [API and Swagger reference](runbook-05-api-reference.md)
- [Authentication and authorization](runbook-06-authentication-authorization.md)
- [Secrets and certificate management](runbook-07-secrets-certificates.md)
- [Logging and monitoring](runbook-08-logging-monitoring.md)
- [L1 troubleshooting guide](runbook-09-l1-troubleshooting.md)
- [Deployment and rollback](runbook-10-deployment-rollback.md)
- [Backup, recovery and disaster recovery](runbook-11-backup-recovery-dr.md)
- [Vulnerability and patch management](runbook-12-vulnerability-patch-management.md)
- [Known risks and security exceptions](runbook-13-risks-exceptions.md)

## References and evidence

- [README.md](../README.md) · [.nvmrc](../.nvmrc)
- [Production workflow](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/.circleci/config.yml) · [Production target selection](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/prod.json) · [Production deployment job](https://app.circleci.com/workflow/f2bc5107-18d8-49c8-b759-b4e8d9bb9aa6/job/3131cfcd-d185-42ab-8583-aaddb5d11966) · [Merged production PR](https://github.com/topcoder-platform/terms-service-v6/pull/45)
