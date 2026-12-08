<p align="center">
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
  <img alt="88 tools" src="https://img.shields.io/badge/tools-88-44403c">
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
{ "mcpServers": { "parkflow": { "url": "https://www.getparkflow.app/mcp" } } }
```

**VS Code** (GitHub Copilot agent mode)

```bash
code --add-mcp '{"name":"parkflow","type":"http","url":"https://www.getparkflow.app/mcp"}'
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

88 tools: 42 read-only, 13 that preview first, and 33 that make a change. Descriptions are exactly what your assistant reads.

- **Read-only**: only looks. Changes nothing.
- **Previews first**: returns a preview and a one-time token. Nothing changes until the person approves that exact request.
- **Makes a change**: the AI app asks before it runs, and it's logged in the getParkFlow portal.

### Overview, money and reporting (12)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_places` | The parking places (lots, garages, communities) this person runs in ParkFlow, with their role, plan and company. | Read-only |
| `get_overview` | Today at a place: occupancy, active passes, things waiting for the manager (approvals, permit requests, reports), and recent activity. | Read-only |
| `get_setup_checklist` | What's left to finish setting up a place. Free visitor registration with no paid products satisfies pricing and payout setup. | Read-only |
| `get_revenue` | Money at a place: revenue by kind, fees, refunds and what's been paid out. Owners only at company locations. | Read-only |
| `list_payments` | The latest 200 payments at a place (visitor parking, resident parking, permits, space rent), newest first, with refund status. | Read-only |
| `get_payout_status` | Whether Stripe payouts are set up for a place, and anything Stripe still needs. | Read-only |
| `get_plan` | The place's ParkFlow plan and billing status. Plan changes and billing happen in the portal, not here. | Read-only |
| `list_team` | Managers, assistant managers and security at a place, and pending team invites. | Read-only |
| `get_parking_links` | The visitor parking link and QR code details for a place's signs. | Read-only |
| `get_analytics` | Trends at a place over a period: revenue, passes, occupancy and busiest times. | Read-only |
| `get_statement` | A place's statement for a period (this month so far unless you give dates): gross, fees, refunds, the place's share and payouts. Owners only at company locations. format csv returns a spreadsheet file. | Read-only |
| `get_payment` | One payment in full: who paid, for what, the amount, fees and any refunds. | Read-only |

### Plates, reports and settings (17)

| Tool | What it does | Type |
| --- | --- | --- |
| `lookup_plate` | Whether a plate is allowed to park at a place right now, and why: a pass, a resident's vehicle, a permit, or nothing. Includes flags and past reports. | Read-only |
| `check_space` | Whether a plate may park in a particular space right now, the same check security runs: wrong zone, wrong level, someone's assigned space, outside permit hours and so on. | Read-only |
| `list_allowed_vehicles` | Vehicles allowed to be parked at a place right now, by space: passes, residents and permit holders. | Read-only |
| `list_reports` | Reports from security and residents (blocked space, unknown car, damage) and their status, plus ones waiting for the manager's review. | Read-only |
| `list_tows` | Tow records at a place: the vehicle, why, and where it stands. | Read-only |
| `review_report` | For a resident report waiting on review: send it on to security, or decline it, with an optional note. | Makes a change |
| `resolve_report` | Close a parking report once it's been dealt with. | Makes a change |
| `get_settings` | A place's settings: visitor parking (pass lengths, pricing unit, approval, attendant mode, plate photos), residents (guest passes, limits, approval), payments (rates in cents) and profile (name, address, contact). | Read-only |
| `update_settings` | Change some of a place's settings, by section (visitor, resident, payments, profile). Sections and fields left out stay the same. Prices are in cents. Managers only. | Makes a change |
| `get_space_rent_settings` | Monthly rent residents pay for assigned spaces: on or off, amount, grace days, when unpaid spaces are released, and autopay. | Read-only |
| `update_space_rent_settings` | Set space rent for residents' assigned spaces. amount is dollars per month; releaseDays null never releases unpaid spaces. Owner only. | Makes a change |
| `update_security_settings` | What security sees about vehicles, whether security can record tows, whether a tow needs a report first, and whether residents can report cars (and if those need review). | Makes a change |
| `file_report` | Log a parking problem for a plate, like a car with no pass or in the wrong space, the way security does. The security team is notified, and it's added to the place's reports. | Makes a change |
| `make_team_code` | Make a sign-up code for a security guard or a tow company at a place. They enter it in the ParkFlow app to join. Make one per person or company. Managers are invited in the portal. | Makes a change |
| `set_team_code` | Turn off a security or towing code (and the account that joined with it), or turn it back on. | Makes a change |
| `contact_support` | Send ParkFlow's team a problem report or a feature idea, like the in-app Help form. Write it in the person's words; ParkFlow replies by email. | Makes a change |
| `send_notice` | Email every resident at a place a notice, like a closure or a towing reminder. Returns a preview unless given its previewToken. | Previews first |

### Passes (5)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_passes` | Active and recent parking passes at a place: visitors, residents' guests and paid parking, with plate, space and times. | Read-only |
| `list_resident_paid_parking` | Extra parking residents paid for at a place (days or months beyond their own space). | Read-only |
| `end_pass` | End an active pass now, so the car is no longer allowed to park. A pass someone paid for can only be ended by the account owner, and this never refunds: refunds are in the portal. | Makes a change |
| `end_resident_paid_parking` | End extra parking a resident paid for, now, without a refund: for when it's being misused. Give the reason; it's kept with the record. Account owners only. Refunds are done in the ParkFlow portal. | Makes a change |
| `list_approvals` | Parking requests waiting for the manager to approve or deny at a place. Approving charges the driver's card, so it's done in the ParkFlow portal (Passes), not here. | Read-only |

### Permits (10)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_permits` | Permit types at a place (price, seats used, waitlist, sign-up link) and everyone holding or asking for one, with their standing: active, waiting for approval, waiting to pay, waitlisted, ending soon or ended. Pro and Enterprise. | Read-only |
| `get_permit_settings` | Every setting of each permit type at a place, plus the zones, levels and company locations a permit can be limited to. | Read-only |
| `save_permit_type` | Create a permit type (leave typeId out and give at least a name) or change one (give typeId and only the settings to change). Managers only. | Makes a change |
| `decide_permit` | Approve or deny someone waiting for a permit. Approved paid permits then wait for the person to pay. | Makes a change |
| `end_permit` | End someone's permit now. Its automatic renewal stops with it. This never refunds: refunds are in the portal. | Makes a change |
| `add_permit_holder` | Add one person to a permit type. A free permit starts now; a paid one waits for them to pay unless free is true (complimentary, owner only for paid types). They're emailed when an email is given. | Makes a change |
| `edit_permit_holder` | Correct a permit holder's name, phone, ID number, plates or note, or move their last day. Fields left out stay the same. | Makes a change |
| `set_permit_price` | Set what one permit holder pays from their next payment: the regular price, a special price group, or a custom amount. Making it free stops their automatic renewal, since there's nothing left to charge. | Makes a change |
| `import_permit_holders` | Give a list of people the same permit type, like a spreadsheet of employees. Returns a preview unless given its previewToken. | Previews first |
| `company_permits` | Enterprise: permit types, counts and people at every company location this person runs, in one view. | Read-only |

### Residents and spaces (14)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_residents` | Residents at a place: name, unit, contact, status (invited, active, disabled, archived), their assigned spaces with dates and vehicles, rent, and extra parking. Use search to narrow a big list. | Read-only |
| `add_resident` | Add a resident and make their invite code. Takes unit, email, phone, lease start and end dates, their space, and their plate and car. Only name and start date are required; the rest may be null. Doesn't email them. Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Makes a change |
| `export_residents` | Every space with who's assigned or parked in it, as a CSV file for a spreadsheet: resident, unit, plate, car and dates. Pro and Enterprise. | Read-only |
| `new_resident_code` | Replace a resident's invite code, when theirs was shared or lost. The old code stops working. | Makes a change |
| `update_resident` | Change a resident's name, unit, email or phone. Send all four; use null to clear one. | Makes a change |
| `set_resident_status` | disable stops a resident's access (they can be turned back on in the portal); archive files them away after they've moved out. | Makes a change |
| `assign_space` | Give a resident a space (their first, or an extra one). Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Makes a change |
| `update_assignment` | Change an assignment's dates or vehicle, by its assignment id. Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Makes a change |
| `change_assigned_space` | Move an assignment to a different open space, keeping its dates and vehicle. | Makes a change |
| `give_space_to_resident` | Give an assigned space to a different resident, for example when someone moves units. | Makes a change |
| `import_residents` | Add many residents from CSV text with a header row. Columns: name, unit, email, phone, space, start date, end date, plate, make, model. Each needs a space unless fillOpenSpots gives them the next open resident spaces. Returns a preview unless given its previewToken. Pro and Enterprise. | Previews first |
| `send_resident_invites` | Email residents their invite to join, with their code. With residentIds it emails those residents; without, everyone invited who hasn't joined. Returns a preview unless given its previewToken. | Previews first |
| `list_resident_requests` | Requests residents sent: a new vehicle, a different space and so on, waiting for the manager. | Read-only |
| `decide_resident_request` | Approve or decline a resident's change request, with an optional note they'll see. | Makes a change |

### Lot map (13)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_spaces` | Every space at a place with its type (public, resident, private), on/off, accessible, EV charging, zone, notes and price overrides, plus the place's zones. | Read-only |
| `update_space` | Change one space: its label, on/off, who can park (public, resident or private), accessible kind, EV charging, notes, zone, or its own hourly/day price in cents. Fields left out stay the same. | Makes a change |
| `update_spaces` | Turn many spaces on or off, or set who can park, accessible kind or EV charging for all of them at once. | Makes a change |
| `save_zone` | Create a zone (no zoneId) or rename or recolor an existing one. | Makes a change |
| `get_lot_map` | The lot map as a text grid per level, with each space's label and square, counted from 0 at the top left. One level can be read at a time. | Read-only |
| `add_lot_level` | Add one or more levels (floors) to the lot map, each an empty grid of rows by columns. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `rename_lot_level` | Rename one or more levels of the lot map. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `resize_lot_level` | Change how many rows and columns a level has. It won't cut off spaces (move or clear them first); lanes and other features outside the new size are dropped. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `remove_lot_level` | Remove one or more levels from the lot map. Their spaces come off the map, as in the lot builder. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `add_space_rows` | Add rows of parking spaces to a level: each run starts at a square and goes right or down, labeled from a prefix (A1, A2…) or a list. Several rows can be added at once. Adding a label the lot already has off the map puts that same space back. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `draw_lot_features` | Draw drive lanes, entrances, ramps, elevators, stairs, walls or pillars over an area of squares, replacing other features there. It won't draw over spaces; clear them first if they should go. Several areas can be drawn at once. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `clear_lot_area` | Clear areas of squares back to empty. Spaces in them come off the map, as in the lot builder. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `move_spaces` | Move spaces to other squares or levels. Each keeps its label, assignments and history. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |

### Pop-up and event lots (10)

| Tool | What it does | Type |
| --- | --- | --- |
| `popup_dashboard` | Pop-up lot: cars in now against capacity, arrivals expected, and today's sales. | Read-only |
| `popup_activity` | Pop-up lot: recent check-ins, check-outs, payments and free passes. | Read-only |
| `popup_analytics` | Pop-up lot: sales and attendance over time, and busy hours. | Read-only |
| `popup_settings` | Pop-up lot: capacity, price, stay length, approval, plate photos and re-entry. | Read-only |
| `popup_parking_link` | Pop-up lot: the link and QR code drivers scan to pay. | Read-only |
| `popup_cars` | Pop-up lot: cars with a pass, and whether each has arrived, is in, or has left. Search by plate or name. | Read-only |
| `popup_check_car` | Pop-up lot: mark a car as arrived (check_in) or gone (check_out), by its pass id. | Makes a change |
| `popup_free_pass` | Pop-up lot: let a car park free, like staff, a vendor or a VIP. It counts toward capacity. | Makes a change |
| `update_popup_settings` | Pop-up lot: change capacity, price, stay length, whether drivers need approval, plate photos or re-entry. Send only what changes. A new price applies to future payments. | Makes a change |
| `popup_money` | Pop-up lot: sales, fees and refunds, and whether Stripe payouts are set up and paying out. Read only. | Read-only |

### Enterprise portfolio (7)

| Tool | What it does | Type |
| --- | --- | --- |
| `company_overview` | Enterprise: the company's locations, plan, billing and payout setup, and totals across locations. | Read-only |
| `company_payments` | Enterprise: recent payments across every location this person can see. | Read-only |
| `company_rollout` | Enterprise: how far along each location's setup is. | Read-only |
| `add_locations` | Enterprise owners: add one or more new locations to the company, up to the number the plan includes. Adding past that raises the monthly bill, so it's done on the ParkFlow website. Pop-up lots are free and don't count toward the plan's locations. Each location is paid to the company's Stripe account or its own. New locations start empty, with no lot map or settings. Returns a preview unless given its previewToken. | Previews first |
| `update_rollout` | Enterprise: track a location's launch. Set its stage, mark signage or staff training done, set a target launch date or change the notes. Send only what changes. | Makes a change |
| `company_statement` | Enterprise: the statement across the company's locations for a period, this month so far when no dates are given. format csv returns a spreadsheet file. | Read-only |
| `company_analytics` | Enterprise: revenue and activity trends across locations, and how they compare. | Read-only |

## Security and permissions

- **Acts as you.** The assistant gets exactly what the signed-in manager's role allows, only at the places they run.
- **Previews before big changes.** Imports, lot map edits, new locations and resident emails return a preview first. The token runs only that exact request, works once, and expires after 10 minutes.
- **Money stays in the portal.** It can't charge, refund or pay out money, change the plan, payout account or managers, or delete anything.
- **Everything is logged.** Each change is recorded with the place, a one-line summary and the time under **Settings → AI assistants**, where the connection can be revoked at once.
- **Rate limits.** 120 reads and 30 changes per minute, per person.
- **Tool annotations.** Every tool sets `readOnlyHint` and `destructiveHint`, so clients can auto-approve lookups and confirm changes.

How getParkFlow handles data from AI assistants is in section 6 of the [Privacy Policy](https://www.getparkflow.app/privacy).

## Support

Questions or a feature request: [getparkflow.app/contact](https://www.getparkflow.app/contact), or ask your assistant to use the `contact_support` tool.

## License

The documentation and examples in this repository are MIT licensed. The getParkFlow service is proprietary and governed by the [getParkFlow Terms](https://www.getparkflow.app/terms).
