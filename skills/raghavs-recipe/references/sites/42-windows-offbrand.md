# 42 · Microsoft Windows (OFF+BRAND showcase) — one kit of parts for a very large brand
https://windows.itsoffbrand.com · written up 2026-12-24 from published articles only. Made by OFF+BRAND for Microsoft.

**Not captured.** The site's robots.txt asks automated visitors to stay out, so it was not opened: no screenshots, no measurements. Sources: [Awwwards](https://www.awwwards.com/sites/microsoft-windows), [OFF+BRAND's case page](https://www.itsoffbrand.com/our-work/microsoft-windows), [Codrops](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/).

## Concept & art direction
- A new Windows website as a design system: a WebGL home page, 10 more pages and reusable parts that Windows, Surface and later products share.
- The look as described on the sister Surface page: a "sky" story, soft gradients, much white space, clean pictures of the devices.

## Typography
- "Lighter type" is all that is published. Typefaces and sizes are not known.

## Colour
- Awwwards shows #044d8a and #0585e7 for this entry. These are its own swatches, not a confirmed palette.

## Layout
- Not known. White space is named as part of the look.

## Components
- The parts range from 3D storytelling to plain content blocks. Named: the hero, a product page reveal and a module to compare products.
- Surface uses the same parts with other picture ratios, corner styles and motion.

## Motion
- The hero is tagged as 3D that reacts to scrolling. GSAP is among the Awwwards tags. No curves or durations are published.

## Tech
- React / Next.js and WebGL, by the studio's own list. The 3D library is not named.

## Mobile
- Not known.

## Corners explored
- Studio case pages for Windows and Surface, the Awwwards entry and one element page, the Codrops studio story, the robots.txt file. The site itself was left alone.

## Steal this (method, not looks)
- Give each part a few dials (picture ratio, corner radius, motion, background) so a sister brand can look different without new parts:
```css
.card { border-radius: var(--card-radius, 16px); }
.card img { aspect-ratio: var(--card-ratio, 4 / 3); object-fit: cover; }
.brand-b { --card-radius: 4px; --card-ratio: 1 / 1; }
```
- One 3D showpiece at the top, quiet and fast parts below it.
- Design the system and the first pages at the same time: real pages show what the parts lack.
- Keep a list of feedback you did not follow, with the reason.

## Watch out
- A shared system for several products needs a yes from many departments. The studio names this as the hardest part, so plan time for it.
- Do not treat the two blues as Microsoft's palette.

## Not verified
- Everything about the live build: fonts, layout, motion, speed, accessibility, phone view.
- When Windows.com went live with it, and how close this copy is to the current site.
