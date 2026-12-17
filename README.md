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
  <img alt="90 tools" src="https://img.shields.io/badge/tools-90-44403c">
  <a href="https://mcptry.com/servers/app.getparkflow/parkflow"><img alt="mcptry" src="https://mcptry.com/badge/app.getparkflow/parkflow"></a>
</p>

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-btech-development-getparkflow-mcp-056a1e33/badge.svg)](https://www.tensorblock.co/mcp/servers/github-btech-development-getparkflow-mcp-056a1e33)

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
{ "mcpServers": { "parkflow": { "url": "https://www.getparkflow.app/mcp" } } }
```

**VS Code** (GitHub Copilot agent mode)

```bash
code --add-mcp '{"name":"parkflow","type":"http","url":"https://www.getparkflow.app/mcp"}'
```

Or add it to `.vscode/mcp.json` ([example](examples/vscode-mcp.json)).

**Any other MCP client**: add a remote server with the endpoint above and sign in when asked.

## What you can do

The examples use fictional places and plates. When you manage several places, name the one you mean.

| Area | What you can do | Example prompts |
| --- | --- | --- |
| Places and setup | List your eligible places, get a location's overview and check its setup checklist. | “Which places can I manage?” · “What still needs setting up at Maple Court?” |
| Lot maps | View each level. Add levels, label rows of spaces, draw lanes and entrances, or move spaces. Clearing an area or removing a level shows the affected spaces first. | “Show me the ground floor.” · “Preview adding five spaces labeled A1 to A5 along its first row.” |
| Residents and spaces | Look up or import residents, send invites, manage space assignments, review change requests and read space rent and autopay status. | “Which space belongs to unit 204?” · “Preview moving that assignment to B12.” |
| Visitor parking | Read and change visitor rates, free registration, stay length and cars per unit. Get the entrance QR link and free registration links for visitor spaces. | “Where does the entrance QR code take visitors?” · “Preview allowing two free visitor cars per unit at once.” |
| Passes and plate lookup | Find active passes by plate, check whether a vehicle may use a particular space, and see the unit behind an active free visitor registration. | “May DEMO123 park in B14?” · “Which unit registered that plate?” |
| Permits | See holders, waitlists, requests and autopay enrollment. Configure permit types, import holders or approve a free permit request. | “Which permit requests are waiting?” · “Preview a complimentary staff permit for Alex.” |
| Events and gate | Read event schedules, capacity and gate plate rules. Look up cash and card sales for an event or day, with the same visibility as the gate app. | “Does Friday's event require a plate at the gate?” · “What did the gate collect yesterday?” |
| Pop-up lots | Check remaining capacity and arrivals, find a car, check a pass in or out, issue a free pass and change gate settings. | “How many cars are in the overflow lot?” · “Preview a two-hour free pass for DEMO123.” |
| Payments, revenue and statements | Read payment details, filter gate or online payments, review one event's sales and export a statement as CSV. | “Show online payments for Saturday's event.” · “Export last month's statement.” |
| Payout status | Check whether the location's payout account is connected, ready or waiting for information. | “Is this location ready for payouts?” |
| Towing and reports | Read tow records, file a parking report, review resident reports or mark a report resolved. | “Show recent tows at Maple Court.” · “Preview reporting DEMO123 in the wrong space.” |
| Team | View managers, assistant managers, security staff and pending invites. Manage security and towing access codes if your role allows it. | “Who is on the security team?” · “Preview making a code for the towing team.” |
| Plan | Read a location's plan, billing status and the date of a scheduled plan change. | “Which plan covers this garage?” · “Is a plan change scheduled?” |
| Enterprise companies | Read company totals, rollout progress, permits and financial reports. Owners can add locations their plan already includes, with the company's or the location's own payout account. | “Which locations still need signs?” · “Preview adding an overflow lot for 80 cars.” |

## Tools

90 tools: 44 read-only and 46 that preview first. Descriptions are exactly what your assistant reads.

- **Read-only**: only looks. Changes nothing.
- **Previews first**: returns a preview and a one-time token. Nothing changes until the person approves that exact request.

### Overview, money and reporting (14)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_places` | The parking places (lots, garages, communities) this person runs in ParkFlow, with their role, plan and company. | Read-only |
| `get_overview` | Today at a place: occupancy, active passes, things waiting for the manager (approvals, permit requests, reports), and recent activity. | Read-only |
| `get_setup_checklist` | What's left to finish setting up a place. Free visitor registration with no paid products satisfies pricing and payout setup. | Read-only |
| `get_revenue` | Money at a place: revenue by kind, fees, refunds and what's been paid out. Owners only at company locations. | Read-only |
| `list_payments` | Latest 200 payments at a place, optionally for one event or filtered to events, gate, or online payments. Includes collection method and refund status. | Read-only |
| `get_payout_status` | Whether Stripe payouts are set up for a place, and anything Stripe still needs. | Read-only |
| `get_plan` | The place's ParkFlow plan, billing status and any recorded pending change with its effective date. Plan changes and billing happen in the portal, not here. | Read-only |
| `list_team` | Managers, assistant managers and security at a place, and pending team invites. | Read-only |
| `get_parking_links` | The entrance QR destination and, for free registration, each visitor space's sign link. Print signs in manager Settings → Print QR codes. | Read-only |
| `list_events` | Parking events at this place with status, times, capacity and each event's gate plate requirement. | Read-only |
| `get_gate_sales` | Read card and cash sales for an event or a local date. Defaults to today. The gate applies the signed-in person's money permissions. | Read-only |
| `get_analytics` | Trends at a place over a period: revenue, passes, occupancy and busiest times. | Read-only |
| `get_statement` | A place's statement for a period (this month so far unless you give dates): gross, fees, refunds, the place's share and payouts. Owners only at company locations. format csv returns a spreadsheet file. | Read-only |
| `get_payment` | One payment in full: who paid, for what, the amount, fees and any refunds. | Read-only |

### Plates, reports and settings (17)

| Tool | What it does | Type |
| --- | --- | --- |
| `lookup_plate` | Whether a plate is allowed to park at a place right now, and why: a pass, a resident's vehicle, a permit, or nothing. Includes flags and past reports. For a free visitor’s unit and contact email use list_passes with the plate. | Read-only |
| `check_space` | Whether a plate may park in a particular space right now, the same check security runs: wrong zone, wrong level, someone's assigned space, outside permit hours and so on. | Read-only |
| `list_allowed_vehicles` | Vehicles allowed to be parked at a place right now, by space: passes, residents and permit holders. | Read-only |
| `list_reports` | Reports from security and residents (blocked space, unknown car, damage) and their status, plus ones waiting for the manager's review. | Read-only |
| `list_tows` | Tow records at a place: the vehicle, why, and where it stands. | Read-only |
| `review_report` | For a resident report waiting on review: send it on to security, or decline it, with an optional note. | Previews first |
| `resolve_report` | Close a parking report once it's been dealt with. | Previews first |
| `get_settings` | A place's settings: visitor parking (free registration, cars per unit at once, pass lengths, pricing unit, approval, attendant mode, plate photos), residents (guest passes, limits, approval), payments (rates in cents) and profile (name, address, contact). | Read-only |
| `update_settings` | Change some of a place's settings, by section (visitor, resident, payments, profile). Sections and fields left out stay the same. For free registration set visitor.freeVisitorEnabled, freeVisitorUnitLimit (1–10 cars per unit), and maxMinutes (up to 7 days, or defaultMinutes for a fixed stay). Prices are in cents. Managers only. | Previews first |
| `get_space_rent_settings` | Monthly rent residents pay for assigned spaces: on or off, amount, grace days, when unpaid spaces are released, and autopay. | Read-only |
| `update_space_rent_settings` | Set space rent for residents' assigned spaces. amount is dollars per month; releaseDays null never releases unpaid spaces. Owner only. | Previews first |
| `update_security_settings` | What security sees about vehicles, whether security can record tows, whether a tow needs a report first, and whether residents can report cars (and if those need review). | Previews first |
| `file_report` | Log a parking problem for a plate, like a car with no pass or in the wrong space, the way security does. The security team is notified, and it's added to the place's reports. | Previews first |
| `make_team_code` | Make a sign-up code for a security guard or a tow company at a place. They enter it in the ParkFlow app to join. Make one per person or company. Managers are invited in the portal. | Previews first |
| `set_team_code` | Turn off a security or towing code (and the account that joined with it), or turn it back on. | Previews first |
| `contact_support` | Send ParkFlow's team a problem report or a feature idea, like the in-app Help form. Write it in the person's words; ParkFlow replies by email. | Previews first |
| `send_notice` | Email every resident at a place a notice, like a closure or a towing reminder. Returns a preview unless given its previewToken. | Previews first |

### Passes (5)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_passes` | Active parking passes at a place: visitors, residents' guests and paid parking, with plate, space and times. Free visitor registrations include the unit and contact email. | Read-only |
| `list_resident_paid_parking` | Extra parking residents paid for at a place (days or months beyond their own space). | Read-only |
| `end_pass` | End an active pass now, so the car is no longer allowed to park. A pass someone paid for can only be ended by the account owner, and this never refunds: refunds are in the portal. | Previews first |
| `end_resident_paid_parking` | End extra parking a resident paid for, now, without a refund: for when it's being misused. Give the reason; it's kept with the record. Account owners only. Refunds are done in the ParkFlow portal. | Previews first |
| `list_approvals` | Parking requests waiting for the manager to approve or deny at a place. Approving charges the driver's card, so it's done in the ParkFlow portal (Passes), not here. | Read-only |

### Permits (10)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_permits` | Permit types at a place (price, seats used, waitlist, sign-up link) and everyone holding or asking for one, with autopay enrollment and their standing: active, waiting for approval, waiting to pay, waitlisted, ending soon or ended. Pro and Enterprise. | Read-only |
| `get_permit_settings` | Every setting of each permit type at a place, plus the zones, levels and company locations a permit can be limited to. | Read-only |
| `save_permit_type` | Create a permit type (leave typeId out and give at least a name) or change one (give typeId and only the settings to change). Managers only. | Previews first |
| `decide_permit` | Approve a free permit request or deny a request. Open paid requests in the portal for approval. | Previews first |
| `end_permit` | End someone's permit now. Its automatic renewal stops with it. This never refunds: refunds are in the portal. | Previews first |
| `add_permit_holder` | Add one person to a permit type. A free permit starts now; a paid one waits for them to pay unless free is true (complimentary, owner only for paid types). They're emailed when an email is given. | Previews first |
| `edit_permit_holder` | Correct a permit holder's name, phone, ID number, plates or note, or move their last day. Fields left out stay the same. | Previews first |
| `set_permit_price` | Set what one permit holder pays from their next payment: the regular price, a special price group, or a custom amount. Making it free stops their automatic renewal, since there's nothing left to charge. | Previews first |
| `import_permit_holders` | Give a list of people the same permit type, like a spreadsheet of employees. Returns a preview unless given its previewToken. | Previews first |
| `company_permits` | Enterprise: permit types, counts and people at every company location this person runs, in one view. | Read-only |

### Residents and spaces (14)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_residents` | Residents at a place: name, unit, contact, status (invited, active, disabled, archived), their assigned spaces with dates and vehicles, rent, and extra parking. Use search to narrow a big list. | Read-only |
| `add_resident` | Add a resident and make their invite code. Takes unit, email, phone, lease start and end dates, their space, and their plate and car. Only name and start date are required; the rest may be null. Doesn't email them. Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Previews first |
| `export_residents` | Every space with who's assigned or parked in it, as a CSV file for a spreadsheet: resident, unit, plate, car and dates. Pro and Enterprise. | Read-only |
| `new_resident_code` | Replace a resident's invite code, when theirs was shared or lost. The old code stops working. | Previews first |
| `update_resident` | Change a resident's name, unit, email or phone. Send all four; use null to clear one. | Previews first |
| `set_resident_status` | disable stops a resident's access (they can be turned back on in the portal); archive files them away after they've moved out. | Previews first |
| `assign_space` | Give a resident a space (their first, or an extra one). Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Previews first |
| `update_assignment` | Change an assignment's dates or vehicle, by its assignment id. Dates are YYYY-MM-DD; endsOn null for no end. plate, vehicleMake and vehicleModel may be null. | Previews first |
| `change_assigned_space` | Move an assignment to a different open space, keeping its dates and vehicle. | Previews first |
| `give_space_to_resident` | Give an assigned space to a different resident, for example when someone moves units. | Previews first |
| `import_residents` | Add many residents from CSV text with a header row. Columns: name, unit, email, phone, space, start date, end date, plate, make, model. Each needs a space unless fillOpenSpots gives them the next open resident spaces. Returns a preview unless given its previewToken. Pro and Enterprise. | Previews first |
| `send_resident_invites` | Email residents their invite to join, with their code. With residentIds it emails those residents; without, everyone invited who hasn't joined. Returns a preview unless given its previewToken. | Previews first |
| `list_resident_requests` | Requests residents sent: a new vehicle, a different space and so on, waiting for the manager. | Read-only |
| `decide_resident_request` | Approve or decline a resident's change request, with an optional note they'll see. | Previews first |

### Lot map (13)

| Tool | What it does | Type |
| --- | --- | --- |
| `list_spaces` | Every space at a place with its type (public, resident, private), on/off, accessible, EV charging, zone, notes and price overrides, plus the place's zones. | Read-only |
| `update_space` | Change one space: its label, on/off, who can park (public, resident or private), accessible kind, EV charging, notes, zone, or its own hourly/day price in cents. Fields left out stay the same. | Previews first |
| `update_spaces` | Turn many spaces on or off, or set who can park, accessible kind or EV charging for all of them at once. | Previews first |
| `save_zone` | Create a zone (no zoneId) or rename or recolor an existing one. | Previews first |
| `get_lot_map` | The lot map as a text grid per level, with each space's label and square, counted from 0 at the top left. One level can be read at a time. | Read-only |
| `add_lot_level` | Add one or more levels (floors) to the lot map, each an empty grid of rows by columns. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `rename_lot_level` | Rename one or more levels of the lot map. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `resize_lot_level` | Change how many rows and columns a level has. It won't cut off spaces (move or clear them first); lanes and other features outside the new size are dropped. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `remove_lot_level` | Remove one or more levels from the lot map. Assigned spaces keep their assignments. Other spaces taken off the map are turned off. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `add_space_rows` | Add rows of parking spaces to a level: each run starts at a square and goes right or down, labeled from a prefix (A1, A2…) or a list. Several rows can be added at once. Adding a label the lot already has off the map puts that same space back. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `draw_lot_features` | Draw drive lanes, entrances, ramps, elevators, stairs, walls or pillars over an area of squares, replacing other features there. It won't draw over spaces; clear them first if they should go. Several areas can be drawn at once. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
| `clear_lot_area` | Clear areas of squares back to empty. Assigned spaces keep their assignments. Other spaces taken off the map are turned off. Squares are counted from 0 at the top left. Returns a preview of the changed map unless given its previewToken. | Previews first |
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
| `popup_check_car` | Pop-up lot: mark a car as arrived (check_in) or gone (check_out), by its pass id. | Previews first |
| `popup_free_pass` | Pop-up lot: let a car park free, like staff, a vendor or a VIP. It counts toward capacity. | Previews first |
| `update_popup_settings` | Pop-up lot: change capacity, price, stay length, whether drivers need approval, plate photos, a gate plate or re-entry. Send only what changes. A new price applies to future payments. | Previews first |
| `popup_money` | Pop-up lot: sales, fees and refunds, and whether Stripe payouts are set up and paying out. Read only. | Read-only |

### Enterprise portfolio (7)

| Tool | What it does | Type |
| --- | --- | --- |
| `company_overview` | Enterprise: the company's locations, plan, billing and payout setup, and totals across locations. | Read-only |
| `company_payments` | Enterprise: recent payments across every location this person can see. | Read-only |
| `company_rollout` | Enterprise: how far along each location's setup is. | Read-only |
| `add_locations` | Enterprise owners: add one or more new locations to the company, up to the number the plan includes. Adding past that raises the monthly bill, so it's done on the ParkFlow website. Pop-up lots are free and don't count toward the plan's locations. Each location is paid to the company's Stripe account or its own. New locations start empty, with no lot map or settings. Returns a preview unless given its previewToken. | Previews first |
| `update_rollout` | Enterprise: track a location's launch. Set its stage, mark signage or staff training done, set a target launch date or change the notes. Send only what changes. | Previews first |
| `company_statement` | Enterprise: the statement across the company's locations for a period, this month so far when no dates are given. format csv returns a spreadsheet file. | Read-only |
| `company_analytics` | Enterprise: revenue and activity trends across locations, and how they compare. | Read-only |

## Security and permissions

- **Acts as you.** The assistant gets exactly what the signed-in manager's role allows, only at the places they run.
- **Previews every change.** The assistant shows a preview and asks before saving. The preview token runs only that exact request at that place, works once, and expires after 10 minutes. Changing the request or the place needs a fresh preview.
- **Everything is logged.** Each change is recorded with the place, a one-line summary and the time under **Settings → AI assistants**, where the connection can be revoked at once.
- **Rate limits.** 120 reads and 30 changes per minute, per person.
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
