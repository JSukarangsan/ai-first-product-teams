# AI-First Product Teams Playbook — Todo

---

## Current Status

**Phase:** IA + project structure complete. Ready to scaffold website and start writing.

---

## Up Next

- [ ] Decide subpath name (e.g. `/playbook`, `/guide`, `/handbook`)
- [ ] Scaffold `website/` (Next.js + Nextra)
- [ ] Configure `basePath` in `next.config.mjs` for Netlify subpath
- [ ] Wire `website/out/` to Netlify deploy
- [ ] Port first content piece (Intro / Operating Model) as MDX
- [ ] Test full deploy to `summerfriday.co/[name]`

---

## Content To Write

### 0-intro/
- [ ] `the-bolt-on-trap.md`
- [ ] `the-4cs-operating-model.md`
- [ ] `how-to-use-this-playbook.md`

### 1-context-as-infrastructure/
- [ ] `overview.md`
- [ ] `the-context-stack.md`
- [ ] `context-engineering-as-a-skill.md`
- [ ] `context-as-team-infrastructure.md`
- [ ] `artifacts-and-tools.md`

### 2-workflows-that-assume-ai/
- [ ] `overview.md`
- [ ] `discovery-and-research.md`
- [ ] `product-development.md`
- [ ] `operations-and-quality.md`
- [ ] `content-and-communication.md`

### 3-ai-native-pm/
- [ ] `overview.md`
- [ ] `the-role-in-full.md`
- [ ] `artifacts-and-templates.md`

### 4-ai-native-designer/
- [ ] `overview.md`
- [ ] `the-non-linear-design-process.md`
- [ ] `moment-1-create-choices.md`
- [ ] `moment-2-iterate.md`
- [ ] `moment-3-make-choices.md`
- [ ] `moment-4-ship.md`
- [ ] `context-infrastructure-for-designers.md`
- [ ] `anti-patterns.md`
- [ ] `artifacts-and-templates.md`

### 5-leading-the-shift/
- [ ] `the-leadership-model.md`
- [ ] `change-management.md`
- [ ] `building-the-team.md`
- [ ] `measuring-progress.md`

---

## Ship Criteria

- [ ] Website live at `summerfriday.co/[tbd-name]`
- [ ] Operating Model complete (4 C's)
- [ ] 2 role sections done (AI PM + AI Designer)
- [ ] 3-5 technical artifacts in `github-artifacts/` with docs
- [ ] Email capture working
- [ ] CTAs throughout
- [ ] No broken links

---

## Key Decisions Open

- [ ] Subpath name for the site
- [ ] "Work with Jon" CTA — footer, standalone page, or end of Section 5?
- [ ] Does Intro need an "about Jon" section?

---

## Done

- [x] IA defined (`/ia/github-directory-structure-v2.md`)
- [x] Distribution strategy shifted from Notion → GitHub + Netlify static site
- [x] Website infra plan documented (`/docs/WEBSITE_INFRA_PLAN.md`)
- [x] `content/` renamed to `materials/`
- [x] `notion-directory-structure` files renamed to `github-directory-structure`
- [x] CLAUDE.md stripped down and updated
