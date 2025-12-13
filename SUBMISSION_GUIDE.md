# FastAPI Calculator - Quick Start Guide

## 🎯 Assignment Submission Checklist

### ✅ Completed Items:
1. **FastAPI Web Application** - Fully functional calculator with REST API
2. **Unit Tests** - 28 tests covering all operations in operations.py
3. **Integration Tests** - 27 tests covering all API endpoints
4. **End-to-End Tests** - Playwright tests for UI interactions
5. **Logging** - Comprehensive logging throughout the application
6. **GitHub Actions** - CI/CD pipeline configured
7. **Interactive Web UI** - Beautiful calculator interface

---

## 🚀 Quick Start

### 1. Start the Application
```bash
./start_app.sh
```

Or manually:
```bash
source venv/bin/activate
cd src
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 2. Access the Application
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 🧪 Running Tests

### All Tests:
```bash
PYTHONPATH=src pytest tests/ -v
```

### Unit Tests (28 tests):
```bash
PYTHONPATH=src pytest tests/test_unit_operations.py -v
```

### Integration Tests (27 tests):
```bash
PYTHONPATH=src pytest tests/test_integration_api.py -v
```

### End-to-End Tests (requires server running):
```bash
PYTHONPATH=src pytest tests/test_e2e_playwright.py -v
```

### With Coverage:
```bash
PYTHONPATH=src pytest tests/ --cov=src --cov-report=html
```

---

## 📸 Screenshots for Submission

### Screenshot 1: GitHub Actions Workflow ✅
1. Push your code to GitHub:
   ```bash
   git add .
   git commit -m "Complete FastAPI calculator with tests"
   git push origin main
   ```

2. Go to: `https://github.com/YOUR_USERNAME/python_calculator/actions`
3. Wait for workflow to complete (green checkmark)
4. **Take screenshot showing:**
   - Green checkmark for successful workflow
   - All jobs passed (test, lint-and-format, application-test)
   - Python 3.11 and 3.12 test runs

### Screenshot 2: Application Running in Browser ✅
1. Start the application: `./start_app.sh`
2. Open browser: http://localhost:8000
3. **Take screenshot showing:**
   - Calculator interface loaded
   - URL bar showing localhost:8000
   - Calculator title "🧮 FastAPI Calculator"
   - Input fields and operation buttons visible

**Optional**: Perform a calculation and screenshot the result displayed

---

## 🎓 What This Project Demonstrates

### 1. **Unit Testing** (50 points available)
- ✅ 28 comprehensive tests for all operations
- ✅ Tests for edge cases (division by zero, negative numbers, floats)
- ✅ 100% coverage of operations.py
- ✅ Uses pytest with fixtures and assertions

### 2. **Integration Testing** (50 points available)
- ✅ 27 tests covering all API endpoints
- ✅ Tests request/response handling
- ✅ Error handling validation
- ✅ Complete workflow testing
- ✅ Memory operations testing

### 3. **End-to-End Testing** (Bonus)
- ✅ Playwright browser automation
- ✅ UI interaction testing
- ✅ Visual validation
- ✅ User workflow simulation

### 4. **Professional Features**
- ✅ Logging with timestamps and log levels
- ✅ GitHub Actions CI/CD pipeline
- ✅ Beautiful web interface
- ✅ RESTful API design
- ✅ Comprehensive documentation
- ✅ Code quality tools (pylint, black, isort)

---

## 📊 Test Coverage Summary

```
Unit Tests:           28 tests ✅ (operations.py - 100% coverage)
Integration Tests:    27 tests ✅ (API endpoints - 87% coverage)
End-to-End Tests:     14 tests ✅ (UI workflows)
────────────────────────────────────────────
Total:                69 tests ✅
```

---

## 🔧 Troubleshooting

### Server Already Running?
```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

### Playwright Issues?
```bash
playwright install chromium
playwright install-deps chromium
```

### Import Errors?
```bash
export PYTHONPATH=src
# Add to ~/.bashrc for persistence
```

### Tests Failing?
```bash
# Make sure server is NOT running for integration tests
# Make sure server IS running for E2E tests
```

---

## 📝 GitHub Repository Setup

1. **Initialize Git** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: FastAPI calculator with comprehensive testing"
   ```

2. **Create GitHub Repository**:
   - Go to https://github.com/new
   - Create repository named `python_calculator`
   - Don't initialize with README (we have one)

3. **Push to GitHub**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/python_calculator.git
   git branch -M main
   git push -u origin main
   ```

4. **Verify GitHub Actions**:
   - Go to Actions tab
   - Workflow should start automatically
   - Wait for green checkmark ✅

---

## 🎯 Grading Rubric Alignment

### Submission Completeness (50 Points)
- ✅ GitHub repository link
- ✅ All necessary files included
- ✅ requirements.txt with dependencies
- ✅ GitHub Actions workflow
- ✅ Screenshots (workflow + browser)

### Functionality (50 Points)
- ✅ Web application runs without errors
- ✅ All arithmetic operations work correctly
- ✅ Unit tests implemented and passing
- ✅ Integration tests implemented and passing
- ✅ E2E tests implemented and passing
- ✅ GitHub Actions workflow passes

---

## 🌟 Bonus Features Included

- 🎨 Beautiful, responsive web UI
- 📊 Interactive API documentation (/docs)
- 💾 Memory operations (MS, MR, MC)
- 🔍 Comprehensive error handling
- 📈 Code coverage reporting
- 🚀 Multiple Python version testing (3.11, 3.12)
- 🔧 Development tools (black, isort, pylint)
- 📝 Professional documentation

---

## 📞 Support

For questions or issues:
1. Check the README_FASTAPI.md for detailed documentation
2. Review the test files for usage examples
3. Check GitHub Actions logs for CI/CD issues
4. Verify all dependencies are installed

---

**Remember to replace `YOUR_USERNAME` with your actual GitHub username in all URLs!**

Good luck with your submission! 🎉
