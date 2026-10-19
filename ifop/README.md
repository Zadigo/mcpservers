# IFOP MCP

This repository contains the code for the IFOP MCP server. IFOP is a French market research and opinion polling company.

## Commands

You can run the following commands to start the server, preview and test your app tools locally, and start the Huey task manager and inspector.

```Shell

# Start the MCP server
fastmcp run app.py:app

# Preview and test your app tools locally without a full MCP host
fastmcp dev apps app.py

# Start the Huey task manager

# Start the inspector
npx @modelcontextprotocol/inspector uv --directory /path/to/.venv/bin run fastmcp run /path/to/app.py:mcp

# Start FastMCP Ui app
fastmcp dev apps app.py
```

## Integration with LLMs

## Claude

```json
"IFOP MCP": {
  "command": "~/.local/bin/uv",
  "args": [
    "run",
    "--project",
    "path/to/ifop",
    "fastmcp",
    "run",
    "path/to/app.py:mcp"
  ],
  "env": {}
}
```
