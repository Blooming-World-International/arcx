# Privacy and data protection

How ARC<sub>x</sub> handles children's personal data, measured against Kenya's **Data Protection Act, 2019** and the guidance of the **Office of the Data Protection Commissioner (ODPC)**.

!!! note "Not legal advice"
    This page describes what the software does. It is not legal advice, and it doesn't make anyone who runs ARC<sub>x</sub> compliant on its own. A school or county using it should have it reviewed by its data protection officer or a lawyer.

## Who is responsible

ARC<sub>x</sub> is open-source software made by its contributors. **The contributors never receive, hold or process any learner data**: there is no ARC<sub>x</sub> server, account or cloud. Whoever installs and runs it decides what data goes in it, and is the **data controller** under the Act:

- **A school** running a hub (a laptop, desktop or Raspberry Pi) for its classes.
- **A parent** running it at home for their own children.
- **A county** running the optional county service, which receives class summaries from hubs.

## Status

Use the [pilot privacy checklist](PILOT_PRIVACY.md) to record decisions and test deletion.

| Step | Status |
| --- | --- |
| ODPC registration of a data controller running ARC<sub>x</sub> | **Not done yet.** Each school or county that uses it for its learners must register as the Act and its registration regulations require |
| Data Protection Impact Assessment (DPIA) | **Not done yet.** Needed before the first school pilot, and before any county export is switched on |
| County data-sharing agreement | **Not done yet.** County export stays off until it exists (see below) |

## What ARC<sub>x</sub> stores, and where

The hub keeps learner records in SQLite. A browser can also hold unsent answers in `arcx-outbox`. Home practice stores a learner code, nickname, avatar, exercises and progress in `arcx-home-practice` on the phone. Answers sync to the hub when it becomes reachable. Before handing a device to another family, confirm that answers have synced, then clear the site's browser data. Clearing it early can lose answers. Include these devices, database backups and exported files in deletion requests.

**AI questions.** Some questions go to Ollama as typed. Keep `OLLAMA_BASE_URL` at its default (`http://localhost:11434`) and use a locally running model. A remote endpoint or cloud model can disclose free text, including personal details typed by mistake. Check both settings before learners use the tutor. Core lessons work without Ollama.

| Data | Personal? | Why |
| --- | --- | --- |
| A nickname and an animal per learner (never a real full name), and the class | Yes, in context | So a child can find their card |
| 3 secret pictures per learner, a random id and a 6-character code | Yes, when linked to a learner | Signing in, and syncing answers from tablets |
| Answers, hints used, skills practised and mastered, placement and assessment results | Yes | Teaching: choosing the next skill and showing progress to the teacher |
| Grown-ups' PINs (hashed) | No | Keeping children out of the grown-ups' screens |
| Weekly class summaries (no names, ids or nicknames, nothing about fewer than 5 learners) | No | Only for the optional county export |

ARC<sub>x</sub> does not request real names, birth dates, photos, voices, locations, phone numbers or contact details, and has no telemetry, analytics or advertising. Full detail: [Child safety](CHILD_SAFETY.md#data-and-privacy).

## How it follows the Act

**Principles (section 25)**

- **Lawful, fair and transparent:** this page, the manuals and [Child safety](CHILD_SAFETY.md) say what is stored and why.
- **Purpose limitation and minimisation:** only what teaching needs. Nicknames instead of names; no free-text questions are kept.
- **Accuracy:** a teacher can re-run a learner's placement check, reset their progress, or move them to the right class.
- **Storage limitation:** learners are **deleted automatically at the end of their school year** (1 January), unless a teacher keeps the class (`ARCX_RETENTION`, on by default).
- **Integrity and confidentiality:** grown-ups' screens need a PIN, and each child's lessons need their secret pictures. On the Raspberry Pi hub image, the data is encrypted (LUKS2), so a lost card can't be read.
- **Data location:** verify where the hub, practice devices, model and any county server process data before deployment.

**Data protection by design and by default (section 41).** The defaults are the private ones:
- learner answers sync to the school hub when using a connected device;
- county export is off;
- automatic deletion is on;
- the AI runs on the device;
- read-aloud uses only on-device voices;
- the update check sends no learner data.

**Children's data (section 33).** The Act allows a child's personal data to be processed only with the consent of a parent or guardian, and in the child's best interests. ARC<sub>x</sub> keeps a child's data to the minimum, so the school can explain it simply to parents. **The school must get and record that consent** before making a child's card. ARC<sub>x</sub> doesn't record consent itself.

**The rights of the people concerned (section 26).** A grown-up with the PIN can:
- see a learner's data (Class progress, and **Download CSV**);
- correct it (re-run placement, move them to another class);
- delete it: reset a learner's progress, or delete the learner and everything about them (`DELETE /api/learners/{id}`).

**DPIA (section 31).** Processing children's data at a school calls for a DPIA. It is planned before the pilot (see Status above).

**Data breaches (section 43).** If a device holding learner data is lost or stolen, the data controller must notify the ODPC within 72 hours of becoming aware of it, where the Act requires. The encrypted Pi hub image, the PINs, nicknames and end-of-year deletion all reduce the harm such a loss can do.

## Files a hub's runner can make

- **Open data** (**School usage → Download open data**): class totals only, under the same rules as the county export below. Made to be published.
- **Answers as xAPI statements** (`python -m tools.xapi`, run on the hub, [spec](specs/xapi/v1.md)): one statement per answer, for a learning record store or research. Learners appear only as a code made for that export, which reduces direct identification but cannot rule out re-identification, but it is still **data about individual children**. Share it only for research, after a DPIA and under a data agreement.

The app never sends either file anywhere.

## The county export

The optional county export sends weekly class totals to a county server: no names, nicknames or learner ids, and nothing that counts fewer than 5 learners. It is encrypted to the county's key and signed by the hub.

It ships **switched off**. It needs both `ARCX_EXPORT=1` and the county's public key, and **neither may be set until the DPIA is done, the county is registered with the ODPC, and the county data agreement is signed.**

## Questions and concerns

For a concern about the software, open an issue on [GitHub](https://github.com/Blooming-World-International/arcx/issues) (leave out any personal data), or follow [SECURITY.md](https://github.com/Blooming-World-International/arcx/blob/main/SECURITY.md) for anything sensitive. For a learner's data, contact the school or county that runs the hub: they are the data controller. Anyone can complain to the ODPC at [odpc.go.ke](https://www.odpc.go.ke).
