"""Rebuild README.md from tools.json.

tools.json is exported from the getParkFlow connector itself (the same list the
https://www.getparkflow.app/ai page shows). Update it, then run:

    python3 scripts/build_readme.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "tools.json").read_text())
limits = catalog["limits"]

GROUPS = [
    ("overview", "Overview, money and reporting"),
    ("operations", "Plates, reports and settings"),
    ("passes", "Passes"),
    ("permits", "Permits"),
    ("residents", "Residents and spaces"),
    ("lot", "Lot map"),
    ("popup", "Pop-up and event lots"),
    ("company", "Enterprise portfolio"),
]
KIND = {"read": "Read-only", "preview": "Previews first", "write": "Makes a change"}

groups = {g["id"]: g for g in catalog["groups"]}
order = [gid for gid, _ in GROUPS if gid in groups] + sorted(set(groups) - {gid for gid, _ in GROUPS})
labels = dict(GROUPS)
counts = {k: sum(t["kind"] == k for g in catalog["groups"] for t in g["tools"]) for k in KIND}


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


tool_sections = []
for gid in order:
    group = groups[gid]
    rows = "\n".join(f"| `{t['name']}` | {cell(t['description'])} | {KIND[t['kind']]} |" for t in group["tools"])
    tool_sections.append(f"### {labels.get(gid, gid.title())} ({len(group['tools'])})\n\n| Tool | What it does | Type |\n| --- | --- | --- |\n{rows}\n")

count = catalog["toolCount"]
readme = f"""<p align="center">
  <img src="assets/logo.svg" alt="getParkFlow" width="88" height="88">
</p>

<h1 align="center">getParkFlow MCP Server</h1>

<p align="center">
  Run parking lots, garages, HOAs and pop-up event lots from Claude, ChatGPT and any MCP client.
</p>

<p align="center">
  <a href="https://registry.modelcontextprotocol.io/v0/servers/app.getparkflow%2Fparkflow/versions/latest"><img alt="MCP Registry: app.getparkflow/parkflow" src="https://img.shields.io/badge/MCP_Registry-app.getparkflow%2Fparkflow-f59e0b"></a>
  <img alt="Transport: Streamable HTTP" src="https://img.shields.io/badge/transport-Streamable_HTTP-44403c">
  <img alt="Auth: OAuth 2.1" src="https://img.shields.io/badge/auth-OAuth_2.1_%2B_PKCE-44403c">
  <img alt="{count} tools" src="https://img.shields.io/badge/tools-{count}-44403c">
</p>

[getParkFlow](https://www.getparkflow.app) is parking management software for apartment communities, HOAs, garages, campuses and pop-up event lots. This hosted MCP server lets a manager's AI assistant read and run their parking with the same permissions they have in the getParkFlow portal: check plates, approve permits, add residents, build lot maps from site plans, and pull revenue and statements.

This repository holds the server's public documentation and registry metadata. The server itself is hosted by getParkFlow; there's nothing to install or run.

| | |
| --- | --- |
| **Endpoint** | `https://www.getparkflow.app/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 authorization code with PKCE (S256) and dynamic client registration |
| **Registry** | [`app.getparkflow/parkflow`](https://registry.modelcontextprotocol.io/v0/servers/app.getparkflow%2Fparkflow/versions/latest) in the official MCP Registry |
| **Account** | A getParkFlow manager account on Pro or Enterprise |
| **Docs** | [getparkflow.app/ai](https://www.getparkflow.app/ai) |

## Connect

You sign in on getparkflow.app in every client, so your AI app never sees your password.

**Claude** (web, desktop and phone)
1. Open **Settings → Connectors** and choose **Add custom connector**.
2. Name it getParkFlow and paste `https://www.getparkflow.app/mcp`.
3. Choose **Connect**, sign in to getParkFlow and choose **Allow**.

**ChatGPT and Codex**
1. Open the [getParkFlow plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ae10be5d13481919239045b915a3a70) in ChatGPT and choose **Add**.
2. Sign in to getParkFlow and choose **Allow**.

**Claude Code**

```bash
claude mcp add --transport http parkflow https://www.getparkflow.app/mcp
```

Then run `/mcp` in Claude Code and choose **parkflow** to sign in.

**Cursor**: add this to `~/.cursor/mcp.json` ([example](examples/cursor-mcp.json)):

```json
{{ "mcpServers": {{ "parkflow": {{ "url": "https://www.getparkflow.app/mcp" }} }} }}
```

**VS Code** (GitHub Copilot agent mode)

```bash
code --add-mcp '{{"name":"parkflow","type":"http","url":"https://www.getparkflow.app/mcp"}}'
```

Or add it to `.vscode/mcp.json` ([example](examples/vscode-mcp.json)).

**Any other MCP client**: add a remote server with the endpoint above and sign in when asked.

## What to ask

- "Give me today's overview for my lot."
- "Is plate 8ABC123 allowed to park here?"
- "Here's the site plan for our new garage. Add it as North Garage and build the lot."
- "Here are 40 employees. Give them all an Employee permit."
- "How full is the stadium lot, and what did we sell today?"
- "Give me October's statement as a CSV."

## Tools

{count} tools: {counts['read']} read-only, {counts['preview']} that preview first, and {counts['write']} that make a change. Descriptions are exactly what your assistant reads.

- **Read-only**: only looks. Changes nothing.
- **Previews first**: returns a preview and a one-time token. Nothing changes until the person approves that exact request.
- **Makes a change**: the AI app asks before it runs, and it's logged in the getParkFlow portal.

{chr(10).join(tool_sections)}
## Security and permissions

- **Acts as you.** The assistant gets exactly what the signed-in manager's role allows, only at the places they run.
- **Previews before big changes.** Imports, lot map edits, new locations and resident emails return a preview first. The token runs only that exact request, works once, and expires after {limits['previewMinutes']} minutes.
- **Money stays in the portal.** It can't charge, refund or pay out money, change the plan, payout account or managers, or delete anything.
- **Everything is logged.** Each change is recorded with the place, a one-line summary and the time under **Settings → AI assistants**, where the connection can be revoked at once.
- **Rate limits.** {limits['readsPerMinute']} reads and {limits['writesPerMinute']} changes per minute, per person.
- **Tool annotations.** Every tool sets `readOnlyHint` and `destructiveHint`, so clients can auto-approve lookups and confirm changes.

How getParkFlow handles data from AI assistants is in section 6 of the [Privacy Policy](https://www.getparkflow.app/privacy).

## Support

Questions or a feature request: [getparkflow.app/contact](https://www.getparkflow.app/contact), or ask your assistant to use the `contact_support` tool.

## License

The documentation and examples in this repository are MIT licensed. The getParkFlow service is proprietary and governed by the [getParkFlow Terms](https://www.getparkflow.app/terms).
"""
(ROOT / "README.md").write_text(readme)
print(f"README.md: {count} tools")
