# 23 · Edifis — industrial real-estate developer (Montréal)
https://edifis.ca/ · captured 2026-12-22 · a warehouse landlord whose whole interface is built from building footprints.
"Website by Tux" (footer); Tux is site 31 and also made site 21.

## Concept & art direction
One idea, used everywhere: **the floor plan**. Labels on photos, the menu, the play button and the page change are all flat
blocks with notches and corners cut out, like buildings seen from above. A dim 3D loading dock with passing trucks sits
behind the hero and returns in the footer. Everything else stays strict: grotesk capitals, hairlines, one navy.

## Typography
| Use | Font | Desktop → phone |
|---|---|---|
| Page titles, "INNOVATION THRIVES HERE" | Neue Haas Grotesk Display 400, UPPER | 165.6px/.9 → 44.9 |
| Hero slogan | same, UPPER | 95px/.9 → 54 |
| Section headings | same, sentence case | 76.2px/.9 → 40, `clamp(40px, 5.29vw, 102px)` |
| Quotes, sub-headings | same | 47.5px/.95 → 30 |
| Word row under a title | same, UPPER | 35px/.95 |
| Names, big labels | Neue Haas Grotesk Display 500 | 19px |
| Body and links | same 500 | 15px (links line-height 1.7) |
| Buttons | Akkurat Mono 400, UPPER | 17px/1 |
| Captions, counters | Akkurat Mono 400, UPPER | 13px/1 |

Letter-spacing is 0 throughout; the tight look comes from the Display cut and the .9 line height. Body text is **heavier**
(500) than the headings (400). Both fonts are commercial (Monotype; Lineto). Stand-ins: Inter Tight + Geist Mono.

## Colour
Navy `#1B2C50` (text and dark sections) · fog `#F5F5F5` · concrete `#C7CBCB` · plan grey `#DDE2E2` (menu shapes, page
change) · tile `#ECECEC` · burgundy `#492925`, kept for the contact page only.

## Layout
12 columns of 97.5px, 20px gutters, 25px margins at 1440. Text usually sits in the right half, leaving the left empty.
Sections open with a 1px navy rule. Small "+" marks sit on the column lines over the space photos and in the footer.

## Components
- **Space card**: tall photo with a white footprint-shaped label: arrow, name, status ("Occupied until…" ×, "Available" ✓), city.
- **Outline button**: 187×62px, square, 1px navy border, mono capitals.
- **Growing stat list**: three rows (area, buildings, tenants). The active row's picture grows from a thumbnail to half the
  page while its label scales up, and the others shrink.
- Logo wall of grey tiles, with the client quote sitting in the gap of the grid.
- Spaces index: title left, result count right, one filter checkbox, spec table under each card.
- Space page: full-screen gallery, accordions with ⊕/⊖, plan buttons, map, "Contact us" pinned bottom right.
- Contact: underline-only form on burgundy. Newsletter: underline field with an arrow.
- Footer: logo across the full width.
- 404: navy, one line, one button.

## Motion
| What | How |
|---|---|
| Loader (a few seconds) | one white block stretches and splits into the logo's letters, then the logo moves to the corner |
| Headline reveal | solid bars wipe in line by line, then retract to leave the words |
| "Push ideas → forward" | words slide apart sideways with the scroll while an arrow draws |
| Menu | four footprints fly up from below, tilted, and settle flat in roughly a second (judged from screenshots) |
| Page change | the same shapes multiply until they fill the screen, then the new page appears |
| Button hover | part of the top border swings up 90° like a loading door while the label rolls through |
| Links | shift 10px right, `.2s ease`; arrows 15px, `.3s cubic-bezier(.215,.61,.355,1)` |
| Text blocks | fade and rise, `.6s cubic-bezier(.215,.61,.355,1)`, delay `.15s` |
| Footer logo | turns from navy to white exactly along the edge of the dark section |

GSAP eases in the code: power4.inOut most, then power2.out and power2.inOut; the usual duration is 1s.

## Tech
Nuxt (Vue), GSAP 3.11 with ScrollTrigger, SplitText and ScrollSmoother, Three.js r146, Lottie, Swiper, Prismic. 2.1 MB in
209 requests. Reduced-motion rules are written into the CSS.

## Mobile
Slogan drops to the bottom of the hero, cards become a slider with a "1 / 3" counter, the stat list stops growing. The menu
keeps the footprints but re-cuts them for a tall screen.

## Corners explored
Home (English and French), Spaces and its filter, a space page (gallery, accordions), Expertise, About, Contact, 404, menu,
page change, video popup (dark full screen, × in a grey corner box), phone menu, and the hidden game: **Enter** opens the
dock doors, a truck drives through and the "Trucks" counter goes up.

## Steal this
1. **Footprint shapes.** Draw 4–6 blocks and cut each one to shape, for example `clip-path: polygon(0 0, 100% 0, 100% 60%, 70% 100%, 0 100%)`. Use them for labels, menu and page change.
2. **Bar-then-text reveal** (my version):
   ```css
   .line{position:relative;display:inline-block}
   .line span{opacity:0;animation:show 0s .5s forwards}
   .line::after{content:"";position:absolute;inset:0;background:#1b2c50;animation:bar 1s cubic-bezier(.77,0,.18,1) both}
   @keyframes bar{0%{transform:scaleX(0);transform-origin:0}50%{transform:scaleX(1);transform-origin:0}
     50.1%{transform:scaleX(1);transform-origin:100%}100%{transform:scaleX(0);transform-origin:100%}}
   @keyframes show{to{opacity:1}}
   ```
3. **Door button.** Leave a gap in the top border, fill it with a short pseudo-element, rotate that -90° on hover.
4. **Growing list.** Tie each row's picture width to its scroll progress: about 110px to 690px, label scaling with it.
5. **Two-tone logo.** Stack a navy and a white copy, and clip the white one to the dark section.
6. Keep one strong colour for a single page (burgundy contact) so it feels like a different room.

## Watch out
The fixed navy logo gets hard to read when photos pass behind it. The Google map showed a loading error when captured.
The intro delays the first look at the content.

## Not verified
Contact form and newsletter not submitted; plans and brochure not downloaded. Whether the menu shapes can be dragged, and the
hover state of the space cards, were not confirmed. The video opened but had not started playing when captured.
