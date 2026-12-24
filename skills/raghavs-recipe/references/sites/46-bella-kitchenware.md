# 46 · Bella Kitchenware — brand and product catalogue for small kitchen appliances
https://bellakitchenware.com/ · captured 2026-12-24 · a quiet shop window without a cart, with one playful moment: a griddle hanging from balloons lands in a 3D kitchen as you scroll.
By OFF+BRAND for Made by Gather. Awwwards Honorable Mention (13 Nov 2024), CSS Design Awards Special Kudos (19 Jan 2025), Orpetron Site of the Day (22 Jan 2025). Eight effects from it with full code: `../effects/46-bella-kitchenware.md`.

## Concept & art direction
- The page wears the colour of the product. Background, header strip and most appliances share one warm off-white ("oatmilk"), so product photos seem to belong to the page.
- Colour is rationed. It comes as whole blocks: a blue sky, a red-orange card, sand panels, a red wall of books. The rest is off-white, white and black.
- The message is "it fits": slim appliances stand between books, inside a globe, on a narrow shelf. Claims about space and coatings are the brand's own.
- Voice: small letters for the name, two short statements per heading, light jokes on "fit".
- Three kinds of product picture: cut-outs on white (lists), cut-out films straight on the page colour (home), sunny kitchen photos (stories).

## Typography
One family for everything: **Supreme LL TT** by Lineto (commercial; the file forbids use without consent). Free alternatives (my suggestion): Outfit, Jost or Urbanist. No capitals except one small pill; letter spacing is normal except in the statement.

| Role | Desktop size / line | Phone | Weight | Tracking |
|---|---|---|---|---|
| Product name, legal title | 56px / 1.1 | 24px product, 40px legal | 700 | 0 |
| Block title | 52px / 1.2 | 40px | 700 | 0 |
| Film hero title | 48px / 1.1 | 40px | 700 | 0 |
| Page title | 40px / 1.1 | 40px | 700 | 0 |
| Statement paragraph | 39px / 1.2 | 30px | 400, name in 700 | -0.01em, phone -0.02em |
| Comparison table: row name, cell | 30px, 24px / 1.2 | 14px row name | 700, 500 | 0 |
| Small title | 24px / 1.2 | 24px or 18px | 700 | 0 |
| Article text | 22px / 1.5 | 22px | 400 | 0 |
| Body, names in lists | 18px / 1.5 | 18px or 16px | 400 | 0 |
| Menu | 16px / 1.5 | seen, not measured | 700 | 0 |
| Footer, small buttons | 14px / 1.5 | 14px | 400 / 700 | 0 |
| Labels | 12px / 1.33 | 12px | 400 | 0 |

Sizes step at 1024px and 768px; they do not flow. Exceptions: the card hero title (8% of the width, between 30px and 40px) and the line on the 3D cupboard, which follows the window.

## Colour
- Oatmilk #ebeadf: page, header strip, footer. About half of nearly every page.
- White #ffffff for cards and bars, black #000000 for text and pill buttons.
- Sand #dbbfa5: text half of the heroes. Red-orange #f04923: toaster card, "Bestseller", article links.
- Sky #24aef7 (written in the code of the loading ring; the flat panel in the intro picture has the same blue, within one step). Powder blue #9eb9e1: "New" label, one card, review bars.
- Quiet text is black at 60% (prices) or 70% (category lines).
- Weak contrast: white on sand 1.75, white on powder blue 2.00, red-orange on oatmilk 3.06, white on red-orange 3.70 (4.5 is the usual minimum, 3 for large text).

## Layout
- Edges: heroes and header 24px, content 96px, phone 16px. Widest: 1600px for heroes, 1440px for content.
- Radius 12px almost everywhere, 999px on pills, 4px on labels and filters. Gap 24px.
- Heroes 500px high, 627px from a 1600px window. Split hero: sand 38%, picture the rest. Home and feature pages: a wide card of 986px, and a narrow one that fills the rest.
- Shop: filters 250px, then three cards of 308px. Home: four products of 230px without boxes. Product page: text 521px, gap 81px, square gallery that stays in view (sticky).
- Space between sections 100px to 148px on desktop, 48px to 88px below 1024px.

## Components
- **Header:** white bar, radius 12px, floating on an oatmilk strip. "Shop" opens a second row of five icon tiles on click and pushes the page down 93px. Phone: a white panel slides down with six bars; Shop unfolds five lines.
- **bella PRO:** same blocks, but the hero panel is black instead of sand.
- **Pill buttons:** 30px or 46px high. Colours swap on hover.
- **Product card:** white picture 308 × 228px, name, price, 20px colour dots that change the picture, small labels.
- **Accordion:** white bars, 24px padding, 18px text, plus turns to minus.
- **Filters:** open lists beside the grid on desktop, a sideways row on phone. The choice goes into the address, so a view can be shared, and a line counts the results.
- **Search:** a white sheet from the top right with suggestion labels; choosing one shows product cards inside the sheet.
- **Page numbers:** 40px squares, radius 12px, current one black.
- **Comparison slider, picture points** that open into a product label, **"Which one fits you?"** table, reviews, and a retailer frame from another company with "BUY" buttons.
- **Sign-up block:** white pill field on a photo of a red bookshelf.

## Motion
- **Intro:** the layout stands at once with a flat blue panel and a turning ring. The griddle faded in after about 7 s in our test on a busy Mac; clouds open over 3s, power2.out.
- **Scroll (home only):** one fixed canvas behind two see-through panels. Clock = scrolled distance / window height. Fall 0–1 (power1.out), turn 0–0.76 (sine.out), open 45° 0–0.25, close 0.25–0.65, light blue to warm 0–0.5, caption 0.55–0.65. Follow speed (how fast the scene catches up with the scroll; the `speed` in idea 3 below): 7 at the top, 500 at the end, 10 on touch.
- **Reveals:** fade and rise 10, 20 or 50px, once, 1 to 2s, items 0.1 to 0.2s apart, `cubic-bezier(.25,.46,.45,.94)`, started 60px inside the window.
- **Two-beat closing** (menu and accordion): 0.8s to a 16px gap, then 0.8s more from 0.9s. Opening an answer takes 0.5s. On screen the closing takes about 1.5s; several answers can stay open.
- **Hover:** menu words to 60% in 0.2s; pills swap in 0.25s; row cards grow 5% wider and push their neighbours in 0.6s ease-out; list pictures zoom 2 or 5%.
- **Comparison line:** shoots in to about 69%, swings back to 50% in 1.8s, back.out(4).
- **Page change:** old page is replaced by an empty oatmilk sheet, then the new one fades up. Time not measured.
- **New filter or page:** the list is empty for about 1.2s, cards then appear one by one, all after 1.7s.
- Smooth scrolling by Lenis with default settings; phones keep normal scrolling.

## Tech
Vue 3.5.42 and Nuxt, Three.js r168, GSAP 3.15.0 (ScrollTrigger, SplitText, CustomEase), Lenis 1.1.13, Embla carousels, UnoCSS. Content from Contentful, product data from Shopify, reviews and pop-up from Klaviyo. Served through Cloudflare.
Home: 266 requests, 6.7 MB; 3D models 1.7 MB and 0.6 MB; four product films of 244 to 536 KB; 26 draw calls, 35,170 triangles; the browser was busy for 8.2 s (busy Mac). First paint 0.46 s. Largest paint 19.764 s was the pop-up photo; this measure ignores canvas. Layout shift 0.008.

## Mobile
- Same 3D scene with smaller model files. Order changes: sky, kitchen, then the toaster card.
- Heroes stack: sand with text above, picture below, in one rounded shape.
- Product name shrinks to 24px, below the 40px of "FAQs". "Which one fits you?" hides its feature lines.
- Small touch targets are common: 57 of 95 on home. No page scrolls sideways.

## Corners explored
Home, bella, bella PRO, Made Better, shop and four feature pages, three products, news and four articles, recipe list and three recipes, six legal and support pages, the 404 page. Quick look at the other 58 products and 56 recipes. Tried: Shop menu, phone menu, search with a word, filters, colour dots, page numbers, accordions, gallery arrows, comparison slider, picture points, pop-up, Tab and Escape keys, reduced motion. Phone 390px, tablet 834px, wide 1920px.

## Steal this
Tested code for all eight effects: `../effects/46-bella-kitchenware.md`. The four shortest ideas:

**1. Two-beat drawer.** Close to a small lip, wait, then shut. Faster than the original (0.75 s instead of 1.7 s).
```js
const h = drawer.offsetHeight, lip = Math.min(14, h);
drawer.style.height = '0px'; drawer.inert = true;
drawer.animate([
  { height: h + 'px', easing: 'cubic-bezier(.55,.08,.68,.53)' },
  { height: lip + 'px', offset: .45 },
  { height: lip + 'px', offset: .52, easing: 'cubic-bezier(.43,1.15,1,.99)' },
  { height: '0px' }
], { duration: matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 750 });
```

**2. Card that widens without distortion.** The picture is 13px wider than its card; the clip hides the extra strip and opens on hover. The gap between cards must be wider than 13px.
```css
.card  { --more: 13px; flex: 0 0 260px; transition: translate .6s ease-out; }
.frame { width: calc(100% + var(--more)); clip-path: inset(0 var(--more) 0 0 round 12px); transition: clip-path .6s ease-out; }
.art   { transition: scale .6s ease-out; }
@media (hover: hover) and (prefers-reduced-motion: no-preference) {
  .card:hover .frame { clip-path: inset(0 round 12px); }
  .card:hover .art   { scale: 1.1; }
  .card:hover ~ .card { translate: var(--more); }
}
```

**3. Loose, then firm.** Follow the scroll with a speed that rises, and use the frame time so every screen feels the same.
```js
const speed = 7 + 93 * shown;                       // shown and goal run from 0 to 1
shown += (goal - shown) * (1 - Math.exp(-speed * secondsSinceLastFrame));
```

**4. Windows on one canvas.** Fix the canvas behind the page, make the panels transparent, and paint the frame around each panel with a thick `box-shadow` in the page colour. Move the camera down by the scrolled distance.

Also worth taking: give the page the main product's colour, and use one small set of labels as menu, filter and tag.

## Watch out
- No reduced-motion rule was found in the site's own files. Add one from the start.
- White on sand and powder blue is too pale. Black passes on both.
- `/bella-pro/` works through the menu but ended in a black "500" (server error) screen when opened directly or reloaded (seen on 24 December 2026 in an ordinary browser window). A menu click in the first second, before the script was ready, failed too. Test every page by its address, not only by clicking.
- A key listener in the 3D scene stops every key press, so Escape does not close the Shop menu on home. It does on news. Search never closes with Escape.
- Filters and page numbers add no step to the history: the back button leaves the page. One recipe filter has no name and gives "No product found".
- 1.7 s to close an answer is long when people compare several.
- The pop-up is the largest paint and covers the page about 15 s after loading; a gift button then stays on every page.
- "Shop now" and "Buy" often lead to another page of information; the purchase happens at another shop.
- 26 of 141 pages share a default title; no canonical links; recipes carry no recipe data.
- The comparison slider has no keyboard control, and the 404 page has no way back.

## Not verified
- Why `/bella-pro/` fails on a direct visit: likely a mismatch between server page and browser page, not proven.
- Hovers on black buttons, equipment cards and gallery arrows: from the style rules. The others were filmed.
- On the Family Sized shop page only the "New" filter was tried; the others were not. Also not tried: the named recipe filters, the film pause button, dragging the home slideshow, Share buttons.
- Exact time of the page change. The pop-up's arrival varies: one load took over 30 s.
- Speed figures: one busy Mac, one run. Accessibility: automatic and partial, no screen reader.
- Exact product sample colours.
