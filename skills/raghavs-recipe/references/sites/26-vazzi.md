# 26 · Vazzi — water-based lubricant brand and shop, Montréal
https://vazzi.fun/ · captured 2026-12-22
An intimate-care product presented like a pool party. Site credits: project Koki-Kiko, design Louis Paquet (site 2), code
Domaine Public; brand Afterglo (site 22).

## Concept & art direction
"Wet" taken literally: a looping video of clear liquid (looks 3D-rendered) fills the first three screens, cut-out people
fall through it, products sit on water photos. Loud parts (blob logo, yellow, giant condensed type) lie on a strict beige
page ruled with black hairlines. Deadpan: a $20,000 water slide, "Out of stock".

## Typography
| Use | Font, tracking | Size/line, desktop → phone |
|---|---|---|
| Closing "Stay wet" | Nimbus Condensed, -0.02em | 482px/.95 → 234 (33.5vw → 60vw) |
| Section heading | Nimbus Condensed | 173px/1 → 70 |
| Text-page titles | Cardinal Fruit, -0.02em | 173px/1.1 → 70 |
| Product titles, statements | Cardinal Fruit, -0.03em | 81px/1 → 50 |
| Scattered lines; hero tagline | Cardinal Fruit, -0.02em | 63px; 49px/1.1 → 35 |
| Floating lines | Cardinal Fruit | 34px/1 → 24 |
| Buttons; FAQ questions | Nimbus Condensed | 44px/1; 43px/1.05 → 38 |
| Nav, ticker, tiles | Nimbus Condensed, -0.02em | 43px/1.1 → 38 (tiles 24–35) |
| Body; header links, footer | Nimbus Sans L Bold | 17px/1.2 → 15; 15px/1–1.3 |

Display weight 400, sentence case, fluid; section heading `clamp(4.0625rem, 2.1rem + 9.82vw, 14.375rem)`, root 15px. Free
stand-ins: Instrument Serif for Cardinal Fruit (Production Type, commercial); Archivo Narrow 400 and Arimo 700 for Nimbus
Sans (URW++, licence not stated).

## Colour
Paper `#DEDCD4`, black type and lines, white type on the liquid, yellow `#FFEB33` the only accent; disabled `#FDF186`
with `#646464` text. Sampled from screenshots: teal `#4EA4A7`, pale liquid `#89AEA4`, packaging blue `#005AC7`.

## Layout
12 columns, 15px gutters and margins, breakpoints 700 and 1000px, square corners. Photos get a 1px black frame; cut-outs
overlap the frames. Product page: photo left, product centred on the seam, title top right, form bottom right.

## Components
- **Header** (50px, under a 50px ticker): transparent on the hero; after half a screen it turns beige, small logo appears,
  links shift 190px.
- **Products menu**: full-screen grid; first product fills half and stays as others scroll.
- **Tile**: cut-out, name, arrow, yellow tag. Hover instantly shows a water photo and white text.
- **Button**: square, 60px. Hover: black at once, a yellow label copy grows from its centre, .4s.
- **Cart**: yellow 492px drawer, .6s; "Close" covers "Cart".
- **Checklist**: 33px yellow tick boxes between hairlines.
- **Kaleidoscope**: two rings of eight identical cut-outs.
- **Jump-rope toy**: a button swaps the photo for a skipping man; rope in chosen colour.
- **"Stop animations"**: freezes everything, videos too, into a re-composed page; remembered; automatic under reduced
  motion.
- **Footer**: yellow, four columns, email line, sliding Credits panel.

## Motion
| What | How |
|---|---|
| House curve | `cubic-bezier(.6,0,.3,1)`; images fade `.6s cubic-bezier(.38,.005,.215,1)` |
| Home entrance | logo scales up 1s; tagline .7s after .3s; man rises, straightening from 10°, 1.2s; button drops 1.4s |
| Product entrance | old page fades .15s; frame scales up .4s; product rises 1.2s; text slides from right 1s; button drops 1.4s |
| Menu | tiles scale up .6s, .05s apart; page fades to black .4s |
| Ticker | 25s linear loop; pauses on hover; hides after 50px scroll |
| Scroll | layer speeds -0.3 to 0.2; figures turn 15°, floating lines 50° |
| Kaleidoscope | 60s per turn, plus 120° and scale .8→1.1 from scroll; copies pulse .7↔1.1 in 4.2s |
| Rope | 1.2s loop; one SVG path flips its bend at 50%, passing behind the man |

## Tech
Astro 4.14, Vercel, DatoCMS, Shopify Storefront cart (React), Locomotive Scroll on Lenis 1.0.45, Swup 4.7, Swiper. CSS
transitions, toggled by classes on `<html>`. 71 requests, 16 MB, 13 of it two 14s videos that play only on screen.

## Mobile
Below 1000px: two-line logo, no "About" or "Stop animations", three-line burger merging into one, menu of one large
tile then pairs, benefits as endless slider (3s per step). Phones: full-width "Shop lube", "Stay wet" on two lines.

## Corners explored
Home, French pages, all seven products, menu, empty cart, rope colours, reduced motion, page changes, credits, keyboard
focus, Help, Shipping, Contact, 404, phone, tablet.

## Steal this
1. **Four directions, one curve.** Under `html:not(.ready)` give the frame `scale(0)`, product `translateY(100vh)`, text
   `translateX(100vw)`, button `translateY(-100vh)`. Add `ready` on `load`; use the times above;
   `body` gets `overflow-x:clip`.
2. **One class stops everything.** Write motion only under `html:not(.still)`; design the still page too.
   ```js
   const root = document.documentElement;
   const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
   root.classList.toggle('still', +(localStorage.still ?? calm));
   button.onclick = () => localStorage.still = +root.classList.toggle('still');
   ```
3. **Kaleidoscope.** In a square `position:relative` box, stack two rings of eight copies (`--i` 0–7); the first (behind)
   gets `rotate:22deg; scale:.8`.
   ```css
   .ring { position:absolute; inset:0 }
   html:not(.still) .ring { animation:turn 60s linear infinite }
   .ring img { position:absolute; left:50%; height:50%; transform-origin:bottom left;
     transform:rotate(calc(var(--i)*45deg)) translate(-50%) }
   @keyframes turn { to { transform:rotate(1turn) } }
   ```
4. **Riding button** ("Shop lube"). Over a tall hero, a full-height absolute layer (`pointer-events:none`) holds
   a `position:sticky; top:0; height:100dvh` flex box, button at its bottom (`pointer-events:auto`).
5. **Shared hairlines.** Tiles: `border:1px solid; margin:-1px 0 0 -1px`.

## Watch out
- 17 kaleidoscope loops keep running off screen (the pause rule never matches).
- White 15px links on teal: ~2.9:1 contrast (calculated).

## Not verified
Filled cart (code: the product flies into it, 1s), Safari (code hides the toy there), newsletter, Terms, Privacy.
No cookie panel appeared (perhaps hidden from automated browsers).
