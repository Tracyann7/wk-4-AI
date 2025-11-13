"""
Task 2: Automated Testing with AI - Selenium Login Test
Author: Tracy
Description: Automated test case for login functionality using Selenium WebDriver
             Tests both valid and invalid credential scenarios
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime


class LoginTestAutomation:
    """
    Automated login testing class using Selenium.
    Tests against the Sauce Demo website (a practice testing site).
    """

    def __init__(self):
        """Initialize the test automation with Chrome WebDriver."""
        print("="*60)
        print("Initializing Selenium WebDriver...")
        print("="*60)

        # Configure Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")

        # Initialize the WebDriver using webdriver_manager
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )

        # Test URL - using SauceDemo practice site
        self.url = "https://www.saucedemo.com/"

        # Test credentials
        self.valid_username = "standard_user"
        self.valid_password = "secret_sauce"
        self.invalid_credentials = [
            {"username": "invalid_user", "password": "wrong_password"},
            {"username": "standard_user", "password": "wrong_password"},
            {"username": "", "password": "secret_sauce"},
            {"username": "standard_user", "password": ""}
        ]

        # Test results tracking
        self.test_results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "test_details": []
        }

    def navigate_to_login(self):
        """Navigate to the login page."""
        self.driver.get(self.url)
        time.sleep(1)  # Allow page to load
        print(f"✓ Navigated to: {self.url}")

    def perform_login(self, username, password):
        """
        Perform login action with given credentials.

        Parameters:
        -----------
        username : str
            Username to enter
        password : str
            Password to enter
        """
        try:
            # Find username field and enter username
            username_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "user-name"))
            )
            username_field.clear()
            username_field.send_keys(username)

            # Find password field and enter password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)

            # Click login button
            login_button = self.driver.find_element(By.ID, "login-button")
            login_button.click()

            time.sleep(1)  # Wait for login processing

        except Exception as e:
            print(f"✗ Error during login attempt: {e}")
            raise

    def verify_successful_login(self):
        """
        Verify that login was successful by checking for dashboard elements.

        Returns:
        --------
        bool
            True if login successful, False otherwise
        """
        try:
            # Check for inventory container (appears after successful login)
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.CLASS_NAME, "inventory_container"))
            )
            # Check for products title
            products_title = self.driver.find_element(By.CLASS_NAME, "title")
            return products_title.text == "Products"
        except Exception:
            return False

    def verify_failed_login(self):
        """
        Verify that login failed by checking for error message.

        Returns:
        --------
        tuple
            (bool, str) - (True if error message present, error message text)
        """
        try:
            # Check for error message container
            error_element = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
            )
            error_text = error_element.text
            return (True, error_text)
        except Exception:
            return (False, "No error message found")

    def test_valid_login(self):
        """Test case: Valid credentials should allow login."""
        test_name = "Valid Login Test"
        print(f"\n{'-'*60}")
        print(f"Running: {test_name}")
        print(f"{'-'*60}")

        self.test_results["total_tests"] += 1

        try:
            self.navigate_to_login()
            print(f"Testing with: username='{self.valid_username}', password='***'")

            self.perform_login(self.valid_username, self.valid_password)

            # Verify successful login
            if self.verify_successful_login():
                print("✓ SUCCESS: Login successful with valid credentials")
                print("✓ Dashboard loaded correctly")
                self.test_results["passed"] += 1
                self.test_results["test_details"].append({
                    "test": test_name,
                    "status": "PASSED",
                    "details": "Valid credentials accepted"
                })

                # Logout for next test
                menu_button = self.driver.find_element(By.ID, "react-burger-menu-btn")
                menu_button.click()
                time.sleep(0.5)
                logout_link = self.driver.find_element(By.ID, "logout_sidebar_link")
                logout_link.click()
                time.sleep(1)

            else:
                print("✗ FAILED: Login unsuccessful with valid credentials")
                self.test_results["failed"] += 1
                self.test_results["test_details"].append({
                    "test": test_name,
                    "status": "FAILED",
                    "details": "Valid credentials rejected"
                })

        except Exception as e:
            print(f"✗ FAILED: Exception occurred - {e}")
            self.test_results["failed"] += 1
            self.test_results["test_details"].append({
                "test": test_name,
                "status": "FAILED",
                "details": f"Exception: {str(e)}"
            })

    def test_invalid_login(self):
        """Test case: Invalid credentials should prevent login."""
        test_name = "Invalid Login Test"

        for idx, creds in enumerate(self.invalid_credentials, 1):
            print(f"\n{'-'*60}")
            print(f"Running: {test_name} #{idx}")
            print(f"{'-'*60}")

            self.test_results["total_tests"] += 1

            try:
                self.navigate_to_login()
                username = creds["username"] if creds["username"] else "(empty)"
                password = "***" if creds["password"] else "(empty)"
                print(f"Testing with: username='{username}', password='{password}'")

                self.perform_login(creds["username"], creds["password"])

                # Verify login failed
                error_present, error_message = self.verify_failed_login()

                if error_present:
                    print(f"✓ SUCCESS: Login correctly rejected")
                    print(f"✓ Error message displayed: '{error_message}'")
                    self.test_results["passed"] += 1
                    self.test_results["test_details"].append({
                        "test": f"{test_name} #{idx}",
                        "status": "PASSED",
                        "details": f"Invalid credentials correctly rejected"
                    })
                else:
                    # Check if somehow logged in (should not happen)
                    if self.verify_successful_login():
                        print("✗ FAILED: Invalid credentials were accepted (security issue!)")
                        self.test_results["failed"] += 1
                        self.test_results["test_details"].append({
                            "test": f"{test_name} #{idx}",
                            "status": "FAILED",
                            "details": "Invalid credentials accepted"
                        })
                    else:
                        print("✗ FAILED: No error message shown")
                        self.test_results["failed"] += 1
                        self.test_results["test_details"].append({
                            "test": f"{test_name} #{idx}",
                            "status": "FAILED",
                            "details": "No error feedback provided"
                        })

            except Exception as e:
                print(f"✗ FAILED: Exception occurred - {e}")
                self.test_results["failed"] += 1
                self.test_results["test_details"].append({
                    "test": f"{test_name} #{idx}",
                    "status": "FAILED",
                    "details": f"Exception: {str(e)}"
                })

    def generate_report(self):
        """Generate and display test execution report."""
        print("\n" + "="*60)
        print(" "*15 + "TEST EXECUTION REPORT")
        print("="*60)
        print(f"Test Run Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Target URL: {self.url}")
        print("-"*60)
        print(f"Total Tests Executed: {self.test_results['total_tests']}")
        print(f"Tests Passed: {self.test_results['passed']} "
              f"({self.test_results['passed']/self.test_results['total_tests']*100:.1f}%)")
        print(f"Tests Failed: {self.test_results['failed']} "
              f"({self.test_results['failed']/self.test_results['total_tests']*100:.1f}%)")
        print("-"*60)
        print("\nDetailed Results:")
        for detail in self.test_results["test_details"]:
            status_symbol = "✓" if detail["status"] == "PASSED" else "✗"
            print(f"{status_symbol} {detail['test']}: {detail['status']}")
            print(f"  └─ {detail['details']}")
        print("="*60)

        # Calculate success rate
        success_rate = (self.test_results['passed'] / self.test_results['total_tests'] * 100)
        if success_rate == 100:
            print("🎉 ALL TESTS PASSED!")
        elif success_rate >= 80:
            print("⚠️  Most tests passed, but some failures detected")
        else:
            print("❌ Significant test failures - review required")
        print("="*60)

        return self.test_results

    def run_all_tests(self):
        """Execute all test cases."""
        print("\n" + "="*60)
        print(" "*10 + "AUTOMATED LOGIN TEST SUITE")
        print("="*60)

        try:
            # Run valid login test
            self.test_valid_login()

            # Run invalid login tests
            self.test_invalid_login()

            # Generate and display report
            results = self.generate_report()

            return results

        finally:
            # Cleanup
            print("\nClosing browser...")
            time.sleep(2)
            self.driver.quit()
            print("✓ Browser closed")


# Main execution
if __name__ == "__main__":
    print("\n" + "🤖 "*15)
    print(" "*10 + "AI-POWERED AUTOMATED TESTING")
    print("🤖 "*15 + "\n")

    # Create test instance and run tests
    test_automation = LoginTestAutomation()
    results = test_automation.run_all_tests()

    # Exit with appropriate code
    exit(0 if results["failed"] == 0 else 1)
