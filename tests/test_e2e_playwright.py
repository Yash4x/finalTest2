"""End-to-end tests using Playwright for calculator web interface."""

import re
import time

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application."""
    return "http://localhost:8000"


@pytest.fixture(scope="function")
def page(browser, base_url):
    """Create a new page for each test."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


class TestCalculatorUI:
    """End-to-end tests for calculator UI."""

    def test_page_loads(self, page: Page, base_url: str):
        """Test that the calculator page loads successfully."""
        page.goto(base_url)
        expect(page).to_have_title(re.compile("FastAPI Calculator"))
        
        # Check for main heading
        heading = page.locator("h1")
        expect(heading).to_contain_text("FastAPI Calculator")

    def test_display_exists(self, page: Page, base_url: str):
        """Test that the display element exists."""
        page.goto(base_url)
        display = page.locator("#display")
        expect(display).to_be_visible()
        expect(display).to_have_text("0")

    def test_input_fields_exist(self, page: Page, base_url: str):
        """Test that input fields exist."""
        page.goto(base_url)
        
        input_a = page.locator("#inputA")
        input_b = page.locator("#inputB")
        
        expect(input_a).to_be_visible()
        expect(input_b).to_be_visible()

    def test_operation_buttons_exist(self, page: Page, base_url: str):
        """Test that all operation buttons exist."""
        page.goto(base_url)
        
        # Check for operation buttons
        buttons = page.locator(".buttons button")
        expect(buttons).to_have_count(4)

    def test_memory_buttons_exist(self, page: Page, base_url: str):
        """Test that memory buttons exist."""
        page.goto(base_url)
        
        memory_buttons = page.locator(".memory-buttons button")
        expect(memory_buttons).to_have_count(3)


class TestCalculatorOperations:
    """End-to-end tests for calculator operations."""

    def test_addition_operation(self, page: Page, base_url: str):
        """Test addition operation through UI."""
        page.goto(base_url)
        
        # Fill in numbers
        page.fill("#inputA", "10")
        page.fill("#inputB", "5")
        
        # Click addition button
        page.click("button:has-text('+')")
        
        # Wait for result
        time.sleep(0.5)
        
        # Check display
        display = page.locator("#display")
        expect(display).to_have_text("15")
        
        # Check result message
        result_div = page.locator("#result")
        expect(result_div).to_contain_text("Result: 15")

    def test_subtraction_operation(self, page: Page, base_url: str):
        """Test subtraction operation through UI."""
        page.goto(base_url)
        
        page.fill("#inputA", "10")
        page.fill("#inputB", "3")
        page.click("button:has-text('-')")
        
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("7")

    def test_multiplication_operation(self, page: Page, base_url: str):
        """Test multiplication operation through UI."""
        page.goto(base_url)
        
        page.fill("#inputA", "6")
        page.fill("#inputB", "7")
        page.click("button:has-text('×')")
        
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("42")

    def test_division_operation(self, page: Page, base_url: str):
        """Test division operation through UI."""
        page.goto(base_url)
        
        page.fill("#inputA", "20")
        page.fill("#inputB", "4")
        page.click("button:has-text('÷')")
        
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("5")

    def test_division_by_zero_error(self, page: Page, base_url: str):
        """Test division by zero shows error."""
        page.goto(base_url)
        
        page.fill("#inputA", "10")
        page.fill("#inputB", "0")
        page.click("button:has-text('÷')")
        
        time.sleep(0.5)
        
        result_div = page.locator("#result")
        expect(result_div).to_be_visible()
        # Error should be visible
        expect(result_div).to_contain_text("Cannot divide by zero")

    def test_invalid_input_handling(self, page: Page, base_url: str):
        """Test that invalid input is handled properly."""
        page.goto(base_url)
        
        # Leave inputs empty and try to calculate
        page.click("button:has-text('+')")
        
        time.sleep(0.5)
        
        result_div = page.locator("#result")
        expect(result_div).to_contain_text("Please enter valid numbers")


class TestMemoryOperations:
    """End-to-end tests for memory operations."""

    def test_memory_store_and_recall(self, page: Page, base_url: str):
        """Test storing and recalling a value."""
        page.goto(base_url)
        
        # Perform calculation
        page.fill("#inputA", "25")
        page.fill("#inputB", "5")
        page.click("button:has-text('+')")
        
        time.sleep(0.5)
        
        # Store in memory
        page.click("button:has-text('MS')")
        time.sleep(0.5)
        
        result_div = page.locator("#result")
        expect(result_div).to_contain_text("stored in memory")
        
        # Clear display by performing another calculation
        page.fill("#inputA", "10")
        page.fill("#inputB", "2")
        page.click("button:has-text('×')")
        time.sleep(0.5)
        
        # Recall memory
        page.click("button:has-text('MR')")
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("30")  # Original stored value
        expect(result_div).to_contain_text("Memory recalled: 30")

    def test_memory_clear(self, page: Page, base_url: str):
        """Test clearing memory."""
        page.goto(base_url)
        
        # Store a value
        page.fill("#inputA", "100")
        page.fill("#inputB", "0")
        page.click("button:has-text('+')")
        time.sleep(0.5)
        
        page.click("button:has-text('MS')")
        time.sleep(0.5)
        
        # Clear memory
        page.click("button:has-text('MC')")
        time.sleep(0.5)
        
        result_div = page.locator("#result")
        expect(result_div).to_contain_text("Memory cleared")
        
        # Recall should show 0
        page.click("button:has-text('MR')")
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("0")


class TestCalculatorWorkflow:
    """End-to-end tests for complete workflows."""

    def test_multiple_operations_sequence(self, page: Page, base_url: str):
        """Test performing multiple operations in sequence."""
        page.goto(base_url)
        
        # First operation: 10 + 5 = 15
        page.fill("#inputA", "10")
        page.fill("#inputB", "5")
        page.click("button:has-text('+')")
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("15")
        
        # Second operation: 20 * 3 = 60
        page.fill("#inputA", "20")
        page.fill("#inputB", "3")
        page.click("button:has-text('×')")
        time.sleep(0.5)
        
        expect(display).to_have_text("60")
        
        # Third operation: 100 - 25 = 75
        page.fill("#inputA", "100")
        page.fill("#inputB", "25")
        page.click("button:has-text('-')")
        time.sleep(0.5)
        
        expect(display).to_have_text("75")

    def test_decimal_numbers(self, page: Page, base_url: str):
        """Test operations with decimal numbers."""
        page.goto(base_url)
        
        page.fill("#inputA", "2.5")
        page.fill("#inputB", "3.7")
        page.click("button:has-text('+')")
        time.sleep(0.5)
        
        display = page.locator("#display")
        # Check display contains the approximate result
        expect(display).to_contain_text("6.2")

    def test_negative_numbers(self, page: Page, base_url: str):
        """Test operations with negative numbers."""
        page.goto(base_url)
        
        page.fill("#inputA", "-10")
        page.fill("#inputB", "5")
        page.click("button:has-text('+')")
        time.sleep(0.5)
        
        display = page.locator("#display")
        expect(display).to_have_text("-5")
