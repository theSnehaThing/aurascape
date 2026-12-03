# Aura & Scape — Remaining Work

**Status:** Site built, deployed (GitHub Pages, live at https://events.auranscape.co.uk),
QA-complete (Lighthouse 98/96/100/100 on prod build). Internal admin tools added
2026-11-15: confidential feedback form, invoice template, inventory workbook (see `tools/`).

---

## ✅ Done

- [x] Full site built (Astro + Tailwind)
- [x] All pages: Home, About, Services, Portfolio, Contact, Privacy
- [x] SEO: meta tags, structured data, sitemap, robots.txt
- [x] Cookie consent + Privacy policy
- [x] Responsive layout with mobile nav
- [x] Gallery with filters + lightbox
- [x] Contact form (FormSubmit, live)
- [x] Testimonials section
- [x] Journey timeline on About
- [x] GitHub Pages deployment (auto-deploy on push to main via `.github/workflows/deploy.yml`)
- [x] MAINTAINERS.md for non-technical team
- [x] Confidential client feedback form (`/feedback/`, FormSubmit → feedback@) — 2026-11-15
- [x] Invoice template (`tools/invoice.html`, offline, print→PDF) — 2026-11-15
- [x] Inventory workbook (`tools/inventory.xlsx`, shared spreadsheet) — 2026-11-15

## User Tasks (need Antima/Shilpa)

| Task | Where | Time |
|------|-------|------|
| Replace remaining placeholder photos with real event photos | `public/assets/gallery/` (6 CC placeholders left: 2, 3, 4, 7, 10, 11 — credits in IMG_CREDITS.md) + `public/assets/hero/`. Real photos: Oct 22 batch + Dec 3 batch; 2026-12-03 dedupe removed repetitive shots (15≈16, 19≈13, 27≈26, 29≈17/18) | 30 min |
| [x] Create `feedback@auranscape.co.uk` mailbox — done 2026-11-15 (Cloudflare email routing → auranscape@gmail.com; catch-all also active) | Cloudflare dashboard | — |
| Activate FormSubmit for feedback: the first submission sends an activation email to feedback@ (lands in auranscape@gmail.com) — click "Activate" once | happens automatically on first client submission | 1 min |
| (Optional) Enable a FormSubmit access code on the feedback form so clients need a shared code to open it | formsubmit.co settings for feedback@ | 2 min |
| Fill in bank details once in the invoice template (Payment block) | `tools/invoice.html` | 2 min |
| Upload `tools/inventory.xlsx` to Google Drive/OneDrive and share with both admins | — | 5 min |
| Add real phone number | `src/components/Footer.astro` + `src/pages/contact.astro` | 2 min |
| [x] Add real email if not using hello@aurascape.in | `auranscape@gmail.com` (done 2026-10-22) | — |

After changes: **commit + push to `main`** — GitHub Actions builds and deploys to
GitHub Pages automatically (see Deployment Info below).

## Internal admin tools (2026-11-15 — not on the public site)

Full instructions: `tools/README.md`.

| Tool | File | Notes |
|------|------|-------|
| Feedback form | `src/pages/feedback.astro` → live at `events.auranscape.co.uk/feedback/` | Confidential: no nav link, excluded from sitemap. Submissions go to `feedback@auranscape.co.uk` via FormSubmit — nothing is stored or displayed on the site. Share the URL (or access code) with clients after each event |
| Invoice | `tools/invoice.html` | Offline single-file tool: open in a browser, fill in, auto-calc (GBP + VAT), **Print / Save as PDF**. Auto-saves in-browser, auto-numbers AS-YYYY-NNN |
| Inventory | `tools/inventory.xlsx` (rebuilt by `tools/build_inventory.py`) | Sheets: Start Here, Summary (self-calculating), Items, Event Log. Dropdowns for category/condition/status, one example row each. Share the file on Drive |
| Email templates | `tools/email-templates.md` | Ready-to-send drafts: asking for feedback, sending an invoice, gentle payment reminder |

QA (2026-11-15): /feedback/ clean at 1440/768/390/320 — no overflow, no console
errors, validation + rating word verified. Invoice math verified (2 × £1,250 +
20% VAT = £3,000), empty rows and placeholder text hidden in print. Inventory:
1027 formulas, 0 recalc errors.

### QA results (2025-09-27, 6 pages × 320/390/768/1440)
- No horizontal overflow anywhere, no console errors, no 404s
- All images have alt text; form inputs labelled; keyboard tab order sane
- Lighthouse (prod build): Performance 98, Accessibility 96, Best Practices 100, SEO 100
- Fixed in this pass: dead gallery filter → working, missing lightbox → added (accessible),
  hero button wrap at 320px, no-JS reveal fallback, lightbox z-index under sticky header

## Dev Tasks

| Priority | Task | Notes |
|----------|------|-------|
| MED | Cross-browser QA | Safari + Firefox visual check (only headless Chrome verified so far) |
| LOW | Map embed on contact | Google Maps iframe |
| LOW | Replace placeholder testimonials | After first real clients |
| LOW | Clean up dead aurascape-site container + stray `~/github/aurascape/nginx.conf/` dir on bugaboxes | Optional; they serve nothing |

## Deployment Info

```text
Live URL:    https://events.auranscape.co.uk
Hosting:     GitHub Pages (custom domain, proxied via Cloudflare)
Deploy:      commit + push to main → GitHub Actions (.github/workflows/deploy.yml)
              builds Astro (npm ci && npm run build) and publishes dist/
Check:       gh api repos/theSnehaThing/aurascape/pages → status "built"
Local prev:  npm run build → dist/   npm run dev → http://localhost:4321
```

> NOTE (2026-11-15): the old Docker/nginx deployment on bugaboxes is
> **decommissioned** — the `aurascape-site` container has been down since
> ~2026-10-04 and the live site has been served from GitHub Pages since then.
> **Don't scp to bugaboxes for deploys.**

## Quick Reference

```text
Project:    ~/github/aurascape
Remote:     git@github.com:theSnehaThing/aurascape.git
Build:      npm run build → dist/
Deploy:     git push to main (GitHub Actions → GitHub Pages, automatic)
Preview:    npm run dev → http://localhost:4321
Live:       https://events.auranscape.co.uk
Maintainer: MAINTAINERS.md (for non-technical team)
Tools:      tools/README.md (invoice + inventory + feedback setup)
```
