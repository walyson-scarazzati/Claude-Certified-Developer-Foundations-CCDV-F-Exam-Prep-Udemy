# Claude Certified Developer Foundations (CCDV-F) - Exam Prep

Course resources for the Udemy course [Claude Certified Developer Foundations (CCDV-F) - Exam Prep](https://www.udemy.com/course/claude-certified-developer-foundations-ccdv-f-exam-prep-n/).

This repository contains lesson examples, exercises, reference notes, and sample data for learning how to build applications with Anthropic Claude APIs and Claude Code.

## Repository Contents

| Path | Description |
| --- | --- |
| [`Claude_VSCode/`](./Claude_VSCode/) | Hands-on Python examples organized by course module |
| [`Course Map/`](./Course%20Map/) | Course map and learning materials |
| [`Notes/`](./Notes/) | Personal course notes and diagrams |
| [`SampleData/`](./SampleData/) | Sample datasets used in exercises |

## Python Examples

The [`Claude_VSCode/`](./Claude_VSCode/) directory includes examples covering:

1. Anthropic API calls
2. Agents and agent SDKs
3. Custom tools and streaming
4. Vision and structured outputs
5. Sessions and session storage
6. Subagents
7. Claude folder configuration
8. MCP servers, skills, and plugins
9. Token tracking and cost estimation
10. Hooks and security
11. Pytest-based examples

The directory has its own setup and module documentation in [`Claude_VSCode/README.md`](./Claude_VSCode/README.md).

## Getting Started

### Requirements

- Python 3.12 or newer
- An Anthropic API key
- [uv](https://docs.astral.sh/uv/) or pip

### Setup

```bash
cd Claude_VSCode
uv sync
```

Create a `.env` file and add your API key:

```env
ANTHROPIC_API_KEY=your_api_key_here
```

Run an example:

```bash
python 1_API_Calls/1_anthropic_api.py
```

Run the tests:

```bash
pytest
```

## Security

Do not commit API keys or other credentials. Keep secrets in environment variables or a local `.env` file excluded from version control.

## Official Resources

- [Anthropic Documentation](https://docs.anthropic.com/)
- [Claude API](https://docs.anthropic.com/en/api/overview)
- [Claude Code Documentation](https://code.claude.com/docs)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Disclaimer

This repository is an independent collection of course resources and practical examples. It is not affiliated with or endorsed by Anthropic or Udemy.
