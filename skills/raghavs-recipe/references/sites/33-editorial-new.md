# 33 · Editorial New — specimen site of a variable serif typeface
https://editorialnew.com/ · captured 2026-12-23
Typeface by Mathieu Desjardins (Pangram Pangram, 2019), website by Locomotive (credits). Listed by Louis Paquet (site
2).

## Concept & art direction
The font is the only content: you read it, push its weight, set posters, type. The look is print: near-black, paper
white, hairlines, old advertising photos smeared into pixel streaks, a front page that spins in, corners that fold over.
Cursor: 100px arrow.

## Typography
| Use | Editorial New, weight | Size/line, desktop → phone |
|---|---|---|
| Footer word, CAPS | 900 | 1728px/1.33 → 468 (120vw) |
| "455" | 500, -0.2em | 864px/1 (60vw) → 390 (100vw) |
| Page title | 200 | 213px/1.33 (14.8vw) → 105/1 (27vw) |
| Sampler; accents headline | 200 | 125px/148px → 45/45; 94px/1.2 → 50 |
| Poster title | 100–900 | 76–52px → 40–27 |
| Statements; newspaper columns | 300 | 58px/1.25 → 25; 16px/1.6 → 9 |
| Subtitle; menu | 200 | 44px/1.33 → 25; 35 |
| Intro paragraph | 200, moved by scroll | 37px/1.33 → 25 |
| Interface | Neue Montreal 400, 500 | 16px/1.33 → 18, buttons 20 |

Tracking 0, sentence case unless noted; discretionary ligatures on. One 88 KB variable file. Root 16px at 1200–1599
wide; 14px from 1000, 13px from 700, 18px on phones and from 1600. Both families: Pangram Pangram, commercial use paid.
Free stand-ins: Roboto Serif set narrow (100–900), Instrument Serif for titles, Inter Tight for Neue Montreal.

## Colour
Paper `#F4F4F4`, ink `#1A1A1A`, hairlines in the opposite colour at 25%, tan `#B69E84` (star sticker, ligatures),
hovered list row `#C5B4A0`. "Invert Colors" toggles a class on `<html>`, no fade.

## Layout
57px bar on top, 57px rail left, both just hairlines. Sections alternate paper and ink, 19,698px in all. Newspaper: four
columns, 53px gaps. Breakpoints 700, 1000, 1200px.

## Components
- **Header**: white, no background, `mix-blend-mode:difference`: flips over light and dark.
- **Contents drawer**: 34vw; ① turns ❶ on hover and when current.
- **"455"**: outlined, solid, outlined digits, linked like a chain.
- **Two poster makers**: invisible full-width rows over a 427px poster; hover draws two hairlines and a "Change" pill,
  click cycles weight, words or photo. On the first, the words run past as a 9s marquee. Size and line height are tuned
  per weight (thin 76px/.98, heavy 52px/1.42), so titles keep their width.
- **Font book**: 380 glyphs; the hovered one shows in a sticky 580px disc.
- **Weight panels**: eight overlapping 708px panels, 130px apart, each a giant "a"; hover shifts the later ones 507px.
- **Sampler**: weight list, three sliders, editable text; the star shrinks away (.3s) on first use.

## Motion
| What | How |
|---|---|
| House curve | `cubic-bezier(0,0,.2,1)`, .45s for drawer, header, panels; hover colours switch at once |
| Loader | five spellings flash in a 1s loop, .2s apart; fixed 1.8s wait, .3s fade |
| Entrance | paper rises 75vh, turning from -90°, .6s; header drops .45s after .45s; rail after .6s |
| Front page, scroll | pinned for its own height (1957px): scale .25 → 1, translateY 25vh → 0, one full turn, linear; rests 200px |
| Intro paragraph | weight 100 → 900 over 1200px of scroll |
| "455" | pointer x sets weight 100 → 900, tracking -0.12 → -0.26em, no easing |
| Page corner | fold grows 1px per scrolled px, starting 306px early |
| Accents headline, tab title | new spelling every .75s |
| Laptop, tablet, phone frames; footer word | rise an extra .6, .4, .2px; slides left 1px, per scrolled px |
| Smooth scroll | 10% of the remaining distance per frame |

## Tech
Locomotive Scroll 3 (inferred), own modules, no GSAP. 26 requests, 1.4 MB.

## Mobile
By width: no spin or fold below 1200px, no glyph disc below 1000px; below 700px two newspaper columns, no device frames,
header buttons in a 64px bottom bar. By user agent: native scroll, no arrow. "455" listens to mouse moves only; panels
open by tap.

## Corners explored
Loader, menu, invert, all controls, keyboard, 404, phone, tablet.

## Steal this
1. **Spinning front page.** Nest `.paper` in `.grow` in `.room`.
   ```css
   .room { background:#1a1a1a; overflow:clip }
   .paper { background:#f4f4f4 }
   @media (min-width:1200px) and (prefers-reduced-motion:no-preference) {
     .room::after { content:""; display:block; height:220vh }
     .grow { position:sticky; top:0; transform-origin:top;
       transform:translateY(calc(25vh - 25vh*var(--p,0))) scale(calc(.25 + .75*var(--p,0))) }
     .paper { rotate:calc(var(--p,0)*1turn) }
   }
   ```
   ```js
   const room = document.querySelector('.room');
   addEventListener('scroll', () => {
     const p = -room.getBoundingClientRect().top / (2 * innerHeight);
     room.style.setProperty('--p', Math.min(1, Math.max(0, p)));
   });
   ```
2. **Thin to black.** Needs a variable font, its `@font-face` declaring weights 100 to 900; end lines with `<br>`.
   ```css
   @media (min-width:1200px) { .intro { white-space:nowrap } }
   ```
   ```js
   const intro = document.querySelector('.intro');
   addEventListener('scroll', () => {
     if (innerWidth < 1200) return;
     const t = 1 - intro.getBoundingClientRect().top / innerHeight;
     intro.style.fontWeight = 100 + 800 * Math.min(1, Math.max(0, t));
   });
   ```
3. **Folded corner.** End a `.sheet` section with `<i class="fold"></i>`; the next section is ink.
   ```css
   .sheet { position:relative; overflow:hidden; background:#f4f4f4 }
   .fold { position:absolute; right:0; bottom:0; width:var(--s,0); height:var(--s,0);
     background:linear-gradient(135deg, #f4f4f4 50%, #1a1a1a 50%); box-shadow:-1px -1px #1a1a1a40 }
   @media (max-width:1199px) { .fold { display:none } }
   ```
   ```js
   const fold = document.querySelector('.fold');
   addEventListener('scroll', () => {
     const end = fold.parentElement.getBoundingClientRect().bottom;
     fold.style.setProperty('--s', Math.max(0, innerHeight - end + 306) + 'px');
   });
   ```
4. **Fan of panels.** Blocks in `.fan` get `style="--i:0"`, then 1, 2…
   ```css
   .fan { display:grid; overflow:hidden }
   .fan > * { grid-area:1/1; width:49vw; background:#f4f4f4; border-left:1px solid #1a1a1a40;
     transform:translateX(calc(var(--i)*9vw)); transition:transform .45s cubic-bezier(0,0,.2,1) }
   .fan > :hover ~ * { transform:translateX(calc(var(--i)*9vw + 35vw)) }
   ```
5. **Chained digits.** Put `<p><b>4</b><b>5</b><b>5</b></p>` twice in `.num`, the second with `aria-hidden="true"`: it
   shows the top 40%, stacked in reverse. Tune the tracking until nothing overlaps at the cut.
   Digits that hang below the line (Georgia, for example) lose their bottoms: pick a font whose digits all stand on it.
   ```css
   .num { position:relative; font-size:40vw; line-height:1; letter-spacing:-.12em; background:#f4f4f4 }
   .num p { display:flex; margin:0; clip-path:inset(calc(40% - 1px) 0 0) }
   .num p+p { position:absolute; inset:0; clip-path:inset(0 0 60%) }
   .num b:nth-child(odd) { color:#f4f4f4; -webkit-text-stroke:2px #1a1a1a40; paint-order:stroke }
   .num p+p b:nth-child(1) { z-index:2 }
   .num p+p b:nth-child(2) { z-index:1 }
   ```

## Watch out
- First visit: positions are measured before the font arrives; pinned parts sat 51px off. Wait for
  `document.fonts.ready`.
- Tab at the top scrolls to -443px (blank band); buttons show no focus; no reduced-motion version.
- White on tan: 2.6:1 (calculated); 9px text on phones.

## Not verified
Louis Paquet's role, Locomotive's case study (bot check), the foundry's shop, Safari, Firefox, a real phone.
