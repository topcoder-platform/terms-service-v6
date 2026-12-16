# terms-service-v6 — Deployment and rollback

## Production promotion

1. Review the code and configuration promoted to master. Record the currently healthy task revision and image digest before promotion. The reviewed merge to master admits the production workflow. The deploy job follows the successful build without a separate CircleCI approval.
2. The production workflow builds the candidate and the deployment identity uses repository-bound OIDC. The deployer evaluates the candidate image and promotes the approved digest to ECS.
3. Follow service events to steady state. Compare the running image digest with the approved candidate, verify the task probe and exercise a representative read or worker outcome.

## Rollback decision and verification

If the rollout fails, inspect ECS deployment events and circuit-breaker status. Confirm which revision is actually serving. If operator action is required, the release owner can restore the last healthy compatible task revision through the approved ECS release process. Recheck task health, digest and the affected business operation.

A task rollback changes executable code. Evaluate schema compatibility, secret versions and external side effects before rolling back a release that has already processed writes or events.

## References and evidence

- [Production workflow](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/.circleci/config.yml) · [Production target selection](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/prod.json) · [Production deployment job](https://app.circleci.com/workflow/f2bc5107-18d8-49c8-b759-b4e8d9bb9aa6/job/3131cfcd-d185-42ab-8583-aaddb5d11966) · [Merged production PR](https://github.com/topcoder-platform/terms-service-v6/pull/45)
- [deploy/README.md](../deploy/README.md) · [scripts/deploy.py](../scripts/deploy.py)
- [Production task probe](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/health-checks.json)
