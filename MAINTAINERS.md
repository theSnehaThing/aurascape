# Aura & Scape Website — Maintainer Guide

This guide is for non-technical team members. You don't need to know code to update this site.

## Quick Reference

| Task | What to do |
|------|-----------|
| Add a photo to gallery | Drop image in `public/assets/gallery/`, add entry in the portfolio page |
| Change text/copy | Edit the `.astro` file for that page |
| Change a phone/email | Edit `src/components/Footer.astro` and `src/pages/contact.astro` |
| Update services | Edit `src/pages/index.astro` (the "What We Do" section) |
| Deploy | Push to the `main` branch — GitHub builds & publishes it automatically (see "How to Deploy") |

## Internal tools (not on the public website)

These live in the `tools/` folder and are for Antima & Shilpa to run day-to-day. Full notes in `tools/README.md`.

| Tool | File | What it does |
|------|------|--------------|
| Invoice | `tools/invoice.html` | Double-click to open in a browser, fill in the client + line items, hit **Print / Save as PDF**, email the PDF to the client. Totals calculate themselves (GBP + VAT). |
| Inventory | `tools/inventory.xlsx` | Open in Excel / Google Sheets / Numbers. Add assets on the **Items** sheet, log each hire on **Event Log**. **Summary** updates itself. Share the file on Drive so both of you edit the same copy. |

The confidential **client feedback form** is a website page at `events.auranscape.co.uk/feedback/` — it's not linked from the menu. Share that URL (or an access code) with clients after an event; their replies land only in `feedback@auranscape.co.uk`.

## Folder Structure

```
aurascape/
├── public/
│   └── assets/
│       ├── gallery/      ← Put new event photos here
│       ├── hero/         ← Hero background, team photos
│       └── logos/        ← Logo files
├── src/
│   ├── pages/            ← One file per page
│   │   ├── index.astro   ← Home page
│   │   ├── about.astro   ← About Us
│   │   ├── services.astro  ← Services
│   │   ├── portfolio.astro ← Gallery / portfolio
│   │   ├── contact.astro ← Contact form
│   │   ├── feedback.astro  ← Confidential client feedback (hidden from menu)
│   │   └── privacy.astro ← Privacy policy
│   ├── components/       ← Shared pieces (header, footer)
│   └── layouts/          ← Page wrapper (SEO, meta tags)
├── tools/                ← Internal tools: invoice.html, inventory.xlsx
└── .github/workflows/    ← Auto-deploy on push to main
```

> The `Dockerfile` / `docker-compose.yml` are old — the site now deploys through
> GitHub (see "How to Deploy"). You don't need them.

## How to Add a New Photo to the Portfolio

1. Take a photo of your event
2. Resize it to ~600×400px (any image editor, or even phone)
3. Save it as `public/assets/gallery/13.jpg` (next number)
4. Open `src/pages/portfolio.astro` in any text editor
5. Add a new line in the `galleryItems` list:
   ```
   { src: '/assets/gallery/13.jpg', alt: 'Description of what the photo shows', category: 'wedding' },
   ```
   - `category` can be: `wedding`, `corporate`, or `private`
   - `alt` is important for SEO — describe the photo in words
6. Commit and push to `main` (see "How to Deploy")

## How to Update Text

Every page is a `.astro` file. Open it in any text editor (VS Code, Notepad++, even Notepad).

The text you see between HTML tags is what appears on the site. Just change the words.

**Warning:** Don't delete the angle brackets or the stuff inside them (`class="..."`). Only change the visible text.

## How to Deploy

The site deploys **automatically** to GitHub Pages whenever changes are pushed to the
`main` branch — there's a build step that runs for you (`.github/workflows/deploy.yml`).

The simplest flow:

1. Make your edit (photo, text, whatever).
2. Commit and push to `main` (or ask whoever manages the GitHub repo to push it).
3. Within a minute or two the live site at `events.auranscape.co.uk` updates.

You can check it went live by refreshing the page with a hard refresh (Ctrl/Cmd + Shift + R).

> The old "upload `dist/` to a server / run Docker" steps are no longer used.
> The live site is served from GitHub, not from a server you log into.

## Updating the Contact Form

The contact form and the feedback form use **FormSubmit** (no signup needed — it just
emails the submissions to an address you own). The form points at an email address in this
line:

```
action="https://formsubmit.co/ajax/hello@auranscape.co.uk"
```

- Contact form → `hello@auranscape.co.uk`
- Feedback form → `feedback@auranscape.co.uk` (see the internal tools note above; that
  mailbox must exist — create it in Cloudflare if it doesn't).

To change where submissions go, swap the email address in that `action=` line and push to
`main`.

## Tips

- **Alt text matters.** Every image needs an `alt` description. This helps Google understand your site.
- **File sizes.** Keep images under 200KB. Use [squoosh.app](https://squoosh.app) to compress.
- **Don't break the structure.** If you're unsure about editing a file, ask.
- **Test before deploying.** Run `npm run dev` to preview locally before going live.

## Commands You Might Need

```bash
npm install       # First time, or if something's broken
npm run dev       # Preview locally at http://localhost:4321
npm run build     # Create the final site in /dist
npm run preview   # Preview the built site
```

## Getting Help

If something breaks or you need a change:
- Email: hello@auranscape.co.uk
- Or ask whoever set this up 🙂
