# sally-vmtest-sandbox

Disposable sandbox repo for testing Sally's VM worker fabric
(agentic coding on throwaway VMs). Coding agents clone this repo,
make small changes on a branch, and (when allowed) push / open PRs.

Nothing here matters — reset or delete at will.

## Layout

- `calculator.py` — a tiny module with deliberate room for improvement,
  so test tasks have something concrete to do.
- `tests/test_calculator.py` — a few pytest tests (some functionality
  is intentionally missing/naive; good fodder for AI stages).

## Running tests

```bash
python -m pytest
```
