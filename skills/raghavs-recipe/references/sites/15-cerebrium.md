# 15 · Cerebrium — serverless GPU infrastructure (developer product)
https://cerebrium.ai/ · captured 2026-12-22 · calm, precise SaaS with one dramatic 3D layer.

## Concept & art direction
Black-plum hero with glossy magenta ribbons, then white rounded "sheets" of clear product proof. Navy text
instead of black; one gradient word per headline.

## Typography
| Face | Use | Desktop → mobile | Licence / free stand-in |
|---|---|---|---|
| ABC Favorit Light (Dinamo) | headlines, w300 | 86px/1 → 45px; 73, 57, 44px; -.025 to -.05em | commercial (CSS calls it "Trial") → Schibsted Grotesk, Geist Light |
| Suisse Int'l (Swiss Typefaces) | body, cards | 15–27px/1.35–1.5 | commercial → Inter, Geist |
| Suisse Int'l Mono | nav, buttons, labels, UPPER | 13px, -.025em | commercial → Geist Mono, JetBrains Mono |

## Colour
Navy `#172B76` · slate `#586490` · pink `#FF488B` → magenta `#E33ADB` (gradient word, CTA) · night `#101421` ·
mist `#EEF2F5` `#DBE5ED` `#CFD7E7`.

## Layout
12 columns, 20px gutters, 40px side padding; 7px radius on nearly everything; sheets with large top radius slide
over the dark hero.

## Components
- Announcement bar · logo whose three bars change length on hover · mono nav in a dark pill.
- Dropdown card with icon rows + full-width pink button; dot button opens a small contact card (page blurs).
- Hero: headline bottom-left, short paragraph and two buttons bottom-right.
- **Sticky feature list** (current item dark, others pale) beside proof cards: benchmark bars, hex-dot world
  map, **typing terminal**, tabbed line chart.
- Security list over a glass sphere · segmented tabs with example cards · case-study rail · two-column arrow
  link list · blog cards · footer with ribbons and a passing light streak.
- **Pricing**: per-second/hour rate table, plans, comparison table, **live cost calculator** (sliders, selects).
- 404: "Page not found… at least latency is low".

## Motion
- Hover background grows in: `::before{transform:scale(.9,.7);opacity:0}` → `scale(1);opacity:.15`,
  `.2s cubic-bezier(.645,.045,.355,1)` (nav and buttons).
- GSAP SplitText heading reveals, `power2/4` eases; cards `translateY(14px)` fade-slide; Swup page fades.
- Sheet/drawer ease `cubic-bezier(.32,.72,0,1)`.

## Tech
Astro 7, React islands, Three.js r183 (WebGPU ready) + post-processing, Draco glTF (38–592 KB), GSAP 3.14,
Lenis 1.3.17, Swup, Swiper, Lottie, DatoCMS. 156 requests, 3.2 MB.

## Mobile
"Menu ::" opens a white card with large links and buttons; feature visuals stack with their captions.

## Corners explored
Hero, home, dropdown, dot menu, Voice use case, Pricing + calculator (moved sliders), About, Blog + article,
Book a demo, Contact, 404, mobile + menu.

## Steal this
1. Show the product as small living widgets, not screenshots.
2. Navy + one hot gradient reads technical yet warm.
3. A slider calculator answers "what will it cost?" on the spot.
4. Three small meshes can carry a whole hero.

## Watch out
The pink has a contrast of 3.2 against white, in either direction: good for a large gradient word, weak for small labels.
Light 300 headlines need size, so do not use that weight below about 40px.

## Not verified
Forms not sent (reCAPTCHA-protected), mobile play button not opened, account pages not visited.
