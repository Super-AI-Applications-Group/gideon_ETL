# gideon_ETL

> Working name. The project name is still under discussion and may change.

ETL pipeline that extracts infectious-disease data from the World Health Organization's Global Health Observatory (GHO) OData API, transforms it, and loads it into a database.

- **Data source:** WHO GHO OData API — <https://who.int/data/gho/info/gho-odata-api> (base URL `https://ghoapi.azureedge.net/api`)
- **Access:** public, no API key or login required.
- **Initial scope (v0.1):** HIV and malaria indicators (see the issue for the full list).
- **Refresh cadence:** the pipeline runs several times a day on a recurring schedule, to pick up new releases from the source.

## Overview

The pipeline follows the classic Extract → Transform → Load flow:

1. **Extract** — read indicators and their country-year observations from the GHO OData API, using `$filter`, `$top` and `$skip` for paging.
2. **Transform** — keep `NumericValue` as the numeric value, store the original `Value` text (it may contain ranges such as `580 [<500 - 660]`), and handle missing values.
3. **Load** — upsert the observations into the target database, so re-runs do not duplicate rows.

The base URL is set in configuration, not hardcoded, because the GHO host may change.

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
