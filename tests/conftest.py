"""Pytest configuration for end-to-end tests."""

import subprocess
import time

import pytest


@pytest.fixture(scope="session")
def browser():
    """Create a browser instance for testing."""
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="session", autouse=True)
def start_server():
    """Start the FastAPI server before tests and stop it after."""
    # Start the server in background
    import os
    import sys
    
    # Get the project root directory
    project_root = os.path.dirname(os.path.dirname(__file__))
    src_dir = os.path.join(project_root, "src")
    
    # Add src to Python path
    env = os.environ.copy()
    env["PYTHONPATH"] = src_dir
    
    # Start server
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=src_dir,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait for server to start
    time.sleep(3)
    
    yield
    
    # Stop server
    process.terminate()
    process.wait(timeout=5)
