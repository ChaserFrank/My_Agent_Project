# Hello World Agent - watsonx Orchestrate ADK

A simple Hello World agent built with watsonx Orchestrate Agent Development Kit (ADK) for learning and demonstration purposes.

## 📋 Description

This is a tutorial agent that demonstrates the basics of creating agents with watsonx Orchestrate ADK. The agent responds to user queries and introduces itself when asked "who are you".

## 🚀 Features

- Simple conversational agent
- Built with watsonx Orchestrate ADK
- Uses Llama 3.2 90B Vision Instruct model
- Easy to understand and extend

## 📁 Project Structure

```
My_Agent_Project/
├── hello-world-agent.yaml    # Agent configuration file
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

## 🛠️ Prerequisites

- watsonx Orchestrate account
- watsonx Orchestrate ADK installed
- Python 3.8 or higher (if using Python SDK)
- Access to watsonx AI models

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/My_Agent_Project.git
cd My_Agent_Project
```

2. Install watsonx Orchestrate ADK (if not already installed):
```bash
pip install watsonx-orchestrate-adk
```

## 🎯 Usage

### Deploy the Agent

```bash
# Deploy using watsonx Orchestrate CLI
watsonx-orchestrate deploy hello-world-agent.yaml
```

### Test the Agent

Once deployed, you can interact with the agent:

**Example Interaction:**
```
User: Who are you?
Agent: I'm the Hello World Agent. Congratulations on completing the Getting Started with watsonx Orchestrate ADK tutorial!
```

## 📝 Configuration

The agent is configured in `hello-world-agent.yaml`:

- **spec_version**: v1
- **kind**: native
- **name**: Hello_World_Agent
- **llm**: watsonx/meta-llama/llama-3-2-90b-vision-instruct
- **style**: default

### Extending the Agent

#### Adding Collaborators

To enable this agent to work with other agents:

```yaml
collaborators:
  - name: DataAnalysisAgent
    description: Handles data processing tasks
  - name: CustomerServiceAgent
    description: Manages customer inquiries
```

#### Adding Tools

To give the agent access to external tools/APIs:

```yaml
tools:
  - name: weather_api
    description: Get current weather information
    endpoint: https://api.example.com/weather
  - name: calculator
    description: Perform mathematical calculations
```

## 🔧 Development

### Local Testing

```bash
# Test the agent configuration
watsonx-orchestrate validate hello-world-agent.yaml

# Run in development mode
watsonx-orchestrate run hello-world-agent.yaml --dev
```

### Making Changes

1. Edit `hello-world-agent.yaml` to modify agent behavior
2. Update instructions, add tools, or configure collaborators
3. Test your changes locally
4. Deploy to watsonx Orchestrate

## 📚 Resources

- [watsonx Orchestrate Documentation](https://www.ibm.com/docs/en/watsonx/watson-orchestrate)
- [Agent Development Kit Guide](https://www.ibm.com/docs/en/watsonx/adk)
- [watsonx AI Models](https://www.ibm.com/products/watsonx-ai)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

Your Name - [@yourhandle](https://twitter.com/yourhandle)

## 🙏 Acknowledgments

- IBM watsonx Orchestrate team for the ADK
- watsonx AI for providing the LLM models
- Tutorial contributors and community

## 📞 Support

For issues and questions:
- Open an issue in this repository
- Contact: your.email@example.com
- Documentation: [watsonx Orchestrate Docs](https://www.ibm.com/docs/en/watsonx)

---

**Note**: This is a tutorial project. For production use, please review security best practices and add appropriate error handling, authentication, and monitoring.