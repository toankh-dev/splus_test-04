# Code generation report

- **0 verified**, 4 implemented but not executed, 0 still stubs, 0 not started (of 4 ids of the design); verified share 0%
- flows: 0 of 0 verified
- drift: 2 difference(s) between the code and the design (2 high)
- open: 0 assumption(s) of medium or high severity, 0 failed unit(s)

## Coverage

| category | total | verified | implemented, not executed | stub | not started |
|---|---|---|---|---|---|
| classes | 2 | 0 | 2 | 0 | 0 |
| methods | 2 | 0 | 2 | 0 | 0 |
| functions | 0 | 0 | 0 | 0 | 0 |
| endpoints | 0 | 0 | 0 | 0 | 0 |
| screens | 0 | 0 | 0 | 0 | 0 |
| screen_items | 0 | 0 | 0 | 0 | 0 |
| screen_events | 0 | 0 | 0 | 0 | 0 |

## Drift

| kind | id | severity | detail |
|---|---|---|---|
| missing_symbol | CLS-001.MTH-01 | high | ExecuteTestTemporaryProcessing.ExecuteTestTemporaryProcessing.run is in the design and not in the code |
| missing_symbol | CLS-002.MTH-01 | high | ExecuteDebugTemporaryProcessing.ExecuteDebugTemporaryProcessing.run is in the design and not in the code |

## Assembly (final unit)

- status: done
- files added: `start.sh`
- files removed: none
- stubs implemented: none
- verification: not run (no sandbox)

## Acceptance criteria that were not met

- `unit_01`: The tests that were written from the design pass.
- `final`: The project installs with `SETUP_ONLY=1 bash setup.sh`.

## Implemented, not executed

`CLS-001`, `CLS-002`, `CLS-001.MTH-01`, `CLS-002.MTH-01`
