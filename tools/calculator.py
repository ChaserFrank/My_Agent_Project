"""
Calculator Tool
Performs mathematical calculations and unit conversions
"""

import math
import re
from typing import Dict, Any, Union
from datetime import datetime


def calculate(expression: str, unit_conversion: bool = False) -> Dict[str, Any]:
    """
    Evaluates mathematical expressions safely.
    
    Args:
        expression: Mathematical expression to evaluate
        unit_conversion: Whether to perform unit conversion
    
    Returns:
        Dictionary containing the result and metadata
    """
    try:
        # Clean the expression
        expression = expression.strip()
        
        # Define safe functions and constants
        safe_dict = {
            'abs': abs,
            'round': round,
            'min': min,
            'max': max,
            'sum': sum,
            'pow': pow,
            'sqrt': math.sqrt,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'log10': math.log10,
            'exp': math.exp,
            'pi': math.pi,
            'e': math.e,
            'ceil': math.ceil,
            'floor': math.floor,
            'factorial': math.factorial,
        }
        
        # Evaluate the expression safely
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        
        response = {
            "expression": expression,
            "result": result,
            "result_type": type(result).__name__,
            "timestamp": datetime.utcnow().isoformat(),
            "status": "success"
        }
        
        # Add formatted result for better readability
        if isinstance(result, float):
            response["formatted_result"] = f"{result:,.6f}".rstrip('0').rstrip('.')
        else:
            response["formatted_result"] = str(result)
        
        return response
        
    except Exception as e:
        return {
            "expression": expression,
            "status": "error",
            "error": str(e),
            "error_type": type(e).__name__,
            "timestamp": datetime.utcnow().isoformat()
        }


def convert_units(value: float, from_unit: str, to_unit: str) -> Dict[str, Any]:
    """
    Convert between different units.
    
    Args:
        value: The numeric value to convert
        from_unit: Source unit
        to_unit: Target unit
    
    Returns:
        Dictionary with conversion result
    """
    # Conversion factors (to base unit)
    conversions = {
        # Length (base: meter)
        'length': {
            'mm': 0.001, 'cm': 0.01, 'm': 1, 'km': 1000,
            'inch': 0.0254, 'foot': 0.3048, 'yard': 0.9144, 'mile': 1609.34
        },
        # Weight (base: kilogram)
        'weight': {
            'mg': 0.000001, 'g': 0.001, 'kg': 1, 'ton': 1000,
            'oz': 0.0283495, 'lb': 0.453592
        },
        # Temperature (special handling)
        'temperature': {
            'celsius': 'C', 'fahrenheit': 'F', 'kelvin': 'K'
        },
        # Volume (base: liter)
        'volume': {
            'ml': 0.001, 'l': 1, 'gallon': 3.78541, 'quart': 0.946353,
            'pint': 0.473176, 'cup': 0.236588
        }
    }
    
    try:
        # Find the category
        category = None
        for cat, units in conversions.items():
            if from_unit.lower() in units and to_unit.lower() in units:
                category = cat
                break
        
        if not category:
            return {
                "status": "error",
                "error": f"Cannot convert from {from_unit} to {to_unit}"
            }
        
        # Handle temperature separately
        if category == 'temperature':
            result = convert_temperature(value, from_unit.lower(), to_unit.lower())
        else:
            # Convert to base unit, then to target unit
            base_value = value * conversions[category][from_unit.lower()]
            result = base_value / conversions[category][to_unit.lower()]
        
        return {
            "original_value": value,
            "original_unit": from_unit,
            "converted_value": result,
            "converted_unit": to_unit,
            "formatted_result": f"{result:.6f}".rstrip('0').rstrip('.'),
            "status": "success"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between Celsius, Fahrenheit, and Kelvin."""
    # Convert to Celsius first
    if from_unit == 'fahrenheit':
        celsius = (value - 32) * 5/9
    elif from_unit == 'kelvin':
        celsius = value - 273.15
    else:
        celsius = value
    
    # Convert from Celsius to target
    if to_unit == 'fahrenheit':
        return celsius * 9/5 + 32
    elif to_unit == 'kelvin':
        return celsius + 273.15
    else:
        return celsius


def solve_equation(equation: str) -> Dict[str, Any]:
    """
    Solve simple algebraic equations.
    
    Args:
        equation: Equation string (e.g., "2x + 5 = 15")
    
    Returns:
        Dictionary with solution
    """
    try:
        # This is a simplified implementation
        # For production, use sympy or similar library
        
        return {
            "equation": equation,
            "status": "info",
            "message": "Equation solving requires additional libraries (sympy). This is a placeholder."
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }


if __name__ == "__main__":
    # Test calculations
    print("Basic calculation:")
    print(calculate("2 + 2 * 3"))
    
    print("\nAdvanced calculation:")
    print(calculate("sqrt(16) + pow(2, 3)"))
    
    print("\nUnit conversion:")
    print(convert_units(100, 'cm', 'm'))