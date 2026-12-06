---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Made with Static Site Generator | Tunnelward"
description: "The Tunnelward website is a static site built with ssg 0.0.77, the Rust static site generator, and served by Cloudflare Workers."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "made-with-ssg"
breadcrumb: true
permalink: "https://tunnelward.com/made-with-ssg/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Colophon"
headline: "Made with SSG"
lead: "This site is a static build: Markdown in, plain HTML and CSS out."
---

This website is generated with
[ssg](https://static-site-generator.com/), the Rust static site generator,
pinned to version 0.0.77. CI checks that the pin is the latest ssg release and
that the committed site was built with it.

- **Content** is Markdown in `_posts/`.
- **Structure** lives in Handlebars-style templates in `_layouts/`.
- **Styles** are built into a single minified stylesheet.
- **Scripts** are self-hosted. The site's own are two small files: one
  applies your theme before the page paints, the other runs the navigation
  menu and the theme toggle. The generator adds the site search, and
  Cloudflare adds its bot check (see [privacy](/privacy/)). There is no
  client-side framework and no tracking.

The built site is committed to the repository and served as static files by
Cloudflare Workers. A path with no matching file gets the 404
page and a 404 status. Every image comes from cloudcdn.pro.
