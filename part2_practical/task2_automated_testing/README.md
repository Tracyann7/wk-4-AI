# Task 2: Automated Testing with Selenium

## Overview
This directory contains an automated testing suite for login functionality using Selenium WebDriver with Python.

## Files
- `login_test.py` - Main test script with automated test cases
- `summary.md` - Analysis of how AI improves test coverage (150+ words)
- `test_results.png` - Screenshot of test execution results (to be captured)
- `README.md` - This file

## Running the Tests

### Prerequisites
```bash
pip install selenium webdriver-manager
```

### Execute Tests
```bash
python login_test.py
```

### Capturing Screenshot
To capture test results screenshot:
1. Run the test script
2. Take a screenshot of the terminal output showing test results
3. Save as `test_results.png` in this directory

Alternatively, on Windows:
```bash
python login_test.py > test_output.txt
```
Then take a screenshot of the terminal window.

## Test Cases Included
1. ✅ Valid credentials login (positive test)
2. ✅ Invalid username + invalid password (negative test)
3. ✅ Valid username + invalid password (negative test)
4. ✅ Empty username field (negative test)
5. ✅ Empty password field (negative test)

## Expected Results
- Valid credentials: Successful login, dashboard loads
- Invalid credentials: Login rejected, error message displayed
- All tests should pass (5/5 success rate)
