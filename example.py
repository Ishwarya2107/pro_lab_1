# example.py

#/// DOC: This module provides basic math utilities for demonstration.

def add(a, b):
    """Return the sum of two numbers"""
    return a + b

#/// DOC: This function multiplies two values.
def multiply(a, b):
    return a * b

class Calculator:
    #/// DOC: Calculator class to perform arithmetic operations.

    def __init__(self):
        self.history = []

    def divide(self, a, b):
        """Return division result, handles division by zero"""
        if b == 0:
            return "Error: Division by zero"
        result = a / b
        self.history.append(result)
        return result

    def power(self, base, exponent):
        return base ** exponent
