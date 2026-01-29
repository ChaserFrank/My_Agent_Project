"""
Code Helper Tool
Generates, explains, and debugs code snippets
"""

import json
from typing import Dict, Any, List, Optional
from datetime import datetime


def assist_with_code(
    language: str,
    task: str,
    code_or_description: str
) -> Dict[str, Any]:
    """
    Provides coding assistance.
    
    Args:
        language: Programming language
        task: Type of assistance ('generate', 'explain', 'debug', 'optimize')
        code_or_description: Code snippet or description
    
    Returns:
        Dictionary containing the assistance result
    """
    try:
        if task == "generate":
            return generate_code(language, code_or_description)
        elif task == "explain":
            return explain_code(language, code_or_description)
        elif task == "debug":
            return debug_code(language, code_or_description)
        elif task == "optimize":
            return optimize_code(language, code_or_description)
        else:
            return {
                "status": "error",
                "error": f"Unknown task: {task}"
            }
            
    except Exception as e:
        return {
            "language": language,
            "task": task,
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


def generate_code(language: str, description: str) -> Dict[str, Any]:
    """Generate code based on description."""
    
    # Code templates for common tasks
    templates = {
        "python": {
            "hello_world": '''def main():
    print("Hello, World!")

if __name__ == "__main__":
    main()''',
            "read_file": '''def read_file(file_path):
    """Read and return file contents."""
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"File {file_path} not found")
        return None''',
            "api_request": '''import requests

def make_api_request(url, method='GET', data=None):
    """Make an API request."""
    try:
        response = requests.request(method, url, json=data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return None''',
            "class_example": '''class Example:
    """Example class with common patterns."""
    
    def __init__(self, name):
        self.name = name
        self._private_var = None
    
    def public_method(self):
        """Public method."""
        return f"Hello from {self.name}"
    
    def _private_method(self):
        """Private method."""
        pass
    
    @property
    def private_var(self):
        """Getter for private variable."""
        return self._private_var
    
    @private_var.setter
    def private_var(self, value):
        """Setter for private variable."""
        self._private_var = value'''
        },
        "javascript": {
            "hello_world": '''function main() {
    console.log("Hello, World!");
}

main();''',
            "async_function": '''async function fetchData(url) {
    try {
        const response = await fetch(url);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching data:', error);
        return null;
    }
}''',
            "class_example": '''class Example {
    constructor(name) {
        this.name = name;
        this._privateVar = null;
    }
    
    publicMethod() {
        return `Hello from ${this.name}`;
    }
    
    get privateVar() {
        return this._privateVar;
    }
    
    set privateVar(value) {
        this._privateVar = value;
    }
}'''
        }
    }
    
    # Try to find a matching template
    lang_templates = templates.get(language.lower(), {})
    
    # Simple keyword matching for template selection
    description_lower = description.lower()
    selected_template = None
    
    for key, template in lang_templates.items():
        if key.replace('_', ' ') in description_lower:
            selected_template = template
            break
    
    if selected_template:
        code = selected_template
        template_used = True
    else:
        # Generate a basic structure
        code = f"# TODO: Implement {description}\n# Language: {language}\n\n"
        template_used = False
    
    return {
        "language": language,
        "task": "generate",
        "description": description,
        "code": code,
        "template_used": template_used,
        "suggestions": [
            "Add error handling",
            "Include docstrings/comments",
            "Add input validation",
            "Consider edge cases"
        ],
        "status": "success",
        "timestamp": datetime.utcnow().isoformat()
    }


def explain_code(language: str, code: str) -> Dict[str, Any]:
    """Explain what the code does."""
    
    lines = code.split('\n')
    
    # Basic code analysis
    analysis = {
        "language": language,
        "task": "explain",
        "code": code,
        "analysis": {
            "total_lines": len(lines),
            "non_empty_lines": len([l for l in lines if l.strip()]),
            "comment_lines": len([l for l in lines if l.strip().startswith('#') or l.strip().startswith('//')]),
        },
        "components": [],
        "explanation": "",
        "status": "success",
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Detect common patterns
    components = []
    
    if 'def ' in code or 'function ' in code:
        components.append("Function definitions")
    if 'class ' in code:
        components.append("Class definitions")
    if 'import ' in code or 'require(' in code:
        components.append("Module imports")
    if 'if ' in code:
        components.append("Conditional statements")
    if 'for ' in code or 'while ' in code:
        components.append("Loops")
    if 'try:' in code or 'try {' in code:
        components.append("Error handling")
    
    analysis["components"] = components
    
    # Generate explanation
    if components:
        analysis["explanation"] = f"This {language} code contains: {', '.join(components)}. "
    else:
        analysis["explanation"] = f"This is a {language} code snippet. "
    
    analysis["explanation"] += "It performs operations as defined in the code structure."
    
    return analysis


def debug_code(language: str, code: str) -> Dict[str, Any]:
    """Analyze code for potential issues."""
    
    issues = []
    suggestions = []
    
    lines = code.split('\n')
    
    # Common issues to check
    for i, line in enumerate(lines, 1):
        line_stripped = line.strip()
        
        # Check for common Python issues
        if language.lower() == 'python':
            if '==' in line and '=' in line and line.count('=') > 2:
                issues.append({
                    "line": i,
                    "type": "warning",
                    "message": "Possible confusion between assignment (=) and comparison (==)"
                })
            
            if line_stripped.startswith('print(') and line_stripped.endswith(')'):
                suggestions.append({
                    "line": i,
                    "type": "suggestion",
                    "message": "Consider using logging instead of print for production code"
                })
        
        # Check for common JavaScript issues
        elif language.lower() == 'javascript':
            if '==' in line and '===' not in line:
                issues.append({
                    "line": i,
                    "type": "warning",
                    "message": "Consider using === instead of == for strict equality"
                })
            
            if 'var ' in line:
                suggestions.append({
                    "line": i,
                    "type": "suggestion",
                    "message": "Consider using 'let' or 'const' instead of 'var'"
                })
    
    # General checks
    if not any('try' in line.lower() for line in lines):
        suggestions.append({
            "type": "general",
            "message": "Consider adding error handling (try-catch/try-except)"
        })
    
    return {
        "language": language,
        "task": "debug",
        "code": code,
        "issues": issues,
        "suggestions": suggestions,
        "issue_count": len(issues),
        "status": "success",
        "timestamp": datetime.utcnow().isoformat()
    }


def optimize_code(language: str, code: str) -> Dict[str, Any]:
    """Suggest optimizations for the code."""
    
    optimizations = []
    
    lines = code.split('\n')
    
    # Check for optimization opportunities
    for i, line in enumerate(lines, 1):
        line_stripped = line.strip()
        
        # Python optimizations
        if language.lower() == 'python':
            if 'for ' in line and 'range(len(' in line:
                optimizations.append({
                    "line": i,
                    "type": "performance",
                    "current": line_stripped,
                    "suggestion": "Use enumerate() instead of range(len())",
                    "benefit": "More Pythonic and slightly faster"
                })
            
            if '+=' in line and 'str' in line.lower():
                optimizations.append({
                    "line": i,
                    "type": "performance",
                    "suggestion": "Use list and join() for string concatenation in loops",
                    "benefit": "Much faster for multiple concatenations"
                })
        
        # JavaScript optimizations
        elif language.lower() == 'javascript':
            if 'for (var i = 0' in line or 'for (let i = 0' in line:
                optimizations.append({
                    "line": i,
                    "type": "readability",
                    "suggestion": "Consider using forEach(), map(), or for...of",
                    "benefit": "More readable and functional"
                })
    
    # General optimizations
    general_tips = [
        "Cache frequently accessed values",
        "Avoid premature optimization - profile first",
        "Use appropriate data structures",
        "Minimize I/O operations",
        "Consider async/parallel processing for I/O-bound tasks"
    ]
    
    return {
        "language": language,
        "task": "optimize",
        "code": code,
        "optimizations": optimizations,
        "general_tips": general_tips,
        "optimization_count": len(optimizations),
        "status": "success",
        "timestamp": datetime.utcnow().isoformat()
    }


def get_code_snippets(language: str, category: str = "common") -> Dict[str, Any]:
    """Get useful code snippets for a language."""
    
    snippets = {
        "python": {
            "file_operations": [
                "Read file: with open('file.txt', 'r') as f: content = f.read()",
                "Write file: with open('file.txt', 'w') as f: f.write(content)",
                "Append to file: with open('file.txt', 'a') as f: f.write(content)"
            ],
            "data_structures": [
                "List comprehension: [x**2 for x in range(10)]",
                "Dictionary comprehension: {k: v for k, v in items}",
                "Set operations: set1.union(set2), set1.intersection(set2)"
            ],
            "error_handling": [
                "Try-except: try: ... except Exception as e: print(e)",
                "Multiple exceptions: except (TypeError, ValueError) as e: ...",
                "Finally block: try: ... except: ... finally: cleanup()"
            ]
        },
        "javascript": {
            "async": [
                "Async function: async function name() { await promise; }",
                "Promise: new Promise((resolve, reject) => { ... })",
                "Promise.all: await Promise.all([promise1, promise2])"
            ],
            "array_methods": [
                "Map: array.map(item => item * 2)",
                "Filter: array.filter(item => item > 5)",
                "Reduce: array.reduce((acc, item) => acc + item, 0)"
            ]
        }
    }
    
    lang_snippets = snippets.get(language.lower(), {})
    
    return {
        "language": language,
        "category": category,
        "snippets": lang_snippets,
        "status": "success"
    }


if __name__ == "__main__":
    # Test code generation
    result = assist_with_code("python", "generate", "create a hello world program")
    print(json.dumps(result, indent=2))