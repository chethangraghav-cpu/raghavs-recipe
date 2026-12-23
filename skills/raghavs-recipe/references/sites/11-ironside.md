# 11 · Ironside Computers — custom gaming PC shop
https://www.ironsidecomputers.com/ · captured 2026-12-22 · a real store that behaves like a game.

## Concept & art direction
Retro-computer culture around glossy product video: boot screen, mono labels, pixel-art badges, ASCII 404.
Dark charcoal and warm off-white bands; colour comes from the product lighting.

## Typography
| Face | Use | Desktop → mobile | Licence / free stand-in |
|---|---|---|---|
| Architekt (Neubau) | huge display, product names, UPPER | 214px/.8 → 75px, -.02em | commercial → Chakra Petch, Orbitron |
| 26A1 Marund 3000 (variable: `wght` 300–700 + three roundness axes `RND1–3`) | headings, body, `RND2 100` | H1 71px/1 w300 → 45px; 40px; 27px; 18px; 16px | commercial → Recursive, Figtree |
| Astro Mono | UI labels, buttons, prices, UPPER | 13px; 12px; 16px | "free for commercial use" per its file → Space Mono |

Root size is fluid (9.52px at 1440, 62.5% base), so everything scales together.

## Colour
`#1F1F1F` `#000` · off-whites `#F1F1ED #ECEDE9 #E4E4DF` · greys `#262626 #333 #47474A #74767D #A7A7A7` ·
badge yellow `#FFC51C/#FFE45C` · LED glows lime `rgb(173,255,113)`, magenta `rgb(239,135,255)`.

## Layout
12 columns, 19px gutters; radius .5rem almost everywhere; full-bleed bands alternate dark/light; hairline tables.

## Components
- **Boot loader**: terminal lines type out, "boot complete", a pixel square opens the hero.
- **Hero slider**: full-screen product film, giant name with a tag-shaped arrow, progress line, dot pager,
  thumbnail prev/next; slides move sideways.
- **Header**: logo in `difference` blend; moon/sun pill toggle (real light theme); trophy with count; cart; burger.
- **Mega menus**: black panel; active link becomes a white tab with a notch; row of product tiles.
- Side menu (right drawer, blurred page, currency switcher) · cart drawer.
- **Exploded-view PC** that assembles as you scroll (canvas image sequence).
- **Video-filled headline** (letters are windows).
- **Handheld mini-game** ("press start, 10 jumps to win").
- Category cards with a "4 themes" select; hover swaps the plain backdrop for a themed scene.
- Line-drawing PC that turns between three guarantees, with icon tabs and "skip".
- **Quest system**: arrow-shaped yellow drawer of hex badges; badges pop up for behaviour (e.g. staying 30s).
- Footer: hairline link table, a fan video (start / loop / stop clips), newsletter. Reviews with pixel avatars.
- 404: ASCII-art terminal. Product page: big viewer, thumbnail strip, bullet specs.

## Motion
- Signature curve `cubic-bezier(.14,1,.34,1)` (.2 / .4 / .6 / .8s).
- GSAP `expo.inOut` for big moves; hero entrance ease `(.12,1,.24,1)`; some `back.out(2)`.
- Glitch text (cycling characters), blinking caret, falling-snow canvas, floating screens (4.5s ease-in-out).
- Nav hover: a 1px line sweeps across the burger bars (.8s).

## Tech
Next.js, GSAP (ScrollTrigger, SplitText, CustomEase, Draggable), Lenis 1.3.14, DatoCMS, Mux video.
27.6 MB over 220 requests (20.6 MB video, forward and reversed clips for turns).

## Mobile
Logo + cart + burger; black full-screen menu with accordions; cards become rows with selects; game bar kept.

## Corners explored
Boot intro, home, four mega menus, side menu, cart, quest drawer, badge popup, light theme, slider, mini-game
start, card hover, About, Reviews, Affiliates, Sponsorship, a product, 404, mobile + menu.

## Steal this
1. Turn the loader into a fake boot log that matches the product.
2. Reward exploring with badges and a small prize.
3. Scroll-scrubbed assembly shows what you are paying for.
4. One ease for the whole UI.
5. Pair a techno display face with a friendly variable text face.

## Watch out
Heavy video; badge popups can cover what you are doing.

## Not verified
Chat not opened, nothing added to cart or submitted, fan hover and sound not tested.
