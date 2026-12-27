# Project plan (draft)

Last updated December 27, 2026. The assignments and dates are assumptions until the team meets, so expect them to change.

## Goal

By June 2027, a researcher can open the website, upload an image or video, pick one of our three tools, and get measurements, warnings and a CSV download.

**Not in the first version:** automatic plant detection (#4), desktop apps (#9), new crops.

For what each tool needs and gives back, see [tools.md](tools.md).

## Stack

This is the same stack as HarvestDB, plus a worker, so the team only has to learn one setup.

| Part | What we plan to use | Why |
| --- | --- | --- |
| Website | React with Vite | Users need to click and draw on images |
| Backend | FastAPI (Python) | The three tools are also in Python |
| Database | PostgreSQL | Stores users, samples, jobs and results |
| Running the tools | A separate Python worker | Analysis can be slow, and the website shouldn't freeze while it runs |
| Images and videos | A storage folder, not the database or GitHub | Files are large, and some data may be unpublished |
| Setup | Docker | Runs the same on every computer and host |
| Checks | GitHub Actions | Runs tests on every pull request |

**How it fits together:** the website sends the image to the backend. The backend saves it and adds a job to the database. The worker picks up the job, runs the tool and saves the results. The website then shows them.

Each tool gets its own Python environment because their packages conflict.

**Options we looked at:** Shiny and Streamlit are quicker to start with, but marking images, logins and saved results would be harder to build as the app grows.

## Who does what

### Student developers

Caleb asked for backend work. The other assignments are guesses, so tell Leo if you'd rather do something else.

| Person | Main job | First task |
| --- | --- | --- |
| Leul Enquanhone | Connecting ActinTrackCV | Set up the empty app and the issues |
| Caleb Mpungu | Backend and database | Draft the database tables (#16) |
| Rudra Patel | TBD | TBD |
| Prabas Dahal | TBD | TBD |
| Kiara Johnson | TBD   | TBD |

Manoj Neupane has worked on TomatoSeedCV and may be able to answer questions about it.

### Project team

These roles come from the proposal.

| Person | Role | Ask about |
| --- | --- | --- |
| Dr. Manoj Sapkota | Project lead, seeds and breeding | Priorities, TomatoSeedCV results |
| Dr. Peizhong Ju | AI design and evaluation | Reviewing our design, how to test accuracy |
| Dr. Nicole Gauthier | Plant disease | NeoPest results |
| Dr. Tomo Kawashima | Microscopy | ActinTrackCV results |
| Dr. Jenalee Hinds | AI-literacy training, user experience | Training materials, user testing |
| Dr. Namrata Maharjan | Project coordinator | Schedules, sample data, hand measurements |

## Timeline

| When | Goal | Lead |
| --- | --- | --- |
| January | Everyone can run the empty app. Design and database agreed. | Leo, Caleb |
| February | TomatoSeedCV works from upload to results, for whole seeds | Prabas, Rudra |
| March | NeoPest works, including marking the ruler | Kiara, Rudra |
| April | ActinTrackCV works. Users can log in and see past results. | Leo, Caleb |
| May | Lab members try it. Results compared with hand measurements. | Kiara, everyone |
| June | Fixes, user guide, training materials, handoff | Everyone |

## Rules for results

- Always ask for the scale. Never fill in a tool's default.
- Save the tool version and settings with every result.
- Show a warning when something looks wrong.
- Don't call a tool accurate until we've compared it with hand measurements.

## Still to decide

- [ ] Where will the website be hosted, and what will it cost? (#6)
- [ ] Can people log in with their UK account? (#13)
- [ ] How many hours a week does each person have, and how much goes to HarvestDB?
- [ ] Who can provide hand measurements for each tool? (#14)
- [ ] Which images are we allowed to use and share?
- [ ] Has Dr. Ju reviewed the design?
