# 02 · Louis Paquet — creative director & designer
https://louispaquet.com/ · captured 2026-12-22 · a whole portfolio as one typeset index page.

## Concept & art direction
Radical restraint: one typeface, one size, one weight, one colour. No images at all. Hierarchy comes only from
position and space. The work list (31 client names) is the portfolio. Whole page is 127 KB in 9 requests.

## Typography
- **Inter** variable (OFL; opsz 14–32, wght 100–900), from Google Fonts.
- Everything: weight **650**, line-height **1.2**, tracking 0, size `max(18px, .9vw, 1.4svh)` set on `:root`.
  It stays 18px until the window is wider than 2000px or taller than 1286px.
- Work names use `text-transform: capitalize`. `font-optical-sizing:auto`, antialiased, `font-synthesis:none`.

## Colour
Warm off-white `#E0DEDA`, ink `#1F1F1F`. Hairlines `color-mix(in srgb, ink, transparent 80%)`.
Variables for red `#8B2635` and green `#D3EFBD` exist but were not seen on screen.

## Layout
- From 1024px: `repeat(3,1fr)` grid, margin and column gap 1.5rem (27px). Header: name | title | empty.
- Each section: label in column 1, content in column 2. Column 3 holds a **sticky footer**: four small black social
  circles (35px) stacked at the right edge, CTA line + underlined email to their left. All of it stays 1.5rem above the window's bottom while the list scrolls.
- Rows of the grid are 100px apart, no rules between sections.

## Components
- **Link row**: name left, thin 16px arrow right, 0.5rem padding *below only*, 1px bottom hairline, then 0.5rem margin.

## Motion
- Ease token `--ease-out-power2: cubic-bezier(.215,.61,.355,1)` (cubic out) used for everything.
- **Underline draw**: `::after` 1px, `scaleX(0)` with `transform-origin:right`; on hover `scaleX(1)`, origin left,
  .5s with .1s delay → draws in from the left, leaves to the right.
- **Arrow swap**: two arrows in a clipped box; on hover main `translateX(200%)`, clone slides in from -200% (.5s, .1s delay).
- Social hover: opacity → .25 (.3s). List items have a 1s opacity transition for entry.

## Tech
Vue + Vite, content from Prismic, no animation or scroll library, no canvas.

## Mobile
Below 1024px: single column, same 18px. Footer becomes a normal block at the end, socials in a row above the CTA.

## Corners explored
Full scroll, hover states, footer, dark-scheme emulation (no separate dark theme: same colours), 404 (host default page).

## Steal this
1. **One-size type system**: pick a strong variable sans at weight 600–650 and use space for hierarchy.
   `:root { font-size:max(1.125rem, .9vw, 1.4svh) }` makes every `rem` grow on big screens. The site writes `18px`;
   `1.125rem` is the same size but also respects a larger text size set in the browser.
2. **Link rows**: line draws in from the left and leaves to the right, arrow is replaced by its twin.
   ```html
   <ul class="rows">
     <li><a href="#">Project one <span class="arrow"></span></a></li>
     <li><a href="#">Project two <span class="arrow"></span></a></li>
   </ul>
   ```
   ```css
   .rows { --out:cubic-bezier(.215,.61,.355,1); list-style:none; margin:0; padding:0 }
   .rows a { position:relative; display:flex; align-items:center; justify-content:space-between; gap:1rem; margin-bottom:.5rem; padding-bottom:.5rem;
     color:inherit; text-decoration:none; border-bottom:1px solid color-mix(in srgb, currentColor, transparent 80%) }
   .rows a::after { content:""; position:absolute; left:0; bottom:-1px; width:100%; height:1px; background:currentColor;
     transform:scaleX(0); transform-origin:right; transition:transform .5s var(--out) }
   .arrow { position:relative; flex:none; overflow:hidden }
   .arrow::before, .arrow::after { content:"→" / ""; display:block; transition:transform .5s var(--out) }
   .arrow::after { position:absolute; inset:0; transform:translateX(-200%) }
   .rows a:is(:hover,:focus-visible)::after { transform:none; transform-origin:left; transition-delay:.1s }
   .rows a:is(:hover,:focus-visible) .arrow::before { transform:translateX(200%); transition-delay:.1s }
   .rows a:is(:hover,:focus-visible) .arrow::after { transform:none; transition-delay:.1s }
   @media (prefers-reduced-motion:reduce) { .rows a::after, .arrow::before, .arrow::after { transition:none } }
   ```
3. **Contact block that waits in the empty column**: it must span all rows and sit at their end, or it has no room to stick.
   ```html
   <main class="index">
     <h2>About</h2> <p>…</p>
     <h2>Latest work</h2> <ul class="rows">…</ul>
     <h2>Courses</h2> <p>…</p>
     <address>Got a project? <a href="mailto:you@example.com">you@example.com</a></address>
   </main>
   ```
   ```css
   .index { display:grid; gap:1.5rem; padding:1.5rem }
   .index > * { margin:0; font:inherit }
   @media (min-width:1024px) {
     .index { grid-template-columns:repeat(3,minmax(0,1fr)); gap:100px 1.5rem }
     .index > h2 { grid-column:1 }
     .index > h2 + * { grid-column:2 }
     .index address { grid-column:3; grid-row:1 / span 3; /* 3 = number of sections */ align-self:end; position:sticky; bottom:1.5rem }
   }
   ```

## Watch out
Only one heading (h1), and the four social links have no text or label for screen readers. No images of the work, so it relies on reputation.
The header grid has a 1rem gap and the content 1.5rem, so the title sits 3px left of the column below it: use one gap.
In one load the first painted list differed in order from the final one (prerendered text, then CMS data).

## Not verified
Entry fade timing (too quick to film). Course links not opened (external). Reduced motion; Safari, Firefox, real phones.
