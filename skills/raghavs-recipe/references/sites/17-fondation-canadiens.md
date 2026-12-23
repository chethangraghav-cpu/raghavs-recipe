# 17 · Fondation des Canadiens pour l'enfance — children's sport charity
https://fondation.canadiens.com/fr · captured 2026-12-22 · joyful bento tiles, real kids, illustrated athletes.

## Concept & art direction
"Move to grow." The whole page is rounded colour tiles with 10px gaps, big action photos, and hand-drawn
characters that skate, skip and paddle over them. Appears to be Cossette's work (site 9).

## Typography
| Face | Use | Desktop → mobile | Licence / free stand-in |
|---|---|---|---|
| FCPE Bauhaus Vole Display SemiBold (Saskia Ketz) | shout headlines, stats | 173px/.85 → 60; statements 60/1 → 32; UPPER -.03em | not free → Fredoka 600, Gabarito 800 |
| Poppins 500/600 | everything else | 50/1.15 → 28; 35 → 25; lead 22/1.3 → 18; body 18/1.4 → 16 | free |

Ten text styles in total. Root size is fluid by width **and** height:
`font-size:max(1px*var(--rem), min(svw-based, svh-based))`.

## Colour (text = darker shade of its own tile, never black)
Paper `#F4F4F4` · navy `#001A66` · blue `#333EF0` · sky `#1F87FF` · ice `#BADEF4` · pink `#FCCCFA` /
`#FF94F6` · red `#FF364B` with maroon `#570000`.

## Layout
10px page margin and gutters; tile radius 13.5px, buttons 9px, pills full.

## Components
- **Notched hero**: logo tab and intro card bite into the photo with soft inside corners.
- White nav pill + always-visible "50/50" (red) and "Donner" (blue); round button opens an "About" panel.
- Story mosaic: colour tile + photo, alternating and overlapping. Impact stats as **tilted white cards**.
- "Ways to help" cards with cut-out children rising from the bottom edge. News cards with a notched tag.
- Partner squares, newsletter tile in footer, accordion with round chevrons, donation-type icon tiles.
- Each section page gets its own header colour (navy, sky, red). Illustrated 404.

## The notch trick (worth keeping)
```svg
<filter id="goo"><feGaussianBlur stdDeviation="6.5"/>
  <feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 18 -7"/></filter>
<mask id="m"><g filter="url(#goo)"><rect …/><rect …/></g></mask>
```
Two overlapping white rectangles become one shape with rounded outer *and* inner corners; mask the photo.

## Motion
SplitText lines rise on scroll; UI `.4s cubic-bezier(.4,0,.2,1)`; reveals `.6s cubic-bezier(.33,1,.68,1)`
staggered 65ms; `elastic.out(1,.7)` pops; Lottie characters loop; nav hides going down, returns going up.

## Tech
Svelte front end, Craft-style plugins (SEOmatic, Formie), GSAP 3.13 + ScrollSmoother, Lenis, dotLottie,
Swiper. Light: 103 requests, 2.3 MB, 38 WebP images.

## Mobile
Top sheet menu with + accordions and two big buttons; tiles stack in one column.

## Corners explored
Home, About (accordion), Donate, 50/50, Auctions, News, 404, About panel, mobile + submenu.

## Steal this
1. Bento with 10px gutters: change the tile colour, keep everything else.
2. Tonal text (maroon on red) stays loud and readable.
3. Inverted corners via the goo mask.
4. Put drawn characters over photo edges so blocks feel connected.

## Watch out
No reduced-motion styles were found, although there is a lot of movement. White on the red or sky blue reaches a contrast of
about 3.5, so save it for large type.

## Not verified
No donation or form sent; English pages and Bleu Blanc Bouge not opened.
