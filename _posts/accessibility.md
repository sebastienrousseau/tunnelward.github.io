---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Accessibility statement for tunnelward.com | Tunnelward"
description: "How the Tunnelward website is built and checked for accessibility, which automated checks run on every push, and how to report a problem."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "accessibility"
breadcrumb: true
permalink: "https://tunnelward.com/accessibility/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Accessibility"
headline: "Accessibility"
lead: "How this site is built and checked for accessibility."
---

This statement covers the tunnelward.com website, not the Tunnelward
software.

## How the site is built

- Every page starts with a visible "Skip to main content" link.
- The navigation menu is a disclosure button that reports its state, and
  Escape closes it and returns focus to the button.
- The theme toggle reports its state with `aria-pressed`. Until you choose a
  theme, the site follows your system's light or dark setting.
- The search button is moved next to the theme toggle in the keyboard order,
  and announces its real shortcut (Cmd+K or Ctrl+K) with `aria-keyshortcuts`.
- Controls that depend on JavaScript stay usable when scripting is
  unavailable.

## How it is checked

The site's CI runs these checks on every push and pull request:

- **`html-validate`** with its recommended rule set, over every built page.
- **A colour-contrast audit** (`audit/contrast.py`) of the site's colour
  tokens in light and dark themes: body text and links at 7:1 or more,
  headings at 4.5:1, focus rings at 3:1.
- **A structure check** that each page has exactly one `<h1>`, a canonical
  link, a Content-Security-Policy and a skip link, and no inline style
  attributes.
- **axe-core** over every built page in a headless browser, failing on any
  violation. Results axe marks as needing review are reported but do not fail
  the build.
- **Lighthouse**, requiring an accessibility score of 100 on a set of key
  pages.

Automated checks cannot find every problem. Results that need a person's
judgement, such as text over the photographic banner, are outside what these
checks prove.

## Found a problem?

If any part of this site is hard to use, please let the maintainer know. The
[Contact](/contact/) page lists the ways to reach the project.
