import httpx

from ..app import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, mcp


@mcp.tool()
async def openrouter_check_usage() -> str:
    """
    Checks the current account balance and usage statistics for the OpenRouter API key.
    """
    headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}"}
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{OPENROUTER_BASE_URL}/auth/key", headers=headers)
        response.raise_for_status()
        data = response.json()

        # OpenRouter returns balance in USD
        usage = data.get("data", {})
        limit = usage.get("limit", 0)
        usage_amount = usage.get("usage", 0)

        # Note: OpenRouter API for /auth/key sometimes returns different structures
        # We'll normalize for the user
        return (
            f"**OpenRouter API Key Status**\n"
            f"- **Label:** {data.get('label', 'Default')}\n"
            f"- **Usage:** ${usage_amount:.4f}\n"
            f"- **Limit:** ${limit if limit else 'Unlimited'}"
        )
