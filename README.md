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

`main` is protected by a repository ruleset:

- Direct pushes to `main` are not allowed. All changes go through a pull request.
- Force pushes and deletion of `main` are blocked.
- Required status checks (lint, type check, and the pipeline tests) run on a **self-hosted runner** on the maintainer's machine. Opening a pull request triggers the runner, which executes the checks and reports the result back to the pull request. Checks must pass before a pull request can be merged.

Workflow:

1. Create a branch from `main`.
2. Commit your changes and open a pull request.
3. Wait for the self-hosted checks to finish green.
4. Merge the pull request.

## License

See [LICENSE](LICENSE).
