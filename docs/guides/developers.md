# Developers and content authors

**Where:** the code on [GitHub](https://github.com/Blooming-World-International/arcx). These docs are also at [arcx.readthedocs.io](https://arcx.readthedocs.io/en/latest/) (`latest` follows `main`).

| To | Read |
| --- | --- |
| Run it from source, run the checks | [Setup](../SETUP.md) |
| Understand the parts | [Architecture](../ARCHITECTURE.md) |
| Call the backend, change settings | [API](../API.md) |
| Add or change skills (no coding) | [Skills](../SKILLS.md), [Curriculum](../CURRICULUM.md) |
| Build and sign content, audio or app packs | [Packs](../PACKS.md) |
| Ship a release | [Releasing](../RELEASING.md) |
| Pick up work | [Build plan](../BUILD_PLAN.md), [Roadmap](../ROADMAP.md) |
| Keep children safe in code and content | [Child safety](../CHILD_SAFETY.md) (required reading) |

The county service is its own project in `county/` ([README](https://github.com/Blooming-World-International/arcx/blob/main/county/README.md)). The roles and PINs are in `backend/services/hub_pin.py`; [Who uses what](../WHO_USES_WHAT.md) says who sees which screen.

## Publishing documentation

After a push to `main`, the CI job `docs` runs `make docs-build`. Once it passes, `publish-stable-docs` advances the `stable` branch to that commit. Read the Docs builds [stable](https://arcx.readthedocs.io/en/stable/) from this branch through the GitHub integration. This can put the guides ahead of the latest installer. Pull requests only validate the docs.

If a guide is missing, compare the commit in the CI run with the [Read the Docs build history](https://app.readthedocs.org/projects/arcx/builds/). Check that the `stable` version is active and tracks the `stable` branch. If a push failed, check branch rules and the workflow’s write permission, then rerun the failed job. If the branch is current but no build started, check the GitHub integration and trigger a build of `stable` in Read the Docs.
