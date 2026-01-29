"""
File Processor Tool
Reads, analyzes, and processes text files
"""

import os
import json
from typing import Dict, Any, Optional, List
from datetime import datetime
import re
from collections import Counter


def process_file(
    file_path: str,
    operation: str,
    options: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Processes text files for analysis or transformation.
    
    Args:
        file_path: Path to the file
        operation: Operation to perform ('read', 'analyze', 'summarize', 'extract')
        options: Additional options for the operation
    
    Returns:
        Dictionary containing the operation result
    """
    if options is None:
        options = {}
    
    try:
        if not os.path.exists(file_path):
            return {
                "file_path": file_path,
                "status": "error",
                "error": "File not found"
            }
        
        # Route to appropriate operation
        if operation == "read":
            return read_file(file_path, options)
        elif operation == "analyze":
            return analyze_file(file_path, options)
        elif operation == "summarize":
            return summarize_file(file_path, options)
        elif operation == "extract":
            return extract_from_file(file_path, options)
        else:
            return {
                "file_path": file_path,
                "status": "error",
                "error": f"Unknown operation: {operation}"
            }
            
    except Exception as e:
        return {
            "file_path": file_path,
            "operation": operation,
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


def read_file(file_path: str, options: Dict[str, Any]) -> Dict[str, Any]:
    """Read file contents."""
    try:
        encoding = options.get('encoding', 'utf-8')
        max_lines = options.get('max_lines', None)
        
        with open(file_path, 'r', encoding=encoding) as f:
            if max_lines:
                lines = [f.readline() for _ in range(max_lines)]
                content = ''.join(lines)
            else:
                content = f.read()
        
        file_stats = os.stat(file_path)
        
        return {
            "file_path": file_path,
            "operation": "read",
            "content": content,
            "metadata": {
                "size_bytes": file_stats.st_size,
                "lines": content.count('\n') + 1,
                "characters": len(content),
                "modified_time": datetime.fromtimestamp(file_stats.st_mtime).isoformat()
            },
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        return {
            "file_path": file_path,
            "status": "error",
            "error": str(e)
        }


def analyze_file(file_path: str, options: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze file contents and provide statistics."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Basic statistics
        lines = content.split('\n')
        words = content.split()
        
        # Word frequency
        word_freq = Counter(word.lower().strip('.,!?;:') for word in words)
        top_words = word_freq.most_common(10)
        
        # Character analysis
        char_count = Counter(content.lower())
        
        # Line length statistics
        line_lengths = [len(line) for line in lines]
        avg_line_length = sum(line_lengths) / len(line_lengths) if line_lengths else 0
        
        analysis = {
            "file_path": file_path,
            "operation": "analyze",
            "statistics": {
                "total_lines": len(lines),
                "total_words": len(words),
                "total_characters": len(content),
                "total_characters_no_spaces": len(content.replace(' ', '')),
                "average_line_length": round(avg_line_length, 2),
                "average_word_length": round(sum(len(w) for w in words) / len(words), 2) if words else 0,
                "blank_lines": sum(1 for line in lines if not line.strip()),
                "unique_words": len(set(word.lower() for word in words))
            },
            "top_words": [{"word": word, "count": count} for word, count in top_words],
            "file_type": os.path.splitext(file_path)[1],
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Add code-specific analysis if it's a code file
        code_extensions = ['.py', '.js', '.java', '.cpp', '.c', '.cs', '.go', '.rs']
        if any(file_path.endswith(ext) for ext in code_extensions):
            analysis["code_metrics"] = analyze_code(content)
        
        return analysis
        
    except Exception as e:
        return {
            "file_path": file_path,
            "status": "error",
            "error": str(e)
        }


def analyze_code(content: str) -> Dict[str, Any]:
    """Analyze code-specific metrics."""
    # Simple code analysis
    comment_lines = len(re.findall(r'^\s*#|^\s*//', content, re.MULTILINE))
    function_defs = len(re.findall(r'\bdef\s+\w+|function\s+\w+|func\s+\w+', content))
    class_defs = len(re.findall(r'\bclass\s+\w+', content))
    
    return {
        "comment_lines": comment_lines,
        "function_definitions": function_defs,
        "class_definitions": class_defs,
        "imports": len(re.findall(r'^\s*import\s+|^\s*from\s+.*\s+import', content, re.MULTILINE))
    }


def summarize_file(file_path: str, options: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a summary of the file contents."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        words = content.split()
        
        # Extract first and last few lines as preview
        preview_lines = options.get('preview_lines', 5)
        first_lines = '\n'.join(lines[:preview_lines])
        last_lines = '\n'.join(lines[-preview_lines:]) if len(lines) > preview_lines else ''
        
        # Extract key sentences (simple heuristic: longer sentences)
        sentences = re.split(r'[.!?]+', content)
        key_sentences = sorted(sentences, key=len, reverse=True)[:3]
        
        return {
            "file_path": file_path,
            "operation": "summarize",
            "summary": {
                "total_lines": len(lines),
                "total_words": len(words),
                "first_lines": first_lines,
                "last_lines": last_lines,
                "key_sentences": [s.strip() for s in key_sentences if s.strip()],
                "file_size": os.path.getsize(file_path)
            },
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        return {
            "file_path": file_path,
            "status": "error",
            "error": str(e)
        }


def extract_from_file(file_path: str, options: Dict[str, Any]) -> Dict[str, Any]:
    """Extract specific information from file based on patterns."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        pattern = options.get('pattern', None)
        extract_type = options.get('type', 'regex')
        
        extracted = []
        
        if extract_type == 'regex' and pattern:
            matches = re.findall(pattern, content)
            extracted = matches
        elif extract_type == 'emails':
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            extracted = re.findall(email_pattern, content)
        elif extract_type == 'urls':
            url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
            extracted = re.findall(url_pattern, content)
        elif extract_type == 'phone':
            phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
            extracted = re.findall(phone_pattern, content)
        elif extract_type == 'dates':
            date_pattern = r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b'
            extracted = re.findall(date_pattern, content)
        
        return {
            "file_path": file_path,
            "operation": "extract",
            "extract_type": extract_type,
            "pattern": pattern,
            "results": extracted,
            "count": len(extracted),
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        return {
            "file_path": file_path,
            "status": "error",
            "error": str(e)
        }


if __name__ == "__main__":
    # Test the functions
    test_file = "test.txt"
    
    # Create a test file
    with open(test_file, 'w') as f:
        f.write("This is a test file.\nIt has multiple lines.\nFor testing purposes.")
    
    print("Read operation:")
    print(json.dumps(process_file(test_file, "read"), indent=2))
    
    print("\nAnalyze operation:")
    print(json.dumps(process_file(test_file, "analyze"), indent=2))
    
    # Clean up
    os.remove(test_file)