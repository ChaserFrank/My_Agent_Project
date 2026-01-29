# Advanced Assistant Agent - watsonx Orchestrate ADK

An advanced, multi-functional AI agent with comprehensive tools, memory management, and context awareness built with watsonx Orchestrate Agent Development Kit (ADK).

## 📋 Description

This is a production-ready agent that demonstrates advanced capabilities of watsonx Orchestrate ADK. The agent includes multiple tools for web search, calculations, weather information, file processing, task management, and code assistance.

## ✨ Features

### Core Capabilities
- 🔍 **Web Search** - Search the web for current information and facts
- 🧮 **Calculator** - Perform mathematical calculations and unit conversions
- 🌤️ **Weather Lookup** - Get current weather and forecasts for any location
- 📄 **File Processor** - Read, analyze, and process text files
- ✅ **Task Manager** - Create, track, and manage tasks and reminders
- 💻 **Code Helper** - Generate, explain, debug, and optimize code

### Advanced Features
- 🧠 **Memory Management** - Conversation history with context retention
- 🤝 **Agent Collaboration** - Work with other specialized agents
- 🔒 **Security** - Content filtering and input validation
- 📊 **Performance Monitoring** - Rate limiting and optimization
- 🎨 **Structured Responses** - Formatted output with sources and confidence

## 📁 Project Structure

```
My_Agent_Project/
├── hello-world-agent.yaml    # Advanced agent configuration
├── config.yaml                # Configuration settings
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── tools/                     # Tool implementations
│   ├── __init__.py
│   ├── web_search.py         # Web search functionality
│   ├── calculator.py         # Mathematical calculations
│   ├── weather.py            # Weather information
│   ├── file_processor.py     # File operations
│   ├── task_manager.py       # Task management
│   └── code_helper.py        # Code assistance
└── examples/                  # Example scripts
    └── test_agent.py         # Tool testing script
```

## 🛠️ Prerequisites

- watsonx Orchestrate account
- watsonx Orchestrate ADK installed
- Python 3.8 or higher
- Access to watsonx AI models

## 📦 Installation

1. **Clone this repository:**
```bash
git clone https://github.com/yourusername/My_Agent_Project.git
cd My_Agent_Project
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables (optional):**
```bash
# Create .env file for API keys
echo "WEB_SEARCH_API_KEY=your_key_here" > .env
echo "WEATHER_API_KEY=your_key_here" >> .env
```

## 🎯 Usage

### Deploy the Agent

```bash
# Deploy using watsonx Orchestrate CLI
watsonx-orchestrate deploy hello-world-agent.yaml
```

### Test the Tools

Run the test script to verify all tools are working:

```bash
# Run all tests
python examples/test_agent.py

# Run in interactive mode
python examples/test_agent.py --interactive

# Test specific tool
python examples/test_agent.py --tool calc
```

### Example Interactions

**Web Search:**
```
User: Search for the latest AI trends
Agent: [Uses web_search tool to find current information]
```

**Calculator:**
```
User: Calculate sqrt(144) + 2^3
Agent: [Uses calculator tool]
Result: 20.0
```

**Weather:**
```
User: What's the weather in Nairobi?
Agent: [Uses weather tool]
Current temperature: 24°C, Condition: Partly Cloudy
```

**Task Management:**
```
User: Create a task to review the project documentation
Agent: [Uses task_manager tool]
Task TASK-001 created successfully
```

**Code Helper:**
```
User: Generate a Python function to read a file
Agent: [Uses code_helper tool to generate code]
```

## 📝 Configuration

### Agent Configuration (`hello-world-agent.yaml`)

The agent includes:
- **Memory**: Conversation history with 4000 token limit
- **Collaborators**: Integration with specialized agents
- **Tools**: 6 comprehensive tools with detailed parameters
- **LLM Settings**: Optimized temperature and token limits

### Application Configuration (`config.yaml`)

Customize:
- Tool settings and API keys
- Rate limiting and performance
- Security and content filtering
- Logging and monitoring
- Development vs production settings

## 🔧 Tool Details

### 1. Web Search
```python
from tools import search_web

result = search_web("artificial intelligence", num_results=5)
```

**Features:**
- Configurable result count
- Language and region filters
- Time range filtering
- Relevance scoring

### 2. Calculator
```python
from tools import calculate, convert_units

# Mathematical calculations
result = calculate("2 + 2 * 3")

# Unit conversions
result = convert_units(100, "cm", "m")
```

**Features:**
- Safe expression evaluation
- Mathematical functions (sin, cos, sqrt, etc.)
- Unit conversions (length, weight, temperature, volume)
- Equation solving

### 3. Weather Lookup
```python
from tools import get_weather, get_weather_forecast

# Current weather
result = get_weather("Nairobi", units="metric")

# 5-day forecast
result = get_weather_forecast("London", days=5)
```

**Features:**
- Current conditions
- Multi-day forecasts
- Weather alerts
- Air quality information

### 4. File Processor
```python
from tools import process_file

# Read file
result = process_file("document.txt", "read")

# Analyze file
result = process_file("document.txt", "analyze")

# Extract information
result = process_file("document.txt", "extract", {"type": "emails"})
```

**Features:**
- Read and analyze files
- Text statistics and metrics
- Code analysis
- Pattern extraction (emails, URLs, dates)

### 5. Task Manager
```python
from tools import manage_tasks

# Create task
result = manage_tasks("create", {
    "title": "Complete documentation",
    "priority": "high",
    "due_date": "2024-12-31"
})

# List tasks
result = manage_tasks("list", {"status": "pending"})
```

**Features:**
- Create, update, delete tasks
- Priority and status management
- Due date tracking
- Task statistics

### 6. Code Helper
```python
from tools import assist_with_code

# Generate code
result = assist_with_code("python", "generate", "hello world program")

# Explain code
result = assist_with_code("python", "explain", code_snippet)

# Debug code
result = assist_with_code("python", "debug", buggy_code)
```

**Features:**
- Code generation
- Code explanation
- Bug detection
- Optimization suggestions

## 🚀 Development

### Local Testing

```bash
# Validate configuration
watsonx-orchestrate validate hello-world-agent.yaml

# Run in development mode
watsonx-orchestrate run hello-world-agent.yaml --dev

# Test individual tools
python -m tools.calculator
python -m tools.weather
```

### Adding New Tools

1. Create a new tool file in `tools/` directory
2. Implement the tool function with proper error handling
3. Add the tool to `tools/__init__.py`
4. Update `hello-world-agent.yaml` with tool definition
5. Add tests in `examples/test_agent.py`

### Extending Functionality

**Add a new collaborator:**
```yaml
collaborators:
  - name: YourNewAgent
    description: Description of what it does
    trigger_keywords: ["keyword1", "keyword2"]
```

**Modify tool behavior:**
Edit the corresponding file in `tools/` directory and adjust parameters in `config.yaml`.

## 📊 Monitoring and Logging

The agent includes comprehensive logging:

```python
# Logs are written to agent.log
# Configure in config.yaml:
logging:
  level: "INFO"
  format: "json"
  log_tool_usage: true
  log_errors: true
```

## 🔒 Security

- Content filtering enabled by default
- Input validation for all tools
- Output sanitization
- Rate limiting to prevent abuse
- Secure file operations with size limits

## 🧪 Testing

Run the comprehensive test suite:

```bash
# All tests
python examples/test_agent.py

# Interactive testing
python examples/test_agent.py -i

# Specific tool
python examples/test_agent.py -t weather
```

## 📚 Resources

- [watsonx Orchestrate Documentation](https://www.ibm.com/docs/en/watsonx/watson-orchestrate)
- [Agent Development Kit Guide](https://www.ibm.com/docs/en/watsonx/adk)
- [watsonx AI Models](https://www.ibm.com/products/watsonx-ai)
- [Python Documentation](https://docs.python.org/3/)

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Chaserfrank**

## 🙏 Acknowledgments

- watsonx Orchestrate team for the ADK
- IBM for watsonx AI platform
- Open source community for inspiration

## 📝 Changelog

### Version 1.0.0 (2024)
- Initial release with 6 comprehensive tools
- Memory management and context awareness
- Agent collaboration support
- Comprehensive configuration system
- Testing framework and examples

---

**Note**: This is a production-ready agent with advanced features. Review the configuration files and adjust settings according to your needs. For production deployment, ensure proper API keys are configured and security settings are reviewed.