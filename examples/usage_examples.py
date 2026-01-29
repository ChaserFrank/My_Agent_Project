"""
Comprehensive Usage Examples for Advanced Assistant Agent
Demonstrates various use cases and tool combinations
"""

import sys
import os
import json
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tools import (
    search_web,
    calculate,
    convert_units,
    get_weather,
    get_weather_forecast,
    process_file,
    manage_tasks,
    assist_with_code
)


def example_research_workflow():
    """
    Example: Research workflow combining multiple tools
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Research Workflow")
    print("="*60 + "\n")
    
    # Step 1: Search for information
    print("Step 1: Searching for AI trends...")
    search_results = search_web("artificial intelligence trends 2024", num_results=3)
    print(f"Found {len(search_results['results'])} results")
    
    # Step 2: Create a task to review findings
    print("\nStep 2: Creating task to review findings...")
    task = manage_tasks("create", {
        "title": "Review AI trends research",
        "description": "Analyze the latest AI trends from web search",
        "priority": "high",
        "due_date": (datetime.utcnow() + timedelta(days=2)).isoformat()
    })
    print(f"Task created: {task['task']['id']}")
    
    # Step 3: Generate code to process the data
    print("\nStep 3: Generating code to process research data...")
    code = assist_with_code(
        "python",
        "generate",
        "function to extract URLs from search results"
    )
    print("Code generated successfully")
    
    print("\n✅ Research workflow completed!")


def example_data_analysis():
    """
    Example: Data analysis workflow
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Data Analysis Workflow")
    print("="*60 + "\n")
    
    # Create sample data file
    sample_file = "sample_data.txt"
    with open(sample_file, 'w') as f:
        f.write("Data Analysis Report\n")
        f.write("=" * 50 + "\n\n")
        f.write("Total Sales: $125,000\n")
        f.write("Total Customers: 450\n")
        f.write("Average Order Value: $277.78\n")
        f.write("Top Product: Widget Pro\n")
        f.write("Growth Rate: 15.5%\n")
    
    # Step 1: Read the file
    print("Step 1: Reading data file...")
    file_content = process_file(sample_file, "read")
    print(f"File size: {file_content['metadata']['size_bytes']} bytes")
    
    # Step 2: Analyze the file
    print("\nStep 2: Analyzing file content...")
    analysis = process_file(sample_file, "analyze")
    print(f"Total words: {analysis['statistics']['total_words']}")
    print(f"Total lines: {analysis['statistics']['total_lines']}")
    
    # Step 3: Extract numbers for calculations
    print("\nStep 3: Performing calculations...")
    avg_calculation = calculate("125000 / 450")
    print(f"Calculated average: ${avg_calculation['result']:.2f}")
    
    # Step 4: Create summary task
    print("\nStep 4: Creating summary task...")
    task = manage_tasks("create", {
        "title": "Prepare data analysis presentation",
        "description": "Create slides based on the analysis",
        "priority": "medium"
    })
    print(f"Task created: {task['task']['id']}")
    
    # Cleanup
    os.remove(sample_file)
    print("\n✅ Data analysis workflow completed!")


def example_weather_planning():
    """
    Example: Weather-based planning
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Weather-Based Planning")
    print("="*60 + "\n")
    
    # Step 1: Check current weather
    print("Step 1: Checking current weather in Nairobi...")
    current = get_weather("Nairobi", units="metric")
    temp = current['current']['temperature']
    condition = current['current']['condition']
    print(f"Current: {temp}°C, {condition}")
    
    # Step 2: Get forecast
    print("\nStep 2: Getting 5-day forecast...")
    forecast = get_weather_forecast("Nairobi", days=5)
    print(f"Forecast for {forecast['forecast_days']} days:")
    for day in forecast['forecast'][:3]:
        print(f"  {day['day_of_week']}: {day['temperature']['high']}°C / {day['temperature']['low']}°C - {day['condition']}")
    
    # Step 3: Create weather-dependent tasks
    print("\nStep 3: Creating weather-dependent tasks...")
    if temp > 25:
        task = manage_tasks("create", {
            "title": "Schedule outdoor team meeting",
            "description": "Weather is good for outdoor activities",
            "priority": "low"
        })
        print(f"Created task: {task['task']['title']}")
    
    print("\n✅ Weather planning completed!")


def example_code_development():
    """
    Example: Code development workflow
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Code Development Workflow")
    print("="*60 + "\n")
    
    # Step 1: Generate initial code
    print("Step 1: Generating initial code...")
    code_gen = assist_with_code(
        "python",
        "generate",
        "function to calculate fibonacci numbers"
    )
    print("Code generated:")
    print(code_gen['code'][:200] + "...")
    
    # Step 2: Explain the code
    print("\nStep 2: Getting code explanation...")
    sample_code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
"""
    explanation = assist_with_code("python", "explain", sample_code)
    print(f"Components found: {', '.join(explanation['components'])}")
    
    # Step 3: Debug code
    print("\nStep 3: Debugging code...")
    buggy_code = """
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)
"""
    debug_result = assist_with_code("python", "debug", buggy_code)
    print(f"Issues found: {debug_result['issue_count']}")
    print(f"Suggestions: {len(debug_result['suggestions'])}")
    
    # Step 4: Create development task
    print("\nStep 4: Creating development task...")
    task = manage_tasks("create", {
        "title": "Optimize fibonacci function",
        "description": "Implement memoization for better performance",
        "priority": "medium",
        "tags": ["optimization", "algorithms"]
    })
    print(f"Task created: {task['task']['id']}")
    
    print("\n✅ Code development workflow completed!")


def example_unit_conversions():
    """
    Example: Various unit conversions
    """
    print("\n" + "="*60)
    print("EXAMPLE 5: Unit Conversions")
    print("="*60 + "\n")
    
    conversions = [
        (100, "cm", "m", "Length"),
        (5, "km", "mile", "Distance"),
        (75, "kg", "lb", "Weight"),
        (25, "celsius", "fahrenheit", "Temperature"),
        (2, "gallon", "l", "Volume")
    ]
    
    for value, from_unit, to_unit, category in conversions:
        result = convert_units(value, from_unit, to_unit)
        if result['status'] == 'success':
            print(f"{category}: {value} {from_unit} = {result['formatted_result']} {to_unit}")
    
    print("\n✅ Unit conversions completed!")


def example_task_management():
    """
    Example: Comprehensive task management
    """
    print("\n" + "="*60)
    print("EXAMPLE 6: Task Management")
    print("="*60 + "\n")
    
    # Create multiple tasks
    print("Creating tasks...")
    tasks_to_create = [
        {"title": "Write project proposal", "priority": "high"},
        {"title": "Review code changes", "priority": "medium"},
        {"title": "Update documentation", "priority": "low"},
        {"title": "Team meeting preparation", "priority": "high"}
    ]
    
    for task_data in tasks_to_create:
        task = manage_tasks("create", task_data)
        print(f"  ✓ {task['task']['title']}")
    
    # List all tasks
    print("\nListing all tasks...")
    all_tasks = manage_tasks("list")
    print(f"Total tasks: {all_tasks['count']}")
    
    # Filter by priority
    print("\nHigh priority tasks:")
    high_priority = manage_tasks("list", {"priority": "high"})
    for task in high_priority['tasks']:
        print(f"  • {task['title']}")
    
    # Get statistics
    print("\nTask statistics:")
    stats = manage_tasks("statistics")
    print(f"  Total: {stats['total_tasks']}")
    print(f"  By status: {stats['by_status']}")
    print(f"  Completion rate: {stats['completion_rate']}%")
    
    print("\n✅ Task management completed!")


def example_file_operations():
    """
    Example: Advanced file operations
    """
    print("\n" + "="*60)
    print("EXAMPLE 7: File Operations")
    print("="*60 + "\n")
    
    # Create a sample Python file
    sample_file = "sample_code.py"
    with open(sample_file, 'w') as f:
        f.write("""
# Sample Python Code
import os
import sys

def greet(name):
    \"\"\"Greet a person by name.\"\"\"
    return f"Hello, {name}!"

class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b

if __name__ == "__main__":
    print(greet("World"))
""")
    
    # Analyze the file
    print("Analyzing Python file...")
    analysis = process_file(sample_file, "analyze")
    print(f"Lines: {analysis['statistics']['total_lines']}")
    print(f"Words: {analysis['statistics']['total_words']}")
    if 'code_metrics' in analysis:
        print(f"Functions: {analysis['code_metrics']['function_definitions']}")
        print(f"Classes: {analysis['code_metrics']['class_definitions']}")
        print(f"Imports: {analysis['code_metrics']['imports']}")
    
    # Summarize the file
    print("\nSummarizing file...")
    summary = process_file(sample_file, "summarize")
    print(f"File size: {summary['summary']['file_size']} bytes")
    
    # Extract patterns
    print("\nExtracting function definitions...")
    extract = process_file(sample_file, "extract", {
        "type": "regex",
        "pattern": r"def\s+\w+\([^)]*\):"
    })
    print(f"Found {extract['count']} function definitions")
    
    # Cleanup
    os.remove(sample_file)
    print("\n✅ File operations completed!")


def run_all_examples():
    """Run all example workflows."""
    print("\n" + "="*60)
    print("  ADVANCED ASSISTANT AGENT - USAGE EXAMPLES")
    print("="*60)
    
    examples = [
        ("Research Workflow", example_research_workflow),
        ("Data Analysis", example_data_analysis),
        ("Weather Planning", example_weather_planning),
        ("Code Development", example_code_development),
        ("Unit Conversions", example_unit_conversions),
        ("Task Management", example_task_management),
        ("File Operations", example_file_operations)
    ]
    
    for name, example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"\n❌ Error in {name}: {e}")
    
    print("\n" + "="*60)
    print("  ALL EXAMPLES COMPLETED")
    print("="*60 + "\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run usage examples")
    parser.add_argument(
        "--example",
        "-e",
        type=int,
        choices=range(1, 8),
        help="Run a specific example (1-7)"
    )
    
    args = parser.parse_args()
    
    if args.example:
        examples = [
            example_research_workflow,
            example_data_analysis,
            example_weather_planning,
            example_code_development,
            example_unit_conversions,
            example_task_management,
            example_file_operations
        ]
        examples[args.example - 1]()
    else:
        run_all_examples()