# FastAPI Calculator - Professional Testing & CI/CD Project

[![CI/CD Pipeline](https://github.com/YOUR_USERNAME/python_calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/python_calculator/actions/workflows/ci.yml)

A professional-grade calculator web application built with FastAPI, demonstrating best practices in testing, logging, and continuous integration.

## 🚀 Features

- **FastAPI Web Application**: Modern async REST API with automatic OpenAPI documentation
- **Interactive Web Interface**: Beautiful HTML/CSS/JavaScript frontend
- **Comprehensive Testing**:
  - Unit tests for all operations
  - Integration tests for all API endpoints
  - End-to-end tests using Playwright
- **Professional Logging**: Detailed logging throughout the application
- **CI/CD Pipeline**: GitHub Actions workflow with automated testing
- **Memory Operations**: Store, recall, and clear calculator memory
- **Error Handling**: Proper validation and error messages

## 📁 Project Structure

```
python_calculator/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD pipeline
├── src/
│   ├── calculator/
│   │   ├── __init__.py
│   │   ├── calculator.py       # Calculator class
│   │   └── operations.py       # Core arithmetic operations
│   └── main.py                 # FastAPI application
├── tests/
│   ├── conftest.py             # Pytest configuration
│   ├── test_unit_operations.py      # Unit tests
│   ├── test_integration_api.py      # Integration tests
│   ├── test_e2e_playwright.py       # End-to-end tests
│   ├── test_calculator.py           # Original calculator tests
│   └── test_operations.py           # Original operations tests
├── requirements.txt            # Project dependencies
├── pyproject.toml             # Project metadata
├── pytest.ini                 # Pytest configuration
├── Makefile                   # Build and test commands
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.11 or 3.12
- pip (Python package manager)
- Git

### Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/python_calculator.git
   cd python_calculator
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers** (for E2E tests):
   ```bash
   playwright install chromium
   ```

## 🚀 Running the Application

### Start the FastAPI server:

```bash
cd src
python -m uvicorn main:app --reload
```

Or using the main.py directly:

```bash
cd src
python main.py
```

The application will be available at:
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## 🧪 Running Tests

### Run all tests:
```bash
PYTHONPATH=src pytest tests/ -v
```

### Run unit tests only:
```bash
PYTHONPATH=src pytest tests/test_unit_operations.py -v
```

### Run integration tests only:
```bash
PYTHONPATH=src pytest tests/test_integration_api.py -v
```

### Run end-to-end tests only:
```bash
PYTHONPATH=src pytest tests/test_e2e_playwright.py -v
```

### Run with coverage:
```bash
PYTHONPATH=src pytest tests/ --cov=src --cov-report=html --cov-report=term-missing
```

View coverage report:
```bash
open htmlcov/index.html  # On macOS
# or
xdg-open htmlcov/index.html  # On Linux
```

## 📊 API Endpoints

### Arithmetic Operations

- `POST /api/add` - Add two numbers
  ```json
  {"a": 10, "b": 5} → {"result": 15}
  ```

- `POST /api/subtract` - Subtract two numbers
  ```json
  {"a": 10, "b": 5} → {"result": 5}
  ```

- `POST /api/multiply` - Multiply two numbers
  ```json
  {"a": 10, "b": 5} → {"result": 50}
  ```

- `POST /api/divide` - Divide two numbers
  ```json
  {"a": 10, "b": 5} → {"result": 2.0}
  ```

### Memory Operations

- `POST /api/memory/store` - Store value in memory
  ```json
  {"value": 42}
  ```

- `GET /api/memory/recall` - Recall stored value
  ```json
  → {"value": 42}
  ```

- `POST /api/memory/clear` - Clear memory

### Utility

- `GET /health` - Health check endpoint
- `GET /` - Web interface

## 🔍 Testing Details

### Unit Tests (test_unit_operations.py)
Tests individual functions in `operations.py`:
- Addition with positive, negative, float, and zero values
- Subtraction with various number combinations
- Multiplication including edge cases
- Division including division by zero error handling

### Integration Tests (test_integration_api.py)
Tests API endpoints using FastAPI's TestClient:
- All arithmetic operation endpoints
- Memory operations (store, recall, clear)
- Display update functionality
- Error handling and validation
- Complete workflow scenarios

### End-to-End Tests (test_e2e_playwright.py)
Tests the complete application using Playwright:
- Page loading and UI elements
- User interactions with buttons
- Input validation
- Calculator operations through the browser
- Memory operations through UI
- Error message display

## 📝 Logging

The application implements comprehensive logging:

- **INFO**: Normal operations (calculation requests, results)
- **ERROR**: Error conditions (division by zero, invalid inputs)

Logs include timestamps, log levels, and descriptive messages.

Example log output:
```
2025-12-13 10:30:45 - __main__ - INFO - Addition requested: 10.0 + 5.0
2025-12-13 10:30:45 - __main__ - INFO - Addition result: 15.0
2025-12-13 10:30:50 - __main__ - ERROR - Error in division: Cannot divide by zero
```

## 🔄 Continuous Integration

GitHub Actions workflow (`.github/workflows/ci.yml`) automatically:

1. **Test Job**:
   - Tests on Python 3.11 and 3.12
   - Runs pylint for code quality
   - Executes unit, integration, and E2E tests
   - Generates coverage reports
   - Uploads coverage to Codecov

2. **Lint and Format Job**:
   - Checks code formatting with Black
   - Validates import sorting with isort
   - Runs pylint for additional quality checks

3. **Application Test Job**:
   - Starts the FastAPI server
   - Performs health checks
   - Tests live API endpoints

## 🎓 Assignment Submission Checklist

- ✅ **FastAPI Calculator Application**: Fully functional with all operations
- ✅ **Unit Tests**: Complete coverage of operations.py
- ✅ **Integration Tests**: All API endpoints tested
- ✅ **End-to-End Tests**: Playwright tests for UI interactions
- ✅ **Logging**: Comprehensive logging throughout the application
- ✅ **GitHub Actions**: CI/CD pipeline configured and working
- ✅ **Documentation**: Complete README with instructions

### Required Screenshots

1. **GitHub Actions Workflow**: 
   - Navigate to: `https://github.com/YOUR_USERNAME/python_calculator/actions`
   - Screenshot showing successful workflow run (green checkmarks)

2. **Application Running in Browser**:
   - Start the server: `cd src && python main.py`
   - Open: `http://localhost:8000`
   - Screenshot showing the calculator interface

## 🧹 Code Quality

### Run linting:
```bash
PYTHONPATH=src pylint src/ tests/
```

### Format code:
```bash
black src/ tests/
isort src/ tests/
```

### Check formatting:
```bash
black --check src/ tests/
isort --check-only src/ tests/
```

## 🐛 Troubleshooting

### Issue: Playwright tests fail
**Solution**: Install Playwright browsers
```bash
playwright install chromium
playwright install-deps chromium
```

### Issue: Import errors
**Solution**: Ensure PYTHONPATH is set
```bash
export PYTHONPATH=src  # Add to your shell profile for persistence
```

### Issue: Server already running
**Solution**: Kill existing process
```bash
lsof -ti:8000 | xargs kill -9  # On Unix/Linux/macOS
# On Windows, use Task Manager or: netstat -ano | findstr :8000
```

## 📚 Learning Outcomes

This project demonstrates:
- ✅ Professional Python project structure
- ✅ FastAPI web framework usage
- ✅ Test-Driven Development (TDD)
- ✅ Multiple testing strategies (unit, integration, E2E)
- ✅ Logging and monitoring
- ✅ CI/CD with GitHub Actions
- ✅ API design and documentation
- ✅ Error handling and validation
- ✅ Code quality tools (pylint, black, isort)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run tests: `pytest tests/`
5. Commit: `git commit -m "Description"`
6. Push: `git push origin feature-name`
7. Create a Pull Request

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Your Name - Your University/Course

---

**Note**: Remember to replace `YOUR_USERNAME` in the URLs with your actual GitHub username before submitting!
