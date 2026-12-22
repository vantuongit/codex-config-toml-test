"""A tiny MCP server that counts whitespace-separated words."""

import json
import sys


TOOL = {
    "name": "count_words",
    "description": "Count whitespace-separated words in text.",
    "inputSchema": {
        "type": "object",
        "properties": {"text": {"type": "string"}},
        "required": ["text"],
    },
}


def error(request_id, code, message):
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }


def handle(request):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
        return error(None, -32600, "Invalid Request")

    method = request.get("method")
    if not isinstance(method, str):
        return error(None, -32600, "Invalid Request")
    if "id" not in request or method == "notifications/initialized":
        return None

    request_id = request["id"]
    params = request.get("params", {})

    if method == "initialize":
        if not isinstance(params, dict) or not isinstance(params.get("protocolVersion"), str):
            return error(request_id, -32602, "Expected a protocolVersion string")
        result = {
            "protocolVersion": params["protocolVersion"],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "wordcount", "version": "1.0.0"},
        }
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        if not isinstance(params, dict) or params.get("name") != TOOL["name"]:
            return error(request_id, -32602, "Expected the count_words tool")
        arguments = params.get("arguments")
        if not isinstance(arguments, dict) or not isinstance(arguments.get("text"), str):
            return error(request_id, -32602, "Expected a text string")
        count = len(arguments["text"].split())
        result = {"content": [{"type": "text", "text": str(count)}]}
    elif method == "ping":
        result = {}
    else:
        return error(request_id, -32601, "Method not found")

    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def main():
    for line in sys.stdin.buffer:
        try:
            request = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            response = error(None, -32700, "Parse error")
        else:
            response = handle(request)
        if response is not None:
            print(json.dumps(response), flush=True)


if __name__ == "__main__":
    main()
