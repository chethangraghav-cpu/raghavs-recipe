# 41 · Autopilot — investing app's launch site for creators
https://launch.joinautopilot.com/ · captured 2026-12-24 · a dark film you play by scrolling, followed by a plain white document. Made by OFF+BRAND.

Eight effects from it with full code: `../effects/41-autopilot.md`. "From the code" means a value the site's scripts ask for; it was not timed on screen.
Money figures on the site are its own claims; none are repeated as facts here.

## Concept & art direction
- One man, "the Pilot", goes from a dark studio to a phone in his hand, to a car, to a hill above a lake. The visitor drives the film by scrolling.
- Around the film the design stays quiet: one typeface, one weight, near-black, near-white, thin lines.
- A grid of dots and squares ties it together: it breaks up the face, wipes between scenes, builds the 3D bull on Hall of Fame and textures the article pictures.
- The steering wheel is the logo, the loader, the glowing wheel in the car and the "sun" in the footer sky.
- Voice: short commands with a full stop. Flying and driving words. Every main button leads to the same sign-up address.

## Typography
FK Grotesk Regular only (Florian Karsten, all rights reserved, so treat as paid), one 35KB file. Free alternative: Hanken Grotesk, or Inter Tight for a narrower feel. All weight 400, sentence case.

| Role | Desktop | Phone | Line | Spacing |
|---|---|---|---|---|
| Hero word | 140px | 92px | 1.0 | -.06em |
| Statement, big numbers, names | 80px | 38 / 56 / 56px | 1.02 | -.05em |
| Section heading | 56px | 28px | 1.1 | -.05em |
| Page title | 50.4px | 28px | 1.1 | -.05em |
| Medium heading | 32px | 28 or 20px | 1.12 | -.04em |
| Questions, intro text | 22px | 16px | 1.24 | -.02em |
| Body | 16px | 14px | 1.3 | -.01em |
| Header buttons, dates | 14px | 14px | 1.2 | -.01em |

- Size does all the ranking, because weight never changes. The bigger the text, the tighter the spacing.
- Bold in the legal text is faked by the browser: no bold file is loaded.

## Colour
- Dark parts `#0d0d0d`, text `#f1f2f3`. Light parts `#fcfcfc`, text `#0d0d0d`. Menu panel `#181818` at 90%.
- Greys are see-through: 60% for quieter text, 35% black or 40% white for the quietest, 3–4% for fills, 8–30% for lines.
- Green `#3cbe69` appears as the focus outline on buttons; links use pale blue `#dfe5f7`.
- Pictures bring the rest: skin, landscape, chart green and red, and a peach wipe.

## Layout
- 12 columns of 89px, 28px gaps, 32px side margins. Phone: 4 columns, 16px gaps and margins.
- Repeated splits: halves of 688px with a thin line between; a narrow label (337px) beside wide content (1011px); three equal columns.
- Article text is 674px wide. Main sections have 120px on top, 80px on phone.
- Above 1440px everything grows together (base size `clamp(16px, 9.143px + .47619vw, 21.333px)`), about 14% at 1920.
- Home is 19432px tall. The hero (2250px) and the steps (11430px) are about 70% of it.

## Components
- **Header**: logo pill 40×30px, Menu pill, solid "Launch a Fund" button. A 90px strip blurs whatever scrolls underneath.
- **Menu**: the logo pill disappears, the Menu pill takes its place and widens, and a dark panel drops below it. The page stays visible but stops scrolling. The same button closes it; Escape or a click outside does too (from the code).
- **Buttons**: pills 30, 48, 66 or 84px tall; corners about half the height; text plus a small round arrow.
- **Label pill**: 3% grey fill, 60% text, above or beside most headings.
- **Step counter**: three pills; the current one fills as the scene advances.
- **Portrait ring** (Hall of Fame): ten tilted cards turn around a pale, pixelated bull. Drag it or use the arrows.
- **Pilot story cards**: portrait video beside details, neighbours cropped, dots and arrows below. Drag the row, or click the picture to pause. A thin line jumps to a point in the video. Each story keeps its place when you leave it.
- **Phone column** above the footer: one screen sharp, the others blurred.
- **404 page**: one dark screen with a glowing pixel wheel turning, one sentence, one button home, a huge "404".
- **Questions**: thin line above each row; the plus turns into a cross. Only one stays open per page: opening another closes it.

## Motion
| What | Time | Curve |
|---|---|---|
| Buttons: colour, arrow swap, letters rolling | .3s | `cubic-bezier(.215,.61,.355,1)` |
| "Menu" label roll | .45s | `cubic-bezier(.19,1,.22,1)` |
| Logo wheel turns 360° | .9s | `cubic-bezier(.87,0,.13,1)` |
| Heading letters rise from 130% | .55s | `cubic-bezier(.16,1,.3,1)` |
| One blur on the whole heading | .35s | constant speed |
| Blog picture grows 5% | .6s | `cubic-bezier(.215,.61,.355,1)` |
| Text sliding 34px in arrow buttons | .45s | `cubic-bezier(.19,1,.22,1)` |
| Question row opens | .3s | `cubic-bezier(.5,0,0,1)` |
| Plus turns into a cross | .3s | `cubic-bezier(.17,.67,.3,1.33)`, overshoots a little |
| Menu, all parts | about 1.2s | panel .3s, links .45s and 60ms apart (stylesheet) |
| Ticker row, one loop | 30s | constant speed |

From the code (read in the site's main script; 2.4s, 1.4s and 1.8s appear only there, not in the page measurements):
- **Loader**: at least 2.4s. A rounded outline draws itself around the logo, then the tagline flies to its place in the hero (1.4s).
- **Scenes that play themselves**: scrolling into a scene locks the page and moves it to the end of that scene at constant speed, 1.25 to 2.5s each.
- **Dot wipe**: dots grow where the picture's depth is close to a moving front, so near things change first.
- **Smooth scroll**: Lenis closes 6.5% of the gap per frame; off on phones.
- **Page change**: page shrinks to 96%, a rounded frame closes in, a dark cover rises and leaves through the top (.85s each way).
- **Phone column**: holds 1.8s, moves in .6s with a small pull-back.

Reduced motion: letters, loader, counters and carousel become still. The film, the wipes and the self-playing scenes stay.

## Tech
- Webflow for content; the studio's own code on Vercel; shader files and films on a separate Cloudflare host.
- Three.js r184, GSAP 3.15.0, Lenis 1.3.17, Taxi.js (page changes), Mux and hls.js (story videos), Lottie (Monetization phone).
- The film is a video on a WebGL surface. Depth and surface-direction pictures add light, pointer shift and wipes.
- Home: 87 requests, 15,322KB in the test. The main film is 7,019KB of that. Speed was measured on a fast Mac while other tests ran, so treat it as rough.

## Mobile
- Text at the top, picture below, step pills in a row at the bottom. Phones get their own smaller film. The self-playing scenes stay.
- Header becomes a round logo button plus one wide pill holding Menu and the launch button.
- Monetization drops from 11902px on desktop to 4050px, because the held phone scene becomes three simple blocks.
- Upright touch tablets see only a "rotate your device" screen.

## Corners explored
All fifteen pages: Home, Hall of Fame, Monetization, News, FAQ, seven articles, three legal pages. Also the 404 page. Loader, menu, page change, hovers, keyboard focus, 61 controls used one by one (story video, drag, arrows, questions, news filter, menu), ring arrows, phone, tablet, a wide window (1920 across) and reduced motion.

## Steal this (make your own art and words)
Eight complete, tested files are in `../effects/41-autopilot.md`. The short versions:

1. **Letters rise, one shared blur.** Split the heading into `.word > .ch`, number the letters with `--i`, and keep a plain copy for screen readers.
   ```css
   .word { display:inline-block; overflow:hidden; padding:.12em .04em; margin:-.12em -.04em; vertical-align:top }
   .ch { display:inline-block; transform:translateY(130%) }
   .split { filter:blur(.08em) }
   .in .split { animation:clear .35s linear both }
   .in .ch { animation:rise .55s cubic-bezier(.16,1,.3,1) both; animation-delay:calc(var(--i)*var(--gap)) }
   @keyframes rise { to { transform:none } }
   @keyframes clear { to { filter:none } }
   ```
   `--gap` = 260ms ÷ number of letters, kept between 8 and 30ms. With reduced motion, do not split at all.
2. **Scenes that finish themselves.** Sticky stage in a 400vh section; everything drawn from one number, the scroll position. On the first wheel movement, scroll to the next stop at constant speed in about 2s. Let the opposite direction, a key or a touch cancel it. The site does not.
3. **Film on scroll, sharp at rest.** Encode a video with a complete picture every 4 frames, let its time cover .18 of the gap to the scroll position in each frame, and fade in a sharp still once scrolling has stopped for 180ms.
4. **Dot wipe by depth.** Grid 50 cells high, one depth value per cell (0 is far, 1 is near). Dots grow within .25 of a front that travels from near to far. Swap the pictures under the full dots.
5. **Hold and step.** Hold 1.8s, move .6s with `cubic-bezier(.8,-.4,.5,1)`; side cards at 95% with an 8px blur. Add a pause button.
6. **Loader that becomes the page.** Move the real headline to the loading position with a transform, then animate the transform away. Always set a maximum waiting time.
7. **One weight, many sizes.** Pick one regular weight and rank by size only, tightening from -.01em at 16px to -.06em at 140px.

## Watch out
Seen on 24 December 2026; the site may have changed since.

- About 15MB on Home, and inner pages ask for the film files too. The 404 page sent 14.6MB on a first visit. Load such files only where they are used.
- Scrolling is taken over with no way out, also for people who ask for less motion.
- With reduced motion the closing glass bar covers the text of steps 2 and 3.
- When live data failed, the cards showed raw text such as "[Name]". Write real fallback text.
- The quietest grey on white is 2.3 to 1 by calculation; small text needs 4.5. The pale blue focus ring is nearly invisible on white pages.
- Closed menu links can still be reached with Tab.
- The seven articles are all titled "Autopilot" and have no description.
- The news search has no "nothing found" message in its code. The "Article" filter changes nothing, because every item is an article.
- An answer opened near the bottom of the window lands out of sight, and the pressed row jumps when an answer above it closes.

## Not verified
- The page code holds a pop-up with details of a Pilot (someone who publishes a portfolio that users copy). It was not seen: another layer covered the rows that open it. Search results were not seen. Real figures on the story cards were never seen.
- Real loader time on a normal connection, frame rate, and speed on a real phone.
- Whether the loader plays once per tab. Scene and loader times are from the code.
- The exact licence terms of FK Grotesk.
