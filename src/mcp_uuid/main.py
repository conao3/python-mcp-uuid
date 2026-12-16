import uuid
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from pydantic import Field

app = MCPServer("mcp-uuid")
MAX_BATCH_SIZE = 100


@app.tool()
def action_uuid() -> str:
    """Generate one random UUID v4 as a lowercase, hyphenated string."""
    return str(uuid.uuid4())


@app.tool()
def action_uuid_batch(
    count: Annotated[int, Field(strict=True, ge=1, le=MAX_BATCH_SIZE)],
) -> list[str]:
    """Generate an ordered list of random UUID v4 strings in one call."""
    if type(count) is not int or not 1 <= count <= MAX_BATCH_SIZE:
        raise ValueError(f"count must be an integer from 1 to {MAX_BATCH_SIZE}")
    return [action_uuid() for _ in range(count)]


def main() -> None:
    app.run()


if __name__ == "__main__":
    main()
