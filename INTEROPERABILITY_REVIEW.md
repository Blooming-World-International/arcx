# ARCx readiness for public reuse and education data exchange

Reviewed commit `377a1a6` on 1 January 2027. Scope covers open-source software, the optional county service and their exchange formats. This is a repository assessment. The submitted application, live school deployments, external integrations and legal compliance were outside the verification scope.

## Decision

Continue the software DPG application. Position ARCx as an offline learning application with reusable education components. The strongest candidate for shared infrastructure is a curriculum catalogue and an aggregate reporting interface that other tools can use independently. Keep learner-level records local by default. A national learner identity system or central answer database is unnecessary for these use cases.

The [DPG Standard](https://www.digitalpublicgoods.net/standard) evaluates the core solution. The [UN DPI Safeguards](https://www.dpi-safeguards.org/) address design and operation of shared public infrastructure. The release gates below are engineering recommendations for ARCx. They do not confer recognition or establish universal DPGA requirements.

## Evidence against the DPG indicators

| Indicators | Evidence already available | Remaining evidence to collect |
| --- | --- | --- |
| 1, SDG relevance | [Curriculum](docs/CURRICULUM.md) and SDG 4 mapping | Publish pilot methods, participation barriers and learning results with safe aggregation. Distinguish measured outcomes from the design rationale. |
| 2–3, licensing and ownership | [Code](LICENSE), [content](CONTENT_LICENSE), [dependencies](docs/DEPENDENCIES.md) and contributor attribution | Name maintainers and release authority, document succession and decisions, and verify rights for every shipped voice, pack and curriculum asset. Record which optional models were tested. |
| 4–5, independence and documentation | [Installation](docs/INSTALL.md), [setup](docs/SETUP.md), offline lessons, optional model and county service | Have a second organisation install from a clean machine, operate without the model or Internet after setup, recover a backup and record any undocumented steps. Verify public evidence links against the actual release. |
| 6, extraction | [Specifications](specs/README.md), CASE, xAPI and aggregate exports | Publish a data inventory showing which fields are exported, excluded or recoverable. Demonstrate a migration with fictional data. Keep credentials and learner details out of public files. |
| 7 and 9A, data protection | [Privacy status](docs/PRIVACY.md#status), local storage, suppressed counts and signed county exchange | Complete deployment-specific reviews and the safeguards below. Keep county sharing off while prerequisites remain open. |
| 8, standards | [CASE import results](specs/skill-map/v1.md), [xAPI store and profile checks](specs/xapi/v1.md) and schema tests | Automate independent reader tests and publish results by release, format and consumer version. |
| 9B–C, content and harassment | [Safety rules and reporting](docs/CHILD_SAFETY.md), restricted learner interaction | Test inappropriate output and nickname abuse with educators across supported languages. Publish reporting, escalation, response targets and safe fallback procedures. |

## Before operational county reporting

### 1. Enforce the data contract at the receiver

[County import](county/county/imports.py) checks the signature, recipient, hub identity and outer version. It then stores item payloads without enforcing the [summary schema](specs/class-summary/v1.schema.json). A trusted sender can still have a software defect. The schema also cannot prove how many learners contributed to an average.

- County maintainers should validate the envelope, decrypted body and every item before writing. Enforce allowed fields, types, count limits, Monday dates, matching class/week references and unique references within a batch. Validate catalogue identifiers against the declared revision when available.
- Keep a strict field allowlist for private exchanges. Reconcile the [general advice to ignore unknown fields](specs/README.md) with the closed summary schema. Specify which extensions require a new version. Add a structured error code and field path without logging learner values.
- Acceptance test — a synthetic batch with one invalid record leaves both imports and summaries unchanged. Test unexpected personal fields, inconsistent totals, incorrect references and unsupported versions. Verify suppression at the producer using known synthetic cohorts.

### 2. Preserve uncertainty in county alerts

[Dashboard logic](county/county/dashboard.py#L58) treats every suppressed active count as low use. The [format](specs/class-summary/v1.md) defines this count as zero through four. At the default 50% threshold, four active learners out of five means 80% participation. The current code still flags the class. This can misdirect support.

Use three outcomes. When the count is suppressed, report low use only if even four active learners would be below the threshold. Otherwise show insufficient information. Keep exact small counts hidden in dashboards, downloads and logs. Test class sizes 5, 8 and 9 at 50% and equality at the threshold. Never use ambiguous alerts for sanctions.

### 3. Make retries, corrections and withdrawals predictable

[County storage](county/county/imports.py) orders replacements by the sender's creation time. Equal timestamps permit replacement in arrival order. Offline hubs may have inaccurate clocks. The current class-week specification documents replacement but lacks an explicit withdrawal operation.

Define a monotonic revision per hub and class-week, a withdrawal record and conflict handling for equal revisions with different content. Include a hub replacement procedure. Test duplicate files, clock rollback, USB and network delivery in opposite orders, and a corrected cohort dropping below five. Every delivery order should converge without restoring a withdrawn summary. Do not send the new small count.

### 4. Demonstrate privacy throughout the data lifecycle

Before a school pilot, the deploying organisation should complete the [documented privacy checks](docs/PRIVACY.md), confirm applicable obligations with its data protection lead and document who handles complaints and incidents. Include [queued answers](frontend/src/lib/outbox.js), [home practice](frontend/src/lib/homePractice.js), database backups, reports and model endpoints. Test reassignment of a shared device, deletion followed by offline reconnection, and backup restoration. Verify that local-only deployments keep typed questions local. Review whether comparing overlapping aggregates can reveal small groups before public release.

## Interoperability work for the next release

| Exchange | Current behaviour | Test that demonstrates reuse |
| --- | --- | --- |
| Curriculum | [CASE generator](backend/tools/case.py) derives UUIDs from skill codes. [xAPI](backend/tools/xapi.py) uses skill IRIs. Summaries use local codes. | Publish a versioned mapping of skill code, CASE UUID, xAPI activity IRI, language, curriculum revision and replacement history. Resolve every fixture across all three formats, including renamed and retired skills. Preserve old identifiers when documentation moves. |
| Answer events | A fresh key per export protects against linking learners across files. Regenerating overlapping windows can duplicate events. | Use a local batch ledger with covered interval, digest and acknowledgement. Retry the same protected file, warn on overlap and define late-answer handling. Import twice into an independent learning record store and verify unchanged totals. Avoid permanent cross-school learner IDs. |
| County reporting | School registration maps a hub key to a school label. Class IDs are local to the hub. | Agree a school code namespace with the reporting partner. Keep school identity separate from replaceable hub keys. Demonstrate two hubs for one school, two schools with the same label and hub replacement without double counting. |
| API and file compatibility | [CI](.github/workflows/ci.yml) checks shipped examples and tests. Independent tool checks are documented separately. | Publish an OpenAPI snapshot, schemas, valid and invalid fictional fixtures, version support periods and a change log. Fail CI on accidental incompatible changes. Run release tests against pinned OpenSALT and SQL LRS versions, recording counts and semantic comparisons. |

Start with offline files. Adopt [OneRoster](https://www.1edtech.org/standards/oneroster) only if a school information system needs roster exchange and the data flow has approval. Pilot a minimal CSV import with fictional identifiers, mapping errors and rollback. [CASE](https://www.1edtech.org/standards/case) file exchange can work without operating a CASE server. State exactly which versions and operations passed. Avoid certification claims without formal evidence.

## Evidence for a shared public service

1. **Public steward and operators.** Agree with a school or county partner who owns the catalogue, approves changes, funds maintenance, handles appeals and can transfer operation to a successor. Publish participation rules and an exit plan.
2. **Independent implementation.** Give a second team only public documentation and fictional fixtures. Ask them to consume the catalogue and produce an accepted aggregate without importing ARCx application code. Record discrepancies and publish the resulting compatibility matrix.
3. **Inclusion and resilience.** Test keyboard navigation, screen readers, offline recovery, language coverage and shared-device workflows with intended users. Agree service targets for recovery, support and sync delays. Run a restore drill and publish measured results.
4. **Accountability.** Establish a confidential safeguarding route, incident response exercises, an accessible correction process and periodic reviews with educators and families. Publish aggregate service performance and governance decisions without exposing children.

## Verification record

The five specification checks passed. The focused backend specification and export suites passed 16 tests and the county suite passed 19. Calling the dashboard function with five learners, a suppressed count and a 0.5 threshold returned true. The OpenSALT, SQL LRS and Persephone results above come from existing project documentation and were not rerun for this review. No real learner records were needed.
