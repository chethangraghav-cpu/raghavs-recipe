# 21 · PrimeAsia — leather tannery, B2B
https://www.primeasialeather.com/ · captured 2026-12-22 · calm corporate site with one playful mark. Built by Tux (footer "Credits" → tux.co, site 31).

## Concept & art direction
The logo's two dots over the two i's are the whole identity: they drop in as the loader, form the menu button, pop out
around button labels on hover, mark cards and sit in the footer as a watermark. Everything else is quiet: bone,
navy, one amber, large light type, real factory photography.

## Typography
| Use | Font | Desktop → mobile (size/line) |
|---|---|---|
| Hero headline | Lausanne 300 | 137px/1 → 65 |
| Marquee CTA "Ready to get started?" | Lausanne 300 | 152px/1 |
| Section titles | Lausanne 300 | 69–74px/1 → 40–50 |
| Statements | Lausanne 300 | 32px/1.08 → 25 |
| Card titles | Lausanne 300 | 24px/1.25, -0.01em |
| UI, body, buttons | Inter variable 450–475 | 13 / 16 / 20px, -0.01em |

Lausanne is commercial (Weltanschauung). Free stand-in: Switzer Light or Inter Tight 300.
Type is fluid against a design artboard, by width **and** height, with a pixel floor:
`font-size: max(16px, min(100 * 16/var(--desktop-width) * 1vw, 100 * 16/var(--desktop-height) * 1svh))`.

## Colour
Navy `#1B2550` · bone `#F1EFEB` / `#EAE8E4` · white pills · amber `#FFAC3A` (one CTA block, active close, apply button).

## Layout
12 columns, 10px gutters and 10px page inset everywhere; radii 5 / 10 / 16px; pills 100px; round icon buttons 50px.

## Components
- **Header**: round search button left, wordmark centre, "Menu" + two-dot circle right.
- **Hero**: full-bleed video through a WebGL distortion layer, headline top left, two photo tiles bottom right, then a
  bone "shelf" (tagline · scroll dot · pill) overlapping the video.
- **Menu**: white panel inset from the right; hovering a parent puts a grey pill behind it and opens a second panel of
  photo tiles to the left. Contact is a big photo card at the bottom. A "pa" badge floats over the dimmed page.
- **Search**: drawer from the left, placeholder that rotates through leather types, latest-collection cards.
- **Collection block**: swatches scroll on the left, text stays on the right with a sideways marquee title.
- **Scroll-read paragraph** over a photo: words go from faint to solid.
- **Brand wall**: photos of different sizes on an irregular grid, caption under each.
- **Catalogue**: filter accordion + checkboxes, amber Apply / white Clear, tag chips and colour dots on each card,
  pagination with an oversized "Next".
- **Product page**: swatch render, colour name, square colour chips with thumbnails, hairline spec table.
- **Floating pager pill** "← Life-Shield →" at the bottom of long pages.
- **Locations**: address cards beside a plain grey map with navy pins.
- Footer: navy, grey column heads, bone newsletter card.

## Motion
| What | How |
|---|---|
| Intro | two navy dots move into place, become the logo's dots, video unfolds with a warped edge |
| Button hover | dots appear either side of the label, `.75s cubic-bezier(.17,1.38,.35,.96)` |
| Photo tiles hover | tile widens 278→322px, `flex .65s cubic-bezier(.4,.15,0,1)`, overlay `.5s` |
| Marquees | CSS `35–40s linear infinite` |
| Scroll cue | dot drops and stretches (`scaleY(3)`), 2s loop |
| Cards | `clip-path` reveals with round corners; values measured: `inset(48px round 16px)` and `inset(0px round 12px)` |
| Easing | CSS variables copying GSAP curves, e.g. power3 out `cubic-bezier(.165,.84,.44,1)`; GSAP `power4.inOut` |

## Tech
Nuxt (Vue), Three.js r171 with custom shaders and an FBX leather model, GSAP 3.12 (ScrollTrigger, ScrollSmoother,
SplitText), Matter.js, Lottie, Swiper, Vimeo HLS. 236 requests, 77 MB, mostly video.

## Mobile
Menu drops from the top with a grab handle; sub-menus rise as a bottom sheet. Products and news become swipers with a
progress line.

## Corners explored
Home end to end, menu + Company sub-panel, search drawer, catalogue + card hover, product page, Fall-Winter collection,
Emboss & Perforation, Why PrimeAsia, Life-Shield, a news article, contact/locations, 404, mobile + both sheets.

## Steal this
1. Pull one tiny detail out of the logo and reuse it as loader, icon, hover and bullet.
2. Fluid type from an artboard using `min(vw, svh)`: nothing overflows on short laptop screens.
3. A sheet ("shelf") that overlaps the hero and carries tagline + action.
4. Name the GSAP curves as CSS variables so CSS and JS motion match.

## Watch out
Very heavy video (77 MB) and a long intro before the headline settles.

## Not verified
No filter was applied, nothing subscribed or sent; the search field did not take typed text; the 404 stayed blank.
