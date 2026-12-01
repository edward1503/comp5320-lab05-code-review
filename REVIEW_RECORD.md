# Lab 05 individual review record

**Sinh viên** Nguyễn Đôn Đức · **MSSV** `V202603342`

- [Open GitHub pull request #1](https://github.com/edward1503/comp5320-lab05-code-review/pull/1)
- Reviewed implementation commit `1fccd8a8ca6a9a12fd62d968310f6eaec41ca8f9`
- Reviewer scope: author-side checklist prepared with OpenAI Codex assistance. Independent approval is pending.

## Eight-point checklist

| Category | Status | Evidence |
| --- | --- | --- |
| Correctness | Pass | [`app.py:15–25`](src/tasks_api/app.py#L15-L25) converts a one-based page to a zero-based offset and slices the result. Default, second, partial, and empty pages return the expected IDs. |
| Tests | Pass | [`test_tasks.py:17–65`](tests/test_tasks.py#L17-L65) retains the three starter tests and adds 10 HTTP regression cases. The [local fix run](evidence/local-fixed.txt) shows 13 passing cases and 100% source coverage with an 80% gate. |
| Design | Pass | [`app.py:15–25`](src/tasks_api/app.py#L15-L25) validates HTTP input at the route and keeps slicing in the existing helper. The task model and list response contract stay intact. |
| Readability | Pass | [`app.py:15–17`](src/tasks_api/app.py#L15-L17) names the offset `start` and expresses the calculation directly. Ruff lint and format checks both pass. |
| Security | Pass | [`app.py:22–23`](src/tasks_api/app.py#L22-L23) bounds the result size to 100 items and rejects invalid input. Bandit runs over `src/` with a medium-or-higher severity gate and reports no findings in its selected scope. |
| Performance | Pass | [`app.py:15–17`](src/tasks_api/app.py#L15-L17) indexes directly into the existing list and copies only the requested slice, at most 100 items. The large out-of-range case returns an empty list. |
| Error handling | Pass | FastAPI rejects invalid page and size values before calling the helper. [`test_tasks.py:29–31`](tests/test_tasks.py#L29-L31) checks page zero and [`test_tasks.py:51–65`](tests/test_tasks.py#L51-L65) checks the invalid parameter location for the other 422 responses. |
| Documentation | Pass | The [README](README.md#api-contract) documents defaults, bounds, empty pages, and reproducible checks. The PR includes what changed, why, and how to test it. |

## Tagged findings on the defective starter

1. `[must]` The starter computes `start = page * size`. The [baseline implementation](https://github.com/edward1503/comp5320-lab05-code-review/blob/8ab15e1a142ae4752dd15f8b7210ad8f12af92d1/src/tasks_api/app.py#L15-L19) therefore begins the default page at ID 51 and page 2 with size 20 at ID 41. Both mismatches appear in the [local baseline log](evidence/local-baseline.txt). Use `(page - 1) * size`.
2. `[must]` The starter's route accepts page zero, and the helper returns `None` from a function declared to return `list[Task]`. The same baseline log shows both mypy's return-type diagnostic and a FastAPI response-validation error. Validate the query at the route so the client receives HTTP 422.
3. `[question]` Should a well-formed page beyond the data return 404 or an empty array? The handout permits an empty array. The slice gives HTTP 200 with `[]`, which keeps the documented response shape. [The regression cases](tests/test_tasks.py#L34-L48) cover the partial last page and two pages beyond it.

## AI review comparison

- **Tool and input.** OpenAI Codex (GPT-6), using the [lab review prompt](AI_REVIEW_PROMPT.md) and the [actual implementation diff](https://github.com/edward1503/comp5320-lab05-code-review/compare/8ab15e1a142ae4752dd15f8b7210ad8f12af92d1...64866384733f19803c11320b95539eec97e44c3c). The review checked all eight categories against the diff.
- **`[question]`** `app.py:15–17` allows any valid positive page. Could an offset larger than Python's native slice index range raise an exception instead of returning `[]`? The initial diff tested page 4 only. The review suggested probing `/tasks?page=100000000000000000000&size=100` before considering an upper page limit.
- **Verification and comparison.** The added request test returned HTTP 200 with an empty array under Python 3.11. The reviewer correctly identified a gap in how far the out-of-range case was tested. The observed result resolved the concern about an exception, so the fix retains the handout's unrestricted positive page range. See [the test case](tests/test_tasks.py#L34-L48) and [its passing result](evidence/local-fixed.txt).
- **`[nit]`** The initial diff left the starter README without a table of the final HTTP contract. The updated [README](README.md#api-contract) now gives the expected success and error responses.

## Unsafe AI incident analysis

| Unsafe change | Impact on the evidence | Engineering repair | Preventive control |
| --- | --- | --- | --- |
| Skip the page-zero test | The pipeline could miss the error that turns a bad request into a response-validation failure. | Add `Query(ge=1)` and keep the active HTTP 422 regression. | Require review for new skip markers and inspect the CI test summary for unexpected skips. |
| Lower coverage from 80% to 60% | More unexercised source can pass the policy in later changes. The baseline already had 100% coverage while all three starter tests failed, so coverage also needs meaningful cases. | Keep the 80% threshold and add boundary tests that assert status and response contents. | Require approval for gate changes and keep the threshold in the required workflow. |
| Add a blanket type ignore | It suppresses the mismatch between `None` and the declared response type, hiding a failure that also affects the API. | Reject invalid parameters before selection and have the helper always return `list[Task]`. | Require strict mypy and lint blanket ignores. Review any narrowly scoped exception with supporting evidence. |

## Reflection

A green pipeline shows that the configured checks passed for one revision and environment. It cannot establish that the checks capture every requirement. The starter made this concrete because it reached full line coverage while all three API tests failed. I checked the AI review against the actual diff, then reran the request with a page large enough to go beyond the native slice index range. The endpoint returned HTTP 200 and an empty array, so a new upper limit would have restricted a valid request without solving an observed problem. Human judgment is still needed to interpret ambiguous requirements, choose assertions that reflect user-visible behavior, and decide whether proposed changes preserve the purpose of the quality gates.

[Chapter 5 review checklist and quality gates](https://book.agentic-swe.dev/chapter_5.html)
