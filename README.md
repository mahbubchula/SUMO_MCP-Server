# SUMO Documentation MCP Server

A Model Context Protocol (MCP) server that provides AI agents with access to the **SUMO (Simulation of Urban MObility)** documentation. This allows LLMs (like Claude, Gemini, etc.) to search and read local SUMO documentation files to answer questions or write simulation scripts.

## Features

- **Search Tool**: `search_sumo_documentation(query)` - Finds relevant documentation pages and returns their content.
- **Local Context**: Runs completely locally, ensuring fast access and privacy.

## Prerequisites

1.  **Python 3.10+**
2.  **SUMO Documentation**: You need the SUMO docs (HTML files) on your machine.
    *   If you have SUMO installed, check your installation directory.
    *   Or download the docs from the [SUMO website](https://sumo.dlr.de/docs/).

## Installation

1.  Clone this repository:
    ```bash
    git clone <your-repo-url>
    cd sumo-mcp-server
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Documentation Path**:
    By default, the server looks for `../sumo_documentation/docs`.
    To specify your own path, set the `SUMO_DOCS_PATH` environment variable:

    **Windows (PowerShell):**
    ```powershell
    $env:SUMO_DOCS_PATH="C:\path\to\sumo\docs"
    ```

    **Linux/Mac:**
    ```bash
    export SUMO_DOCS_PATH="/path/to/sumo/docs"
    ```

## Usage

Run the server directly:

```bash
python main.py
```

### connecting to an MCP Client

You can use this server with any MCP-compatible client (like Claude Desktop or an IDE extension).

**Example Configuration (claude_desktop_config.json):**

```json
{
  "mcpServers": {
    "sumo-docs": {
      "command": "python",
      "args": ["/absolute/path/to/sumo-mcp-server/main.py"],
      "env": {
        "SUMO_DOCS_PATH": "C:\\Users\\YourName\\sumo_documentation\\docs"
      }
    }
  }
}
```
