# 27 · Sandy Shore — vegetable farm (Norfolk, Ontario)
https://sandyshore.ca/ · captured 2026-12-22 · a farm brochure where headlines melt, plants sprout and pages get buried in soil.
By Tux (site 31): Louis Paquet (creative direction, web design, UX; site 2), Alexandre Lepage (illustration), Félix Arsenault
(2D animation), Adrien Vanderpotte (code). Awwwards Site of the Day, 20 June 2023.

## Concept & art direction
Growth and earth, taken literally. The hero tells a four-step story ("We are farmers", innovators, dreamers) inside a
circle that hands, flowers and birds break out of. The rest is strict: paper beige, one yellow, 1px black lines.

## Typography
| Use | Font | Desktop → mobile |
|---|---|---|
| Hero | Nordic Pavilion Book | 151px/.85 → 43 |
| Page titles, values | same | 92px/1.05 → 40 |
| Statements, subtitles | same | 37px/1.05 → 25 |
| Ticker | same | 27.5px/1.05 → 20 |
| "Norfolk, ON" | Seryph, caps | 22px/1.1 → 20 |
| Buttons, labels | Nordic Pavilion Book Italic | 18px/1.1 → 18 |
| Body, nav | Roboto Mono | 13px/1.3 → 13 |

All weight 400, sentence case, tracking -.02em (mono 0): size, italic and mono make the hierarchy. Nordic Pavilion: Scott Vander
Zee; Seryph: The Pyte Foundry; licences not checked. Stand-ins: Fraunces at optical size 30, Newsreader Italic, and Kelly
Slab (rough match for Seryph's octagonal caps). Roboto Mono is free.

## Colour
Beige `#f6ebe6` (home, products), yellow `#fbe24f` (accent, About, footer), brown `#b49e81` (Contact, "innovators"), lines
`#181715`, text `#000000`, form error `#9a1e17`, selection `#ffea6f`. One theme colour per page; header and rails follow.

## Layout
12 columns, 20px gutters, 60px margins (phone: 6, 15px, 30px); one breakpoint, 1024px. A fixed 60px header and a 40px rail on
each side frame the page; every section is a 1px-ruled box.

## Components
- **Rails** fill with yellow as you scroll: the frame is the progress bar.
- **Button**: 48px pill, hard shadow `0 4px 0`; hover sinks it 2px into the shadow.
- **Nav hover**: a yellow tab drops from the top edge, 18px past the header.
- **Dropdown**: three square cells under "Retail" and "Processing".
- **Product slider**: text tabs; a four-point star rolls to the active one.
- **Cut-outs**: yellow paper vegetables over a framed photo.
- **Values**: pinned 92px list, letters turning black while notes scroll past.
- **Product page**: big title, cell for a spinning vegetable, sticky "Get our onions" pill.
- **Contact form**: ruled rows, italic labels, 3px focus line.
- **Footer**: ticker (17.25s loop), links, soil photo with pebbles over the giant wordmark.

## Motion
| What | How |
|---|---|
| Hero entrance, 5s | lines rise 1.5s power4.inOut, stagger .2s, as a blur clears; at 2.7s circle and seed land, 1.5s elastic.out |
| Word change (wheel or swipe) | blur 0→10→0 (.4s each way) with a hard alpha cut; words move 50px in .6s |
| "Innovators" | brown circle scales ×6 in 1s and becomes the page |
| Plants | sprite sheets, 27–49 frames in 1.25–2.2s, then an idle loop |
| Mouse | drawing layers shift .75–10%, sideways only |
| Page frame | lines draw 1s `cubic-bezier(.37,.31,0,1)`, delay .5s |
| Nav tab | `.4s cubic-bezier(.215,.61,.355,1)` |
| Button | `.6s cubic-bezier(.19,1,.22,1)` |
| Page change | WebGL soil rises 1s power2.out, then clears from below in 1s; header and rails stay |
| Product slider | 1s power4.inOut, photos counter-move 15% |
| Cut-outs | scale 0→1, 1s elastic.out(1,.85); parallax ±150, 100 or 50px |
| Photo dissolve (About, Contact) | noise mask tied to scroll |
| About hero | pinned 900px; first line grows ×5.5 |

## Tech
Nuxt 2, Prismic, Netlify, GSAP 3.11 (ScrollTrigger), Swiper, Hammer.js, custom wheel smoothing. WebGL draws the soil and keys out
the blue behind the vegetable videos. 3.5 MB, 94 requests.

## Mobile
Swipes step the hero; rails shrink to 15px; the slider becomes a carousel; values are unpinned. The menu slides in over
.6s; "Products" opens a two-column picture grid.

## Corners explored
All pages, 404, dropdown, slider, page changes, keyboard, phone, archived videos.

## Steal this
1. **Melting word swap.** Wrap both words in an element with `filter:url(#goo)`:
   ```html
   <filter id="goo"><feGaussianBlur id="b" stdDeviation="0"/>
   <feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 18 -8"/></filter>
   ```
   Tween `stdDeviation` up and back, .4s each, while the words slide. Peak blur: 6% of the font size; more erases thin strokes.
2. **Frame as progress bar.** Stretch a coloured `::before` over a 40px fixed strip with `transform-origin:bottom`, then
   `animation:fill linear both;animation-timeline:scroll()` and `@keyframes fill{from{transform:scaleY(0)}}`.
3. **Photo dissolve.** On the upper photo: `feTurbulence` (fractalNoise, `.015 .01`, 5 octaves), `luminanceToAlpha`, linear
   `feFuncA`, discrete `feFuncA` `0 1`, `feComposite operator="in"`. Scrub the linear slope 0→2.5.
4. **Type that fits any window.** 100px on a 1512×982 artboard becomes `clamp(40px,min(6.61vw,10.18vh),127px)`: divide your size by
   each side, cap at ×1.27.
5. **Paper depth.** One flat colour, three speeds: small shapes travel 150px (scrub 2), medium 100 (1.5), large 50 (.5).
6. **Tabs that jump anywhere.** Build all slides in one paused GSAP timeline, then tween only its `progress`.

## Watch out
- All five videos return 403, leaving blank areas: give videos a poster.
- The hero waits for sprite sheets; one load in 15 stayed blank.
- Arrow keys and Space do nothing in the hero; Tab skips it.
- "Products" shows in Arial: buttons need `font:inherit`.
- Scripts ignore reduced motion.

## Not verified
Form not sent. Site and recipes tested in Chrome only, phone emulated. Videos seen as Wayback copies.
