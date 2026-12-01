# COMP5320 Lab 05 | Tasks API

**Sinh viên** Nguyễn Đôn Đức · **MSSV** `V202603342`

The pagination repair is on `lab05-pagination`. The `main` branch preserves the defective starter for comparison.

## API contract

`GET /tasks` returns an array of task objects with `id`, `title`, and `completed` fields. Page numbers start at 1. The default page is 1 and the default size is 50. Both query parameters must be integers, with `page >= 1` and `1 <= size <= 100`. Invalid query parameters return HTTP 422.

| Request | Expected result |
| --- | --- |
| `/tasks` | IDs 1–50 |
| `/tasks?page=1&size=20` | IDs 1–20 |
| `/tasks?page=2&size=20` | IDs 21–40 |
| `/tasks?page=3&size=50` | IDs 101–120 |
| `/tasks?page=4&size=50` | HTTP 200 with `[]` |
| `/tasks?page=0`, `/tasks?size=0`, `/tasks?size=101` | HTTP 422 |

## Reproduce the checks

Use Python 3.11 in a fresh virtual environment. On macOS or Linux, run `python3.11 -m venv .venv` and `source .venv/bin/activate`. On Windows PowerShell, run `py -3.11 -m venv .venv` and `.venv\Scripts\Activate.ps1`.

```sh
python -m pip install -r requirements-dev.txt
ruff check .
ruff format --check .
mypy src/ --strict
pytest -q --cov=src --cov-fail-under=80
bandit -r src/ -ll
```

To run the API, use `uvicorn tasks_api.app:app --app-dir src` and open `http://127.0.0.1:8000/docs`.

## Review and evidence

- [Review record](REVIEW_RECORD.md) includes the eight-point checklist, AI review comparison, incident analysis, and reflection.
- [Run links, commit SHAs, and logs](evidence/README.md) document the initial failure and verified fix.
- [GitHub Actions workflow](.github/workflows/quality.yml) runs the three mandatory gates on GitHub. The completed [GitLab configuration](.gitlab-ci.yml) uses the course's pinned image and dependencies. Running it on GitLab requires the course project and runner.
