"""Check the client files offline, or compare them with the hosted server too."""

import argparse
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
NAME = "rake-mcp"
URL = "https://mcp.rakelabs.ai/mcp"
CARD = "https://mcp.rakelabs.ai/.well-known/mcp/server-card.json"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also check the public server card")
    args = parser.parse_args()
    claude = json.loads(read(".claude-plugin/plugin.json"))
    cursor = json.loads(read(".cursor-plugin/plugin.json"))
    gemini = json.loads(read("gemini-extension.json"))
    for client in (claude, cursor, gemini):
        check(client["name"] == NAME, "Unexpected plugin name")
        check(client["version"] == claude["version"], "Plugin versions differ")
        check(client["description"] == claude["description"], "Plugin descriptions differ")
    check(claude["description"].startswith("Rake for agents."), "Check the plugin description")
    check((ROOT / cursor["logo"]).is_file(), "Missing Cursor logo")
    for path, config in ((".mcp.json", json.loads(read(".mcp.json"))),
                         ("Gemini", gemini), ("Cursor", cursor)):
        servers = config["mcpServers"]
        check(list(servers) == [NAME], f"{path} has an unexpected server ID")
        check(servers[NAME]["url"] == URL, f"{path} has an unexpected endpoint")
        if config is not cursor:
            check(servers[NAME]["type"] == "http", f"{path} must use HTTP")

    readme = read("README.md")
    for line in ("# Rake for agents", f"claude mcp add --transport http {NAME} {URL}",
                 f"codex mcp add {NAME} --url {URL}", f"gemini extensions install {claude['repository']}"):
        check(line in readme.splitlines(), f"README is missing {line}")
    for link in re.findall(r"\]\(([^)]+)\)", readme):
        check(link.startswith("https://") or (ROOT / link).is_file(), f"Broken README link {link}")
    check("name: rake-debug" in read("skills/rake-debug/SKILL.md"), "Check the skill name")

    if args.live:
        request = Request(CARD, headers={"User-Agent": "rake-mcp-client-check/1.1", "Accept": "application/json"})
        with urlopen(request, timeout=10) as response:
            card = json.load(response)
        check(card["transport"] == {"type": "streamable-http", "endpoint": URL},
              "Server transport differs from client settings")
        check(card["documentationUrl"] == claude["homepage"] == cursor["homepage"],
              "Documentation URLs differ")
        check(claude["description"] == f"Rake for agents. {card['description'].rstrip('.')}.",
              "Plugin description differs from the server card")
    print("Rake client checks passed")


if __name__ == "__main__":
    main()
