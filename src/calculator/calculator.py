"""Calculator implementation that uses our operations."""

from .operations import add, divide, multiply, subtract


class Calculator:
    """Calculator class to perform arithmetic operations."""

    def __init__(self):
        """Initialize calculator with memory set to 0."""
        self.memory = 0
        # Initialize the display attribute to avoid creating it outside __init__
        self.display = ""

    def update_display(self, value):
        """Update the calculator display."""
        self.display = str(value)

    def add(self, a, b):
        """Add two numbers."""
        return add(a, b)

    def subtract(self, a, b):
        """Subtract b from a."""
        return subtract(a, b)

    def multiply(self, a, b):
        """Multiply two numbers."""
        return multiply(a, b)

    def divide(self, a, b):
        """Divide a by b."""
        return divide(a, b)

    def memory_store(self, value):
        """Store a value in memory."""
        self.memory = value

    def memory_recall(self):
        """Recall the value from memory."""
        return self.memory

    def memory_clear(self):
        """Clear the memory."""
        self.memory = 0
