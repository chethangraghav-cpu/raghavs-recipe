# 52 · Apple — product pages, shop and brand site
https://www.apple.com/ · captured 2026-12-29 · Apple's US site: a calm shell of type and grey around large product films, made by its in-house team.
Ten effects from it with full code: `../effects/52-apple.md`.

## Concept & art direction
- The product is the only loud thing. Everything around it is white, pale grey or black, one typeface and one blue.
- Each product page follows the same order: opening, highlights, a closer look, chapters, reasons to buy, comparison, environment, small print.
- Headlines are short statements that end in a full stop. One sentence on the card, the full story behind a plus sign.
- Awards: D&AD Black Pencil 2010 for the site, Webby 2026 for the iPhone 17 Pro page.

## Typography
| Role | Font | Desktop (1440) | Mobile (390) |
|---|---|---|---|
| Largest headline | SF Pro Display 600 | 96px / 1.04, -.015em | 48px |
| Chapter headline | SF Pro Display 600 | 80px / 1.05, -.015em | 48px |
| Tile headline | SF Pro Display 600 | 56px / 1.07, -.005em | 32px |
| Section heading | SF Pro Display 600 | 48px / 1.08, -.003em | 32px |
| Card heading | SF Pro Display 600 | 28px / 1.14, +.007em | 21px |
| Body | SF Pro Text 400 | 17px / 1.47, -.022em | 17px |
| Menu, small print | SF Pro Text 400 | 12px / 1.33, -.01em | 12px |
- After the slash comes the line height; em values are the letter spacing. Large text is pulled together, 28px opened a little, 17px tightened again.
- Two weights carry nearly everything. Key phrases are black or white inside grey text.
- Licence: Apple's own typeface, not for other websites. Free alternatives: Inter, Geist, Public Sans, or `system-ui` for the visitor's own system font.

## Colour
- White #ffffff · pale grey #f5f5f7 · near-black #1d1d1f · black #000000 · quiet grey #86868b · text grey #6e6e73.
- One action blue, #0071e3, on under 0.1% of the measured area. Links #0066cc on light, #2997ff on dark.
- Accents come from the product; the environment page adds green #00d959.
- White on the blue button reaches 4.70 to 1. Grey #86868b on white reaches 3.62; small text needs 4.5.

## Layout
- Content 1260px wide at 1440, plain facts and footer 980px. Side margin 90px.
- Above a section 144px, tablet 120px, phone 112px.
- Cards: radius 28px, gap 20px, almost no shadow.
- Type and spacing step down at 1068px and 734px.

## Components
- **Main menu**: 44px bar, 80% pale grey, page behind blurred by 20px. A full-width panel opens under each word.
- **Product bar**: 1044 × 64px, rounded and floating on iPhone pages, full width elsewhere. Name, links, Buy.
- **Buttons**: fully round, 44px high with 17px text, 36px with 14px. Filled blue or a blue outline.
- **Highlights gallery**: 1260 × 612px cards with dots and a pause button.
- **Viewer**: a large product with pills 56px high beside it.
- **Pop-up**: 816px wide over a blurred, darkened page.
- **Order options**: radius 12px, 2px blue line when chosen.

## Motion
- **House curve**: `cubic-bezier(0.4, 0, 0.6, 1)`.
- **Hover**: button colours change at once. Whole-card links grow by about 1.5% in 0.3s.
- **Menu**: the panel grows in 0.254s.
- **Arriving text**: fades in over 0.9s and rises 30px in 0.7s, items 0.15s apart, once only.
- **Pinned scenes**: the section stays still while the scroll moves a film. The longest lasts 5400px, on MacBook Neo.
- **Page change**: normal loading, no cover. Scrolling is the browser's own.
- **Reduced motion**: pinned scenes become normal rows, the opening shows its last picture.

## Tech
Apple's own scripts and scroll engine on product pages, Next.js with React on the Mac overview, Vue on compare and environment, React in the shop. Three.js 165 draws the iPhone in 3D.
Home: 101 requests, about 4.7 MB. MacBook Neo: about 33.8 MB, a third of it one scroll film.

## Mobile
- One column, no sideways overflow on any recorded page.
- Openings are recomposed, not cropped: on iPhone 18 Pro the letters P, R, O stand on top of each other.
- Pinned scenes stay, with text above the picture. Viewer pills run sideways.
- The menu fills the screen in 0.422s with rows of 28px text.

## Corners explored
Home, line-ups for iPhone and Mac, 11 product pages, iOS, Apple Intelligence, environment. In part: accessibility, store, comparison and one order page up to "Continue". Menu, search, bag, galleries, pop-ups, keyboard focus, reduced motion, four window widths.

## Steal this (your own words, pictures and colours)
1. **Menu that unfolds in a wave**: the panel grows in .25s; links start 4px higher, fade in for .32s and follow each other by 20ms; the page behind blurs by 20px.
2. **Gallery with a control that splits in two**: one circle rises 180px, then parts into a 192px pill of dots and a 56px pause button; the current dot stretches from 8 to 48px and fills in 6.15s.
3. **Product bar that comes loose**: past the opening, a 64px bar drops in over .4s with name, links and Buy; its panel opens in .4s, the buy part .25s later.
4. **Pills that open into explanations**: a 56px pill grows into a text card on a spring (stiffness 100, damping 14); old text out in .3s, new text in over .6s after .25s.
5. **Frosted sheet over a still picture**: a full-screen photo stays for about 950px of scrolling while a sheet, 80% near-white with a 20px blur, slides over it with the text.
6. **Picture that steps back into its screen**: a photo fills the window, then shrinks from about 2.3 to 1 while pinned for 950 to 1750px, until it sits in the device.
7. **Card that opens the whole story**: one sentence and a plus sign; the card grows by 1.5% under the pointer in .3s; the window is 816px wide, radius 28px, page behind blurred by 20px.
8. **Questions that lead to a price**: one question at a time, a 2px line round the answer, the page moves on by itself, and the price in the bar rolls over in .5s.
9. **Comparison whose names stay in view**: three drop-downs, with names and prices fixed above a very long table; a dash where a feature is missing.
10. **Switch whose words change colour at the edge**: the pill slides in .32s; the old word changes in .12s, the new one in .16s after a wait of .16s.

## Watch out
- **Do not copy the page.** Apple's guidelines forbid imitating its "web site design, logos, or typefaces": https://www.apple.com/legal/intellectual-property/guidelinesfor3rdparties.html
- Its site terms claim the look and feel and bar automatic copying: https://www.apple.com/legal/internet-services/terms/site.html
- The San Francisco typeface may not be used for other websites: https://developer.apple.com/fonts/
- So take the principles, proportions and pacing, never the page.
- Observed faults: no "skip to content" link was found, some controls have no name for screen readers, and 6 to 11 small animations still ran with reduced motion on.

## Not verified
- Exact opening time of the pop-ups.
- Whether Escape closes the search panel.
- Behaviour in Safari and on a real iPhone; the phone view was a narrow Chrome window.
- Loading speed for normal visitors, and contrast of text over pictures.
