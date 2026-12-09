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
KIND_NOTE = {
    "read": "only looks. Changes nothing.",
    "preview": "returns a preview and a one-time token. Nothing changes until the person approves that exact request.",
    "write": "the AI app asks before it runs, and it's logged in the getParkFlow portal.",
}

# What a manager can do, by area, with example prompts (fictional places and plates).
AREAS = [
    ("Places and setup", "List your eligible places, get a location's overview and check its setup checklist.", "\u201cWhich places can I manage?\u201d · \u201cWhat still needs setting up at Maple Court?\u201d"),
    ("Lot maps", "View each level. Add levels, label rows of spaces, draw lanes and entrances, or move spaces. Clearing an area or removing a level shows the affected spaces first.", "\u201cShow me the ground floor.\u201d · \u201cPreview adding five spaces labeled A1 to A5 along its first row.\u201d"),
    ("Residents and spaces", "Look up or import residents, send invites, manage space assignments, review change requests and read space rent and autopay status.", "\u201cWhich space belongs to unit 204?\u201d · \u201cPreview moving that assignment to B12.\u201d"),
    ("Visitor parking", "Read and change visitor rates, free registration, stay length and cars per unit. Get the entrance QR link and free registration links for visitor spaces.", "\u201cWhere does the entrance QR code take visitors?\u201d · \u201cPreview allowing two free visitor cars per unit at once.\u201d"),
    ("Passes and plate lookup", "Find active passes by plate, check whether a vehicle may use a particular space, and see the unit behind an active free visitor registration.", "\u201cMay DEMO123 park in B14?\u201d · \u201cWhich unit registered that plate?\u201d"),
    ("Permits", "See holders, waitlists, requests and autopay enrollment. Configure permit types, import holders or approve a free permit request.", "\u201cWhich permit requests are waiting?\u201d · \u201cPreview a complimentary staff permit for Alex.\u201d"),
    ("Events and gate", "Read event schedules, capacity and gate plate rules. Look up cash and card sales for an event or day, with the same visibility as the gate app.", "\u201cDoes Friday's event require a plate at the gate?\u201d · \u201cWhat did the gate collect yesterday?\u201d"),
    ("Pop-up lots", "Check remaining capacity and arrivals, find a car, check a pass in or out, issue a free pass and change gate settings.", "\u201cHow many cars are in the overflow lot?\u201d · \u201cPreview a two-hour free pass for DEMO123.\u201d"),
    ("Payments, revenue and statements", "Read payment details, filter gate or online payments, review one event's sales and export a statement as CSV.", "\u201cShow online payments for Saturday's event.\u201d · \u201cExport last month's statement.\u201d"),
    ("Payout status", "Check whether the location's payout account is connected, ready or waiting for information.", "\u201cIs this location ready for payouts?\u201d"),
    ("Towing and reports", "Read tow records, file a parking report, review resident reports or mark a report resolved.", "\u201cShow recent tows at Maple Court.\u201d · \u201cPreview reporting DEMO123 in the wrong space.\u201d"),
    ("Team", "View managers, assistant managers, security staff and pending invites. Manage security and towing access codes if your role allows it.", "\u201cWho is on the security team?\u201d · \u201cPreview making a code for the towing team.\u201d"),
    ("Plan", "Read a location's plan, billing status and the date of a scheduled plan change.", "\u201cWhich plan covers this garage?\u201d · \u201cIs a plan change scheduled?\u201d"),
    ("Enterprise companies", "Read company totals, rollout progress, permits and financial reports. Owners can add locations their plan already includes, with the company's or the location's own payout account.", "\u201cWhich locations still need signs?\u201d · \u201cPreview adding an overflow lot for 80 cars.\u201d"),
]

groups = {g["id"]: g for g in catalog["groups"]}
order = [gid for gid, _ in GROUPS if gid in groups] + sorted(set(groups) - {gid for gid, _ in GROUPS})
labels = dict(GROUPS)
counts = {k: sum(t["kind"] == k for g in catalog["groups"] for t in g["tools"]) for k in KIND}
kinds = [k for k in KIND if counts[k]]
SUMMARY = {"read": "read-only", "preview": "that preview first", "write": "that make a change"}
parts = [f"{counts[k]} {SUMMARY[k]}" for k in kinds]
kind_summary = " and ".join([", ".join(parts[:-1]), parts[-1]]) if len(parts) > 1 else parts[0]
kind_legend = "\n".join(f"- **{KIND[k]}**: {KIND_NOTE[k]}" for k in kinds)
area_rows = "\n".join(f"| {a} | {d} | {e} |" for a, d, e in AREAS)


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
  <a href="https://mcptry.com/servers/app.getparkflow/parkflow"><img alt="mcptry" src="https://mcptry.com/badge/app.getparkflow/parkflow"></a>
</p>

[getParkFlow](https://www.getparkflow.app) is parking management software for apartment communities, HOAs, garages, campuses and pop-up event lots. This hosted MCP server connects a manager's AI assistant to the places they manage. Ask which cars may park, what needs attention or how much a location collected. Build a lot map, issue a complimentary pass or prepare a resident notice. The assistant shows the proposed change and asks before saving it.

This repository holds the server's public documentation and registry metadata. The server itself is hosted by getParkFlow; there's nothing to install or run.

| | |
| --- | --- |
| **Endpoint** | `https://www.getparkflow.app/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 authorization code with PKCE (S256) and dynamic client registration |
| **Registry** | [`app.getparkflow/parkflow`](https://registry.modelcontextprotocol.io/v0/servers/app.getparkflow%2Fparkflow/versions/latest) in the official MCP Registry |
| **Glama** | [getParkFlow connector](https://glama.ai/mcp/connectors/app.getparkflow/parkflow): browse the tools and check the quality score |
| **Account** | A getParkFlow manager account on Pro or Enterprise |
| **Docs** | [getparkflow.app/ai](https://www.getparkflow.app/ai) |

## Connect

You sign in on getparkflow.app in every client, so your AI app never sees your password. Review the places and permissions on the consent screen, then choose **Allow**. For a first question, try "Which places can I manage?"

Managers find these steps, and can disconnect an assistant, under **Settings → AI assistants** in the portal. Assistant managers use **Account → AI assistants**.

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

## What you can do

The examples use fictional places and plates. When you manage several places, name the one you mean.

| Area | What you can do | Example prompts |
| --- | --- | --- |
{area_rows}

## Tools

{count} tools: {kind_summary}. Descriptions are exactly what your assistant reads.

{kind_legend}

{chr(10).join(tool_sections)}
## Security and permissions

- **Acts as you.** The assistant gets exactly what the signed-in manager's role allows, only at the places they run.
- **Previews every change.** The assistant shows a preview and asks before saving. The preview token runs only that exact request at that place, works once, and expires after {limits['previewMinutes']} minutes. Changing the request or the place needs a fresh preview.
- **Everything is logged.** Each change is recorded with the place, a one-line summary and the time under **Settings → AI assistants**, where the connection can be revoked at once.
- **Rate limits.** {limits['readsPerMinute']} reads and {limits['writesPerMinute']} changes per minute, per person.
- **Tool annotations.** Every tool sets `readOnlyHint` and `destructiveHint`, so clients can auto-approve lookups and confirm changes.

How getParkFlow handles data from AI assistants is in section 6 of the [Privacy Policy](https://www.getparkflow.app/privacy).

## Reserved for the portal and gate app

- **Money movement.** Charges, refunds, payouts, paid request approvals and changes to existing payout destinations stay in the portal. The connector can report on money and set prices for future payments. Drivers and permit holders complete their own payments.
- **Billing, access and deletion.** Plan purchases or changes, manager invitations and removals, removing permit types or assignments, and deleting records stay in the portal, because they can change a bill, grant access or permanently remove information.
- **The gate.** Staff take gate payments and scan tickets in the getParkFlow gate app. The connector can report on gate activity.

## Support

Questions or a feature request: [getparkflow.app/contact](https://www.getparkflow.app/contact), or ask your assistant to use the `contact_support` tool.

## License

The documentation and examples in this repository are MIT licensed. The getParkFlow service is proprietary and governed by the [getParkFlow Terms](https://www.getparkflow.app/terms).
"""
(ROOT / "README.md").write_text(readme)
print(f"README.md: {count} tools")
