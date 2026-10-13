# openrouter-mcp Agent Context

Quick reference for openrouter-mcp - OpenRouter API access via MCP (FastMCP 3.2).

## Quick Ref
```powershell
# Run (stdio)
uv run python -m openrouter_mcp.server
# Tests
uv run pytest tests/ -q
# Lint
uv run ruff check src/ tests/
```

## What it does
FastMCP server over the OpenRouter API. Discovery + pricing + account + chat
against any model OpenRouter routes to (400+ models behind one key). Requires
OPENROUTER_API_KEY in .env.

## Tools (4)
- openrouter_list_models(query?) - list/filter the model catalog
- openrouter_get_model_details(model_id) - context window + per-1M pricing
- openrouter_check_usage() - API key balance / limit / usage
- openrouter_chat(prompt, model, system?, temperature, max_tokens?, fallback_models?, stream?)
  - chat completion against any model; supports OpenRouter `models` fallback routing
  - stream=True aggregates SSE server-side (does NOT stream tokens to the MCP client)

## Notes
- No webapp/port - stdio MCP only (intentionally minimal).
- Default chat model is `openrouter/auto` (OpenRouter picks the model).
- Ranking headers (HTTP-Referer / X-Title) configurable via env; harmless if unset.
