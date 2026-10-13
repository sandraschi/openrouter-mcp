import httpx

from ..app import OPENROUTER_BASE_URL, mcp


@mcp.tool()
async def openrouter_list_models(query: str | None = None) -> str:
    """
    Lists all available models on OpenRouter, optionally filtered by a search query.
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{OPENROUTER_BASE_URL}/models")
        response.raise_for_status()
        data = response.json()

        models = data.get("data", [])

        if query:
            models = [
                m
                for m in models
                if query.lower() in m.get("id", "").lower()
                or query.lower() in m.get("name", "").lower()
            ]

        if not models:
            return f"No models found matching '{query}'" if query else "No models available."

        output = [f"Found {len(models)} models:"]
        for m in models[:20]:  # Limit to first 20 for brevity
            output.append(f"- {m.get('id')} ({m.get('name')})")

        if len(models) > 20:
            output.append(f"... and {len(models) - 20} more. Use a more specific query to filter.")

        return "\n".join(output)


@mcp.tool()
async def openrouter_get_model_details(model_id: str) -> str:
    """
    Retrieves detailed pricing and context window information for a specific model.
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{OPENROUTER_BASE_URL}/models")
        response.raise_for_status()
        data = response.json()

        models = data.get("data", [])
        model = next((m for m in models if m.get("id") == model_id), None)

        if not model:
            return f"Model '{model_id}' not found."

        context_window = model.get("context_length", "Unknown")
        pricing = model.get("pricing", {})
        prompt_price = float(pricing.get("prompt", 0)) * 1000000
        completion_price = float(pricing.get("completion", 0)) * 1000000

        return (
            f"**Model:** {model.get('name')} (`{model.get('id')}`)\n"
            f"**Context Window:** {context_window:,} tokens\n"
            f"**Pricing (per 1M tokens):**\n"
            f"- Prompt: ${prompt_price:.2f}\n"
            f"- Completion: ${completion_price:.2f}\n"
            f"**Description:** {model.get('description', 'No description available.')}"
        )
