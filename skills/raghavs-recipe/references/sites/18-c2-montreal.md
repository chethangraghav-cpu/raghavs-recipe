# 18 · C2 Montréal 2023 — creative-business conference
https://c2mtl.koki-kiko.com/ · captured 2026-12-22 · built by Koki-Kiko (the address is their domain);
Sid Lee listed as partner. Event is over; the site says so.

## Concept & art direction
"Combined lenses": translucent circles that overlap into new colours. They build the C2 logo, spell words'
backdrops and even the 404. Flat gradients, one acid green, giant grotesk.

## Typography
One family, **one weight**: Neue Montreal Medium 500 (Pangram Pangram; commercial use needs a licence →
General Sans, Inter Tight 500).

| Use | Desktop → mobile |
|---|---|
| Display | 175px/.85 → 60px (vw-based) |
| Headlines, UPPER | 150 and 146px/.8 → 50, 40; 75px/.8 → 45 |
| Big button | 103px UPPER → 59 |
| Titles, menu | 30px/1.05 |
| Everything else | 18px/1 (80 uses) · 14px/1 |

Line-height is 1 or below everywhere. Hierarchy comes from size alone.

## Colour
Paper `#F2F2F2` · ink `#141414` · grey `#999999` · **green `#00FF00`** (only UI accent) ·
sunset `90deg #ED6339 → #FA5CA6 42% → #EB7D2E` · cobalt `-40deg #27249C → #177AEE → #4A19D2` · red circles.

## Layout
12 columns, 24px gutters, only 12px page padding, 5px radius. **Navigation is a 65px rail on the right**
(black menu square, sideways links, FR, green "Get Passes"); a top bar on phones.

## Components
- Split hero (orange half, blue half) with a black name block that scrolls over it.
- **Windowed headline**: letters filled with photography (`mix-blend-mode:lighten` white box over an image).
- Words carousel over the circle logo · staggered speaker cards · format tabs with green arrow disc ·
  three huge stats with hairlines · highlight rail · logo boxes · footer with mini circle logo and CTA tile.
- **Speakers**: plain rows; hover floods the row green and shows the portrait; click opens a split sheet with a
  green "Back to Speakers" bar.
- **Programme**: sticky filter select + day pills + "Free events only"; rows with small meta tables; click opens
  a right drawer.
- Menu: two white cards and a green button slide in, page dims. E-book pop-up bottom right.

## Motion
| What | How |
|---|---|
| Wipes and slides | `.8s cubic-bezier(1,0,.25,.995)` (sharp snap) |
| Colour, button labels rolling up | `.6–.8s cubic-bezier(.19,1,.22,1)` (expo out) |
| Rail link bar | `::before scaleY(0→1)` from top |
| Headlines | split into characters, rise on scroll |
| Circles | WebGL shader, regroups as you scroll |
A custom arrow cursor follows over carousels.

## Tech
Nuxt 2 / Vue, Contentful, Three.js r148 + GLSL, GSAP 3.11 ScrollSmoother, Lenis 1.0. 66 requests, 33 MB
(one 30 MB video loop).

## Mobile
The side rail becomes a top bar: black menu square, name, FR, green "Get Passes" with an arrow. The two hero halves stack, with
the black name block sliding over them. The e-book pop-up covers the lower 60% of the screen.

## Corners explored
Whole home (17,000px), speakers + sheet, programme + drawer, good-to-know, partners, French, 404, menu,
mobile + menu.

## Steal this
1. One weight, few sizes, huge jumps between them.
2. A shape system (overlapping circles) that can draw letters is a whole identity.
3. A side rail keeps the top of the screen for art.
4. Hover that reveals a portrait makes a plain list feel rich.

## Watch out
The pop-up covers most of a phone screen; the video is very heavy.

## Not verified
Ticketing (external), e-book form, newsletter, map interaction.
