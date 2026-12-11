# Code generation report

- **0 verified**, 6 implemented but not executed, 0 still stubs, 0 not started (of 6 ids of the design); verified share 0%
- flows: 0 of 0 verified
- drift: 3 difference(s) between the code and the design (3 high)
- open: 1 assumption(s) of medium or high severity, 0 failed unit(s)

## Coverage

| category | total | verified | implemented, not executed | stub | not started |
|---|---|---|---|---|---|
| classes | 3 | 0 | 3 | 0 | 0 |
| methods | 3 | 0 | 3 | 0 | 0 |
| functions | 0 | 0 | 0 | 0 | 0 |
| endpoints | 0 | 0 | 0 | 0 | 0 |
| screens | 0 | 0 | 0 | 0 | 0 |
| screen_items | 0 | 0 | 0 | 0 | 0 |
| screen_events | 0 | 0 | 0 | 0 | 0 |

## Drift

| kind | id | severity | detail |
|---|---|---|---|
| missing_symbol | CLS-001.MTH-01 | high | TempModule.TempModule.run is in the design and not in the code |
| missing_symbol | CLS-002.MTH-01 | high | TempModule2.TempModule2.run is in the design and not in the code |
| missing_symbol | CLS-003.MTH-01 | high | TempModule3.TempModule3.run is in the design and not in the code |

## Assembly (final unit)

- status: done
- files added: `start.sh`
- files removed: none
- stubs implemented: none
- verification: not run (no sandbox)

## Acceptance criteria that were not met

- `unit_01`: The tests that were written from the design pass.
- `final`: The project installs with `SETUP_ONLY=1 bash setup.sh`.

## Critiques that the reviews left open

- `final`: [medium] start.sh remains non-executable (mode 100644). Although README.md now says to invoke it with bash start.sh, this is the same documentation-only workaround rejected in the previous review, and the earl

## Assumptions that are open

- `ASM-001` (high) Las tres funciones `run()` solo especifican que devuelven un `str`; no se define qué operación realizan, qué contenido debe tener la cadena ni qué errores o efectos secundarios pueden producir. Un programador no puede implementar correctamente su comportamiento sin una decisión del diseñador. Assume

## Implemented, not executed

`CLS-001`, `CLS-002`, `CLS-003`, `CLS-001.MTH-01`, `CLS-002.MTH-01`, `CLS-003.MTH-01`
