# 19 · Silent House — live entertainment production group
https://silent-house.com/ · captured 2026-12-22 · gallery-white editorial; the shows provide the colour.
Credits link points to Koki-Kiko (also site 18).

## Concept & art direction
"Three companies under one roof." White pages, black grotesk, hairlines, huge concert photography, and one
soft living gradient (yellow → red → blue) as the only brand colour.

## Typography
Aktiv Grotesk variable (Dalton Maag, commercial; 604 KB) → free: Inter or Instrument Sans.
Weight **450** for anything large, 400/500 small. Tracking -.04em large, -.025em small.

| Use | Desktop → mobile |
|---|---|
| Division titles | 230px/1 |
| Project and "Press" titles | 160px → 65 |
| Statements | 100px/1.05 |
| Opening sentence | 54px/1.05 → 32 |
| Workhorse (rows, links) | 38px/1.1 → 22 |
| UI, meta | 18px/1.25 → 16 |

## Colour
White · black `#141414` · grey `#999999` · hairlines `#D6D6D6` `#EAEAEA`.

## Layout
12 columns, 18px (1rem) gutters and padding, radius 4.5px. Text often starts at column 7, leaving air.
Root font fluid by width and height (same recipe as site 17).

## Components
- **Loader**: Studios → Productions → Touring full screens fold like faces of a box, then shrink into a small
  3D house between the words "Silent" and "House".
- Header: tiny logo, grey inline links, "Play Reel", "Let's talk ::" → **split menu** (gradient half, white half
  with contact, links, photo).
- Numbered division rows 1-2-3 that **stack and stay** while you scroll; `↳ Learn More` arrow links.
- Full-screen featured slides with a centre line "2/4 · title · division".
- Press rows (logo tile, headline, "Read ↗"); work-type carousel; footer as a white card on the gradient.
- Work page: **filters unfold as plain text columns** inside the header; 3-column grid; compact "More Work" list.
- Project page: credits table, poster video, huge press quotes. Team grid with a count. Reel in a full-screen
  player. 404: a cartoon house, "You've wandered off script."

## Motion
| What | How |
|---|---|
| Hover, colour, position | `.4s cubic-bezier(.4,0,.2,1)` |
| Living gradient | blurred image, `rotate(0→360deg) scale(1→1.2→1)` forever (3s and 7s layers), grain on top |
| Headings | GSAP SplitText, ScrollSmoother parallax |

## Tech
SvelteKit-style front end, DatoCMS, Vimeo (Vidstack player), GSAP 3.13, Lenis, Swiper. 155 requests,
81 MB, about 78 MB of it video.

## Mobile
Plain full-screen list menu over the gradient; slides stay full height; rows stack.

## Corners explored
Loader frames, home, menu, reel, work + filters, three division pages, a project, about, 404, mobile + menu.

## Steal this
1. A loader that becomes the logo.
2. A gradient that breathes with two CSS animations, no WebGL.
3. Weight 450 with tight tracking: calm but firm.
4. Filters as text, not boxed dropdowns.

## Watch out
Very heavy video; the cookie bar hides the loader's big words.

## Not verified
Grid column switch, video playback to the end, contact link.
