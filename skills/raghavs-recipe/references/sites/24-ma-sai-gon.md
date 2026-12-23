# 24 · Má Sài Gòn Space — LGBTQ+ letter space for a documentary
https://masaigon.space/ · captured 2026-12-22 · visitors' letters drift through a 3D scene coloured by their feelings.
Companion to Khoa Lê's film; credits link to Koki-Kiko (sites 18, 19, 26); in Louis Paquet's portfolio (site 2).

## Concept & art direction
One piece of data, each letter's feeling, colours everything: background, labels, filters, cards, form. The space is
black, blurred and drifting; menu, list and film pages are still, white and indigo. A plain list repeats the scene's
letters, so nobody chases moving text.

## Typography
| Use | Font | Desktop → phone |
|---|---|---|
| Title | Playfair Display | 183px/1 → 85 |
| Quotes; opened letters | Playfair, -0.01em | 69px/1 → 35; letters × 1.2 to .6 by length |
| Panel titles; menu | Playfair | 46px/1 → 35; 41px/1 → 31.5 |
| Page titles; letters in list | Neue Montreal | 27.5px/1.2 → 24; 22px/1.15 → 20 |
| Body; intro (UPPER) | Neue Montreal | 18.3px/1.2; /1.1 → 16 |
| Labels (UPPER) | Roboto Mono | 12px/1 → 12 |

Weight 400 only; sizes `max(floor, min(vw, svh))`, so type shrinks in low windows. Neue Montreal (Pangram Pangram)
is paid for commercial work; try Inter Tight or Switzer. Playfair Display (OFL) and Roboto Mono (Apache) are free.

## Colour
Indigo `#413FA5` on white; quiet buttons `#ECECF6`. Feelings: Excited `#F6C971` · At peace `#FF9356` · Exhausted
`#95A8B9` · Grateful `#60CBBE` · Hopeful `#FF5B5B` · Loved `#FF8BD1` · Proud `#AD45FF` · Sad `#6D93DD` · Seen `#423D71` ·
Worried `#4BB055`. Two feelings: `linear-gradient(154deg, A, B)`; letter cards lay it over white at 20%.

## Layout
12 columns, 25px gutters and margins (6 and 15px below 1024px). The space is one unscrolled screen, controls in its
corners. Other pages scroll on white above a fixed 144px indigo fade.

## Components
- **Header**: name, EN/FR/VI, three-dot pill that opens into a 55px × circle.
- **Menu**: 714px white sheet; mono section labels, ruled 59px rows, film promo.
- **Space controls**: 55px info and list circles, "Share your story" pill, SOUND with bouncing strokes.
- **List**: 615px white panel; feeling pills with superscript counts, active one in its colour; portraits play on hover.
- **Letter card**: sticky bar with feeling, recipient, reactions, emoji buttons unfolding from a heart; comments below.
  Film characters: same card, filled with their enlarged video.
- **Form**: four steps (recipient, letter, up to two feelings, signature); "Next step" dim until valid.
- **Table pages** (screenings, resources, press): ruled rows make way for climbing photos.
- **Carousel**: alternating three- and two-column portraits; arrows, drag; hover shows video and name.
- **Film page**: trailer plays inside its frame; 93px play button follows the pointer.

## Motion
| What | How (site code) |
|---|---|
| Opening | words rise from `skewY(50deg) scaleY(4)`, 1.2s power4.out, .2s apart; then spread to the edges, 1.2s power4.inOut |
| Reveal | at 2.7s a clip-path polygon grows from the centre; two corners take .6s, two 1s, so the frame skews |
| Hovers | .3–.6s `cubic-bezier(.215,.61,.355,1)`; gate button pulls outer title words 4vw inwards |
| Letters | ride a huge ellipse, small top right to large lower left; the wheel speeds them |
| Mood | after .3s the background takes the passing letter's colours, 1s linear |
| Buttons | dot grows, splits into a pill, .5s each; hover: circle rises and fills, .5s `cubic-bezier(.645,.045,.355,1)` |
| Menu; list | unrolls .6s; slides in 1.2s; both power4.inOut |
| Letter card | rises 1.2s power3.out, delay .5s; 30 emojis fly up, mixed like its real reactions; side gaps and corners close over 225px of scroll; words darken from 24% to 100% |
| Panel open | music muffles: low-pass 24,000→600Hz, 2s |
| Page change | curved indigo sheet wipes up; pages swap at 1.5s |

## Tech
Nuxt, Three.js r156, custom shaders, GSAP 3.12.2, Splitting, Lottie; Prismic, Firestore (letters), Vimeo, Netlify.
74 requests, 14 MB, 12.4 of it video. `/en?debug` still opens the makers' sliders.

## Mobile
Two-line title, then white 53px header. Corner controls stay (48px), SOUND goes. List and cards fill the width.
Table photos vanish; the page's action becomes a floating pill. Carousel: scroll-snap, neighbours at 85%.

## Corners explored
Gate, space, list, letter card, character panel, form, info, contact, menu, languages, trailer, carousel, film
pages, 404, `?debug`, Esc, reduced motion, phone.

## Steal this
1. **One mood variable.** Set `--mood` per item; pills, squares and tints follow.
   ```css
   .card { --mood:linear-gradient(154deg,#FF8BD1,#FF5B5B); position:relative; isolation:isolate; background:#fff }
   .card::before { content:""; position:absolute; inset:0; z-index:-1; background:var(--mood); opacity:.2 }
   ```
2. **Card becomes page.** `sheet` sits inside `box`.
   ```css
   .box { position:fixed; inset:0; overflow:auto }
   .sheet { margin-top:25vh; clip-path:inset(0 calc(25px*var(--p,1)) round calc(15px*var(--p,1))) }
   ```
   ```js
   box.onscroll = () => sheet.style.setProperty('--p', Math.max(0, 1 - box.scrollTop/(innerHeight*.25)));
   ```
3. **Living gradient.** Shader: noise (scale 2.5 × 4, plus time) picks from black, A, black, B, black, C; add 2% grain.
4. **Rules make way.** The photo climbs one extra window height as the table passes; a white 2px bar hides each rule
   beside it (.2s) and text shifts 168px (.3s).
5. **Size by length.** `fontSize = 69 * (1.2 - .6*chars/1000)`.

## Watch out
- **Esc breaks panels**: list, letter card and contact panel stay on screen, and the list's × stops working. Route ×,
  backdrop and Esc through one function.
- 4 of 26 loads showed no letters and no message.
- Reduced motion stops only CSS transitions.
- The transparent header overlaps scrolling text.

## Not verified
Sending, commenting, reacting (nothing submitted); sound (code read, not heard); Safari; tablets; designer and
developer (unnamed).
