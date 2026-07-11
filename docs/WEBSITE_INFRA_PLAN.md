# Website Infrastructure & Deployment Plan

## Inspired By
- Reference repo: https://github.com/carlvellotti/claude-code-pm-course
- Live site: ccforpms.com
- Key insight: GitHub markdown → static Next.js site via Nextra, auto-deployed on push

---

## Hosting Decision

- **Host:** Netlify (already live at summerfriday.co)
- **URL pattern:** `summerfriday.co/[tbd-name]` as a subpath
- **No new hosting needed** — deploy as a subpath of existing Netlify site

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Framework | Next.js 14 (static export) | `output: 'export'` = pure static HTML |
| Docs theme | Nextra 3 | Purpose-built for docs/playbooks, dark mode, great typography |
| Search | Pagefind (post-build) | Zero config, runs on the `out/` dir |
| Styling | Tailwind + Nextra theme | Custom components beyond standard docs |
| Hosting | Netlify (summerfriday.co) | Already configured, free tier |
| Email capture | Custom component (DownloadGate pattern) | A/B test gate on artifact downloads |

---

## Repo & Folder Structure

```
AI-First-Product-Teams-Playbook/          ← this repo (GitHub)
├── .claude/CLAUDE.md                     ← project instructions
├── content/                              ← source markdown files (edit these)
│   ├── drafts/
│   └── outlines/
├── docs/
│   └── WEBSITE_INFRA_PLAN.md            ← this file
├── github-artifacts/                     ← technical artifacts (prompts, configs, etc.)
├── website/                             ← Next.js app (to be scaffolded)
│   ├── pages/
│   │   ├── index.mdx                    ← landing/hero
│   │   ├── _meta.ts                     ← nav config (single source of truth)
│   │   ├── operating-model/
│   │   │   └── index.mdx               ← 4 C's framework
│   │   ├── role-playbooks/
│   │   │   ├── ai-pm.mdx
│   │   │   └── ai-designer.mdx
│   │   ├── context-engineering/
│   │   └── patterns/
│   ├── components/
│   │   └── EmailCapture.jsx             ← gated artifact downloads
│   ├── theme.config.tsx                 ← site name, logo, nav, dark mode
│   ├── next.config.mjs                  ← basePath set to /[tbd-name]
│   └── package.json
└── scripts/
    └── convert-content.sh               ← optional: auto-convert content/ → website/pages/
```

---

## Content → Web Pipeline

### Manual (recommended for now)
Write `.mdx` files directly in `website/pages/`. Each file = one page. Frontmatter sets title/description.

### Semi-automated (Carl's approach, optional later)
```
content/[section]/[file].md
      ↓  scripts/convert-content.sh
website/pages/[section]/index.mdx
      ↓  next build
out/  (static HTML)
      ↓  netlify deploy
summerfriday.co/[tbd-name]/[section]
```

---

## Navigation Pattern

`website/pages/_meta.ts` is the single source of truth for sidebar nav:

```ts
// Auto-builds sidebar from this object
export default {
  'operating-model': 'The 4 C\'s Operating Model',
  'role-playbooks': 'Role Playbooks',
  'context-engineering': 'Context Engineering Library',
  'patterns': 'Workflow & Agent Patterns',
}
```

Adding a new page = add `.mdx` file + one line in `_meta.ts`.

---

## Netlify Subpath Setup

In `next.config.mjs`:
```js
const nextConfig = {
  output: 'export',
  basePath: '/playbook',   // or whatever [tbd-name] is
  trailingSlash: true,
}
```

In Netlify: configure the build to publish `website/out/` and set the publish path as a subdir of the main site.

---

## Email Capture Pattern (from Carl's DownloadGate)

- Gate artifact/template downloads behind email form
- 50/50 A/B test: half see gate, half get direct download
- On submit: POST to email provider API
- Store flag in localStorage to skip gate on return visits
- Track funnel events for analytics

---

## Key Design Conventions to Follow

1. **`_meta.ts` drives all navigation** — never hardcode nav elsewhere
2. **MDX pages only** — no `.tsx` page files for content (keep it portable)
3. **Dark theme by default** — matches summerfriday.co aesthetic
4. **Every section has a CTA** — consulting inquiry, email capture, or artifact download
5. **Artifacts live in `github-artifacts/`** — website links to them, doesn't host them inline

---

## To-Do: Scaffold Website

- [ ] Decide on subpath name (e.g., `/playbook`, `/guide`, `/handbook`)
- [ ] Run `npx create-nextra-app` in `website/`
- [ ] Configure `basePath` in `next.config.mjs`
- [ ] Connect `website/out/` build to Netlify deploy
- [ ] Port first content piece (Operating Model) as MDX
- [ ] Test full deploy to `summerfriday.co/[name]`
