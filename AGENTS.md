# AGENTS.md — Antigravity Skills Routing Guide

This workspace uses the **Logiaweb Skills Vault** located in `.agents/skills/` (or global `~/.gemini/config/skills/`).

## Skill Selection Rules

1. **Read `SKILL.md` before coding:** Whenever a task matches a skill below, open and follow its `SKILL.md` instructions before editing UI or animation code.
2. **Pick one primary design skill per task** to avoid conflicting design systems:
   - `impeccable` — product UI, dashboards, forms, UX audits, `DESIGN.md`
   - `design-taste-frontend` — art-directed landing pages and marketing sites
   - `awwwards` — immersive portfolios, agency/brand launches, WebGL showcases
   - `oil-ui` — 3-direction side-by-side HTML design exploration
   - `unslop` — cleaning up generic/vibecoded UI in code (`limora-unslop` only if Limora MCP is active)
   - `make-interfaces-feel-better` — final micro-polish (alignment, shadows, states)
   - `frontend-design` — lightweight aesthetic direction for greenfield UI
3. **Component & Reference Skills:**
   - `shadcn` — required when adding, theming, or debugging shadcn/ui components
   - `design-to-code` — converting screenshots, mockups, or live sites into responsive code
   - `figma-design-to-code` — mandatory before calling Figma MCP tools
   - `icon-design` / `kubai-icons` / `hairline-create` / `stageshow` — icons, isometric line figures, and faux product UI demos
4. **Motion & Video Skills:**
   - `apple-design` — spring physics, gesture velocity, interruptible transitions
   - `motion-design` — timing, easing, choreography across CSS, Framer Motion, Lottie, GSAP
   - `gsap-core` (and `gsap-scrolltrigger`, `gsap-timeline`, `gsap-react`, `gsap-performance`) — GSAP animations
   - `cinetic-studio` / `remotion-best-practices` — launch films and React-to-MP4 videos
5. **Pre-Ship QA & Decisions:**
   - Run `break-ui` (edge-case data), `web-design-guidelines` (accessibility/reduced-motion), and `playwright-cli` (real browser check) before shipping.
   - Use `llm-council` for high-stakes product or architecture decisions.
