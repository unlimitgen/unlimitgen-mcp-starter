#!/usr/bin/env python3
"""Offline generator and validator for UnlimitGen MCP client configurations.

Matches the exact Streamable HTTP endpoint, headers, tools, and client setup
patterns documented at https://unlimitgen.com/docs/mcp and
https://unlimitgen.com/connect. Makes zero network calls.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any
from urllib import parse
import uuid

MCP_URL = "https://api.unlimitgen.com/mcp"
SERVER_NAME = "unlimitgen"
KEY_ENV_VAR = "UNLIMITGEN_API_KEY"
TRANSPORT = "streamable-http"

MCP_TOOLS = ("models", "usage", "create_request", "request_status")
CREATE_REQUEST_KINDS = ("chat", "image", "speech", "transcription", "video")
SUPPORTED_CLIENTS = ("claude-code", "codex", "cursor", "vscode", "gemini", "n8n")

SECRET_KEY_PATTERN = re.compile(r"ug_[A-Za-z0-9_-]{12,}")


def build_client_configs(
    mcp_url: str = MCP_URL,
    key_env: str = KEY_ENV_VAR,
) -> dict[str, dict[str, Any]]:
    """Build secret-free MCP configs/commands for all 6 documented clients."""
    parsed = parse.urlparse(mcp_url)
    if parsed.scheme != "https" or parsed.netloc != "api.unlimitgen.com" or parsed.path != "/mcp":
        raise ValueError(f"Unexpected MCP URL: {mcp_url}")

    return {
        "claude-code": {
            "name": "Claude Code",
            "guide_url": "https://unlimitgen.com/connect/claude-code",
            "mode": "cli",
            "command": (
                f'claude mcp add --transport http {SERVER_NAME} {mcp_url} '
                f'--header "Authorization: Bearer ${key_env}"'
            ),
            "note": "Добавьте --scope user после http, чтобы сервер был доступен во всех проектах.",
        },
        "codex": {
            "name": "Codex",
            "guide_url": "https://unlimitgen.com/connect/codex",
            "mode": "cli",
            "command": (
                f"codex mcp add {SERVER_NAME} --url {mcp_url} "
                f"--bearer-token-env-var {key_env}"
            ),
            "note": f"Codex читает API-ключ UnlimitGen из переменной окружения {key_env}.",
        },
        "cursor": {
            "name": "Cursor",
            "guide_url": "https://unlimitgen.com/connect/cursor",
            "mode": "json",
            "file": "~/.cursor/mcp.json",
            "config": {
                "mcpServers": {
                    SERVER_NAME: {
                        "url": mcp_url,
                        "headers": {
                            "Authorization": f"Bearer ${{env:{key_env}}}",
                        },
                    }
                }
            },
        },
        "vscode": {
            "name": "VS Code",
            "guide_url": "https://unlimitgen.com/connect/vscode",
            "mode": "json",
            "file": ".vscode/mcp.json",
            "config": {
                "inputs": [
                    {
                        "type": "promptString",
                        "id": "unlimitgen-key",
                        "description": "Ключ UnlimitGen (ug_…)",
                        "password": True,
                    }
                ],
                "servers": {
                    SERVER_NAME: {
                        "type": "http",
                        "url": mcp_url,
                        "headers": {
                            "Authorization": "Bearer ${input:unlimitgen-key}",
                        },
                    }
                },
            },
        },
        "gemini": {
            "name": "Gemini CLI",
            "guide_url": "https://unlimitgen.com/connect/gemini",
            "mode": "cli",
            "command": (
                f'gemini mcp add --transport http {SERVER_NAME} {mcp_url} '
                f'--header "Authorization: Bearer ${key_env}"'
            ),
            "note": "После добавления запустите gemini и проверьте сервер командой /mcp.",
        },
        "n8n": {
            "name": "n8n",
            "guide_url": "https://unlimitgen.com/connect/n8n",
            "mode": "node",
            "node": "MCP Client Tool",
            "config": {
                "serverTransport": "HTTP Streamable",
                "endpointUrl": mcp_url,
                "authentication": "Bearer Auth",
                "credentialRef": f"UnlimitGen API Key ({key_env})",
            },
        },
    }


def build_jsonrpc_samples() -> dict[str, Any]:
    """Build valid Streamable HTTP JSON-RPC 2.0 sample payloads per openapi.json."""
    sample_request_id = str(uuid.uuid4())
    return {
        "headers": {
            "Authorization": f"Bearer ${KEY_ENV_VAR}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        "messages": [
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26",
                    "capabilities": {},
                    "clientInfo": {"name": "unlimitgen-mcp-starter", "version": "1.0.0"},
                },
            },
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/list",
                "params": {},
            },
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "models", "arguments": {}},
            },
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "usage", "arguments": {}},
            },
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {
                    "name": "create_request",
                    "arguments": {
                        "requestId": sample_request_id,
                        "kind": "image",
                        "model": "nano-banana-3",
                        "prompt": "Светлая студийная композиция для карточки товара, нейтральный фон.",
                    },
                },
            },
            {
                "jsonrpc": "2.0",
                "id": 6,
                "method": "tools/call",
                "params": {
                    "name": "request_status",
                    "arguments": {"requestId": sample_request_id},
                },
            },
        ],
    }


def validate_configs(configs: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Verify every generated client config has the exact endpoint and zero secrets."""
    errors: list[str] = []
    checked_clients: list[str] = []

    for client_id in SUPPORTED_CLIENTS:
        entry = configs.get(client_id)
        if not entry:
            errors.append(f"Missing client config: {client_id}")
            continue
        serialized = json.dumps(entry, ensure_ascii=False)
        if MCP_URL not in serialized:
            errors.append(f"{client_id}: missing {MCP_URL}")
        if SECRET_KEY_PATTERN.search(serialized):
            errors.append(f"{client_id}: contains hardcoded ug_ secret")
        if client_id == "codex":
            if f"--bearer-token-env-var {KEY_ENV_VAR}" not in serialized:
                errors.append("codex: missing --bearer-token-env-var")
        elif client_id == "n8n":
            if "HTTP Streamable" not in serialized or "Bearer Auth" not in serialized:
                errors.append("n8n: missing Streamable HTTP / Bearer Auth fields")
        else:
            if "Authorization" not in serialized or "Bearer" not in serialized:
                errors.append(f"{client_id}: missing Authorization Bearer header")
        checked_clients.append(client_id)

    samples = build_jsonrpc_samples()
    serialized_samples = json.dumps(samples, ensure_ascii=False)
    if SECRET_KEY_PATTERN.search(serialized_samples):
        errors.append("jsonrpc samples: contain hardcoded ug_ secret")

    called_tools = {
        msg["params"]["name"]
        for msg in samples["messages"]
        if msg["method"] == "tools/call"
    }
    if called_tools != set(MCP_TOOLS):
        errors.append(f"jsonrpc samples: tool mismatch {sorted(called_tools)}")

    return {
        "ok": len(errors) == 0,
        "network_calls": 0,
        "server_name": SERVER_NAME,
        "mcp_url": MCP_URL,
        "transport": TRANSPORT,
        "key_env_var": KEY_ENV_VAR,
        "tools": list(MCP_TOOLS),
        "create_request_kinds": list(CREATE_REQUEST_KINDS),
        "checked_clients": checked_clients,
        "errors": errors,
        "clients": configs,
        "jsonrpc_samples": samples,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate and validate secret-free UnlimitGen MCP configs offline."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Offline verification mode (0 network calls, default).",
    )
    parser.add_argument(
        "--client",
        choices=("all", *SUPPORTED_CLIENTS),
        default="all",
        help="Target client to inspect.",
    )
    parser.add_argument(
        "--format",
        choices=("json", "config"),
        default="json",
        help="Print full validation report JSON or only the selected client config.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    configs = build_client_configs()
    report = validate_configs(configs)

    if args.format == "config" and args.client != "all":
        selected = configs[args.client]
        payload = selected.get("config", selected.get("command"))
        if isinstance(payload, str):
            print(payload)
        else:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 1

    if args.client != "all":
        report["clients"] = {args.client: configs[args.client]}

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
