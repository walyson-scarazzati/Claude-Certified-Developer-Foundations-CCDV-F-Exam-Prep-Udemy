# Claude Certified Developer Course

A comprehensive, hands-on course for mastering the Claude API and building intelligent applications with Anthropic's Claude models. This directory contains practical examples, tutorials, and projects organized by learning progression.

## Course Overview

This course is designed to take you from beginner to advanced Claude developer, covering everything from basic API calls to building sophisticated AI agents, working with vision models, implementing secure patterns, and deploying production-ready applications.

## Learning Path

- **Module 1**: API Fundamentals - Basic and advanced API calls
- **Module 2**: Building Agents - From simple agents to complex agentic patterns
- **Module 3**: Tool Use & Integration - Custom tools and tool calling
- **Module 4**: Vision & Multimodal - Working with images and structured outputs
- **Module 5**: Session Management - Continuing conversations and session handling
- **Module 6**: SubAgents & Orchestration - Advanced agent patterns
- **Module 7**: Claude Code Integration - Programmatic integration with Claude Code
- **Module 8**: MCP Servers & Integrations - Model Context Protocol and plugins
- **Module 9**: Token & Cost Optimization - Understanding token counting and pricing
- **Module 10**: Security Best Practices - Secure API usage and patterns
- **Module 11**: Testing & Quality Assurance - Pytest and test patterns

---

## Prerequisites

Before starting this course, you should have:

- **Python 3.12+** installed on your system
- A basic understanding of Python programming
- An Anthropic API key (get one at [console.anthropic.com](https://console.anthropic.com))
- Familiarity with command-line interfaces
- Basic understanding of REST APIs and JSON

---

## Quick Start

### 1. Set Up Python Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Then add your Anthropic API key to `.env`:

```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 4. Verify Installation

```bash
python main.py
```

---

## Course Structure and Modules

### Module 1: API Calls (1_API_Calls)

**Objective**: Understand the fundamentals of calling the Claude API.

- `1_anthropic_api.py` - Direct API calls using the raw Anthropic SDK
- `2_claudeSDK.py` - Using the high-level Claude SDK
- `3_claudequerysdk.py` - Advanced query patterns with the SDK

**Key Concepts**:
- Making API requests
- Handling responses
- Error handling
- Model selection and parameters

### Module 2: Agents (2_Agents)

**Objective**: Build intelligent agents that can reason and act independently.

- `1_anthropic_api_agent.py` - Agents using the Anthropic API directly
- `2_agentsdk.py` - Agents built with the Claude Agent SDK
- `3_langgraph.py` - Building agents with LangGraph framework

**Key Concepts**:
- Agent loops and state management
- Tool calling in agent context
- Multi-step reasoning
- LangGraph workflows

### Module 3: Tools (3_Tools)

**Objective**: Master tool definition and integration for extending agent capabilities.

- `1_custom_tools.py` - Define and implement custom tools
- `2_stream.py` - Streaming responses and tool calls
- `3_stream_tools.py` - Combining streaming with tool use
- `4_thinking.py` - Leveraging Claude's extended thinking capabilities

**Key Concepts**:
- Tool schemas and validation
- Tool execution patterns
- Streaming implementations
- Extended thinking for complex problems

### Module 4: Vision (4_Vision)

**Objective**: Integrate image processing and multimodal understanding into your applications.

- `1_image_input.py` - Basic image input handling
- `2_image_input_base64.py` - Base64 encoded image processing
- `3_structured_output.py` - Extracting structured data from images
- `4_stream_input.py` - Streaming image analysis

**Key Concepts**:
- Image encoding and transmission
- Vision model capabilities
- Structured output extraction
- Multimodal applications

### Module 5: Sessions (5_Sessions)

**Objective**: Manage conversation state and continuity across API calls.

- `1_continue.py` - Continuing existing conversations
- `2.1_resume.py` - Resuming sessions with specific message IDs
- `2.2_resume.py` - Advanced session resumption patterns
- `3_fork.py` - Forking conversations for branching logic
- `4_session_store.py` - Persistent session storage

**Key Concepts**:
- Session tokens and IDs
- Conversation continuity
- State management
- Branching conversations

### Module 6: SubAgents (6_SubAgents)

**Objective**: Orchestrate multiple specialized agents working together.

- SubAgent creation and management
- Parallel agent execution
- Communication between agents
- Hierarchical agent structures

**Key Concepts**:
- Multi-agent systems
- Agent specialization
- Coordination patterns
- Result aggregation

### Module 7: Claude Code Integration (7_ClaudeFolder)

**Objective**: Integrate with Claude Code for programmatic IDE integration.

- Claude Code SDK usage
- Workspace interaction
- File operations through Claude Code
- IDE plugins and extensions

**Key Concepts**:
- Claude Code API
- Programmatic workspace control
- IDE integration
- Plugin development

### Module 8: MCP Servers & Integrations (8_MCP)

**Objective**: Understand and implement the Model Context Protocol (MCP).

- `1_custom_tools.py` - Define custom tools for MCP
- `2_mcp_server.py` - Building MCP servers
- `3_mcpJSON.py` - MCP configuration and JSON schemas
- `4_list_tools.py` - Listing and discovering tools
- `5_mcp_status.py` - Monitoring MCP status
- `6_mcpddg.py` - MCP debugging and development
- `7.1_skill_apiFetch.py` - API fetching skill implementation
- `7.2_skill_pdf.py` - PDF processing skill
- `7.3_listcommands.py` - Command listing utilities
- `7.4_skill_automate.py` - Automation skill patterns
- `8.1_plugin_list.py` - Plugin discovery and listing
- `8.2_plugin_run.py` - Plugin execution patterns

**Key Concepts**:
- Model Context Protocol
- Tool definition and discovery
- Skill implementation
- Plugin architecture

### Module 9: Token & Cost Optimization (9_TokenCost)

**Objective**: Optimize API usage and understand pricing models.

- Token counting and estimation
- Cost calculation
- Batch processing for efficiency
- Optimization strategies

**Key Concepts**:
- Token counting
- Pricing models
- Batch operations
- Cost monitoring

### Module 10: Security (10_Security)

**Objective**: Implement secure patterns and best practices.

- API key management
- Input validation
- Output sanitization
- Security vulnerabilities and mitigation

**Key Concepts**:
- Secure credential handling
- Input/output validation
- Rate limiting
- Audit logging

### Module 11: Testing & Quality (11_Pytest)

**Objective**: Write comprehensive tests for Claude integrations.

- `1_test_hooks.py` - Testing hooks and callbacks
- Unit testing patterns
- Integration testing
- Mocking Claude API responses

**Key Concepts**:
- Pytest basics
- Mocking and fixtures
- Test organization
- CI/CD integration

---

## Project Setup

### Dependencies

This project uses the following key dependencies:

```
anthropic>=0.120.2          # Official Anthropic SDK
claude-agent-sdk>=0.2.131   # Agent SDK for building agents
langchain>=1.3.16           # LangChain framework
langchain-anthropic>=1.6.1  # LangChain Claude integration
langgraph>=1.2.11           # LangGraph for agent workflows
pydantic>=2.13.4            # Data validation
pytest>=9.1.1               # Testing framework
pytest-asyncio>=1.4.1       # Async testing support
ipython>=9.16.1             # Interactive shell
python-dotenv>=0.9.9        # Environment variable management
```

### Directory Structure

```
claude-vs/
├── 1_API_Calls/          # Module 1: Basic API interactions
├── 2_Agents/             # Module 2: Agent implementations
├── 3_Tools/              # Module 3: Tool definitions and usage
├── 4_Vision/             # Module 4: Vision and multimodal examples
├── 5_Sessions/           # Module 5: Session management
├── 6_SubAgents/          # Module 6: Multi-agent orchestration
├── 7_ClaudeFolder/       # Module 7: Claude Code integration
├── 8_MCP/                # Module 8: MCP servers and plugins
├── 9_TokenCost/          # Module 9: Token counting and optimization
├── 10_Security/          # Module 10: Security patterns
├── 11_Pytest/            # Module 11: Testing patterns
├── my-first-plugin/      # Example Claude Code plugin
├── .env.example          # Environment variables template
├── .mcp.json             # MCP servers configuration
├── .python-version       # Python version (3.12)
├── main.py               # Example agent with tools
├── pyproject.toml        # Project dependencies
└── README.md             # This file
```

---

## How to Use This Course

### Sequential Learning Path

1. **Start with Module 1** (1_API_Calls) to understand the basics
2. **Progress to Module 2** (2_Agents) once comfortable with API calls
3. **Master Module 3** (3_Tools) to build capable agents
4. **Explore Module 4** (4_Vision) for multimodal applications
5. **Study Module 5** (5_Sessions) for stateful applications
6. **Advance to Module 6** (6_SubAgents) for complex systems
7. **Learn Module 7** (7_ClaudeFolder) for IDE integration
8. **Master Module 8** (8_MCP) for extensibility
9. **Optimize with Module 9** (9_TokenCost) for production
10. **Secure with Module 10** (10_Security) for safe deployment
11. **Finalize with Module 11** (11_Pytest) for quality assurance

### Running Examples

Each module contains numbered files that build upon each other:

```bash
# Run an example
cd 1_API_Calls
python 1_anthropic_api.py

# Or from the root directory
python 1_API_Calls/1_anthropic_api.py
```

### Interactive Exploration

Use IPython for interactive learning:

```bash
python -m IPython
>>> from anthropic import Anthropic
>>> client = Anthropic(api_key="your-key")
>>> # Explore interactively
```

---

## Security and Configuration

### Environment Variables

The `.env` file should contain:

```env
ANTHROPIC_API_KEY=sk_...
```

**Important**: Never commit your `.env` file to version control. It's already in `.gitignore`.

### MCP Configuration

MCP servers are configured in `.mcp.json`:

```json
{
    "mcpServers": {
        "claude-code-docs": {
            "type": "http",
            "url": "https://code.claude.com/docs/mcp"
        },
        "ddg-search": {
            "command": "uvx",
            "args": ["duckduckgo-mcp-server"]
        }
    }
}
```

---

## Common Tasks

### Running the Main Example

The `main.py` file demonstrates a complete agent with tools:

```bash
python main.py
# Then ask: "What's the weather in London?"
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest 11_Pytest/1_test_hooks.py

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov
```

### Checking Token Counts

```bash
python 9_TokenCost/token_counter.py "Your text here"
```

### Developing with Claude Code

```bash
# Install Claude Code CLI
npm install -g @anthropic-ai/claude-code

# Run Claude Code in this directory
claude-code
```

---

## Key Concepts

### Claude Models

This course covers multiple Claude models:

- **Claude 3.5 Sonnet** - Best for complex reasoning (recommended for most tasks)
- **Claude 3.5 Haiku** - Fast and efficient for simple tasks
- **Claude 3 Opus** - Most capable for complex analysis (when available)

### Tool Use

Tools extend Claude's capabilities to interact with external systems:

```python
tools = [
    {
        "name": "get_weather",
        "description": "Get weather for a city",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string"}
            },
            "required": ["city"]
        }
    }
]
```

### Agents

Agents are loops where Claude:
1. Reasons about a task
2. Decides to use tools if needed
3. Acts on tool results
4. Repeats until task is complete

### Sessions

Sessions maintain conversation state, allowing:
- Continuous multi-turn conversations
- Resuming previous interactions
- Forking conversations for alternatives

---

## Advanced Topics

### Streaming

For faster user experience with long responses:

```python
with client.messages.stream(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=messages
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

### Vision Models

Process images alongside text:

```python
message = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": base64_image_data
                    }
                },
                {
                    "type": "text",
                    "text": "What's in this image?"
                }
            ]
        }
    ]
)
```

### Extended Thinking

For complex reasoning tasks:

```python
message = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=16000,
    thinking={
        "type": "enabled",
        "budget_tokens": 10000
    },
    messages=messages
)
```

---

## Resources

- [Anthropic Documentation](https://docs.anthropic.com)
- [Claude API Reference](https://docs.anthropic.com/messages/overview)
- [Claude Code Documentation](https://code.claude.com/docs)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [LangChain Documentation](https://python.langchain.com)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph)

---

## Contributing

This is an educational repository. Contributions for improvements are welcome:

1. Create a new branch for your feature
2. Make your changes
3. Follow the coding standards in CLAUDE.md
4. Test your changes with pytest
5. Submit a pull request

### Coding Standards

- Follow PEP 8 guidelines
- Use snake_case for functions and variables
- Add prefix "ansh" to all function names (per CLAUDE.md)
- Include comments for complex logic
- Write clear and concise code

---

## Code Examples

### Simple API Call

```python
from anthropic import Anthropic

client = Anthropic(api_key="your-key")

message = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello, Claude!"}
    ]
)

print(message.content[0].text)
```

### Agent with Tools

```python
# See main.py for a complete working example
```

### Vision Example

```python
# See 4_Vision/ for complete vision examples
```

---

## Troubleshooting

### "ANTHROPIC_API_KEY not found"

Make sure you've created a `.env` file with your API key:

```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### Import Errors

Ensure all dependencies are installed:

```bash
pip install -e .
# or
uv sync
```

### Python Version

This project requires Python 3.12+:

```bash
python --version
# Should output: Python 3.12.x or higher
```

---

## License

This educational course material is provided as-is for learning purposes.

---

## Course Completion

Upon completing this course, you will be able to:

- Make API calls to Claude with various parameters
- Build intelligent agents that can reason and act
- Define and use tools to extend agent capabilities
- Process and analyze images with vision models
- Manage multi-turn conversations with sessions
- Orchestrate multiple agents for complex tasks
- Integrate with Claude Code for IDE automation
- Build and deploy MCP servers
- Optimize tokens and costs for production
- Implement secure patterns and best practices
- Write comprehensive tests for AI applications

---

## Support

For questions or issues:

1. Check the specific module documentation
2. Review the example code in each module
3. Consult the Anthropic documentation

---

**Happy Learning!**

