# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Developers preparing for coding interviews. They are studying alone, often in short sessions, and want to recognise which pattern a new problem is a disguise of instead of memorising individual solutions. They work in Python, TypeScript or C#.

## Product Purpose

DSA Patterns teaches the patterns behind data-structure and algorithm problems (two pointers, sliding window, hash maps, etc.). Each problem follows the same path: recognise it, brute force, the insight, the optimal solution with time and space complexity. Success is a learner who can derive the solution to an unfamiliar problem by spotting the pattern.

## Positioning

Pattern-first teaching with live evidence: step-by-step animations show the data changing as the algorithm runs, every solution is run against real test cases, and in-browser timings show brute force and optimal diverging as input grows. Code is shown in Python (the default), TypeScript and C#.

## Capabilities and Constraints

- Static site, no backend, hosted on GitHub Pages at https://jharteaga.github.io/dsa-coding-patterns/ with hash routing.
- Free, no sign-up, no accounts.
- Light and dark mode with a toggle whose label reflects the current theme; both must stay supported.
- Responsive, with an accessible mobile hamburger menu.
- Stack: React, react-router-dom, Tailwind CSS v4, Vite, shiki for code highlighting. Analytics via GoatCounter.

## Evidence on Hand

Real content only: the problems, solutions, test cases and timings in `src/`. Preview image at `docs/preview.png`. No testimonials, user counts or benchmarks against other sites exist; do not fabricate them.

## Product Principles

1. Patterns over problems: every screen should help the learner recognise, not memorise.
2. Show, don't assert: animations, test results and timings are the proof.
3. Same path every time: the recognise, brute force, insight, optimal structure stays predictable.
4. Free and frictionless: no sign-up, no gating.
5. Language-neutral: Python, TS and C# are equal citizens.

## Accessibility & Inclusion

Target an accessibility standard (WCAG AA proposed, not yet confirmed): keyboard navigation, sufficient contrast in both themes, and reduced-motion support for the animations.
