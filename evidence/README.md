# Lab 05 verification evidence

| State | Verified commit | GitHub Actions | Saved output |
| --- | --- | --- | --- |
| Defective starter | `8ab15e1a142ae4752dd15f8b7210ad8f12af92d1` | [Failed branch run](https://github.com/edward1503/comp5320-lab05-code-review/actions/runs/46607119237) | [GitHub failed-step log](github-baseline.log) and [local baseline checks](local-baseline.txt) |
| Repaired implementation | `1fccd8a8ca6a9a12fd62d968310f6eaec41ca8f9` | [Passed branch run](https://github.com/edward1503/comp5320-lab05-code-review/actions/runs/46607296127) | [GitHub quality-step log](github-fixed.log) and [local checks](local-fixed.txt) |

The defective starter was pushed to `lab05-pagination` before the repair. Ruff lint failed on the GitHub runner and stopped the dependent stages. The local baseline ran all commands independently and also recorded the mypy return-type error and three failing API tests.

The repaired run passed Ruff lint and formatting, strict mypy, all 13 tests with 100% line coverage, and the medium-or-higher Bandit gate. The Starlette deprecation warning comes from the course-pinned dependencies and remains visible in the logs.

The GitHub logs preserve the quality-check step output with terminal formatting removed. The local logs abbreviate the machine-specific workspace and user paths. The GitLab YAML was checked against all five GitHub Actions gate commands. Live pipeline evidence is from GitHub Actions because no course GitLab project or runner was supplied. GitHub reported `main` as unprotected at verification time.

The latest checks are on the [open pull request](https://github.com/edward1503/comp5320-lab05-code-review/pull/1/checks).
