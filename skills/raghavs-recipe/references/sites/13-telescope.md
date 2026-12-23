# 13 · Telescope — recommendations from curators (beta app landing page)
https://telescope.fyi/ · captured 2026-12-22 · calm editorial scroll story; one lime accent.

## Concept & art direction
Lots of air, small photos scattered like a mood board, people first. The "telescope" idea shows up as thin
chevron lines (a lens cone), zoom transitions and a round cursor.

## Typography
| Face | Use | Desktop → mobile | Licence / free stand-in |
|---|---|---|---|
| Beausite Classic (Fatype) 400/700 | headlines, body | 57px/1.15 (-.007em) → 28px; 55px; 23px; 19px → 17px | commercial → Figtree, Instrument Sans |
| CM Geom (geometric display) | "Curate your taste" | 250px/1 → 99px | unknown licence → Outfit, Urbanist |
| DM Mono (OFL) | labels, buttons, UPPER +.03em | 12px | free |

**Fit-both-ways sizing:** `font-size: max(19px, min(100vw * 19 / var(--desktop-width), 100svh * 19 / var(--desktop-height)))`
with `--desktop-width: 1512` and `--desktop-height: 982` (the size of the design file), so type never overflows short or narrow screens.

## Colour
Cream `#F4F3F0` · ink `#1A1915` · lime `#E3F794` · greys `#D8D7D1 #CFCDC7 #82868E` · white cards.

## Layout
One column of full-screen scenes; a 4-column masonry grid for picks; 14–19px gaps; radius 2px (sharp);
floating bottom bar instead of a top nav.

## Components
- **Bottom bar**: wordmark · Login · Sign up; "currently in beta" and "scroll" pinned in the corners.
- Buttons whose sides bulge (pseudo-element end caps) and whose letters roll on hover.
- Hand-drawn bracket around key words ("best curators", "real people").
- Curator slide: portrait, name, interests, bio, dots, filmstrip of picks, cursor turns into a lime ‹ button.
  **Lines pass behind the person** (a masked copy of the photo sits on top).
- Product tiles with a + that becomes a blue bookmark; a fake cursor demonstrates saving.
- Lime slanted bands; bouncing giant letters; doodle arrow.
- "Discover": full-bleed photo with a tall list of collection names scrolling over it, "collection by" chip.
- Footer: giant wordmark whose "o" spins into a starburst.
- Sign-up: split screen, Google or email on the left, rotating curator art with credit on the right.
- 404: big "404" and a way back.

## Motion
- **Signature:** text splits apart and a photo grows out from between two words until it fills the screen
  (used twice: "by real ▢ people", "Zoom in with ▢ Telescope").
- Paragraphs ink in character by character with scroll.
- Hover letters: `slideUpDown .4s`, each letter 12ms after the last: `animation-delay: calc(var(--i) * 12ms)`.
- Easing set mirrors GSAP power1–4; .2–.4s UI; images settle from scale 1.2 → 1.1 → 1.

## Tech
Nuxt/Vue, GSAP (ScrollTrigger, ScrollSmoother), Lenis 1.3.1, Lottie. 187 requests, 10.9 MB (10.5 MB images).

## Mobile
Bar moves to the top; same split-and-grow transition; curator arrows become two lime round buttons.

## Corners explored
Intro, whole scroll, curator switching area, product grid, footer, sign-up screen, login, 404, mobile.

## Steal this
1. Open a photo from inside a sentence (clip from a small rect to full screen while the words slide out).
2. Depth with two layers: photo, line art, cut-out of the same photo.
3. `min(vw, svh)` type scaling.
4. Demonstrate the product with an animated cursor on the page.

## Watch out
Very long scroll (about 21 screens) before the full product is explained. The mid grey on cream has a contrast of 3.3, too low
for small text.

## Not verified
Nothing submitted; credits panel not found; footer link targets not followed.
