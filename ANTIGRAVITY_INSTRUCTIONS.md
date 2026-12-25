# Antigravity Instructions: Using the Logiaweb Skills Vault

Copy the **System / Workspace Rules Block** below into your project's `AGENTS.md` or Antigravity Workspace Rules so Antigravity routes tasks to the right skill automatically and avoids overlapping-skill conflicts.

---

## Setup Checklist for Google Antigravity

1. **Install skills into `.agents/skills/` (workspace) or `~/.gemini/config/skills/` (global):**
   - Run `./install-antigravity.ps1` (Windows) or `./install-antigravity.sh` (macOS/Linux), OR install only the subset you need with `npx skills add <owner/repo> -a antigravity`.
2. **Keep the active skill count focused:**
   - Antigravity reads every installed skill's `name` + `description` at session start within a description budget. Keep 5–10 core skills globally in `~/.gemini/config/skills/` and put specialized skills (like `remotion-best-practices`, `cinetic-studio`, or `figma-design-to-code`) in project-local `.agents/skills/`.
3. **Reload & verify:**
   - In Antigravity CLI, run `/skills reload`.
   - In Antigravity App/IDE, type `/` in the prompt box to confirm your skills appear as slash commands.

---

## Copy-Paste Rules Block for Antigravity (`AGENTS.md`)

```markdown
## Agent Skills Routing Protocol

You have access to the Logiaweb design, motion, frontend, and QA skills installed in `.agents/skills/` (and `~/.gemini/config/skills/`). Always load the single most relevant skill's `SKILL.md` before writing UI, animation, or verification code.

### 1. Choosing the Right Design Skill (Avoid Overlap)
- **New product UI, dashboards, settings, forms, or `DESIGN.md`:** Use `impeccable`.
- **Landing pages, marketing sites, or art-directed portfolios:** Use `design-taste-frontend` (fast art direction) or `awwwards` (full award-caliber showcase with WebGL and browser QA).
- **Comparing 3 visual directions side-by-side before building:** Use `oil-ui`.
- **Fixing an existing AI-looking / vibecoded screen:** Use `unslop` (pure code/layout/design fix) or `limora-unslop` (only when Limora MCP is connected and custom generated visuals are requested).
- **Final micro-polish on spacing, shadows, states, and feel:** Use `make-interfaces-feel-better`.
- **Building with shadcn/ui components or presets:** Always load `shadcn` first.
- **Rebuilding from a screenshot, mockup, or live URL:** Use `design-to-code`.
- **Rebuilding from a Figma file via Figma MCP:** Always load `figma-design-to-code` BEFORE calling Figma MCP tools.

### 2. Choosing the Right Motion & Visual Asset Skill
- **Interactive UI physics, springs, gestures, and Apple-like feel:** Use `apple-design`.
- **Planning easing, timing, and choreography across CSS/Framer/Lottie:** Use `motion-design`.
- **ScrollTrigger, pinning, timelines, or GSAP in React/vanilla JS:** Use `gsap-core` (plus `gsap-scrolltrigger`, `gsap-timeline`, `gsap-react` as needed).
- **Icons and SVGs:** Use `icon-design` (matching Lucide / auditing SVGs) or `kubai-icons` (layered animated / duotone / linear hover icons).
- **Pointer-reactive isometric line art:** Use `hairline-create`.
- **Faux product UI demos, bento cards, and cursor walkthroughs:** Use `stageshow`.
- **Launch films & programmatic videos:** Use `cinetic-studio` (full launch film direction) or `remotion-best-practices` (React-to-MP4 video engineering).

### 3. Mandatory Pre-Ship Verification Stack
Before declaring any frontend build complete, run:
1. `break-ui` — stress-test with worst-case data (long names, empty states, overflow, extreme numbers).
2. `web-design-guidelines` — audit accessibility, keyboard focus states, forms, and `prefers-reduced-motion`.
3. `playwright-cli` — open the running app in a real browser, test interactions, and inspect screenshots.

### 4. High-Stakes Tradeoff Decisions
- When stuck between competing architecture, product, or design directions, invoke `llm-council` to run a 5-advisor peer-reviewed verdict before implementing.
```

---

## Recommended Skill Combos (Prompt Recipes)

- **Build a SaaS dashboard from scratch:**
  `Use /impeccable and /shadcn to design and build the analytics dashboard, then audit it with /break-ui and /web-design-guidelines.`
- **Fix a generic AI landing page:**
  `Run /unslop on src/app/page.tsx, apply /apple-design motion to the interactive cards, and verify desktop + mobile screenshots with /playwright-cli.`
- **Clone a Figma or screenshot accurately:**
  `Use /design-to-code to recreate this screenshot in Next.js + Tailwind, then run /make-interfaces-feel-better for final spacing and state polish.`
- **Build an award-level launch page with scroll animations:**
  `Use /awwwards and /gsap-scrolltrigger to build the product launch page, and generate a faux product demo section with /stageshow.`
