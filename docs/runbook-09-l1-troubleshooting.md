# terms-service-v6 — L1 troubleshooting guide

## Initial triage

1. Record the UTC onset, affected operation, observed status and scope of impact. Identify the last successful request or event without collecting its payload.
2. Compare desired and running ECS task counts, deployment events and the latest task probe for `/v5/terms/health`. Determine whether the first failure coincided with a new task revision.
3. Correlate agreement, term version and envelope state with the receiver. Keep signer identities, session URLs and acceptance records in the restricted case.

## User returned from signing without recorded acceptance

A user returning from a signing session can precede receipt of the completion callback. Compare the envelope, member-term mapping and receiver transaction before modifying acceptance.

If the affected state remains ambiguous, escalate to the service on-call with the revision, time window, correlation reference and dependency observations. Route suspected disclosure or incorrect authorization to Security through the restricted incident channel. Leave write retries, replay and rollback with the incident owner.

## Read-only ECS triage

With the production account and region selected, obtain the cluster and service from the linked target. This query returns rollout counts without fetching task environment values.

```bash
aws ecs describe-services --cluster "$ECS_CLUSTER" --services "$ECS_SERVICE" \
  --query 'services[].{desired:desiredCount,running:runningCount,pending:pendingCount,deployments:deployments[].[status,rolloutState,runningCount,desiredCount]}'
```

A healthy primary deployment with continuing business failures directs the investigation to the request or consumer path. Repeated task starts or a failed rollout directs it to the service events, stopped reason and application log stream.

## References and evidence

- [Production task probe](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/health-checks.json)
- [src/terms.service.ts](../src/terms.service.ts) · [src/docusign.service.ts](../src/docusign.service.ts) · [prisma/schema.prisma](../prisma/schema.prisma)
- [Logging and monitoring](runbook-08-logging-monitoring.md)
- [Deployment and rollback](runbook-10-deployment-rollback.md)
- [Production target selection](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/prod.json)
