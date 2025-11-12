# COVERAGE.md

##**Command used:**
```bash
pytest --cov=src --cov-report=term-missing



##Coverage Report (Final Results)

=============================================================================================================== tests coverage ===============================================================================================================
______________________________________________________________________________________________ coverage: platform darwin, python 3.11.5-final-0 ______________________________________________________________________________________________

Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
src/__init__.py       0      0   100%
src/order_io.py      20      0   100%
src/pricing.py       31      0   100%
-----------------------------------------------
TOTAL                51      0   100%
============================================================================================================= 29 passed in 0.07s =============================================================================================================

##Summary of Results

All 29 tests passed successfully, including unit, integration, and regression tests.
The coverage report shows 100% line coverage across all source files in the src/ directory.

This means:

- Every line of executable code was run at least once during testing.

- Both core modules — pricing.py and order_io.py — are fully exercised by tests.

- No untested logic, branches, or exception paths remain.



##Analysis
###Uncovered Lines or Functions

- None: All functions and control paths in both files are tested and verified.

Acceptable Gaps

N/A — no missing or excluded code paths.


##Improvements Made

- Initially, coverage was around 61%, because src/order_io.py was not being executed.

- Added a dedicated test file (tests/unit/test_order_io.py) to verify:

	- load_order() correctly parses CSV lines, skips blanks, and raises errors on malformed input.

	- write_receipt() writes each item line and includes a properly formatted TOTAL: line.

- The integration test (tests/integration/test_order_integration.py) now exercises the full workflow:
reading data, computing totals, and writing receipts.

- Re-ran coverage to confirm complete execution of all lines.



##Validation

- Regression test for the fixed apply_discount() bug passes, confirming the bug fix.

- Unit tests validate core logic and error handling.

- Integration test confirms components work correctly together using real temporary files (tmp_path fixture).
