# PlantAI Forge

A website that brings the Sapkota Lab's plant image-analysis tools together in one place. You upload an image or video, pick a tool, and get measurements back.

**Status:** just getting started. Nothing to run yet.

## Tools we're connecting

| Tool | What it measures |
| --- | --- |
| [TomatoSeedCV](https://github.com/Sapkota-Lab/TomatoSeedCV) | Tomato seed count, size and shape from photos |
| [NeoPest](https://github.com/Sapkota-Lab/neopest) | Leaf area and possible disease area on strawberry leaves |
| [ActinTrackCV](https://github.com/Sapkota-Lab/ActinTrackCV) | Actin movement and angle in Arabidopsis cells under a microscope |

Each tool stays in its own repo. See [docs/tools.md](docs/tools.md) for what each one needs and gives back.

## First version (goal: June 2027)

1. Upload an image or video and pick a tool
2. Enter the scale, and mark the image if the tool needs it
3. Get measurements, with warnings if something looks wrong
4. Download the results as a CSV

We'll start with whole seeds in TomatoSeedCV, then add the other tools. See [docs/plan.md](docs/plan.md) for the stack, timeline and who is doing what.

## How it will work

```mermaid
flowchart LR
    Website["Website (React)"] --> Backend["Backend (FastAPI)"]
    Backend --> DB[("Database (PostgreSQL)")]
    Backend --> Files["Image storage"]
    DB --> Worker["Worker (Python)"]
    Files --> Worker
    Worker --> Tools["TomatoSeedCV, NeoPest, ActinTrackCV"]
    Worker -->|results| DB
```

This is the plan, not what's built.

## Timeline

| Month | Goal |
| --- | --- |
| January | Plan agreed, and everyone can run the empty app |
| February | TomatoSeedCV works |
| March | NeoPest works |
| April | ActinTrackCV works, and users can log in |
| May | Lab members test it |
| June | Fixes, user guide and handoff |

See [milestones](https://github.com/Sapkota-Lab/PlantAI-Forge/milestones) for progress.

## Running it on your computer

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and open.

```
docker compose up --build
```

Then open http://localhost:8000/health. You should see that the backend and database are both `ok`. The list of backend routes is at http://localhost:8000/docs.

Press `Ctrl+C` to stop it. There's no website yet, only the backend and database.

## Working on this

1. Pick an [issue](https://github.com/Sapkota-Lab/PlantAI-Forge/issues) from the current milestone and assign it to yourself
2. Make a branch, such as `16-database-tables`
3. Open a pull request into `main` and link the issue
4. Ask someone to review it before merging

Don't commit passwords, API keys or unpublished data.

| Label | Used for |
| --- | --- |
| `planning` | Decisions, design and coordination |
| `tools` | Connecting the three tools |
| `website` | Pages people see and use |
| `backend` | API, database, logins and hosting |
| `testing` | Checks and hand measurements |
| `later` | Not in the first version |
