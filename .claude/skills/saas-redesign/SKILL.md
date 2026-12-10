---
name: saas-redesign
description: Redesign a Vue 3 app's UI into a modern SaaS-style interface with a fixed vertical navigation sidebar on the left (replacing a top nav bar), a single design-token system for spacing, color, radius and type, and a polished, consistent look across every view. Use this whenever the user asks to modernize, restyle, polish or "make professional" a Vue app's UI, move navigation to a sidebar or left rail, fix inconsistent spacing or padding, or make the app look like a SaaS dashboard (Linear, Stripe or Vercel style), even if they don't say "redesign".
---

# SaaS redesign for Vue 3

Turn an existing Vue 3 app into a clean SaaS dashboard shell. The app should keep working exactly as before; only layout and styling change.

The value of this skill is **consistency**. One token set and one shell pattern get applied everywhere, rather than each view being restyled by eye. Every spacing, color and radius value should come from a token. That is what makes the result look designed rather than patched.

## Workflow

### 1. Audit (read only)

Before changing anything, find:
- **Shell**: the root component, usually `App.vue`. Note where the top nav lives, what it contains (links, logo, language switcher, profile menu, search) and how the active link is styled.
- **Routes**: the router config (`main.js` or `router/index.js`). Each route becomes a sidebar item.
- **Global styles**: where they live (`App.vue` `<style>` without `scoped`, `style.css`, `main.css`). Also list existing CSS variables and hard-coded colors and spacing values (`grep -E "#[0-9a-fA-F]{3,6}|[0-9]+px"`).
- **Shared classes** used across views (`.card`, `.stat-card`, `.page-header`, table styles). Restyling these once restyles every view.
- **Project rules**: read `CLAUDE.md` files. If they require delegating `.vue` edits to a subagent (for example `vue-expert`), or set design constraints such as a palette or "no emojis", follow them. Those rules win over this skill.

### 2. Plan (show the user, keep it short)

Give a 5 to 10 line plan: which files change, which top-nav elements move where, and anything you won't touch. Then continue, unless the user asked to review first.

### 3. Implement

1. **Tokens**: add the token block from `references/tokens.css` to the global stylesheet, in `:root`. If the project already defines brand colors or a palette in CLAUDE.md, map them onto the token names instead of replacing them.
2. **Shell**: replace the top nav with the sidebar layout from `references/sidebar-shell.md`:
   - Fixed left sidebar, 240px wide.
   - Brand at the top, nav items generated from the existing links, and utility controls (language switcher, profile) at the bottom.
   - A slim top bar inside the content area holds the page title and actions.
   - Keep every existing link, its i18n label and its route path. Keep every control that was in the top nav, moved rather than dropped.
3. **Shared classes**: rewrite `.card`, `.stat-card`, `.page-header`, tables, buttons and inputs to use the tokens. This brings consistency to every view at once.
4. **Views**: replace remaining hard-coded spacing and colors in views with tokens, where they conflict with the system. Don't rewrite view logic or templates beyond what styling needs.
5. **Delete** the old top-nav CSS. Don't leave dead selectors behind.

### 4. Verify

- The production build passes (`npx vite build` or the project's build script).
- Every route is still reachable from the sidebar, and the active item is highlighted on each one.
- Below 1024px, the sidebar collapses to an off-canvas drawer opened by a menu button. It closes on navigation, on Escape and on a backdrop click.
- Keyboard: Tab reaches every nav item, and focus rings are visible. The nav is a `<nav aria-label>`, the active link has `aria-current="page"` (vue-router's `router-link` adds this automatically), and the menu button has `aria-expanded`.
- Text contrast is at least 4.5:1. The token colors meet this; re-check any brand colors you mapped in.
- If a browser tool (for example Playwright MCP) is available, screenshot at 1440px and 390px wide and look at the result. Otherwise, say that the visual check is still to be done.

## Design rules

These are the reasons behind the tokens. Apply them to anything the tokens don't cover.

- **4px spacing scale only** (`--space-1` to `--space-8`). Use the same gap inside cards, between cards, and between sections. Inconsistent gaps are the main thing that makes a UI look amateur.
- **One accent color** for active states, primary buttons and links. Everything else is neutral slate. Status colors (green, amber, red, blue) appear only on status badges and values.
- **Quiet surfaces**: white cards on a `--color-bg` canvas, a 1px `--color-border`, and at most `--shadow-sm`. Use no gradients and no heavy shadows.
- **Type hierarchy from size and weight, not color**: one page title (`--text-xl`, 600), section titles (`--text-md`, 600) and 14px body text. Tabular numbers (`font-variant-numeric: tabular-nums`) in tables and stats.
- **Content width**: the main area fills the space next to the sidebar, up to a 1400px max-width, with `--space-6` padding.
- **Motion**: 150ms ease on hover and active states only. Respect `prefers-reduced-motion`.
- No emojis or decorative icons, unless the app already uses an icon set. In that case, reuse it for the nav items.
