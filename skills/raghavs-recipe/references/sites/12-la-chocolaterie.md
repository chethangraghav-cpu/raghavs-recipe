# 12 · La Chocolaterie — chocolate shop, Réunion Island
https://lachocolaterie.re/ (→ /en) · captured 2026-12-22 · 3D product story + cartoon mascot + tiny game.

## Concept & art direction
Vintage packaging and 1930s "rubber hose" cartoon (a walking chocolate bar, one-line drawings) around
photo-real 3D chocolates. Everything melts, drips, waves or bounces. Tagline: "Smile, you're going to melt".

## Typography
| Face | Use | Desktop → mobile | Notes |
|---|---|---|---|
| Fabiola Capitals (The Type Founders, commercial) | all headlines, menu, UPPER | 190px → 100px (marquee); 150/115/110px h1; 75px → 57px h2; 55px; 45px → 47px | leading .8–.85. Free: Big Shoulders Display, Antonio |
| Instrument Sans (OFL, variable 400–700) | everything else | 19 / 17 / 16 / 15 / 13px, weight 500 | leading 1.1–1.35 |

Curved headlines (text on a path) for "Finest chocolates in the world" and "You're going to melt".
Sizing trick: `font-size: calc(1 / var(--max-vw) * 100vw)` with `--max-vw: 1440` (as on Cossette), capped by
`--r: min(1rem, 1px)`.

## Colour
Green `#20401E` · cream `#EFEDDA` / `#F3EFE3` · cocoa `#3A161A` and a darker brown · coral `#FF4A21` (buttons,
hover) · pink accent on corporate page.

## Layout
30px gutters; a small floating pill header; big rounded cards (10–35px, pills 999px); wavy or dripping
section edges.

## Components
- **Header pill**: menu · language · wordmark · account · cart.
- **Menu**: a brown wave drops from the top; five giant links; minor links follow the curve of the wave.
- **Hero**: 3D gift box with floating chocolates and soft window shadows; scroll opens the box; card invites
  you to click chocolates to swap them.
- Product cards with chocolate-drip tops · brand logo marquee · illustrated panorama.
- **Product page**: photo + floating configurator (flavour tiles "pick up to 3", sugar-free, size select,
  stepper, add to cart, minimum-order accordion).
- Cart drawer with a **"€ to reach the minimum order" bar** · sign-in drawer.
- Tilted step cards "01 Choose / 02 Personalise", two-column checklist panel, mascot peeking over edges.
- FAQ groups, loyalty page, QR-code gift page, contact form, newsletter (email + phone).
- **Game under the footer**: arrow keys, catch dippable treats, dodge onion and broccoli; score, timer, sound
  toggle, "play again" over flowing chocolate.
- 404: "Oups, cette page a fondu" (this page melted).

## Motion
- Intro: huge wordmark, mascot walks in, cut to the hero.
- Squash-and-stretch buttons: `scale:1.04 .96; translate:0 -1px; transition:scale .32s cubic-bezier(.34,1.8,.64,1)`.
- Dialogs: `scale(.86)→1` + fade, 320ms `cubic-bezier(.33,1,.68,1)` (Web Animations API).
- Marquees 40s and 64s linear; colour changes .5s; Lenis 1.3.26; View Transitions.

## Tech
Light custom WebGL (own shaders with LUT grading, AO, bloom), glTF models of 90–550 KB, one environment map.
No big 3D library detected. 117 requests, **2.5 MB** — small for a 3D site.

## Mobile
Same 3D box; pill header; info card docks at the bottom.

## Corners explored
Intro, home, wave menu, Order (products), Coffret product, Corporate offers, Shops, Our story, FAQ, Loyalty,
QR page, Contact, cart, sign-in drawer, game, 404, mobile.

## Steal this
1. A mascot that reappears peeking over sections.
2. Wave menu with links on a curve.
3. Small, baked-looking 3D models instead of a heavy scene.
4. Squash-and-stretch on buttons.
5. A short game as the last thing on the page.

## Watch out
White on the coral buttons reaches a contrast of only 3.4: fine for big capitals, weak for small labels. The intro delays
the first look at the shop.

## Not verified
My clicks on chocolates showed no visible swap; quote dialog not opened; no forms sent; sound not heard.
