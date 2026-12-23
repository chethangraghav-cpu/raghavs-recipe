# 22 · Afterglo — sexual-wellness shop (Montréal)
https://www.myafterglo.com/ · captured 2026-12-22 · an intimate-goods store designed like an art magazine.
Design by Louis Paquet (site 2), code by Domaine Public & Luc Lapierre.

## Concept & art direction
Warm paper, still-life photography and a condensed serif make a sensitive category feel calm and grown-up; the humour
lives in small places (a "(Vibes)" mode, the 404 line). The logo is three plain shapes (triangle, two circles) that
reappear as giant black forms.

## Typography
| Use | Font | Desktop → mobile |
|---|---|---|
| "FEEL YOUR (BEST) SELF" | Cardinal Fruit 400, UPPER | 187px/1 → 97 |
| Hero + "Featured" | Aeonik 500 | 132px/.9 → 78 |
| Editorial statements | Cardinal Fruit 400 | 54px/1.1 → 29 |
| Category heads | Aeonik 500 | 50px/.8 → 33 |
| Asides "(Best)" | Cardinal Fruit italic | 42px |
| UI and body | Aeonik 400/500 | 15px/1.3; tags 12.5px UPPER |

Aeonik (CoType) and Cardinal Fruit (Production Type) are commercial. Stand-ins: General Sans or Switzer + Instrument Serif.
Parentheses are a house device: "(Best)", "(Vibes)", and pill-shaped labels set inside a serif sentence.

## Colour
Paper `#F3F2EC` · ink `#131313` · product card `#E3E4DF` · stone `#CBC9BD` (journal section) · coral `#F68E6D`
(announcement) · powder blue `#7FAAD2` (chat, "best seller") · soft peach radial blurs.

## Layout
Editorial: 4-column product grid with one 2×2 feature tile; category titles and arrows sit **inside an empty grid cell**;
indented first lines; torn-paper edge between sections.

## Components
- Two-row header (logo + icons / categories + secondary links); compact shape-logo once scrolled; coral promo bar with ×.
- Dropdown: link list beside a preview photo of the category.
- Search: black bar that drops under the header.
- Cart drawer: empty state plus a house-product upsell card.
- Product card: photo on grey, name, type, price, stock/favourite tag.
- Product page: thumbnail rail, big photo, serif "What is it", colour dots, "Drop a hint" share link, stepper, black
  button, accordions.
- Journal grid with mixed image sizes, author and date.
- Footer card floating on an animated warm gradient video; arrow-only email field.
- **404**: a product floats at the edge, "…vibrated itself out of the interwebs", huge tilted "Page not found".

## Motion
| What | How |
|---|---|
| Hero | photo rail scrolls sideways, CSS `50s linear infinite` |
| Curved hairline | joins the headline to the subline |
| Figures | `.6s cubic-bezier(.38,.005,.215,1)`, fade delayed `.2s` |
| Blurred circles | drift on 10s and 14s ease-in-out loops |
| Nav underline | `::before` scaleX 0→1 |
| Big serif words | move at different scroll speeds (Locomotive) |
| "(Vibes)" | switches on a buzzing product and a "Stop vibrating" pill |

## Tech
Shopify, Vue, GSAP 3.6 (ScrollTrigger, SplitText), Locomotive Scroll, Swiper. Only 3.6 MB for 380 requests.

## Mobile
Full-height photo rail, serif menu with "+" accordions and two-column sub-links, category rows with arrow boxes,
two-up products.

## Corners explored
Home, New, Art, a product page, Community, Help & FAQ, 404, dropdown, search bar, cart drawer (opened empty), Vibes mode,
mobile menu with accordion.

## Steal this
1. Put section titles and arrows in a grid cell so products flow around them.
2. A serif sentence with inline "(badge)" labels instead of a feature-icon row.
3. A playful opt-in mode tied to the brand, with an obvious off switch.
4. Turn the logo's shapes into large section furniture.

## Watch out
Images lazy-load behind spinners on collection pages.

## Not verified
Nothing added to the cart, no email sent; chat widget not opened.
