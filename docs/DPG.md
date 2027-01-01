# Digital Public Goods review

This self-assessment covers ARCx v0.23.2 as open-source educational software. It maps the [DPG Standard](https://www.digitalpublicgoods.net/standard) to evidence reviewers can inspect. Recognition is decided by the Digital Public Goods Alliance.

| Indicator | Evidence and limits |
| --- | --- |
| 1. SDG relevance | [SDG 4](index.md#sdg-4-quality-education) and the [curriculum](CURRICULUM.md) show how offline numeracy practice supports early learning. Learning outcomes still need evaluation in schools. |
| 2. Open licensing | [MIT code](https://github.com/Blooming-World-International/arcx/blob/v0.23.2/LICENSE), [CC BY 4.0 content](https://github.com/Blooming-World-International/arcx/blob/v0.23.2/CONTENT_LICENSE) and [third-party licences](DEPENDENCIES.md). The optional model is downloaded separately. |
| 3. Ownership | [Ownership and licences](index.md#ownership-and-licences) identifies contributors as owners. The [project repository](https://github.com/Blooming-World-International/arcx) records contributions and releases. |
| 4. Platform independence | [Source setup](SETUP.md) and [deployment options](CHOOSING_A_SETUP.md) describe how to run the tutor locally. Core lessons work without an AI service or county server. |
| 5. Documentation | [Installation](INSTALL.md), [architecture](ARCHITECTURE.md), [API](API.md) and [teacher guidance](manuals/teachers.md) cover deployment, maintenance and classroom use. |
| 6. Data extraction | [Export options](PRIVACY.md#files-a-hubs-runner-can-make) cover class totals and individual answer records. The [xAPI profile](specs/xapi/v1.md) describes the latter. Treat them as sensitive. |
| 7. Privacy and applicable laws | [Privacy](PRIVACY.md) describes data flows, responsibilities and outstanding deployment checks for Kenya. Each adopting organisation should review its own obligations. |
| 8. Standards and best practices | [Versioned specifications](specs/README.md) document CASE and xAPI. [Continuous integration](https://github.com/Blooming-World-International/arcx/blob/v0.23.2/.github/workflows/ci.yml) checks shipped examples and runs automated tests. |
| 9A. Privacy and security | [Child safety](CHILD_SAFETY.md) describes access controls, retention and county exports. Check local model settings and shared devices. Disk encryption on the Pi image does not cover family phones. |
| 9B. Harmful content | [Model safeguards](CHILD_SAFETY.md#model-behaviour) and [reporting instructions](CHILD_SAFETY.md#reporting-a-concern) cover generated content. A correct numerical result alone cannot guarantee safe wording. |
| 9C. Harassment | The tutor has no learner-to-learner messaging. Teachers should review visible nicknames on shared screens and handle bullying through school safeguarding procedures. Use the [code of conduct](https://github.com/Blooming-World-International/arcx/blob/v0.23.2/CODE_OF_CONDUCT.md) for contributor interactions. |

## Before a school pilot

Use fictional learners to test sign-in, offline answer sync, export and deletion on both the hub and a shared phone. Record the release, configuration and results without personal data. Complete the [privacy readiness checks](PRIVACY.md#status) before using real learner data. Keep county export disabled until the documented conditions are met.
