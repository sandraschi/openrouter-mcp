import os
import sys

from .app import mcp

# Import tools to register them
from .tools import account, chat, models  # noqa: F401


def main():
    """Main entry point for the OpenRouter MCP server."""
    # CRITICAL: Set stdio to binary mode on Windows for Antigravity IDE compatibility
    if os.name == "nt":  # Windows only
        try:
            import msvcrt

            msvcrt.setmode(sys.stdin.fileno(), os.O_BINARY)
            msvcrt.setmode(sys.stdout.fileno(), os.O_BINARY)
        except (OSError, AttributeError):
            pass

    # FastMCP handles transport detection (stdio by default)
    mcp.run()


if __name__ == "__main__":
    main()
