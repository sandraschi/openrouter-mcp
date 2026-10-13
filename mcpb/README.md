# openrouter-mcp (MCPB Bundle)

SOTA 2026 OpenRouter MCP Server

## Usage

Add to \claude_desktop_config.json\:
\\\json
{
  "mcpServers": {
    "openrouter-mcp": {
      "command": "uv",
      "args": ["run", "--directory", "\D:\Dev\repos", "python", "-m", "openrouter_mcp"],
      "env": { "PYTHONPATH": "\D:\Dev\repos/src" }
    }
  }
}
\\\

## Tools

- **openrouter_check_usage**: openrouter_check_usage
- **openrouter_list_models**: openrouter_list_models

## Requirements

- Python 3.12+
- uv
