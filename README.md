![Repository Workflow banner](docs/banner.svg)

# SWYNEX Task 01: Repository Workflow

A branch workflow with a protected release path for a **simulated** delivery pipeline.

## Project structure

```text
.
├── .github/
│   ├── workflows/ci.yml          # CI and release path check
│   └── pull_request_template.md
├── data/                         # input and test files
├── docs/                         # banner, results, logs
├── scripts/validate.py           # data validator
└── README.md
```

## Workflow diagram

```mermaid
flowchart LR
    F[feature/*] -->|Pull Request| C1{CI passes?}
    C1 -->|No| F
    C1 -->|Yes| D[develop]
    D -->|Release PR| C2{CI + release path check}
    C2 -->|Fail| D
    C2 -->|Pass| M[main]
    M --> T[tag v1.0.0]
    H[hotfix/*] -->|Pull Request| C2
```

## Branches

| Branch | Purpose | Merges into |
|---|---|---|
| `main` | Release-ready, protected | (release) |
| `develop` | Integration | `main` |
| `feature/*` | New work | `develop` |
| `hotfix/*` | Urgent fixes | `main`, then `develop` |

## Protected release path

Ruleset on `main`: pull request required, `validate` status check required, force push and deletion blocked.

## Setup

1. Create a public repository and push these files to `main`.
2. Create `develop` from `main` and push it.
3. Add a ruleset on `main` with the settings above.
4. Work on `feature/<name>`, open a PR into `develop`, then `develop` into `main`.

## Run it

Needs Python 3. Tools: Git, GitHub Actions, Python standard library.

```bash
python scripts/validate.py data/practice-data.csv
```

## Input to output

`data/practice-data.csv` (unchanged input) → `scripts/validate.py` → `PASS`/`FAIL` log (output) → CI check → merge allowed or blocked

## Validation evidence

See [docs/validation-results.csv](docs/validation-results.csv) and the logs in [docs/logs](docs/logs).

## Assumptions and decisions

- The supplied data is **synthetic** (24 records, 5 fields). The original is kept unchanged.
- The `test-*.csv` files are synthetic examples created for testing.
- `run_id` is kept as text. Allowed values come from the values seen in the supplied data.
- `stage` is received, processing, shipped or complete; `status` is pending, open or closed.
- `duration_seconds` is whole seconds, 0 or more; `version` is `Version N`.
- Missing values are reported, never filled in.
- Zero required approvals, because this is a single-person repository.

## Limitations

- No real deployment happens.
- Duplicate records are not checked.
- A hotfix must be merged back into `develop` manually.

## Author

**Saniya Pathan**, DevOps Intern, SWYNEX Technologies
## Author

**Saniya Riyaj Pathan**, DevOps Intern, SWYNEX Technologies
