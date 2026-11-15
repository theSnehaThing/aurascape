# AGENTS.md — aurascape (Aura & Scape website)

## One-liner
Astro + Tailwind static site for Aura & Scape (luxury Indian event decor),
deployed to GitHub Pages (auto-deploy on push to main via `.github/workflows/deploy.yml`).
The old Docker deployment on bugaboxes is decommissioned (container down since Oct 2026) —
do NOT scp to bugaboxes for deploys.

## Key files
- `TODO.md` / `REMAINING.md` — milestone status and open user tasks (read first).
- `MAINTAINERS.md` — non-technical editing guide; keep it accurate.
- `IMG_CREDITS.md` — placeholder image credits (CC). Do not drop credits when swapping photos.
- `src/pages/` — 6 public pages: index, about, services, portfolio (gallery), contact, privacy.
- `src/pages/feedback.astro` — CONFIDENTIAL client feedback form: no nav link, excluded from
  sitemap (filter in astro.config.mjs). Submissions → FormSubmit → feedback@auranscape.co.uk.
  Keep it unlisted; never surface submissions on the site.
- `tools/` — internal admin tools, NOT on the public site: invoice.html (offline invoice,
  print→PDF), inventory.xlsx (+ build_inventory.py), README.md. Keep them brand-styled.
- `src/components/` — Header, Footer (contact info lives here too), gallery, lightbox.
- `public/assets/{gallery,hero}/` — current placeholders; real photos replace them in place.

## Brand
- Name "Aura & Scape"; byline Antima & Shilpa. Motto: "Where Memories Become Magic".
- Brand email is **hello@auranscape.co.uk** everywhere (footer, contact, privacy,
  JSON-LD). Don't reintroduce old domains/emails.
- Dark brand = navy #153552 lineage (see git history for token decisions).
- Copy tone: luxurious, romantic; site copy is English.

## Rules
1. Check `REMAINING.md` before claiming work is done; update it when state changes.
2. Contact form goes to FormSubmit — keep the working error state, don't "clean up" fallbacks.
3. SEO/structured data already audited (Lighthouse 98/96/100/100) — preserve meta/JSON-LD; run a production build (`npm run build`) before judging layout changes.
4. Keep the site buildable with only the two dependencies in package.json (astro, @astrojs/sitemap) — no new runtime deps without reason.
5. Deployment is GitHub Pages via the `deploy.yml` workflow (push to main). Verify changes with the prod build (`npm run build`) and the live URL after the Pages deploy — not dev server only.
