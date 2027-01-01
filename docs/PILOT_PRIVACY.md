# Privacy review before a pilot

**Status — pending local review.** This checklist records the technical controls and decisions to complete with a school or county. It does not certify legal compliance. Use fictional learners until the operator has approved the pilot. Keep signed records outside the public repository.

## Decision record

| Record locally | Responsible person |
| --- | --- |
| Deployment site, jurisdiction, named operator, purpose, age range, supported languages and alternatives for children who do not participate | School lead |
| Data inventory, necessity, lawful basis, parent or guardian information, authorisation process, rights requests, registration status and data protection impact assessment | Data protection lead |
| Device access, network isolation, retention periods, backup expiry, restoration procedure, incident contacts and response exercise | Hub administrator |
| Recipients, permitted indicators, risks of combining weekly reports, access roles, retention, withdrawal and county agreement | School and county leads |
| Remaining risks, safeguards, named owners, due dates, approval decision, signature and review date | Accountable operator |

## Checks to record with the release number

- **Model boundary.** Keep `ARCX_LOCAL_AI_ONLY=true`. Hub mode forces this setting. ARCx restricts Ollama to loopback, disables proxy inheritance and redirects for model requests, rejects cloud model names and checks GGUF metadata before chat. Metadata alone cannot prove how an external daemon behaves. Use a trusted local Ollama installation, block its outbound traffic after installation and test offline. Core lessons can run without the model.
- **Shared devices.** Delete a fictional learner while their phone is offline. Reconnect to the original hub and reopen the app. It checks saved practice on startup, focus and reconnection. A confirmed missing learner clears the saved batch. Queued answers to missing problems are discarded during sync. Confirm unrelated work still arrives. For lost or disconnected phones arrange local removal. Clear site data before reassignment after syncing unrelated work.
- **Migration backups.** Record the fictional learner's public UUID before deletion. From `backend/`, run `uv run python -m tools.check_deletion` and enter the UUID at the prompt. Exit zero means no matching learner row in the configured database or detected numbered migration snapshots. A match or unreadable backup requires review. Restrict affected copies, apply the agreed expiry policy and reapply deletions before restoring service. The command leaves files unchanged. It cannot verify external backups, filesystem remnants, USB media or xAPI exports. Inventory and review those separately.
- **County reporting.** Leave `ARCX_EXPORT` disabled until the [privacy prerequisites](PRIVACY.md#status) are met. With fictional records verify the [upgrade and withdrawal procedure](specs/class-summary/v2.md), ambiguous participation and delayed USB replay. Check that year-end retention has run. When export is on, outstanding summaries can delay deletion. Assign someone to clear that backlog and verify deletion within the approved period.
- **Safeguarding.** Exercise confidential incident reporting, child-friendly explanations, correction requests and a stop decision. Record any unresolved risk and its owner before authorising the pilot.
