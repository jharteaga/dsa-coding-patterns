---
name: DSA Patterns
description: An interactive study notebook for learning the coding patterns behind data-structure and algorithm problems.
colors:
  page: "#f6f6f4"
  surface: "#ffffff"
  ink: "#18181b"
  ink-2: "#52525b"
  line: "#e4e4e7"
  page-dark: "#111113"
  surface-dark: "#1c1c1f"
  ink-dark: "#f4f4f5"
  ink-2-dark: "#a1a1aa"
  line-dark: "#2e2e33"
  action-indigo: "#4f46e5"
  topic-amber: "#b45309"
  section-teal: "#0f766e"
  section-teal-dark: "#5eead4"
  section-rule: "#14b8a6"
  section-rule-dark: "#2dd4bf"
  edge: "#a1a1aa"
  edge-dark: "#71717a"
  error-rose: "#e11d48"
  success-emerald: "#059669"
  tone-active-bg: "#fde68a"
  tone-compare-bg: "#bae6fd"
  tone-good-bg: "#86efac"
  tone-bad-bg: "#fecaca"
  tone-done-bg: "#d1fae5"
  tone-window-bg: "#e0e7ff"
  tone-alt-bg: "#e9d5ff"
typography:
  display:
    fontFamily: "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1.875rem"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.025em"
  title:
    fontFamily: "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    lineHeight: 1.5
  body:
    fontFamily: "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.625
  reading:
    fontFamily: "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.625
  label:
    fontFamily: "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "0.6875rem"
    fontWeight: 800
    letterSpacing: "0.05em"
  mono:
    fontFamily: "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
    fontSize: "0.8125rem"
    fontWeight: 600
rounded:
  sm: "4px"
  md: "6px"
  lg: "8px"
  xl: "12px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
components:
  button-primary:
    backgroundColor: "{colors.action-indigo}"
    textColor: "#ffffff"
    rounded: "{rounded.lg}"
    padding: "0 20px"
    height: "48px"
  button-nav-active:
    backgroundColor: "{colors.action-indigo}"
    textColor: "#ffffff"
    rounded: "{rounded.md}"
    padding: "4px 10px"
  button-nav:
    backgroundColor: "transparent"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.md}"
    padding: "4px 10px"
  route-badge:
    backgroundColor: "{colors.action-indigo}"
    textColor: "#ffffff"
    rounded: "{rounded.full}"
    size: "20px"
  route-list:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "16px"
  chip:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.full}"
    padding: "2px 8px"
  input-search:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "8px 44px 8px 12px"
---

# Design System: DSA Patterns

## Overview

**Creative North Star: "The Study Notebook"**

A calm, paper-like workspace where colour is reserved for meaning. Surfaces are quiet neutral zinc on a warm off-white page; hues appear only when they carry a job: indigo for what you can act on or follow, amber for topic groups, teal for sections within a page, and a fixed set of tones inside the visualizers. The goal is a friendly study companion that gets out of the way of the algorithm being explained.

The system is dense but unhurried: compact controls, generous reading widths, and short bursts of colour. It follows Tailwind's default restraint and adds friendliness through rounded corners, soft state transitions and clear affordances rather than decoration. Dark mode is a full peer, not an afterthought.

The product guides rather than only lists: a four-step **first route** runs through the home page, the sidebar badges and the pattern pages, and ends at the quiz. That route is the one place the interface expresses sequence, and it does so in indigo.

**Key Characteristics:**
- One hue, one job: colour is semantic, never ornamental.
- Flat surfaces separated by 1px hairlines; depth is rare and state-driven.
- System font stack with a monospace voice for anything that is code or data.
- Both themes share the same variable names; components never hard-code a theme.
- A single obvious next action on each screen: the start / continue button, or the route's next step.

## Colors

A neutral zinc base with three role hues and an eight-tone visualizer vocabulary.

### Primary
- **Action Indigo** (#4f46e5, indigo-600 as fill; indigo-400 on dark): the active nav item, selected segment buttons, the primary start/continue button, route numbers and badges, the "DSA" wordmark, primary links, hover borders on cards and pointer labels in visualizers. If it is indigo, you can click it or follow it.

### Secondary
- **Topic Amber** (#b45309, amber-700 on light, amber-400 on dark, with an amber-500 square marker): pattern-group headings in the sidebar and in the catalogue.
- **Section Teal** (#0f766e light, #5eead4 dark, with a 4px #14b8a6 light / #2dd4bf dark left rule): section headings inside a pattern page. Deliberately distinct from topics (amber) and actions (indigo).

### Neutral
- **Page** (#f6f6f4 light, #111113 dark): the app background.
- **Surface** (#ffffff light, #1c1c1f dark): cards, header, inputs, code panels, the route list.
- **Ink** (#18181b light, #f4f4f5 dark): primary text.
- **Ink Secondary** (#52525b light, #a1a1aa dark): captions, taglines, placeholders, inactive nav.
- **Line** (#e4e4e7 light, #2e2e33 dark): every border and divider.
- **Edge** (#a1a1aa light, #71717a dark): connector lines in drawn graphs and trees.

### Feedback
- **Rose** (rose-600/700 light, rose-300 dark, with 15% tinted fills) for errors and failing tests; **Emerald** (emerald-600/700, emerald-300 dark) for passing tests and success.

### Visualizer Tones
Fixed meanings used everywhere an algorithm is drawn: **active** (amber), **compare** (sky), **good** (green), **bad** (red), **done** (mint), **window** (indigo), **alt** (violet), **muted** (transparent, faded). Each tone sets background, border and text together via `--tb`, `--td`, `--tf` and has a dedicated dark variant. A categorical chart series `--s1` to `--s8` is defined for graphs. The home-page demo reuses these tones unchanged.

### Named Rules
**The One Hue, One Job Rule.** Indigo means action or sequence, amber means topic, teal means section, and visualizer tones keep one meaning across the whole app. Never reuse a hue for a second purpose.
**The Variable Surfaces Rule.** Backgrounds, text and borders come from `--surface`, `--page`, `--ink`, `--ink-2`, `--line`, so both themes work without per-component overrides.

## Typography

**Display / Body Font:** the system UI stack (`ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif`)
**Mono Font:** `ui-monospace, 'SF Mono', Menlo, Consolas, monospace` for code, array cells, SVG values, pointer labels and route numbers.

**Character:** Native and familiar, with weight (700 to 800) doing the hierarchy work instead of size or a second typeface. Mono signals "this is data".

### Hierarchy
- **Display** (800, 1.875rem, tight tracking -0.025em): page titles (`h1`).
- **Title** (700, 1rem): card titles, route item titles and problem names.
- **Body** (400, 0.875rem to 1rem, relaxed leading): prose and taglines. The home intro is held to about 60ch.
- **Reading** (400, 15px): the "Mental model" paragraphs on pattern pages, a deliberate step above body for long-form reading.
- **Label** (800, 11px, 0.05em tracking, uppercase): group headings in amber.
- **Micro** (10px to 13px): sidebar links, card footers, hint lines, SVG notes.
- **Mono** (600, 13px): visualizer values, code and route numbers.

### Named Rules
**The Weight, Not Size Rule.** Hierarchy comes from weight and colour; the scale stays small and tight.

## Layout

A sticky 64px header over a centred container (max 1500px, 16px side padding). From `lg` up a 240px sticky sidebar of pattern groups sits beside a fluid main column (`py-6`, bottom padding 96px); below `lg` the header collapses to a 48px hamburger and the sidebar is hidden.

**Home.** The reading order is title, one short intro, the primary start button, search, then the first route and the demo card. On `lg` and wider the sidebar is the only full catalogue, so the home page shows just the Start view. Below `lg` two segmented tabs, "Start here" and "All patterns", let the learner reach a 1 / 2 / 3-column card catalogue. Searching replaces both views with matching cards at every size.

**Sidebar order.** Groups run from easiest to hardest (Arrays, Strings, Search, Sorting, Matrix, Stacks, Queues, Linked lists, Trees, Heaps, Graphs, Data structure design, Other). The four first-route patterns carry numbered badges in place; the route is not contiguous, so the badges carry its order.

Spacing follows Tailwind's 4px steps (gaps of 4, 8, 12, 16, 24). Touch targets on mobile are 44 to 48px.

## Elevation & Depth

Flat by default. Surfaces separate with 1px `--line` borders, and the header adds a translucent `bg-(--surface)/95` plus backdrop blur when sticky. Cards gain a single `shadow-sm` on hover only; tone changes in the visualizers animate over 250ms. Transitions respect `prefers-reduced-motion`.

### Named Rules
**The Flat-Until-Touched Rule.** Shadows appear only as a response to hover or overlay state, never at rest.

## Shapes

Softly rounded: 6px for nav and segment buttons, 8px for inputs, the primary button and button groups, 12px for cards and the route list, full pills for chips, tags and route badges, 4px for inline code and small markers. Borders are 1px hairlines; visualizer boxes use a 1.5px border to read as drawn objects. Section headings use a 4px left rule as their only signature shape.

## Components

### Buttons and Segmented Controls
- **Primary button:** indigo-600 fill, white 16px bold text, 8px radius, 48px high. One per screen: "Start with …" / "Continue with …", or the quiz link when the route is done.
- **Segments and nav links:** 6px radius inside a 8px-radius bordered group with 2px padding. Active: indigo-600 fill, white text, bold. Inactive: transparent, `--ink-2` text, `--page` fill on hover. Mobile versions grow to 44 to 48px.

### Cards
- **Corner Style:** 12px. **Background:** `--surface`. **Border:** 1px `--line`.
- **Hover:** border turns indigo-500 with a small `shadow-sm`. Padding 16px.
- **Content:** an `h3` title, a tagline, and a quiet footer line with problem and animation counts, pinned to the bottom so card heights align. When a search matches problem titles, a "Matches:" line names them.

### Route List and Badges
- **Route list:** a single bordered 12px-radius container of rows divided by hairlines, each row a link with a mono indigo number, a bold title and a tagline. A visited step shows a drawn check in place of its number.
- **Route badge:** a 20px indigo circle with a mono numeral, shown in the sidebar and as "First route · step N of 4" above a pattern title. Under the active sidebar link it turns white-tinted. A legend at the top of the sidebar explains it.

### Pattern Page Navigation
- Route patterns end with captioned "Previous in the route" and "Next in the route" links; the last step ends with the quiz. Other patterns use captioned "Previous pattern" and "Next pattern" links in catalogue order.

### Visited Marks
- A drawn check (not a glyph), indigo on route items and grey elsewhere. Marks mean "opened", not "finished", and are stored locally with a "Clear visited marks" control.

### Inputs
- **Search:** 8px radius, 1px `--line` border, `--surface` fill, 16px text on mobile and 14px from `sm`, `--ink-2` placeholder. Focus draws an indigo outline. A 44px clear button appears once there is text, and Escape also clears. A hint line below turns into the live result count while typing.

### Chips
- Pill shaped, `--page` fill, `--ink-2` text, 11px. Used for problem lists inside pattern pages.

### Navigation
- **Top bar:** wordmark with indigo "DSA" (order swaps in Spanish), pill-like links, active state indigo fill.
- **Sidebar:** amber group labels with a square marker, links in a left-ruled list, active link indigo fill.
- **Mobile:** a 48px square hamburger toggles `aria-expanded`, closes on route change, Escape and outside tap.

### Visualizer Boxes (signature)
- `.box` and `.svg-box` pick up `--tb`/`--td`/`--tf` from a `tone-*` class, so state is communicated by colour and animates smoothly. Edges use Edge, pointers indigo-600 (indigo-300 dark), notes `--ink-2`.

### Home Demo Card
- A preview of the step-by-step animations: the real brute-force and two-pointer traces of one problem, side by side on the same input, in two bordered cards with a kind badge, the drawn array, a caption and a step counter. It autoplays with a Pause control and Step button, and starts paused under reduced motion. Moving visuals are hidden from assistive tech; a text line states the step counts.

## Do's and Don'ts

### Do:
- **Do** take surfaces, text and borders from the CSS variables so both themes work automatically.
- **Do** keep each hue to its one job (indigo = action or sequence, amber = topic, teal = section).
- **Do** reuse the `tone-*` classes for any new visualizer state instead of adding colours.
- **Do** give each screen one obvious next action, in indigo.
- **Do** keep touch targets at 44px or larger on mobile.
- **Do** use weight and colour for hierarchy before adding larger sizes.
- **Do** honour `prefers-reduced-motion` for anything that moves.

### Don't:
- **Don't** add decorative gradients, glows or resting shadows.
- **Don't** introduce a second typeface; mono is reserved for code, data and numerals.
- **Don't** reuse indigo, amber or teal for unrelated meaning.
- **Don't** hard-code light-only colours in components; add a `.dark` variant when a literal is unavoidable.
- **Don't** duplicate the catalogue on screens where the sidebar already shows it.
- **Don't** use glyph characters as icons; draw them (see the check mark).
