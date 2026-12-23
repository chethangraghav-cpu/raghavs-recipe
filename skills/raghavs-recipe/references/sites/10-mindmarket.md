# 10 · MindMarket — qualitative market research agency
https://mindmarket.com/ · captured 2026-12-22 · illustrated scroll story; very rich yet only ~1.6 MB.

## Concept & art direction
Flat, bouncy character illustration (blue, coral, yellow, lilac on green and cream). A winding green path carries
you down the page; white cards pop in beside the characters.

## Typography — Inter (OFL), mostly weight 500
| Role | Desktop | Mobile | Tracking / leading |
|---|---|---|---|
| Big numbers "60+" | 144px (400) | 105px | -.06em / .95 |
| H1 | 140px | 67px | -.06em / .95 |
| Section heading | 81px | 47px | -.06em / .95 |
| "Brands that choose…" | 53px | 35px | -.06em / 1.15 |
| Card title | 40px / 30px | 35 / 24px | -.06em / 1.2 |
| Body | 20px / 18px | 19px | -.04em / 1.25 |
| UI | 17–18px | | 0 |
| Kicker | 15px 700 UPPER | | +.12em |

## Colour
Ink `#2C2E2A` · cream `#F5F1E4` · sand `#E0DBCE` · green `#8ED462` · yellow `#F5E211` · coral `#FF705D` · blue
`#2BA0FF` · lilac `#EBC1FF`. Each section or card owns one accent.

## Layout
16-column grid, 20px gutters; three-up cards with 17px gaps. Radii 10px (cards), 50px+ (pills). Rounded "sheet"
edges between colour sections.

## Components
- **Header**: floating white bar + separate "Get a quote" button with a little character-face badge.
- **Mega menus**: white panel; one photo card with arrow + link columns. Round dot button → three photo cards.
- **Button**: label + coloured circle arrow; hover floods the colour in from a `::after`.
- **Squiggle underline** that keeps flowing under key words.
- Sticky **stacking number cards**, each slightly rotated (white, green, coral).
- Yellow looping ribbon with text on a path over a photo.
- Brand pills in three marquee rows · article bento with tag chips · section pill nav (About · Why Us · …) that
  dims what you have not reached.
- **Cost estimator**: four numbered questions (cards and chips) with a sticky green live price range.
- Article pages: title stays pinned left, "See all" back button, ring-shaped reading progress bottom-left.
- 404: a blue ribbon looping the digits "404 · 404".

## Motion
| What | Values |
|---|---|
| Fades / moves | .3–.4s `cubic-bezier(.5,0,0,1)` |
| Bouncy pops | .2–.6s `cubic-bezier(.17,.67,.3,1.33)` |
| Larger moves | .6s `(.38,.005,.215,1)` and `(.455,.03,.515,.955)` |
| GSAP | `power2/4.inOut`, `elastic.out(1,.3)` |
| Intro | cream screen, logo loop draws itself, curtain lifts, characters fly in |
| Page change | Swup slide |

Squiggle recipe (write your own wave SVG):
```css
u{position:relative;text-decoration:none}
u::after{content:"";position:absolute;left:0;right:0;bottom:-.25em;height:.35em;background:currentColor;
  mask:url(wave.svg) repeat-x 0 100%/48px 100%;animation:wave 3s linear infinite}
@keyframes wave{to{mask-position:-48px 100%}}
```

## Tech
Astro 5, Swup, GSAP 3.13 (ScrollTrigger, CustomEase, DrawSVG), Lenis 1.3.17, **Rive** characters (14 `.riv`
files of 4–44 KB), DatoCMS, Netlify. 159 requests.

## Mobile
Same story stacked; menu = white list with chevrons plus a separate Contact card.

## Corners explored
Intro, home, four mega menus + dot menu, Services, synthetic users, recruitment, moderation, a method page,
Pricing + estimator, Contact form (viewed only), Network, About, 404, mobile + menu.

## Steal this
1. Tell the pitch along one drawn path with a character at each stop.
2. Rive for characters: animation at a few KB each.
3. Publish a price estimator: questions left, sticky answer right.
4. One accent per section; same card and button everywhere.
5. Tight tracking (-.06em) on a plain font gives it a voice.

## Watch out
The -.06em tracking only works on large type. The green and coral are too pale for text on cream (contrast 1.6 and 2.4, where
4.5 is the usual minimum), so keep them for shapes and use the dark ink for words.

## Not verified
Estimator options not switched; forms not sent; Rive hover reactions not tested.
