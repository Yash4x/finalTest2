"""Integration tests for FastAPI Calculator endpoints."""

import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Test cases for health check endpoint."""

    def test_health_check(self):
        """Test health check returns healthy status."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


class TestRootEndpoint:
    """Test cases for root endpoint."""

    def test_root_returns_html(self):
        """Test root endpoint returns HTML page."""
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "FastAPI Calculator" in response.text


class TestAdditionEndpoint:
    """Test cases for addition endpoint."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers via API."""
        response = client.post("/api/add", json={"a": 10, "b": 5})
        assert response.status_code == 200
        assert response.json() == {"result": 15}

    def test_add_negative_numbers(self):
        """Test adding negative numbers via API."""
        response = client.post("/api/add", json={"a": -10, "b": -5})
        assert response.status_code == 200
        assert response.json() == {"result": -15}

    def test_add_floats(self):
        """Test adding float numbers via API."""
        response = client.post("/api/add", json={"a": 2.5, "b": 3.7})
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(6.2)

    def test_add_with_zero(self):
        """Test adding with zero via API."""
        response = client.post("/api/add", json={"a": 0, "b": 5})
        assert response.status_code == 200
        assert response.json() == {"result": 5}

    def test_add_invalid_input(self):
        """Test addition with invalid input."""
        response = client.post("/api/add", json={"a": "invalid", "b": 5})
        assert response.status_code == 422  # Unprocessable Entity


class TestSubtractionEndpoint:
    """Test cases for subtraction endpoint."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers via API."""
        response = client.post("/api/subtract", json={"a": 10, "b": 5})
        assert response.status_code == 200
        assert response.json() == {"result": 5}

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers via API."""
        response = client.post("/api/subtract", json={"a": -10, "b": -5})
        assert response.status_code == 200
        assert response.json() == {"result": -5}

    def test_subtract_floats(self):
        """Test subtracting float numbers via API."""
        response = client.post("/api/subtract", json={"a": 7.5, "b": 2.3})
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(5.2)

    def test_subtract_with_zero(self):
        """Test subtracting with zero via API."""
        response = client.post("/api/subtract", json={"a": 5, "b": 0})
        assert response.status_code == 200
        assert response.json() == {"result": 5}


class TestMultiplicationEndpoint:
    """Test cases for multiplication endpoint."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers via API."""
        response = client.post("/api/multiply", json={"a": 10, "b": 5})
        assert response.status_code == 200
        assert response.json() == {"result": 50}

    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers via API."""
        response = client.post("/api/multiply", json={"a": -10, "b": -5})
        assert response.status_code == 200
        assert response.json() == {"result": 50}

    def test_multiply_floats(self):
        """Test multiplying float numbers via API."""
        response = client.post("/api/multiply", json={"a": 2.5, "b": 4.0})
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(10.0)

    def test_multiply_with_zero(self):
        """Test multiplying with zero via API."""
        response = client.post("/api/multiply", json={"a": 5, "b": 0})
        assert response.status_code == 200
        assert response.json() == {"result": 0}

    def test_multiply_with_one(self):
        """Test multiplying with one via API."""
        response = client.post("/api/multiply", json={"a": 5, "b": 1})
        assert response.status_code == 200
        assert response.json() == {"result": 5}


class TestDivisionEndpoint:
    """Test cases for division endpoint."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers via API."""
        response = client.post("/api/divide", json={"a": 10, "b": 2})
        assert response.status_code == 200
        assert response.json() == {"result": 5.0}

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers via API."""
        response = client.post("/api/divide", json={"a": -10, "b": -2})
        assert response.status_code == 200
        assert response.json() == {"result": 5.0}

    def test_divide_floats(self):
        """Test dividing float numbers via API."""
        response = client.post("/api/divide", json={"a": 7.5, "b": 2.5})
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(3.0)

    def test_divide_by_zero(self):
        """Test dividing by zero returns error via API."""
        response = client.post("/api/divide", json={"a": 10, "b": 0})
        assert response.status_code == 400
        assert "Cannot divide by zero" in response.json()["detail"]

    def test_divide_zero_by_number(self):
        """Test dividing zero by a number via API."""
        response = client.post("/api/divide", json={"a": 0, "b": 5})
        assert response.status_code == 200
        assert response.json() == {"result": 0.0}


class TestMemoryEndpoints:
    """Test cases for memory operations endpoints."""

    def test_memory_store_and_recall(self):
        """Test storing and recalling memory via API."""
        # Store a value
        response = client.post("/api/memory/store", json={"value": 42})
        assert response.status_code == 200
        assert "stored" in response.json()["message"].lower()

        # Recall the value
        response = client.get("/api/memory/recall")
        assert response.status_code == 200
        assert response.json() == {"value": 42}

    def test_memory_clear(self):
        """Test clearing memory via API."""
        # Store a value
        client.post("/api/memory/store", json={"value": 100})

        # Clear memory
        response = client.post("/api/memory/clear")
        assert response.status_code == 200
        assert "cleared" in response.json()["message"].lower()

        # Verify memory is 0
        response = client.get("/api/memory/recall")
        assert response.status_code == 200
        assert response.json() == {"value": 0}

    def test_memory_multiple_operations(self):
        """Test multiple memory operations in sequence."""
        # Clear first
        client.post("/api/memory/clear")

        # Store first value
        client.post("/api/memory/store", json={"value": 25})
        response = client.get("/api/memory/recall")
        assert response.json()["value"] == 25

        # Store second value (overwrite)
        client.post("/api/memory/store", json={"value": 50})
        response = client.get("/api/memory/recall")
        assert response.json()["value"] == 50


class TestDisplayEndpoint:
    """Test cases for display endpoint."""

    def test_update_display(self):
        """Test updating display via API."""
        response = client.post("/api/display/update", json={"value": 123.45})
        assert response.status_code == 200
        assert response.json()["message"] == "Display updated"
        assert response.json()["display"] == "123.45"

    def test_update_display_with_integer(self):
        """Test updating display with integer via API."""
        response = client.post("/api/display/update", json={"value": 100})
        assert response.status_code == 200
        assert response.json()["display"] == "100.0"


class TestAPIWorkflow:
    """Test cases for complete API workflows."""

    def test_complete_calculation_workflow(self):
        """Test a complete workflow using multiple endpoints."""
        # Clear memory first
        client.post("/api/memory/clear")

        # Perform addition
        response = client.post("/api/add", json={"a": 10, "b": 5})
        result1 = response.json()["result"]
        assert result1 == 15

        # Store result in memory
        client.post("/api/memory/store", json={"value": result1})

        # Perform multiplication
        response = client.post("/api/multiply", json={"a": 3, "b": 4})
        result2 = response.json()["result"]
        assert result2 == 12

        # Recall memory
        response = client.get("/api/memory/recall")
        recalled = response.json()["value"]
        assert recalled == 15

        # Subtract recalled value from result2
        response = client.post("/api/subtract", json={"a": result2, "b": recalled})
        final_result = response.json()["result"]
        assert final_result == -3
