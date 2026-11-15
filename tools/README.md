# Tools — internal use only

These files are **not** part of the public website. They live in the repo so
they can be found and versioned, but they run entirely offline.

| File | What it does | How to use |
|------|--------------|------------|
| `invoice.html` | Branded invoice, fill-in and print | Double-click to open in any browser → type in the fields → **Print / Save as PDF** → email the PDF to the client |
| `inventory.xlsx` | Shared inventory + hire log | Open in Excel / Google Sheets / Numbers. Fill from row 5 down on **Items** and **Event Log**; **Summary** calculates itself. Share the file on Drive so both of you edit the same copy |
| `build_inventory.py` | The script that built `inventory.xlsx` | Only needed if you want to rebuild the workbook from scratch |

## Invoice — quick notes

- **Auto-saves in your browser.** Close the tab and reopen `invoice.html` and
  your in-progress invoice is still there. "New invoice" starts a fresh one
  and bumps the number (AS-2026-001 → AS-2026-002).
- **VAT** defaults to 20% — change the box if an invoice is VAT-exempt (0%).
- **Payment block:** fill in your bank details once; they stay saved.
- Totals (line amounts, subtotal, VAT, total) calculate themselves.
- Works offline. (If you're online, the site fonts load and it looks exactly
  like the website; offline it falls back to similar system fonts.)

## Inventory — quick notes

- One row per asset on **Items** (chair sets, drapery kits, lighting rigs…).
  Category / condition / status use the dropdowns.
- **Event Log** is the hire diary: date out → date returned. The Status
  column (Out / Returned) works itself.
- Never edit the **Summary** sheet or the navy header rows.
- The italic rows are examples — replace them with real data.

## Client feedback (website)

The confidential feedback form lives at `events.auranscape.co.uk/feedback/` —
it is intentionally **not** linked from the site navigation and not in the
sitemap. Share the URL (or an access code, if you enable FormSubmit's access
code feature) by email or WhatsApp after each event. Responses go straight to
`feedback@auranscape.co.uk` — nothing is stored or displayed on the website.

**One-time setup (owner):**
1. Cloudflare dashboard → auranscape.co.uk → Email → Email addresses →
   create `feedback@auranscape.co.uk` forwarding to your inbox
   (same setup as `hello@`).
2. FormSubmit activation: the first time a client submits, FormSubmit sends
   an activation email to `feedback@auranscape.co.uk` — click **Activate**
   once. Submissions after that arrive automatically.
