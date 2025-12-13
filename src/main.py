"""FastAPI Calculator Application."""

import logging
from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from calculator.calculator import Calculator
from calculator.operations import add, divide, multiply, subtract

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Calculator API", version="1.0.0")

# Global calculator instance
calculator = Calculator()


class OperationRequest(BaseModel):
    """Request model for binary operations."""
    a: float
    b: float


class MemoryRequest(BaseModel):
    """Request model for memory operations."""
    value: float


class DisplayRequest(BaseModel):
    """Request model for display operations."""
    value: float


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the calculator HTML interface."""
    logger.info("Root endpoint accessed")
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FastAPI Calculator</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 600px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
            }
            .display {
                background: #f0f0f0;
                padding: 15px;
                border-radius: 5px;
                font-size: 24px;
                text-align: right;
                margin-bottom: 20px;
                border: 2px solid #ddd;
                min-height: 40px;
            }
            .input-group {
                margin-bottom: 15px;
                display: flex;
                gap: 10px;
            }
            input {
                flex: 1;
                padding: 10px;
                font-size: 16px;
                border: 1px solid #ddd;
                border-radius: 5px;
            }
            .buttons {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 10px;
                margin-bottom: 20px;
            }
            button {
                padding: 15px;
                font-size: 18px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                background: #667eea;
                color: white;
                transition: background 0.3s;
            }
            button:hover {
                background: #5568d3;
            }
            .memory-buttons {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 10px;
                margin-top: 20px;
            }
            .memory-buttons button {
                background: #764ba2;
            }
            .memory-buttons button:hover {
                background: #653a8a;
            }
            .result {
                margin-top: 15px;
                padding: 10px;
                background: #e8f5e9;
                border-radius: 5px;
                display: none;
            }
            .error {
                background: #ffebee;
                color: #c62828;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🧮 FastAPI Calculator</h1>
            <div class="display" id="display">0</div>
            <div class="input-group">
                <input type="number" id="inputA" placeholder="First number" step="any">
                <input type="number" id="inputB" placeholder="Second number" step="any">
            </div>
            <div class="buttons">
                <button onclick="calculate('add')">+</button>
                <button onclick="calculate('subtract')">-</button>
                <button onclick="calculate('multiply')">×</button>
                <button onclick="calculate('divide')">÷</button>
            </div>
            <div class="memory-buttons">
                <button onclick="memoryStore()">MS</button>
                <button onclick="memoryRecall()">MR</button>
                <button onclick="memoryClear()">MC</button>
            </div>
            <div class="result" id="result"></div>
        </div>

        <script>
            async function calculate(operation) {
                const a = parseFloat(document.getElementById('inputA').value);
                const b = parseFloat(document.getElementById('inputB').value);
                const resultDiv = document.getElementById('result');
                const display = document.getElementById('display');
                
                if (isNaN(a) || isNaN(b)) {
                    resultDiv.textContent = 'Please enter valid numbers';
                    resultDiv.className = 'result error';
                    resultDiv.style.display = 'block';
                    return;
                }
                
                try {
                    const response = await fetch(`/api/${operation}`, {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({a, b})
                    });
                    const data = await response.json();
                    
                    if (response.ok) {
                        display.textContent = data.result;
                        resultDiv.textContent = `Result: ${data.result}`;
                        resultDiv.className = 'result';
                        resultDiv.style.display = 'block';
                    } else {
                        resultDiv.textContent = data.detail || 'Error occurred';
                        resultDiv.className = 'result error';
                        resultDiv.style.display = 'block';
                    }
                } catch (error) {
                    resultDiv.textContent = 'Network error';
                    resultDiv.className = 'result error';
                    resultDiv.style.display = 'block';
                }
            }
            
            async function memoryStore() {
                const value = parseFloat(document.getElementById('display').textContent);
                if (isNaN(value)) return;
                
                await fetch('/api/memory/store', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({value})
                });
                document.getElementById('result').textContent = 'Value stored in memory';
                document.getElementById('result').className = 'result';
                document.getElementById('result').style.display = 'block';
            }
            
            async function memoryRecall() {
                const response = await fetch('/api/memory/recall');
                const data = await response.json();
                document.getElementById('display').textContent = data.value;
                document.getElementById('result').textContent = `Memory recalled: ${data.value}`;
                document.getElementById('result').className = 'result';
                document.getElementById('result').style.display = 'block';
            }
            
            async function memoryClear() {
                await fetch('/api/memory/clear', {method: 'POST'});
                document.getElementById('result').textContent = 'Memory cleared';
                document.getElementById('result').className = 'result';
                document.getElementById('result').style.display = 'block';
            }
        </script>
    </body>
    </html>
    """


@app.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint."""
    logger.info("Health check endpoint accessed")
    return {"status": "healthy"}


@app.post("/api/add")
async def add_numbers(request: OperationRequest) -> Dict[str, float]:
    """Add two numbers."""
    logger.info(f"Addition requested: {request.a} + {request.b}")
    try:
        result = add(request.a, request.b)
        logger.info(f"Addition result: {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Error in addition: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/subtract")
async def subtract_numbers(request: OperationRequest) -> Dict[str, float]:
    """Subtract two numbers."""
    logger.info(f"Subtraction requested: {request.a} - {request.b}")
    try:
        result = subtract(request.a, request.b)
        logger.info(f"Subtraction result: {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Error in subtraction: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/multiply")
async def multiply_numbers(request: OperationRequest) -> Dict[str, float]:
    """Multiply two numbers."""
    logger.info(f"Multiplication requested: {request.a} * {request.b}")
    try:
        result = multiply(request.a, request.b)
        logger.info(f"Multiplication result: {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Error in multiplication: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/divide")
async def divide_numbers(request: OperationRequest) -> Dict[str, float]:
    """Divide two numbers."""
    logger.info(f"Division requested: {request.a} / {request.b}")
    try:
        result = divide(request.a, request.b)
        logger.info(f"Division result: {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Error in division: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/memory/store")
async def store_memory(request: MemoryRequest) -> Dict[str, str]:
    """Store a value in memory."""
    logger.info(f"Memory store requested: {request.value}")
    calculator.memory_store(request.value)
    return {"message": "Value stored in memory"}


@app.get("/api/memory/recall")
async def recall_memory() -> Dict[str, float]:
    """Recall the value from memory."""
    logger.info("Memory recall requested")
    value = calculator.memory_recall()
    logger.info(f"Memory recall value: {value}")
    return {"value": value}


@app.post("/api/memory/clear")
async def clear_memory() -> Dict[str, str]:
    """Clear the memory."""
    logger.info("Memory clear requested")
    calculator.memory_clear()
    return {"message": "Memory cleared"}


@app.post("/api/display/update")
async def update_display(request: DisplayRequest) -> Dict[str, str]:
    """Update the calculator display."""
    logger.info(f"Display update requested: {request.value}")
    calculator.update_display(request.value)
    return {"message": "Display updated", "display": calculator.display}


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting FastAPI Calculator application")
    uvicorn.run(app, host="0.0.0.0", port=8000)
