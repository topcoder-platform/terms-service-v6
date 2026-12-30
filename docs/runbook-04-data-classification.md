# terms-service-v6 — Data flow and classification

## Personally identifiable information (PII)

**DocuSign exchange.** For a signing session, the service looks up the member and supplies the signer’s first and last name, email, handle and applicable template fields to DocuSign. The recipient-view URL grants access to a signing session and requires restricted handling. [docusign.service.ts](../src/docusign.service.ts)

**Agreement records.** The terms database associates member IDs with envelopes, terms definitions, acceptance or bans. A generic terms document may be widely available while an individual’s signing or acceptance history remains restricted. [schema.prisma](../prisma/schema.prisma) · [terms.service.ts](../src/terms.service.ts)

## Data in motion

Resolve the requested terms and validate access for the target operation. For agreement operations, resolve the member, applicable terms and constraints. Persist agreement state or initiate the DocuSign flow as applicable. Completion of an external signing session is reconciled through Terms Receiver.

| Boundary | Data or operation | Handling |
| --- | --- | --- |
| Business data | Terms text and versions, member agreements, bans and signing-session references | Restricted legal and personal records. |
| Shared Terms PostgreSQL | Term versions, member acceptance, bans and envelope references | Preserve the link between a member's acceptance and its exact legal definition. |
| DocuSign and API clients | Signing-session URL or authorized terms and agreement fields | Protect session links and restrict individual agreement history. |
| Diagnostic record | Time, operation, status and redacted correlation reference | Internal operational data. Restrict access to any identifier that can be joined back to a person. |
| Authentication boundary | Credentials, tokens and signed capabilities used by this workload | Restricted. Keep values out of URLs shared for support, exports and scan evidence. |

## Persistence and disclosure

The controller declares access metadata per operation. For example, terms reference search declares administrator access for humans and read:terms for machine callers. Agreement routes have their own policies.

Use the classifications above as engineering handling guidance. The data owner supplies the applicable retention period and deletion schedule for each production store and export.

## References and evidence

- [prisma/schema.prisma](../prisma/schema.prisma) · [src/terms.service.ts](../src/terms.service.ts) · [src/docusign.service.ts](../src/docusign.service.ts)
- [Architecture diagram](runbook-02-architecture.md)
- [Backup, recovery and disaster recovery](runbook-11-backup-recovery-dr.md)
