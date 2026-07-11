# Packaging AI playbooks when Notion hubs are commoditized

**Jon's instinct is correct: static paywalled Notion hubs are in the danger zone in 2026, and the highest-leverage move for an AI-native consultant with n8n/MCP/Claude Code fluency is to ship his playbooks as installable Claude Code / MCP assets plus a high-ticket workshop wrapper — not as a PDF library.** The clearest signal across the landscape is that "executable knowledge" (a skill, an MCP server, a course that runs inside Claude Code) commands premium pricing and real defensibility, while prompt packs, static Notion bundles, and generic AI guides are collapsing toward zero. The creators producing $20K–$100K+ months are almost all running the same pattern: free open-source core → paid training + community → selective high-ticket engagement. Gennaro Cuofano, the creator Jon explicitly flagged, has already mostly made this shift — he's built a 90K+ Substack and a tiered Gumroad/Teachable/GPT/coaching stack, and the weakest leg of his funnel is precisely the static PDF layer Jon is trying to avoid. The new breakout format in late 2025–early 2026 is the "course that runs inside Claude Code" (Carl Vellotti's model), and it maps almost perfectly onto Jon's stated content (context libraries, prompt libraries, use case registries, implementation playbooks).

Below: a dissection of the Gennaro stack, a survey of what's working in Claude Code / MCP / skill products, a comparison matrix across formats, and a specific packaging recommendation.

---

## The Gennaro Cuofano stack, dissected

Gennaro runs a layered funnel with a **clear tripwire → book → bundle → subscription → coaching** ladder, and despite publishing prolifically, the monetization is heavier on digital goods than on recurring software.

**What he sells, with prices:**
- **Tripwires:** $1.99–$9 PDFs (Google Sheets for Business People, Entrepreneur's Guide to Digital Marketing)
- **Core ebooks:** $29–$99 PDFs — *Financial Accounting Explained In 100 Pages* ($29), *An Entire MBA in Four Weeks* ($49), *100 Strategy Tools* ($49), *Tech Business Models* ($49–$79 with workshop), *AI Business Models* ($99)
- **Flagship book:** *Business Engineering* (1,120 pp, bundled with 130-slide deck, MP4 workshop, and a **Business Engineering custom GPT**) — tiered pricing, top tier includes GPT access
- **Subscriptions:** *100+ Business Models yearly* at $49/yr (live Google Doc with updates); **BizBooks unlimited** at $199/yr or $499 one-time
- **Course:** *BMI Bundle* on Teachable (~$99–$499 promotional range; list value $2,047)
- **Newsletter:** *The Business Engineer* Substack at businessengineer.ai — **90,000+ subscribers, ranked #43 in Business** on Substack's paid leaderboard. Paid tier gives premium executive reports plus "Week in AI Business" issues
- **High-ticket:** **BE Thinking OS Coaching** — human-delivered program that installs a "thinking operating system" into the client's ChatGPT/Claude memory. Price not public; implied high-ticket

**What Jon should copy, what he should skip.** Copy the ladder shape, the visual-framework-as-IP strategy, and the discount-wheel tripwires that make the blog profitable. Copy the **custom GPT packaged with a book** pattern — it's a simple, real example of AI-native productization. Skip the 30+ low-price PDF catalog; Amazon review counts (single digits per book) and the need for constant 70%-off exit-intent popups indicate Gennaro is doing enormous content labor for modest per-unit economics. His LinkedIn scale (~18.7K) is smaller than his Substack because the real audience concentration is on Substack, and that's where his pricing power lives. **The most sophisticated thing in his stack is the BE Thinking OS** — productized consulting delivered by configuring the client's AI memory. That's structurally very close to what Jon already does in client engagements, and it's the part of Gennaro's business most worth emulating.

**Gap he has not closed:** there's no standalone software, no Claude Projects shop, no MCP server, no interactive diagnostic. His "AI-native" layer is still ChatGPT custom GPTs plus PDFs. Jon, by virtue of being comfortable with Claude Code and MCP, can leapfrog Gennaro on the exact axis that will matter most over the next 18 months.

---

## The new category: Claude Code skills, plugins, and agentic repos

This is where Jon's technical skillset unlocks the largest premium over typical creator output. Anthropic launched **Agent Skills on Oct 16, 2025**, made it an **open standard on Dec 18, 2025** (adopted by Codex CLI, Gemini CLI, Cursor), and shipped Claude Code Plugins (bundles of skills, commands, MCP servers) shortly after. The result: a genuine new product surface that most info-product creators cannot service.

**The standout creator examples:**

- **Carl Vellotti — ccforpms.com** ("Learn Claude Code IN Claude Code"). Free tier with 5,000+ PMs completed; upgraded **Claude Code Mastery** cohort is application-only with 50 founding applicants, Slack community, weekly office hours. Also hosts the top-ranked *Zero to Claude Code Pro for PMs* Maven course (8,520 students). This is the single most important product for Jon to study — **an installable course that grades itself inside Claude Code is fundamentally different from a Notion hub**, and it's demonstrably working with a PM audience that overlaps heavily with Jon's.
- **Brian Casel — buildermethods.com.** *Agent OS* (free, spec-driven dev system) as lead magnet → *Builder Methods Pro* membership including *Build with Claude Code* course, *OpenClaw Starter Kit*, monthly live sessions, private community. Explicitly frames the free OSS tool as "unlock for monetization."
- **Cole/Bush/Litt — Claude Cowork Bootcamp** (claudecoworkbootcamp.com). 2-week, 6-session live cohort launched Feb 2026; teaches students to build 6 Claude Cowork Skills including a meta-skill "Skill Maker." Sold to a writer audience. Companion: *Write The Course With AI Prompt Library* at $149.
- **Greg Isenberg — Skills Suite** (free, pitched as "the missing layer for your AI team," works with Paperclip, Claude Code, n8n) feeds into **Community Empire** at $99/mo on Skool. His podcast is the single biggest distribution channel for the category, and his public thesis — **"code is cheap; taste + domain insight is scarce; distribution is the new moat"** — is the consensus position among AI creators in 2026.
- **Indie skill sellers on Gumroad:** Brian Wagner (AI Marketing Claude Skills, $9–$19 per skill, $49 bundle of 7); Usama Akram (300+ skills bundle); RAXXO Studios (Git Dojo skill at €5); chongdashu (Builder Pack workflows). These are **commodity-priced** — the Gumroad zip-file skill market is already racing to the bottom.

**The MCP server layer.** By April 2026, paid MCP servers are a real but early category:
- **Marketplaces:** Smithery.ai (7K+ servers, $30/mo hosting, no revenue share); Glama.ai (6K+ listings); **MCPize** (85% creator revenue share, claims top creators at $3K–$10K/mo, average at $100–$500/mo); **Apify MCP Marketplace** (80% rev share, pay-per-event).
- **Concrete paid products:** *Ref* by Matt Dailey ($9/month for 1,000 documentation searches — frequently cited as the first standalone paid MCP server); *21st.dev Magic MCP* ($16–$32/mo for UI component generation, the biggest Cline Marketplace success); enterprise-tier compliance MCPs pricing $149–$500/mo per seat.
- **Market reality:** of 11,000+ public MCP servers, **fewer than 5% are monetized**. This is the same shape MCP had in early 2025 — infrastructure and aggregators are mature, revenue concentration is thin, top creators earn modestly.

**No paid Claude Skills marketplace yet.** Anthropic runs GitHub (anthropics/skills) but takes no commission and operates no revenue-sharing store. Third-party attempts (ClaudeSkills.ai promising 90% rev share via Stripe Connect; ClaudeSkillsMarket.com) are pre-launch or thin. As of April 2026, **there is no widely documented creator making meaningful revenue *directly* from selling Claude Skills.** The money is flowing to the training-and-community layer that sits on top of the skills.

---

## Notion hubs and cohort courses: the baseline Jon wants to beat

**Notion template pricing ladder, verified examples:**

| Creator | Product | Price |
|---|---|---|
| Ben Lang | Couple's Home Base | $10 one-time |
| Thomas Frank | Ultimate Brain 3.0 | ~$129 (bundle $179 with Creator's Companion) — reported $100K in a single month |
| Marie Poulin | Notion Mastery | $79/quarter renewal after Year 1; initial price in high hundreds |
| August Bradley | Notion Life Design v3 | Several hundred dollars; 12-month mastermind with community + AI coach trained on PPV |
| Easlo / Eva Zivanovic | AI Prompt Library bundles | $15–$49 individual, $199 lifetime |

**What separates a $50 Notion template from a $500+ one:** community, recurring updates, synchronous cohort access, embedded AI (a custom GPT or Claude coach trained on the methodology), and — critically — *identity*. Poulin and Bradley charge high-hundreds because they sell a *system of thinking*, not a document.

**Cohort courses in AI/product/marketing:**
- **Hamel Husain & Shreya Shankar's *AI Evals for Engineers & PMs*** is reportedly the top-grossing course on Maven, with 2,000+ alumni including teams from OpenAI, Anthropic, Google, Meta. Price sits in the typical Maven band of $500–$3,000 per cohort.
- **Lenny Rachitsky** is the benchmark: paid Lenny's Newsletter at **$200–$400/yr**, **18,000+ paid subscribers** (est. $2M+/yr from subscription alone), Slack community of 30,000+, and the **Product Pass** perk bundling a year of Lovable, Replit, Gamma, n8n, Bolt, Devin, Wispr Flow, Descript, Linear, PostHog, and 10+ more (marketed as "$15K–$30K+ value"). This bundle-as-magnet is the gold standard for newsletter monetization in 2026.
- **Pat Walls / Starter Story:** ~$1.1M/yr revenue, 2,500 members generating $30K/mo; three tiers including a Founder's Club one-time high-ticket; separate *Lean SEO* course at $249 rising to $449.
- **Hybrid (course + AI tool) examples are still rare.** August Bradley's PPV with an AI coach trained on his content is one of the few live examples. This gap is an opportunity.

**Prevailing funnel pattern across categories (confirmed in multiple sources):**
1. Free content (newsletter, YouTube, X)
2. Paid challenge or low-ticket entry $47–$97 (filters freebie-seekers)
3. Community $47–$197/mo or cohort $197–$997
4. High-ticket $1,500–$10,000+ for the most committed segment

Creators report **20–35% conversion from challenge completers to recurring community**. The recurring theme from 2025–2026 case studies (Escape the Cubicle did $100K from three simple digital products; Justin Welsh's Substack Unsubscribe hit $19K MRR in one month) is that **workshops outperform courses and subscriptions** — "about 90% of people who buy a course never finish it; people actually finish workshops."

---

## Micro-SaaS and vibe-coded tools: the high ceiling, high distribution cost route

This is where the raw revenue numbers are largest, but the defensibility is weakest and the marketing labor is heaviest.

**Solo creator benchmarks (publicly disclosed):**
- **Marc Lou** — $1.032M in 2025; **$81,683 in February 2026** split across TrustMRR ($33.3K), DataFast ($19.7K), CodeFast ($14.9K), ShipFast ($8.8K). TrustMRR was vibe-coded in 24 hours and hit $25K MRR within days before pivoting. His pattern is **portfolio of feature-scoped launches cross-selling via a personal brand** — ShipFast is the boilerplate, CodeFast teaches the course, DataFast tracks analytics, TrustMRR provides the marketplace. No single product dominates.
- **Pieter Levels** — Photo AI at $132–138K MRR (~$1.6M ARR) as of Nov 2025; combined portfolio ~$3M/yr, zero employees. Recently declared "indie hacking is dead" in the fringe sense — it's now mainstream.
- **Danny Postma** — *HeadshotPro* at ~$300K/month ($3.6M ARR), over $50K/month from affiliates alone. Previously exited Headlime for ~$1M. Combined portfolio >$100K/month. 
- **Lovable** (platform, not solo) — $200M ARR in 12 months, $6.6B Series B in Dec 2025. **Cursor** at $2B ARR, 360,000 paid subs. **Bolt.new** at $40M ARR from a single tweet in Oct 2024. These are the substrate enabling solo creators to ship in days.

**Notable vibe-coded wins:** Sleek.design ($10K MRR in 6 weeks), Cameron's Kleo + Mentions ($62K MRR in 3 months), Leadmore AI ($30K MRR solo), Samuel ($28K/mo portfolio, self-taught).

**The specific "chat-with-a-framework" / "AI maturity assessment" category Jon asked about is dominated by consultancies and enterprise platforms** — MIT CISR, Gartner, EY, ISG, MITRE, Nemko all run their own AI maturity models, and ISG's ai-maturity-index.com is a live conversational-AI assessment product. Solo creators have mostly **not cracked this interactive-assessment niche yet**, which is another open lane for someone like Jon targeting mid-market teams.

**Known weakness of the micro-SaaS route:** Veracode (2025) found 45% of AI-generated code fails security tests; CodeRabbit (Dec 2025) found AI co-authored code has 2.74× more security vulnerabilities. Quality is the emerging moat and the thing that separates a $5K/mo toy from a $50K/mo business.

---

## Comparison matrix across formats

| Format | Time to v1 | Pricing range | Defensibility | Distribution | Solo ceiling |
|---|---|---|---|---|---|
| Static Notion hub / PDF library | 2–6 weeks | $49–$299 | **Very low** (AI replicates overnight) | SEO, Twitter, Gumroad | $10K–$50K/mo with hustle; declining |
| Prompt pack / skill bundle on Gumroad | Days | $9–$99 | **Very low** (commoditized) | Gumroad SEO, X | $5K–$20K/mo typical |
| Custom GPT / Claude Project (public) | Days | GPT Store rev share | Low; GPT Store ceiling ~$100–$500/mo | OpenAI discovery | $500/mo typical |
| Paid MCP server | 1–4 weeks | $9–$500/mo subscription | Medium (early mover, data moat possible) | Smithery, MCPize, Apify | $100–$500/mo typical; top ~$5–10K/mo |
| Claude Code plugin / skills repo (paid) | 2–6 weeks | $49–$299 one-time | Medium; stronger if tied to workflow | GitHub, X, Product Hunt | Early; few data points over $5K/mo alone |
| "Course that runs in Claude Code" (Vellotti model) | 4–8 weeks | $500–$3,000 cohort | **High** (format novelty + community) | Creator audience, Maven | $50K–$200K per cohort demonstrated |
| Cohort course + community + AI tool | 6–12 weeks | $500–$3,000 + $99/mo | **High** (community compounds) | Newsletter, podcast | $100K+/mo (Lenny scale) |
| Interactive AI assessment / diagnostic micro-SaaS | 2–8 weeks | $49–$499/mo B2B | Medium-high (data + brand) | SEO, LinkedIn, partnerships | $10K–$100K/mo |
| Productized consulting ("Thinking OS" / memory install) | Days per client | $2K–$20K one-time | **High** (human-delivered, trust) | Referral, speaking | $20K–$80K/mo solo |
| Full vibe-coded micro-SaaS | 3 days – 6 weeks | $9–$99/mo subscription | Low-medium; moat is speed + distribution | Build-in-public on X, SEO | $10K–$300K/mo (Postma ceiling) |

---

## What's commoditized vs what's still working in 2026

**Commoditized (avoid or heavily differentiate):** generic prompt packs on Gumroad; static paywalled Notion hubs of curated info; "Ultimate Guide to AI" ebooks; "another AI wrapper" with no owned distribution; GPT Store listings as a primary revenue play. Any artifact that a competent user can regenerate with Claude + a weekend of deep research is in structural decline. Adobe's 2025 Creators' Toolkit Report: 86% of creators now use generative AI, which is exactly why "generic low-effort products are becoming easier to ignore."

**Clearly working (bet here):**
1. **MCP servers with real billing** via MCPize/Apify — early enough that first-mover matters, especially in specific verticals (compliance, niche data, industry frameworks)
2. **Workshop-format digital products** layered on an owned newsletter — empirically outperform courses and subscriptions in multiple 2025–2026 revenue reports
3. **Claude Code plugins / skills** bundled with a training layer and a community — Casel and Vellotti are both growing on this pattern
4. **B2B custom GPTs / Claude Projects sold as consulting engagements** ($5K–$20K setup + $1K–$5K/mo maintenance), **not** as GPT Store listings
5. **Interactive AI diagnostics** targeting specific enterprise segments (still under-supplied by solo creators; dominated by Gartner/EY/MIT)

**The consensus moat hierarchy** (distilled from Isenberg, Welsh, Karpathy, Levels, chiefmartec, Gartner commentary in early 2026): proprietary data > owned distribution > brand/taste/curation > workflow integration depth > community > outcomes (not information) > speed.

---

## Specific recommendation for Jon

Jon's situation — technically capable, client-tested playbooks, targeting product teams at mid-market and digital agencies — aligns with one specific stack more than any other. **Build the "Vellotti model" for AI-native enablement, not a Notion hub.**

**Concretely, a three-layer product:**

1. **Free layer (lead magnet, 4–6 weeks to build):** an open-source `@jonsuk/ai-native-pm` Claude Code plugin that bundles his core skills — *prompt-library-builder*, *use-case-registry-scaffold*, *context-library-architect*, *n8n-workflow-generator*, *implementation-playbook-template*. Publish to GitHub, claudemarketplaces.com, claudepluginhub.com, and Anthropic's own skills directory. This is the SEO/credibility engine — it's doing-something, not telling-something, which is the exact defensibility the static-Notion creators lack.

2. **Mid layer ($500–$1,500 workshop, not a course):** a 2–3 session **live workshop** called something like *Ship Your AI-Native Stack in 10 Days*, where attendees install his plugin, build their own team's prompt library and use case registry inside Claude Code, and leave with working artifacts. Sell via an owned newsletter and LinkedIn (where his ICP lives, not Substack where Gennaro concentrates). Workshops convert where courses leak — this is the single most robust pattern in 2025–2026 creator data.

3. **High-ticket layer ($15K–$50K per engagement):** a productized consulting offer — *AI-Native Operating System install for Product Teams* — that takes the same playbook and delivers it hands-on. This is Gennaro's "Thinking OS" pattern, scaled to teams instead of individuals, and priced at the B2B custom-GPT benchmark ($5K–$20K setup + monthly retainer). Agencies will pay more than individuals will.

**What Jon should specifically *not* do:** (a) spend three months building a Notion hub that lives at notion.so/jonsuk-ai-playbook-pro — it will be structurally commoditized before launch; (b) try to run a subscription newsletter at Substack scale (Gennaro needed 8+ years to get to 90K and he has a co-founded startup as day job — newsletter subscriptions are a long compounding game); (c) sell a $49 prompt pack on Gumroad (floor is already raced to zero). The **skills-and-MCP surface is where he has a durable edge over the info-product incumbents**, and the **workshop + productized consulting wrapper is where the real revenue sits**.

**Early validation test, costing ~1 week:** publish one opinionated Claude Code plugin on GitHub this month, write a 2-part LinkedIn post series for product leaders, offer 5 free 45-minute "Claude Code audit" calls to his target ICP. If more than 2 of those 5 ask "can you do this for our team" — the high-ticket lane is real. If not, the issue is distribution, not format.

---

## Conclusion

The 2026 landscape has bifurcated: **executable artifacts win, explanatory artifacts lose**. A Notion hub and a 200-page PDF cover the same ground as a Claude Code plugin and an MCP server, but only the latter two survive the "could a user regenerate this with Claude in an afternoon" test. Gennaro Cuofano is a useful template for the *shape* of a funnel — tripwire, book, bundle, subscription, coaching — but his stack is 80% static content that his own AI-native coaching product is quietly making redundant. The creators with durable momentum (Casel, Vellotti, Isenberg, Cole/Bush, Lou, Postma) are all running some version of the same pattern: **ship a free executable thing that proves you have taste, charge for the training and community around installing it, and selectively take high-ticket engagements from the buyers who don't want to learn — they want the outcome.** Jon's edge is that he can skip Gennaro's PDF-heavy middle decade and go directly to the shape that works in 2026 — as long as he resists the pull of the Notion-hub default. The static paywall is not neutral; it's actively ceiling-limiting. The Claude Code plugin, the workshop, and the embedded consulting install are the three products that compound.