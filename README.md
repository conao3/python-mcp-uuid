<p align="center"><img src="docs/assets/banner.png" alt="mcp-uuid: An MCP server that generates random UUID v4 values for AI clients" width="880"></p>

<p align="center"><strong>An MCP server that generates random UUID v4 values for AI clients</strong></p>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/github/license/conao3/python-mcp-uuid" alt="License"></a> <a href="https://github.com/conao3/python-mcp-uuid/stargazers"><img src="https://img.shields.io/github/stars/conao3/python-mcp-uuid?style=flat" alt="GitHub stars"></a></p>

<p align="center"><a href="#installation">Installation</a> | <a href="#configuration">Configuration</a> | <a href="#development">Development</a> | <a href="#license">License</a></p>

<h1>mcp-uuid</h1>

A local Model Context Protocol (MCP) server that generates random version 4 UUIDs. It communicates over standard input and output and does not make network requests to generate IDs.

## Requirements

- Python 3.13 or higher

## Installation

Run the server directly from PyPI with `uvx mcp-uuid`.

For a persistent installation, choose one of these commands:

```sh
uv tool install mcp-uuid
# Or use pip in a virtual environment
pip install mcp-uuid
```

Find the launcher with `command -v mcp-uuid` on Unix or `where.exe mcp-uuid` on Windows.

## Configuration

### Claude Desktop

Add the following to your `claude_desktop_config.json`. Replace the example path with the one printed above. An absolute path works even when your desktop client does not inherit your shell's PATH.

```json
{
  "mcpServers": {
    "uuid": {
      "command": "/absolute/path/to/mcp-uuid"
    }
  }
}
```

On Windows, use the printed `mcp-uuid.exe` path and escape its backslashes in JSON.

## Tools

- `action_uuid` takes no arguments and returns one lowercase, hyphenated UUID v4 string. Existing callers can keep using it unchanged.
- `action_uuid_batch` takes a JSON integer `count` from 1 to 100 inclusive (for example, `{"count": 3}`) and returns that many UUID v4 strings in generation order. Strings, booleans, and fractional numbers are not accepted as counts. The array is available at `structuredContent.result`.

UUID v4 is useful for random identifiers, not deterministic IDs or secrets.

## Development

For development from a checkout, install [PDM](https://pdm-project.org/) and run `pdm install`.

Start the server over standard input and output:

```bash
pdm run mcp-uuid
```

After installing the package, run the unit tests and the offline MCP integration test:

```bash
pdm run python -m unittest discover -s tests -v
```

The integration test launches the installed `mcp-uuid` command and connects over standard input and output. It does not contact external services. To check lint and formatting with Ruff installed, run `ruff check src tests` and `ruff format --check src tests`.

## NixOS Notes

### Virtual Environment Backend

PDM uses `virtualenv` by default, which may not be available on NixOS-managed Python installations. Configure PDM to use the built-in `venv` module instead:

```bash
pdm config venv.backend venv
```

See [NixOS/nixpkgs#225730](https://github.com/NixOS/nixpkgs/issues/225730) for more details.

## Release

Register `conao3/python-mcp-uuid` and `release.yml` as a trusted publisher on PyPI with the `pypi` environment.
From the repository root, run:

```sh
gh workflow run release.yml --ref master -f version_bump=patch
```

Choose `patch`, `minor`, or `major`. The workflow verifies the package, pushes the
version commit and tag together, publishes to PyPI via OIDC, and creates a GitHub Release.

## License

See [LICENSE](LICENSE) for details.
