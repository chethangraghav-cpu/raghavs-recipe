# 43 · Dialed Coffee — canned cold brew shop
https://www.dialedcoffee.com/ · captured 2026-12-24 · an online shop where a 3D can walks you from the hero to the products. By OFF+BRAND. Awwwards Honorable Mention, 15 Nov 2026.
Eight effects from it with full code: `../effects/43-dialed-coffee.md`.

## Concept & art direction
- Coffee for surviving the working day: studio shots of cans mixed with office scenes (papers, a drawer, a water cooler).
- Loud and quiet in turn. Huge thin capitals and one saturated colour per flavour introduce a product; small, plain controls sell it.
- Dry office humour, with the brand name used as a verb. Caffeine and focus statements are the brand's own claims.

## Typography
| Role | Font | Desktop | Phone |
|---|---|---|---|
| Giant title | Hando 400, capitals | 200px / 0.8 | 72.5px / 0.8, tracking -0.01em |
| Email field, figures | Hando 400 | 72px / 1 | 49.5px / 1 |
| Section title | Hando 400, capitals | 48px / 0.8 | 40.5px, tracking -0.01em |
| Questions, quotes | Affairs (weight 500 asked, only 400 loaded) | 36px / 1.1 | 28.5px / 1 |
| Names, footer heads | Affairs 400 | 24px / 1.1 | 21.8px / 1.1 |
| Body, menu | Hando 400 | 14px / 1.1 (answers 1.5) | 12.1px |
| Labels | Hando 500, capitals | 14px / 1 | 14px / 1 |

Tracking is normal on desktop. Sizes scale with `clamp()` between 320px and 1440px windows, then stop.
Hando is by Eko Bimantara ("all rights reserved" in the file), Affairs by Soft Machine; treat both as paid. Free alternatives (our suggestion): Hanken Grotesk, and Newsreader.

## Colour
- Page near-white #fcfcfc, panels off-white #f2f2f2, hero and footer warm grey #e4dfdb.
- Text brown #281b13, buttons #33251c.
- One colour per flavour: red #c10017, blue #2b95c5, wine #671f31. Each fades to near-black #140e0a at the top on /products.
- Softer tones are the brown or off-white at 16, 24, 32, 48 or 64% strength. No extra greys.
- Warm grey, white and brown cover most of the site. The flavour colours feel dominant because each fills a whole screen.

## Layout
12 columns with 8px gaps, 20px side margins, no maximum width. Big sections are one window tall and touch each other; a change of colour or photo is the border.
Several stay fixed while the next slides over them. Breakpoints: 991, 767 and 479px.

## Components
- **Header**: fixed, 54px, no background; text switches between light and dark to suit the section. No hamburger on phones: all four links stay visible.
- **Shop panel**: opens on hover or keyboard focus, 2 × 2 products with prices, then "All products".
- **Small product card**: 320px wide; picture, name, pack, price, Buy Now (which opens the product page).
- **Buy card** on product pages: 464px, stays beside the story; the price is inside the Add to cart button.
- **Product details** in the buy card: Nutrition Facts and Ingredients open one at a time (0.6s, script); the card sits at the bottom of the window and grows upwards.
- **Cart panel**: white, 464px, slides in from the right in 0.5s; the page behind is not dimmed. Escape closes it, a click beside it does not.
- **FAQ row**: 36px serif question, 80×64px plus button; one answer open at a time.
- **Buttons**: square corners, 45px tall, 16px 32px padding. Cards have 4px corners, pictures 2px.

## Motion
Times below come from the site's script unless marked "measured".
- **Loader**: at least 2.2s (script, `app.js`) with two short pauses, and it also waits for the 3D. The layer is then cut away from the bottom up in 0.9s.
- **Intro**: the can rises with a slight overshoot in 1.75s while a 45° lean straightens; papers fly to their places in 2s.
- **Titles**: every letter has its own slot; line one rises, line two drops. 1.2s, letters 0.02s apart.
- **Scroll**: Lenis smoothing. The can turns, moves right and shrinks to 0.9 over two screens; a red section wipes up behind it. On /products each flavour wipes over the last.
- **Hover**: buttons darken in 0.2s `ease` (measured). In the FAQ list the other questions fade to 55% in 0.3s (style rule).
- **Page change**: the new page is uncovered from the bottom and rises 8% in 0.9s, on `cubic-bezier(0.569, 0.006, 0.072, 0.993)`.
- Default in the styles: 0.735s, `cubic-bezier(0.65, 0.05, 0, 1)`. Shared shape: slow start, fast middle, long soft stop.
- **Flavour change on home**: thumbnail and small card react at once, then a straight colour edge crosses the screen (from the right with a thumbnail or key, from the left after a drag to the left), the can turns once and takes its new colour while its back shows (after a drag: on the front), and beans give way to flowers or chocolate. Up to 2s.
- **Pointer**: papers lift and drift away, then spring back.
- **Hidden page**: typing a certain word on the keyboard opens it. A golden shape grows from the bottom centre in 3s until it fills the window: the word in 200px letters, a golden can with floating beans, a small discount, a white Close button. Escape shrinks it back in about 2s.

## Tech
Webflow, one custom script on Vercel (Three.js r184, GSAP 3.15.0, Lenis 1.3.25, Taxi.js for page changes, Lottie in the loader), Shopify through Storesynk.
One hidden WebGL renderer fills two canvases, one behind the text and one in front. Models use Draco, textures KTX2 (both are compressed formats).
Home, first visit: 131 requests, about 7.3 MB.

## Mobile
No sideways scrolling. The title takes four lines with the can below it. No beans and no pouring scene. The product row shows one card and a sliver of the next.
The buy card becomes a normal block. Body text of 12.1px is small, and 30 of 56 links and buttons on home are under 40px wide or high.

## Corners explored
All 11 pages and the error page at 1440 and 390px, ten of them also at tablet and wide sizes; shop panel, FAQ, product row, Teams testimonials, home-to-products page change, keyboard focus, reduced motion.
Filmed separately: flavour change by thumbnail, arrow key and drag, Nutrition Facts and Ingredients, the empty cart panel, the easter egg and how it closes.

## Steal this (make your own art and words)
Tested example code for each is in `../effects/43-dialed-coffee.md`.
1. **Object between the words** (effect 4): two fixed canvases with `pointer-events:none`, z-index 1 and 3, text at 2. Render layer 0 and copy it to the back canvas, then layer 1 to the front one. Cap `devicePixelRatio` at 1.5 and draw only while something moves.
2. **Letters from alternate sides** (effect 2): wrap each letter in an `overflow:hidden` box, start at `translateY(115%)` on odd lines and `-115%` on even ones. Move to 0 in 1.2s `cubic-bezier(.62,0,.13,1)`, delay = .15s + line × .12s + letter × .02s. Keep one unsplit copy for screen readers.
3. **Curtain loader** (effect 1): animate `clip-path: inset(0)` to `inset(0 0 100% 0)` in .9s `cubic-bezier(.57,0,.07,1)`. Wait for the count and the files, but never longer than 6s.
4. **Panels that wipe** (effect 3): a box of N × 100vh, a `position:sticky` screen inside, all panels stacked. Set each panel's `clip-path: inset(X% 0 0 0)` from the scroll position and move its picture 5% the other way.
5. **Drag with resistance** (effect 5): angle = 28 × tanh(distance / 300). Change the item after 120px, or after a flick faster than .5px per ms. Add buttons and arrow keys too.
6. **Page that rises** (effect 8): `@view-transition { navigation: auto }`, old page still, new page from `inset(100% 0 0 0)` and `translateY(8%)` in .9s.
7. **A colour per product, neutrals for the rest**: one full screen each, never side by side.

## Watch out
Seen on 24 December 2026; the site may have changed since.

- The 3D keeps moving when a visitor asks for reduced motion, and home testimonials change every 5s without a pause button.
- All four product pages jump while loading (layout shift 0.215; aim for 0.1 or less). The moving element was not identified.
- Titles on /products use `mix-blend-mode: color-burn` and almost vanish on the dark photos.
- Headings are chosen by look: 13 h1 on home, none on product pages. Three product links have no name for screen readers.
- Facts disagree: 335 ml or 355 ml, "3 products" above four cards, $24 in a search description and $45.99 on the page.
- The error page is Webflow's default, without a link back.
- Account, Cart and one Close button on home are all named "About" for screen readers.

## Not verified
A filled cart, checkout, dragging the product row, the page change that carries a product picture along, and form messages were read in the code, not seen. The discount on the hidden page was not tried.
Speed was measured on a busy Mac: the loader took 12.8 s on home and up to 40 s on product pages, so real visits are probably quicker. Frame rate was not measured. Font licences are unknown.
