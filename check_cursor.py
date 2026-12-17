"""Compare the UnlimitGen entry only. Never print other servers or credentials."""
import json
import sys
from pathlib import Path
from verify_unlimitgen_mcp import SERVER_NAME, build_client_configs


def check(config):
    expected = build_client_configs()["cursor"]["config"]["mcpServers"][SERVER_NAME]
    servers = config.get("mcpServers") if isinstance(config, dict) else None
    entry = servers.get(SERVER_NAME) if isinstance(servers, dict) else None
    if not isinstance(entry, dict):
        return "Missing mcpServers.unlimitgen"
    if entry.get("url") != expected["url"]:
        return "Check the exact HTTPS endpoint and /mcp path"
    if entry.get("headers") != expected["headers"]:
        return "Use the UNLIMITGEN_API_KEY placeholder from the template"
    if set(entry) != set(expected):
        return "Unexpected options. Compare with the starter before enabling."
    return None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_cursor.py PATH")
    try:
        error = check(json.loads(Path(sys.argv[1]).expanduser().read_text(encoding="utf8")))
    except (OSError, ValueError):
        sys.exit("Cannot read file or invalid JSON")
    if error:
        sys.exit(error)
    print("Template matches. No network calls. Key availability was not checked.")
