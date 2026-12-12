#!/usr/bin/env python3
"""Minimal read-only MCP server (Streamable HTTP, JSON responses). Standard library only."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json"), encoding="utf-8"))
ORIGINS = set(os.environ.get("MCP_ORIGINS", "https://solusindotama.com").split(","))
VERSIONS = ("2025-06-18", "2025-03-26")
TOOLS = {
    "get_services": ("List the services STT Solusindo offers.", "services"),
    "get_success_stories": ("List published client success stories.", "stories"),
    "get_contact": ("Get email, phone, WhatsApp and office address.", "contact"),
}

def handle(msg):
    method, params = msg.get("method"), msg.get("params") or {}
    if method == "initialize":
        v = params.get("protocolVersion")
        return {"protocolVersion": v if v in VERSIONS else VERSIONS[0], "capabilities": {"tools": {}},
                "serverInfo": {"name": "stt-solusindo", "version": "1.0.0"}}, None
    if method == "ping":
        return {}, None
    if method == "tools/list":
        return {"tools": [{"name": n, "description": d, "annotations": {"readOnlyHint": True},
                           "inputSchema": {"type": "object", "properties": {}}} for n, (d, _) in TOOLS.items()]}, None
    if method == "tools/call":
        tool = TOOLS.get(params.get("name"))
        if not tool:
            return None, {"code": -32602, "message": "Unknown tool"}
        return {"content": [{"type": "text", "text": json.dumps(DATA[tool[1]], ensure_ascii=False)}]}, None
    return None, {"code": -32601, "message": "Method not found"}

class Handler(BaseHTTPRequestHandler):
    timeout = 10

    def reply(self, status, body=None):
        raw = json.dumps(body).encode() if body is not None else b""
        self.send_response(status)
        if raw:
            self.send_header("Content-Type", "application/json")
        if status == 405:
            self.send_header("Allow", "POST")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        self.reply(405)

    def do_POST(self):
        if self.path.rstrip("/") != "/mcp":
            return self.reply(404)
        origin = self.headers.get("Origin")
        if origin and origin not in ORIGINS:
            return self.reply(403)
        try:
            size = int(self.headers.get("Content-Length", ""))
            if not 0 < size <= 16384:
                return self.reply(413)
            msg = json.loads(self.rfile.read(size))
            if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("params", {}), dict):
                raise ValueError
            if "id" not in msg:
                return self.reply(202)
            result, error = handle(msg)
        except (ValueError, TypeError, RecursionError):
            return self.reply(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid request"}})
        out = {"jsonrpc": "2.0", "id": msg["id"]}
        out.update({"error": error} if error else {"result": result})
        self.reply(200, out)

if __name__ == "__main__":
    ThreadingHTTPServer((os.environ.get("MCP_HOST", "127.0.0.1"), int(os.environ.get("MCP_PORT", "8765"))), Handler).serve_forever()
