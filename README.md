# Homework
- Name: Thao Huynh

## Question 1) Define the following unit, integration, and regression tests and when you would use each

- **Unit test:**  
  Developers test a **small, isolated piece of code** (a “unit”) such as a single function or class method.  
  Each unit test focuses on verifying that this piece behaves correctly given specific inputs.  
  **When to use:**  
  During development, before committing changes. It’s easiest to find and fix bugs when testing small, individual parts of your program (bottom-up testing).

---

- **Integration test:**  
  Checks how **multiple units or modules work together**.  
  **When to use:**  
  After unit tests pass, to verify that data and control flow correctly between components — for example, between your Flask routes, database, and service logic.

---

- **Regression test:**  
  Ensures that **new code changes do not break existing functionality**.  
  **When to use:**  
  After fixing bugs or adding new features. Regression testing confirms that older, already-working features still work as expected and that no new bugs were introduced.

---

## Question 2) Briefly explain pytest discovery (file/function naming) and what a fixture is

- **Pytest discovery:**  
  Pytest automatically finds and runs tests that follow naming conventions:
  - Test files are named `test_*.py` or `*_test.py`
  - Test functions are named `test_*`
  - Test classes are named `Test*` (without an `__init__` method)  
  Pytest scans these files and functions automatically. There is **no need to register them manually**.

---

- **Fixture:**  
  A **reusable setup and teardown function** that provides test data or resources.  
  Defined with `@pytest.fixture()`.  
  - Everything **before** the `yield` in a fixture runs **before** the test (setup)  
  - The value **after** `yield` is **given to the test**  
  - Everything **after** the `yield` runs **after** the test (cleanup)  

  Fixtures can create Flask apps, database connections, or temporary files and share them across tests with configurable scopes (`function`, `module`, `session`).

  **Example:**
  ```python
  import pytest
  from myapp import create_app

  @pytest.fixture()
  def app():
      app = create_app()
      app.config.update({"TESTING": True})
      yield app  # setup before, cleanup after

---

## Pytest Features Used

This project demonstrates several key pytest features:

- **`@pytest.mark.parametrize`** – Runs the same test function with multiple sets of inputs and expected outputs (used in most unit tests).  
- **`@pytest.fixture()`** – Provides reusable setup data, such as the `simple_price_list` used in bulk total tests.  
- **`pytest.raises()`** – Verifies that invalid inputs correctly raise expected exceptions (used in invalid input tests).  
- **`pytest.approx()`** – Allows comparison of floating-point values with small rounding differences (used for currency and discount calculations).  
- **`tmp_path` fixture** – Creates and cleans up temporary files automatically for integration tests that simulate reading/writing CSV and receipt files.

These features were used across unit, integration, and regression tests to make the test suite reusable, organized, and complete.

