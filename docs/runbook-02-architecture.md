# terms-service-v6 — Architecture diagram

Manages terms definitions, resource mappings and member agreements while preserving legacy /v5 contracts. DocuSign-backed terms also involve the callback receiver.

```mermaid
flowchart LR
    inputNode["Member and platform clients"] -->|"HTTPS"| serviceNode["terms-service-v6 on ECS"]
    serviceNode -->|"store definitions and agreements"| dep0["Terms PostgreSQL"]
    serviceNode -->|"create signing session"| dep1["DocuSign"]
    serviceNode -.->|"publish terms events"| dep2["Bus API"]
```

CircleCI promotes an image digest to ECS. The production manifest identifies the service, task family and container-to-image mapping.

## References and evidence

- [src/terms.service.ts](../src/terms.service.ts) · [src/docusign.service.ts](../src/docusign.service.ts) · [prisma/schema.prisma](../prisma/schema.prisma)
- [Production target selection](https://github.com/topcoder-platform/terms-service-v6/blob/89fb7cedbe2cacd137c16b8a0a1a1eeb134033c1/deploy/prod.json)
- [Restricted infrastructure evidence](https://github.com/topcoder-platform/v6-services-iac/blob/dee28e8a34b08f5c049c863f49560f96f01b7ae7/services/terms-service-v6/deploy/prod-runtime.json)
