# Open the dashboards

The school app and the county service run separately. Teachers, parents and hub administrators start at the learner cards. County staff open a separate website with a separate password. A school PIN cannot open the county website.

## Choose the right address

| Setup | Open in the browser | How to start it |
| --- | --- | --- |
| Installed desktop app | The app window or the address printed at startup, normally `http://127.0.0.1:8765/` | Launch ARCx. See [installation](INSTALL.md). |
| Tablet on a school network | The address under **This computer** on the hub, including the scheme and port | Join the same network. Follow the [Linux hub manual](manuals/linux-hub.md) or [Pi image guide](HUB_IMAGE.md). |
| Built from source | <http://127.0.0.1:8000/> | Run `make start` from the repository root after [setup](SETUP.md). |
| Frontend development | <http://localhost:5173/> | Run `make backend` and `make frontend` in separate terminals. Port 8000 serves the API. |
| County service on this computer | <http://127.0.0.1:8010/> | Use the [county setup](manuals/county.md). Port 8010 is the example used here. |
| Deployed county service | The HTTPS address supplied by the county administrator | Open [County staff](guides/county.md) for a walkthrough. |

On a phone, `localhost` means the phone itself. Use the hub's network address instead. `0.0.0.0` is a server setting, never a browser address. The school app uses an in-app menu. Bookmark its home address and sign in to open the relevant screen.

## School and home screens

1. **Learner.** Tap a card and choose the three secret pictures. Open **My path** to see progress. See [helping learners](manuals/learners.md).
2. **Teacher.** At the bottom of the card screen select **For teachers and parents**. Enter the teacher PIN. Open **This week** for plans, **Class progress** for the mark book, or **Term report** for assessments. Choose the class you want to review. See the [teacher manual](manuals/teachers.md).
3. **Parent.** On the home computer use the same sign-in entry and the PIN chosen during setup. With one PIN you have both teaching and administration tools. See the [parent manual](manuals/parents.md).
4. **Hub administrator.** Enter the hub PIN through **For teachers and parents**. Open **School usage** for weekly practice and **Send to the county** for transfers. Use **Hub health** for storage, versions and last export. **This computer** shows network and AI settings. See [running a hub](guides/hub-runner.md).
5. Return to the learners before handing over the device. Check the role shown in the sidebar if a screen is missing.

## School configuration

On the installed app, choose the PINs on the hub computer during setup. For a source installation, edit `backend/.env` locally and restart the backend. Keep credentials out of Git.

| Setting | What to choose |
| --- | --- |
| `ARCX_ADMIN_PIN` | A private 4–8 digit hub PIN. With one PIN it opens both adult roles. |
| `ARCX_TEACHER_PIN` | Optional, 4–8 digits, different from the admin PIN. Setting it separates teaching from hub administration. |
| `ARCX_HOST`, `ARCX_PORT` | The launcher defaults to `127.0.0.1` and `8765`. For a shared school hub configure the admin PIN first. With Make, run `ARCX_HOST=0.0.0.0 ARCX_PORT=8000 make start` on the trusted school network. Make passes its own host and port values. |
| `ARCX_LOCAL_AI_ONLY` | Defaults to true and is forced on shared hubs. Use a trusted local Ollama server and a local GGUF model. The default address is `http://localhost:11434`. |
| `ARCX_EXPORT`, `COUNTY_URL` | Export defaults to off. See [connect a school](manuals/county.md#connect-a-school) for the public key, eligibility checks and upload URL. |

See the [pilot privacy checks](PILOT_PRIVACY.md) for offline practice, deletion, backups and local AI verification.

## County screens

Sign in at the county website. The browser asks for a username and password. The current service accepts any username and checks one shared dashboard password. Use a private browser window on shared computers and close all private windows when finished.

- **Overview** at `/` lists schools, last imports and low-use alerts for each class's latest reported week.
- **School detail** at `/schools/{school_id}` opens when you select a school name. The number comes from the county database. Use the link in the overview instead of guessing an ID.
- **All schools** returns to the overview. A school with no imported summaries can appear without class rows.

For an example with three classes, follow [Run the fictional demo](manuals/county.md#run-the-fictional-demo).
