# What's new

Changes in each release, in plain words. The full list of merged pull requests is on each [GitHub release](https://github.com/Blooming-World-International/arcx/releases).

## 0.25.0 (January 2027)

ARCx now links 54 practice skills to all 39 Grade 1–3 mathematics sub-strands. The [curriculum guide](CURRICULUM.md) identifies outcomes that still require classroom observation.

### Before you update

Upgrading from 0.24.0 requires no database migration or configuration changes. Existing skill IDs are preserved. Allow time for up to 16 placement questions. The new teacher-led activities do not affect placement or mastery.

If you use an earlier version, review the county service and local AI requirements in the 0.24.0 notes below before updating school hubs.

### Classroom activities and practice

- Teachers can [join and separate shapes in Grade 3](manuals/teachers.md#join-shapes-in-grade-3) using three offline figures. Learners can compare a shared edge with a single point of contact.

- The [Grade 3 place value board](manuals/teachers.md#build-three-digit-numbers-in-grade-3) shows hundreds, tens and ones as blocks and an expanded sum. Teachers can check each three-digit target offline.

- Teachers can run an [offline shop in Grades 1 and 2](manuals/teachers.md#pay-exactly-in-grades-1-and-2) to check exact payments using play money. The activity leaves learner scores unchanged.

- [Grade 3 shopping practice](manuals/teachers.md#give-change-in-grade-3) now includes KSh 200, 500 and 1,000 notes. Hints show how to count up to the next hundred.

- The teacher guide uses the detailed KICD headings for Grade 2 Number concept, Grade 3 Number activities and Grade 3 Position and direction. The [CASE import check](specs/skill-map/v1.md#imported-into-opensalt) now covers all 54 skills.
- [Grade 3 Position and direction](manuals/teachers.md#follow-directions-in-grade-3) adds interactive routes using straight, left and right moves. Placement can now sample one additional question on position.

- Grade 2 learners can [trace and redraw paths](manuals/teachers.md#draw-lines-in-grade-2), hide the guide and compare their drawing with the original. The app checks the number of straight or curved sections. Teachers assess the drawing.

- [Grade 1 pre-number activities](manuals/teachers.md#teach-pre-number-activities-in-grade-1) now include repeating patterns of lids. Learners choose the next size using picture buttons. The CASE map connects this skill to Grade 2 number patterns.

## 0.24.0 (January 2027)

This release adds offline mathematics practice for Grades 1–3, a curriculum guide for teachers and revised county reporting. The guide links 51 practice skills to 36 of 39 sub-strands.

### Before you update

**Upgrade the [county service](manuals/county.md) before school hubs.** Deploy the accompanying schemas and back up both databases before migrating. Receivers accept legacy files and [version 2](specs/class-summary/v2.md). Updated hubs send version 2.

- Local AI mode defaults to on and is required on shared hubs. Check the loopback address and local GGUF model before upgrading.
- The term assessment bank moves to version 2. Compare results only within the same grade and bank version.

### Mathematics

- [Grade 3 number games](manuals/teachers.md#play-number-games-in-grade-3) now cover first to twentieth. Learners identify a starred card and practise counting across rows of five. Placement still uses at most 15 questions.

- [Grade 2 number games](manuals/teachers.md#play-number-games-in-grade-2) let learners mark bundles of ten and loose sticks, then enter a numeral up to 100. Placement and the CASE map include this step before tens and ones.

- Grade 1 learners can [compare length, mass and capacity](manuals/teachers.md#teach-measurement-in-grade-1) with equal blocks and cups. Each row counts taps separately. Placement and the CASE export connect these comparisons to Grade 2 measurement.

- Grade 2 learners can [count equal measurement units](manuals/teachers.md#teach-measurement-in-grade-2) using tappable strips, weights and bottles. Placement and the CASE skill map connect these skills to Grade 3 calculations. The placement limit stays at 15 questions.

- Grade 3 learners can solve [measurement problems](manuals/teachers.md#teach-measurement-in-grade-3) offline in metres, kilograms and litres. Placement allows one extra question per eligible measurement topic, up to 15 questions overall. The CASE export includes all three new skills.

- Grade 3 learners can practise [three-digit addition and subtraction](manuals/teachers.md#teach-three-digit-arithmetic) offline with place-value diagrams, worked examples and feedback on missed exchanges. The CASE export includes the four new skills.

- Grade 2 and 3 learners can practise [multiplication and exact division](CURRICULUM.md#equal-groups-in-grades-2-and-3) with interactive arrays, sharing, countable bags, offline word problems and read-aloud symbols. The teacher guide and placement check include four new skills. The term assessment bank is unchanged by this addition.

- Teachers can browse [Grades 1–3 mathematics](CURRICULUM.md) offline by KICD sub-strand. Counting and clock practice now follow the revised 2024 progression.

### County and home practice

- County imports validate whole batches. Revisions order corrections and withdrawals even when USB files arrive late.
- [County dashboards](guides/county.md) distinguish low use from insufficient information for small classes.
- Saved home practice is checked on reconnection. Temporary sync failures keep answers queued. The [pilot checklist](PILOT_PRIVACY.md) covers deletion checks and backup review.

## 0.23.2 (December 2026)

A maintenance release that completes the transition of ARCx repository references to the Blooming World International organization.

### Before you update

Nothing to do. This release does not change the application, learner data, progress, classes or PINs.

### What's new

- **Corrected repository references:** Updated the application update service to use the official Blooming World International repository instead of the former personal GitHub repository.
- **Updated xAPI metadata:** The xAPI profile now identifies ARCx contributors as the author organization and links to the official organizational repository.
- **Consistent project identity:** Repository references in the application and machine-readable specifications now align with the project's organizational repository.
- **No application changes:** Existing functionality, learner records, progress, classes and PINs remain unchanged.

## 0.23.1 (December 2026)

A maintenance release marking ARCx's move from an individual GitHub account to the Blooming World International organization.

### Before you update

Nothing to do. This release does not change the application, learner data, progress, classes or PINs.

### What's new

- **Organizational repository:** ARCx now lives under the [Blooming World International GitHub organization](https://github.com/Blooming-World-International/arcx).
- **Updated documentation:** Repository references, links and project documentation now point to the organizational repository.
- **Project continuity:** Existing commit history, branches, contributors and release history are retained following the repository transfer.

## 0.23.0 (December 2026)

The app takes on the colours of its logo.

### Before you update

Nothing to do: learners, progress, classes and PINs are all kept.

### What's new

- **Purple, like the logo:** buttons, the question dots, "You are here" on the skill path and counted things are now the logo's purple (a light lilac in dark mode), and so are the browser bar and this documentation site. Green now means only "correct", and the second group of counters stays orange, like the x in the logo.
- **More checks of the open formats:** the CASE skill map was imported into [OpenSALT](specs/skill-map/v1.md#imported-into-opensalt) and read back unchanged, and the xAPI profile and statements passed [Persephone](specs/xapi/v1.md#checked-against-the-profile), Yet Analytics' profile validator.

## 0.22.0 (December 2026)

Open standards: the formats ARCx reads and writes are written down as versioned specifications, the skill map exports as CASE, and answers export as xAPI.

### Before you update

- **Schools:** nothing to do. Learners, progress, classes and PINs are all kept.
- **Other software using the API:** requests now take only a learner's `public_id`. The old number ids, deprecated since 0.19.0 and due to stop after 0.20, are refused (`422`). The app itself already uses `public_id` everywhere, including answers waiting on a tablet and home practice on a phone.

### What's new

- **Specifications:** the formats ARCx reads and writes are now [written down](specs/README.md), each with its own version and a JSON Schema: class summaries and open data, the skill map, content packs, the misconception catalogue, and an xAPI profile for answers. CI checks every shipped file against its schema.
- **The skill map as CASE** (`python -m tools.case`), for curriculum tools. It passes 1EdTech's own CASE 1.0 and 1.1 schemas ([how it was checked](specs/skill-map/v1.md#checked-against-1edtechs-schemas)).
- **Answers as xAPI statements** (`python -m tools.xapi`, run on the hub), for a learning record store or research. Learners appear only as a code made for that export. A real record store accepted them as xAPI 1.0.3 and 2.0 ([how it was checked](specs/xapi/v1.md#checked-with-a-learning-record-store)).

## 0.21.0 (December 2026)

Classes of their own, a warmer start for each lesson, a clearer teacher home, and open data.

### Before you update

Nothing to do: learners, their progress, classes and PINs are all kept. Learners who were in "My class" stay there until a teacher makes more classes and moves them.

### What's new

- **Teacher home:** one card each for teaching, learners and classes; the class at a glance at the top ("7 learners · 3 practised in the last 7 days"), with the switch for which class's cards this device shows; the whole learner list; and the new-card form folded behind **+ Make a learner card**. It fits a phone screen.
- **Forgotten PIN:** close ARCx and run `arcx --reset-pins`, then choose new PINs. Learners are kept. Tablets are switched off until then: tick **Let tablets and phones connect** again.
- **Classes screen:** make a class for each class on the hub, rename one, set its grade, or delete an empty one (under **For teachers and parents**). Before, every learner was in "My class". A learner can move to another class from their row on **Learners and their pictures**, keeping their progress.
- **Welcome back:** each session after the first starts with a short hello: the child's animal, their stars, the warm-up and today's skill, read aloud. One tap starts the lesson.
- **Open data:** whoever runs the hub can download a year of weekly class totals as a file to publish (**School usage**, then **Download open data**): no names or ids, and nothing that counts fewer than 5 learners. It works with sending to the county switched off.
- **New logo** in the app, the installers and the docs.
- **Download page** in the docs, with one-click links to the latest Windows installer, Linux package and Raspberry Pi 5 hub image.
- **Privacy and licences:** [Privacy and data protection](PRIVACY.md) (against Kenya's Data Protection Act 2019) and [Dependencies and licences](DEPENDENCIES.md). The code stays MIT; the learning content and docs are now marked CC BY 4.0.
- **Step-by-step manuals:** [a Linux computer as the hub](manuals/linux-hub.md), [teachers](manuals/teachers.md), [helping children use it](manuals/learners.md) and [parents](manuals/parents.md).

## 0.20.0 (December 2026)

A big release: ARCx becomes a school system. One computer, or a Raspberry Pi 5, serves a whole class on its own Wi-Fi, with sign-in for every child and grown-up, term assessments, content packs, home practice and an optional county dashboard.

### Before you update

Read this first if ARCx is already in use. Learners' progress is kept.

- **Learners will be deleted on 1 January unless you keep their class.** New: at the end of a class's school year, its learners are deleted (the empty class stays). Existing classes are given this school year, 2026, so **their learners are deleted on 1 January 2027**. To keep them, a teacher opens **Class progress** and presses **Keep the class** (from 1 October the screen warns). To turn this off for the whole computer, set `ARCX_RETENTION=false`. See [Child safety](CHILD_SAFETY.md).
- **Every learner gets 3 secret pictures** to sign in with, chosen at random when you update. Children can't start a lesson until a grown-up shows them theirs: under **For teachers and parents → Learners and their pictures**, or **Print the cards** to hand out.
- **Grown-ups always need a PIN.** The first time someone opens **For teachers and parents**, they choose one on that computer. A hub that already had `ARCX_ADMIN_PIN` keeps it.
- **County servers:** the dashboard password (`COUNTY_DASHBOARD_PASSWORD`) must be at least 16 characters, or the service won't start.

### For children

- **Their own sign-in:** tap your card, then your 3 secret pictures, in order. Nobody else can open your lessons. ([Learners](guides/learners.md))
- **Practice steps up** from small numbers to bigger ones within a skill, and a known skill is paused so time goes where it's needed.
- **Read-aloud recordings** in a real voice, with the computer's own voice as a fallback.
- **Home practice:** take 15 problems home on a phone and practise with no internet; the answers reach the teacher next time the phone is at school. ([Parents](guides/parents.md))
- More mistakes recognised and explained in every skill (at least 3 per skill), with wording teachers can edit.

### For teachers

- **Teacher and hub PINs** are separate, and every grown-up screen says whose it is. ([Teachers](guides/teachers.md))
- **This week:** a plan for the class, and a companion screen for teaching it.
- **Term assessments** from a fixed item bank, and a printable **term report**.
- **One class per device:** each tablet shows only its class's cards, set on the teacher's page.

### For whoever runs the hub

- **A laptop as the hub:** tick **Let tablets and phones connect** under **This computer**, reopen ARCx, and tablets on the same Wi-Fi or the laptop's hotspot open the address it shows. ([Running a hub](guides/hub-runner.md#a-laptop-or-desktop-as-the-hub))
- **A Raspberry Pi 5 as the hub:** a card image with its own Wi-Fi, a sign-in page that opens ARCx, an encrypted data partition and a system that survives power cuts. Not yet tested on a real Pi. ([Hub image](HUB_IMAGE.md))
- **Optional HTTPS**, so phones can keep the app and open it offline.
- **Content packs:** new stories, feedback lines, mistake wording, recordings and app updates from signed packs, by USB stick, with no internet. Roll back to the one before. ([Packs](PACKS.md))
- **Hub health** (storage, battery, uptime, last export) and **School usage** per class per week.

### For the county

- **County service:** registers hubs, imports their exports, and shows dashboards per school and class with low-use alerts. ([County staff](guides/county.md))
- **Exports** hold only weekly class summaries, never a learner's name, encrypted to the county's key and signed by the hub. Off until the data agreements are in place.

### Fixes

- The installed app reads its settings only after it knows where your data folder is.
- A restart (power cut, update) no longer signs every child out mid-lesson.
- On a shared tablet, one child's home practice can't be opened by others.
- The installed app bundles everything PyNaCl needs, so exports work outside a developer's computer.
- Assessments ask for the class's grade before starting.

## 0.19.1 and earlier

See the [releases page](https://github.com/Blooming-World-International/arcx/releases).