# 14 · Maxima Therapy — therapy programmes for every age (California)
https://maximatherapy.com/ (→ /programs/3-to-18) · captured 2026-12-22 · flat geometric storybook.

## Concept & art direction
Cut-paper shapes, smiling blobs and clouds. One layout, four colour worlds: each age group (0–3, 3–18, 18–65,
65+) is its own illustrated scene, and pages link onward ("next stop").

## Typography
| Face | Use | Desktop → mobile | Notes |
|---|---|---|---|
| Robuck Rounded | headlines, UPPER, condensed | 214px/.8 → 88px; 62px/.8 → 47px | free: Anton, Passion One |
| ABC Diatype Rounded (Dinamo, variable) | UI, body, card titles | 19/1.2 w500; 24 and 33px w700, -.02em; 575px w900 giant word | the served files are labelled **"Unlicensed Trial"**: buy a licence, or use Figtree / Nunito Sans |

Fluid root size (1.0582vw desktop).

## Colour
Orange `#FD4401` · blue `#2668FD` · yellow `#FDCB40` · pale yellow `#FFF2B7` · green `#00B351` · mint `#A7EB98` ·
pink `#F780D4` · lilac `#F5CBFF` · cream `#F3EFE0` · salmon `#FFCCCD`.

## Layout
12–13 columns, 19px gutters; big radii (24–48px); slanted section edges; tilted photo pairs.

## Components
- Floating white nav pill + Donate pill + mail button.
- **Dropdown as a tilted card**: programme names in giant condensed caps with age tags.
- **Programme carousel** hero: illustrated world, V-shaped foreground, round arrows, name card.
- **Card stack**: services sit as a rotated pile and are dealt away while scrolling.
- Steps list with face icons · testimonials in huge caps beside round portraits · benefits checklist.
- FAQ with +/− discs · **illustrated map** of served regions with legend · shop tiles · contact card.
- Footer wordmark whose letters are people. 404: huge digits and a character with binoculars.
- Page transition: triangle wipe with a spinning square.

## Motion
- GSAP with lots of `elastic.out(1–2, .6–1)` plus `expo.out`: everything overshoots softly.
- Intro words tumble into place; logo figures hop.
- Clouds drift forever (`translate 10% → -50%`, 25–35s linear).
- UI fades .5s `cubic-bezier(.4,0,.2,1)`.

## Tech
React, GSAP (ScrollTrigger, SplitText, MorphSVG, ScrollSmoother), Lenis 1.3.11, Matter.js (loaded; where it is
used not confirmed), Lottie. 124 requests, 3.1 MB (650 KB of fonts).

## Mobile
Donate + burger; menu is the same tilted card; cards stack full width.

## Corners explored
Intro, programme pages 0–3 / 3–18 / 18–65, carousel, dropdown, Our story, Careers, FAQ (opened), Service areas,
Shop, Contact, 404, mobile + menu.

## Steal this
1. Same template, new palette and scene per audience.
2. "Next stop" links turn separate pages into one journey.
3. Dealt-card scroll for a short list of services.
4. Elastic easing for a warm, childlike feel.

## Watch out
Do not copy the font files: they are labelled as an unlicensed trial. White text fails on the yellow (contrast 1.5) and the pink
(2.3); use dark text on the light colours.

## Not verified
Donate not opened, forms not sent, blog articles not read.
