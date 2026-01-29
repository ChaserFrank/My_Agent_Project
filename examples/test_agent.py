"""
Test script for the Advanced Assistant Agent
Demonstrates how to use the agent's tools
"""

import sys
import os
import json

# Add parent directory to path to import tools
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tools import (
    search_web,
    calculate,
    get_weather,
    process_file,
    manage_tasks,
    assist_with_code
)


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def test_web_search():
    """Test web search functionality."""
    print_section("Testing Web Search")
    
    result = search_web("artificial intelligence trends 2024", num_results=3)
    print(json.dumps(result, indent=2))


def test_calculator():
    """Test calculator functionality."""
    print_section("Testing Calculator")
    
    # Basic calculation
    print("Basic calculation:")
    result = calculate("2 + 2 * 3")
    print(json.dumps(result, indent=2))
    
    # Advanced calculation
    print("\nAdvanced calculation:")
    result = calculate("sqrt(16) + pow(2, 3)")
    print(json.dumps(result, indent=2))
    
    # Mathematical functions
    print("\nTrigonometry:")
    result = calculate("sin(pi/2)")
    print(json.dumps(result, indent=2))


def test_weather():
    """Test weather lookup functionality."""
    print_section("Testing Weather Lookup")
    
    result = get_weather("Nairobi", units="metric")
    print(json.dumps(result, indent=2))


def test_file_processor():
    """Test file processing functionality."""
    print_section("Testing File Processor")
    
    # Create a test file
    test_file = "test_sample.txt"
    with open(test_file, 'w') as f:
        f.write("This is a test file.\n")
        f.write("It contains multiple lines.\n")
        f.write("For testing the file processor tool.\n")
        f.write("Python is awesome!\n")
    
    # Read file
    print("Reading file:")
    result = process_file(test_file, "read")
    print(json.dumps(result, indent=2))
    
    # Analyze file
    print("\nAnalyzing file:")
    result = process_file(test_file, "analyze")
    print(json.dumps(result, indent=2))
    
    # Clean up
    os.remove(test_file)
    print(f"\nCleaned up test file: {test_file}")


def test_task_manager():
    """Test task management functionality."""
    print_section("Testing Task Manager")
    
    # Create a task
    print("Creating task:")
    result = manage_tasks("create", {
        "title": "Complete project documentation",
        "description": "Write comprehensive documentation for the agent",
        "priority": "high",
        "tags": ["documentation", "important"]
    })
    print(json.dumps(result, indent=2))
    
    # List tasks
    print("\nListing all tasks:")
    result = manage_tasks("list")
    print(json.dumps(result, indent=2))
    
    # Get statistics
    print("\nTask statistics:")
    result = manage_tasks("statistics")
    print(json.dumps(result, indent=2))


def test_code_helper():
    """Test code helper functionality."""
    print_section("Testing Code Helper")
    
    # Generate code
    print("Generating Python code:")
    result = assist_with_code(
        "python",
        "generate",
        "create a hello world program"
    )
    print(json.dumps(result, indent=2))
    
    # Explain code
    print("\nExplaining code:")
    sample_code = """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
"""
    result = assist_with_code("python", "explain", sample_code)
    print(json.dumps(result, indent=2))
    
    # Debug code
    print("\nDebugging code:")
    buggy_code = """
x = 5
if x = 5:
    print(x)
"""
    result = assist_with_code("python", "debug", buggy_code)
    print(json.dumps(result, indent=2))


def run_all_tests():
    """Run all test functions."""
    print("\n" + "=" * 60)
    print("  ADVANCED ASSISTANT AGENT - TOOL TESTING")
    print("=" * 60)
    
    tests = [
        ("Web Search", test_web_search),
        ("Calculator", test_calculator),
        ("Weather", test_weather),
        ("File Processor", test_file_processor),
        ("Task Manager", test_task_manager),
        ("Code Helper", test_code_helper)
    ]
    
    for name, test_func in tests:
        try:
            test_func()
        except Exception as e:
            print(f"\n❌ Error in {name} test: {e}")
    
    print("\n" + "=" * 60)
    print("  TESTING COMPLETE")
    print("=" * 60 + "\n")


def interactive_mode():
    """Run in interactive mode."""
    print("\n" + "=" * 60)
    print("  INTERACTIVE MODE")
    print("=" * 60)
    print("\nAvailable tools:")
    print("1. Web Search")
    print("2. Calculator")
    print("3. Weather")
    print("4. File Processor")
    print("5. Task Manager")
    print("6. Code Helper")
    print("7. Run All Tests")
    print("0. Exit")
    
    while True:
        try:
            choice = input("\nSelect a tool (0-7): ").strip()
            
            if choice == "0":
                print("Goodbye!")
                break
            elif choice == "1":
                test_web_search()
            elif choice == "2":
                test_calculator()
            elif choice == "3":
                test_weather()
            elif choice == "4":
                test_file_processor()
            elif choice == "5":
                test_task_manager()
            elif choice == "6":
                test_code_helper()
            elif choice == "7":
                run_all_tests()
            else:
                print("Invalid choice. Please select 0-7.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Test the Advanced Assistant Agent tools")
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "--tool",
        "-t",
        choices=["web", "calc", "weather", "file", "task", "code"],
        help="Test a specific tool"
    )
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.tool:
        tool_map = {
            "web": test_web_search,
            "calc": test_calculator,
            "weather": test_weather,
            "file": test_file_processor,
            "task": test_task_manager,
            "code": test_code_helper
        }
        tool_map[args.tool]()
    else:
        run_all_tests()