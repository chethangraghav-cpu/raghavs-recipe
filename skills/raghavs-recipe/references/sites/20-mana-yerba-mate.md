# 20 · MANA yerba maté — energy drink shop (Québec)
https://manayerbamate.com/ · captured 2026-12-22 · playful, light-weight giant type, sticker illustrations, 3D can.

## Concept & art direction
Flat cheerful illustrations around a real 3D can; each flavour owns a colour and recolours its world.
Big thin capitals keep it airy instead of childish.

## Typography
Neue Montreal 2020 300/400/500 (Pangram Pangram, commercial) → General Sans or Inter Tight 300.

| Use | Desktop → mobile |
|---|---|
| "SAVEURS" | 334px/1 w300 UPPER → 82 |
| Page titles | 233px/.85 w300 → 65 |
| Section titles | 81px/.98 w300 → 32–40 |
| Product name | 57px → 36 |
| Body, buttons, nav | 16–28px w400 |

Curved headlines run along arcs ("QUE DU BON", "ET TA GARDE-ROBE").

## Colour
Cream `#FEF7E6` · ink `#0E0E0E` · leaf `#ACD084` · forest `#195E1C` · sun `#FFD372` · sky `#88C1F8` ·
pink `#F6B1CF` · navy `#2B3D73` · tomato `#F15B40`.

## Layout
12-column CSS variables (gutter 2.7vw, width 94.6vw); 1px ink or navy outlines; pills radius 40px; wavy
section edges.

## Components
- Navy announcement bar; white pill nav and round icon buttons.
- Flavour switcher under the can (arrows + flavour pill in its colour).
- **Tilted benefit cards** with green header tabs and one icon each.
- Three full-height flavour tiles; product page with photo, quantity pill, four icon claims, round seal.
- **3D buttons**: outlined pill with a solid lower edge; on hover the face drops `translateY(.15em)`.
- Rocket subscription block, tilted Instagram photos, FAQ rows with "+".
- **Footer game**: a walking character; press Space (tap on phones) to jump cans; "BOOST".

## Motion
| What | How |
|---|---|
| Headline entrance | letters land one by one, flashing brand colours, then settle black with sparkles |
| Can | rotates, tumbles and dives with scroll (Three.js, glTF + HDR light) |
| Bounce | CSS `.3–.6s cubic-bezier(.65,0,.09,1.38)` (overshoot); GSAP `elastic.out(2,.5)` |
| Illustrations | Lottie, floating bubbles |

## Tech
Shopify theme, Three.js r141, GSAP 3.10 (MorphSVG, ScrollSmoother), Lenis, Lottie, Swiper. 412 requests, 8.4 MB.

## Mobile
Can centred, benefit cards stacked, menu as a white sheet with round social buttons.

## Corners explored
Home end to end, all-products, two product pages, maté story, FAQ, footer game, mobile + menu.

## Steal this
1. Rainbow letter-by-letter entrance that resolves to black: joyful but readable.
2. Press-down 3D buttons.
3. One colour per product, applied to the whole hero.
4. A tiny game as a footer reward.

## Watch out
A very long smoothed scroll (13,000px) makes the can sequence slow; 412 requests.

## Not verified
No cart or subscription actions; an FAQ row did not open in headless Chrome; the 404 only showed its loader.
