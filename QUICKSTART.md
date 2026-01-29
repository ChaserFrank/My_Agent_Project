# Quick Start Guide - Advanced Assistant Agent

Get up and running with the Advanced Assistant Agent in 5 minutes!

## 🚀 Quick Setup

### 1. Install Dependencies

```bash
# Clone the repository
git clone https://github.com/yourusername/My_Agent_Project.git
cd My_Agent_Project

# Install required packages
pip install -r requirements.txt
```

### 2. Test the Tools

```bash
# Run all tool tests
python examples/test_agent.py
```

### 3. Deploy the Agent

```bash
# Deploy to watsonx Orchestrate
watsonx-orchestrate deploy hello-world-agent.yaml
```

## 💡 Quick Examples

### Example 1: Web Search
```python
from tools import search_web

result = search_web("latest AI news", num_results=3)
print(result)
```

### Example 2: Calculator
```python
from tools import calculate

result = calculate("sqrt(144) + 2^3")
print(f"Result: {result['result']}")
```

### Example 3: Weather
```python
from tools import get_weather

weather = get_weather("Nairobi", units="metric")
print(f"Temperature: {weather['current']['temperature']}°C")
```

### Example 4: Task Management
```python
from tools import manage_tasks

# Create a task
task = manage_tasks("create", {
    "title": "Review documentation",
    "priority": "high"
})

# List all tasks
tasks = manage_tasks("list")
print(f"Total tasks: {tasks['count']}")
```

### Example 5: Code Generation
```python
from tools import assist_with_code

code = assist_with_code(
    "python",
    "generate",
    "function to read a CSV file"
)
print(code['code'])
```

## 🎯 Common Use Cases

### Use Case 1: Research Assistant
```
User: "Search for recent developments in quantum computing"
Agent: [Uses web_search] → Returns latest articles and summaries
```

### Use Case 2: Data Analysis Helper
```
User: "Analyze the file data.txt and give me statistics"
Agent: [Uses file_processor] → Returns word count, line count, analysis
```

### Use Case 3: Project Manager
```
User: "Create a task to review the Q4 report with high priority"
Agent: [Uses task_manager] → Creates and tracks the task
```

### Use Case 4: Coding Assistant
```
User: "Generate a Python function to sort a list"
Agent: [Uses code_helper] → Generates optimized code with explanation
```

## 🔧 Configuration Tips

### Customize Tool Behavior

Edit `config.yaml`:

```yaml
tools:
  web_search:
    max_results: 10  # Increase search results
  
  calculator:
    precision: 10    # More decimal places
  
  weather:
    default_units: "imperial"  # Use Fahrenheit
```

### Enable Debug Mode

```yaml
development:
  debug_mode: true
  verbose_logging: true
```

## 🐛 Troubleshooting

### Issue: Import errors
**Solution:** Make sure you're in the project directory and dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Tool not working
**Solution:** Check if the tool is enabled in `config.yaml`
```yaml
tools:
  tool_name:
    enabled: true
```

### Issue: Rate limiting
**Solution:** Adjust rate limits in `config.yaml`
```yaml
rate_limit:
  requests_per_minute: 120
```

## 📚 Next Steps

1. **Read the full README.md** for detailed documentation
2. **Explore the tools/** directory to understand implementations
3. **Customize config.yaml** for your specific needs
4. **Add your own tools** following the existing patterns
5. **Deploy to production** with proper API keys and security settings

## 🆘 Getting Help

- Check the [README.md](README.md) for detailed documentation
- Review [examples/test_agent.py](examples/test_agent.py) for usage examples
- Visit [watsonx Orchestrate Documentation](https://www.ibm.com/docs/en/watsonx/watson-orchestrate)

## ✅ Checklist

- [ ] Dependencies installed
- [ ] Tools tested successfully
- [ ] Configuration customized
- [ ] Agent deployed
- [ ] First interaction completed

Happy coding! 🎉