# Logiaweb Skills Vault for Google Antigravity

A combined, Antigravity-ready repository of all **25 skills** curated in the [Logiaweb Skills Library](https://logiaweb.net/hub/library/skills/) (24 open-source GitHub skills + 1 Limora AI community skill reference), complete with one-command installers for Windows/macOS/Linux, an automated upstream sync script, and routing instructions for **Google Antigravity** (App, IDE, and CLI).

---

## Quick Start for Google Antigravity

Antigravity discovers Agent Skills (`SKILL.md` folders) from two locations:

| Scope | Path | Use For |
| :--- | :--- | :--- |
| **Workspace (Project)** | `<project-root>/.agents/skills/<skill-name>/` | Project-specific design/UI/motion skills committed to your repo |
| **Global (All Projects)** | `~/.gemini/config/skills/<skill-name>/` | Everyday skills available across every Antigravity workspace |

### Option 1: One-Command Install (Recommended)

**Windows (PowerShell):**
```powershell
git clone https://github.com/kaelvossofficial-cloud/logiaweb-antigravity-skills.git
cd logiaweb-antigravity-skills
# Install into a specific project's .agents/skills/ folder:
.\install-antigravity.ps1 -Target "C:\path\to\your-project\.agents\skills"
# Or install globally for all Antigravity projects:
.\install-antigravity.ps1 -Global
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/kaelvossofficial-cloud/logiaweb-antigravity-skills.git
cd logiaweb-antigravity-skills
# Install into a specific project's .agents/skills/ folder:
./install-antigravity.sh /path/to/your-project/.agents/skills
# Or install globally:
./install-antigravity.sh --global
```

### Option 2: Install Specific Bundles via `npx skills add`

Because Antigravity enforces a context budget on skill descriptions, installing only the bundle you need for a project keeps discovery sharp:

```bash
# Core Frontend & Anti-AI-Slop Bundle
npx skills add pbakaus/impeccable -a antigravity
npx skills add Leonxlnx/taste-skill -a antigravity
npx skills add anthropics/skills --skill frontend-design -a antigravity
npx skills add heydamir/unslop -a antigravity

# Motion & Interactive Polish Bundle
npx skills add emilkowalski/skills --skill apple-design -a antigravity
npx skills add LottieFiles/motion-design-skill -a antigravity
npx skills add greensock/gsap-skills -a antigravity
npx skills add jakubkrehel/make-interfaces-feel-better -a antigravity

# QA, Stress-Testing & Browser Verification Bundle
npx skills add emilkowalski/skills --skill break-ui -a antigravity
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a antigravity
npm install -g @playwright/cli@latest && playwright-cli install --skills
```

### Option 3: Sync All 24 Full Upstream Skills into This Repo

Run the included Python sync script locally (or trigger the GitHub Actions workflow) to populate `skills/` with all 31 full skill folders (including the 8 individual GSAP sub-skills, references, and helper scripts):

```bash
python3 scripts/sync_skills.py
```

---

## Using These Skills in Antigravity

1. Copy [`AGENTS.md`](./AGENTS.md) into your project root (or paste [`ANTIGRAVITY_INSTRUCTIONS.md`](./ANTIGRAVITY_INSTRUCTIONS.md) into Antigravity's workspace rules).
2. In Antigravity CLI, run `/skills reload` after adding new folders.
3. Trigger skills automatically by describing your task, or invoke any skill explicitly with `/<skill-name>` (for example, `/impeccable`, `/apple-design`, `/break-ui`, `/awwwards`).

---

## Complete Catalog (25 Logiaweb Skills)

### Design Systems & Anti-AI-Slop
| Skill | Folder / Trigger | Upstream Repo | Best Used For |
| :--- | :--- | :--- | :--- |
| **Impeccable** | `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Product UI design language, dashboards, UX critique, `DESIGN.md` |
| **Taste** | `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Art-directed landing pages, typography, layout, anti-generic UI |
| **Frontend Design** | `frontend-design` | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Intentional aesthetic direction before writing frontend code |
| **Awwwards** | `awwwards` | [juliobsz/skills](https://github.com/juliobsz/skills) | Award-caliber portfolios, brand launches, WebGL, browser QA |
| **Oil UI** | `oil-ui` | [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | 3-direction side-by-side HTML exploration & screenshot review |
| **unslop** | `unslop` | [heydamir/unslop](https://github.com/heydamir/unslop) | Turning vibecoded/AI-looking UI into a designed interface |
| **Limora Unslop** | `limora-unslop` | [Logiaweb/limora-unslop](https://github.com/Logiaweb/limora-unslop) | Unslopping apps with custom Limora AI visuals (requires Limora MCP) |
| **Make Interfaces Feel Better** | `make-interfaces-feel-better` | [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | Micro-polish: alignment, shadows, interaction states, transitions |
| **shadcn** | `shadcn` | [shadcn-ui/ui](https://github.com/shadcn-ui/ui/tree/main/skills/shadcn) | Adding, styling, and customizing shadcn/ui components & presets |

### Design-to-Code & Visual Assets
| Skill | Folder / Trigger | Upstream Repo | Best Used For |
| :--- | :--- | :--- | :--- |
| **design-to-code** | `design-to-code` | [Atharvsinh-codez/skills](https://github.com/Atharvsinh-codez/skills) | Turning screenshots, mockups, or live sites into responsive code |
| **Figma Design to Code** | `figma-design-to-code` | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide/tree/main/skills/figma-design-to-code) | Implementing Figma frames accurately via Figma MCP |
| **Icon Design** | `icon-design` | [Jaksenc/icon-design](https://github.com/Jaksenc/icon-design) | Matching Lucide/custom icon families, auditing & fixing SVGs |
| **Kubai Icons** | `kubai-icons` | [kubai087/kubai-icons](https://github.com/kubai087/kubai-icons) | Layered animated, duotone, and linear hover-reactive SVG icons |
| **Hairline Create** | `hairline-create` | [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline/tree/main/skills/hairline-create) | Pointer-reactive isometric line illustrations (single HTML file) |
| **Stageshow** | `stageshow` | [benjitaylor/skills](https://github.com/benjitaylor/skills) | Faux product UI demos, bento grids & animated cursor walkthroughs |

### Motion, Video & Animation
| Skill | Folder / Trigger | Upstream Repo | Best Used For |
| :--- | :--- | :--- | :--- |
| **Apple Design** | `apple-design` | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/apple-design) | Spring physics, gesture velocity, interruptible fluid UI motion |
| **Motion Design Skill** | `motion-design` | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | Timing, easing, choreography across CSS, Framer Motion, GSAP, Lottie |
| **GSAP** | `gsap-core` (+ 7 sub-skills) | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | Timelines, ScrollTrigger, pinning, React integration, performance |
| **Cinetic** | `cinetic-studio` | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | Launch films, product updates, kinetic typography & VFX from code |
| **Remotion** | `remotion-best-practices` | [remotion-dev/skills](https://github.com/remotion-dev/skills) | Programmatic React-to-MP4 motion graphics videos |
| **Scroll animation hero clip** | *(Limora AI Community)* | [Limora AI Skill](https://limora.ai/app/community?skill=v17dwtjxj29jkq2pdq1fpp05698jmzf5) | Scroll-scrubbed continuous hero video clips (run on Limora AI / Vinci) |

### QA, Auditing & Decision Making
| Skill | Folder / Trigger | Upstream Repo | Best Used For |
| :--- | :--- | :--- | :--- |
| **Break UI** | `break-ui` | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/break-ui) | Worst-case data stress testing (long strings, empty states, overflow) |
| **Web Design Guidelines** | `web-design-guidelines` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | Pre-ship accessibility, focus states, forms, reduced-motion audit |
| **Playwright CLI** | `playwright-cli` | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | Automated real-browser clicks, screenshots, and visual verification |
| **Run the Council** | `llm-council` | [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | 5-advisor anonymous peer-review council for tough product/design calls |
