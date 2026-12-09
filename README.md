# gideon_ETL

ETL pipeline that extracts data from the Gideon Online API, transforms it, and loads it into a database.

- **Data source:** Gideon Online API — <https://api-doc.gideononline.com/>
- **Refresh cadence:** the source database is updated several times a day, so the pipeline runs on a recurring schedule rather than once.

## Overview

The pipeline follows the classic Extract → Transform → Load flow:

1. **Extract** — pull data from the Gideon Online API.
2. **Transform** — clean, validate and reshape the raw records.
3. **Load** — write the transformed data into the target database.

## Tech stack

- **Language:** Python
- **Package manager:** [uv](https://docs.astral.sh/uv/)
- **Linting / formatting:** [ruff](https://docs.astral.sh/ruff/)
- **Type checking:** [ty](https://docs.astral.sh/ty/)
- **Deployment:** Docker Compose, with a multi-stage Dockerfile (build stage with the full toolchain, slim runtime stage with only what the pipeline needs, to keep the final image small)

## Deployment

The project is deployed with Docker Compose:

```bash
docker compose up -d --build
```

The `Dockerfile` uses two build stages:

1. **Builder** — installs dependencies with uv and builds the project.
2. **Runtime** — copies only the resulting virtual environment and application code into a slim base image.

## Development

Requirements: Python and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
uv sync            # install dependencies
uv run ruff check  # lint
uv run ruff format # format
uv run ty check    # type check
```

## Contributing and branch protection

Two long-lived branches, both protected by repository rulesets:

- **`dev`** — integration branch. All feature work is merged here first.
- **`main`** — stable branch. Only receives finished work, promoted from `dev`.

Rules on both branches:

- Direct pushes are not allowed. All changes go through a pull request.
- Force pushes and deletion are blocked.
- Only **rebase** merges are allowed (no squash, no merge commits).
- Required status checks (lint, type check, and the pipeline tests) are planned to run on a **self-hosted runner** on the maintainer's machine. They are not configured yet.

Workflow:

1. Create a feature branch from `dev`.
2. Commit your changes and open a pull request **into `dev`**.
3. Wait for the checks to finish green, then rebase-merge into `dev`.
4. When `dev` is ready for release, open a pull request from `dev` into `main` and rebase-merge it.

## License

See [LICENSE](LICENSE).
