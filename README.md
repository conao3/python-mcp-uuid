<p align="center"><img src="docs/assets/banner.png" alt="mcp-uuid: An MCP server that generates random UUID v4 values for AI clients" width="880"></p>
<p align="center"><strong>An MCP server that generates random UUID v4 values for AI clients</strong></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/github/license/conao3/python-mcp-uuid" alt="License"></a> <a href="https://github.com/conao3/python-mcp-uuid/stargazers"><img src="https://img.shields.io/github/stars/conao3/python-mcp-uuid?style=flat" alt="GitHub stars"></a></p>
<p align="center"><a href="#installation">Installation</a> | <a href="#configuration">Configuration</a> | <a href="#tools">Tools</a> | <a href="#development">Development</a> | <a href="#license">License</a></p>

Language models tend to repeat familiar patterns when asked to invent UUIDs in text. `mcp-uuid` runs a local stdio Model Context Protocol server that generates cryptographically random UUID v4 values offline using Python's standard library. It requires Python 3.13 or newer.

## Installation

Run directly with `uvx`, install as a `uv` tool, or install with `pip`:

```bash
uvx mcp-uuid
```

```bash
uv tool install mcp-uuid
# or
pip install mcp-uuid
```

## Configuration

Add the server to your Claude Desktop configuration (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "mcp-uuid": {
      "command": "uvx",
      "args": ["mcp-uuid"]
    }
  }
}
```

## Tools

The server exposes two MCP tools over stdio:

- `action_uuid()`: returns a single random UUID v4 string.
- `action_uuid_batch(count)`: returns a list of `count` random UUID v4 strings (`1` to `100`).

Example tool output for `action_uuid_batch(count=3)`:

```json
[
  "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
  "109156be-c4fb-41ea-b1b4-efe1671c5836",
  "6ec0bd7f-11c0-43da-975e-2a8ad9ebae0b"
]
```

## Development

Clone the repository and run the test suite with `uv`:

```bash
git clone https://github.com/conao3/python-mcp-uuid.git
cd python-mcp-uuid
uv sync
uv run pytest
```

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
