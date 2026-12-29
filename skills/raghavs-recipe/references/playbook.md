# Playbook: what these sites share, and how to build your own

Drawn from the notes on 52 sites in [sites/](sites/). Site numbers are in brackets, e.g. [23] = `sites/23-edifis.md`.
Figures come from the 49 sites that could be measured live: 07 never ran, 05 only as an archived copy, and 42 asks scripts to
stay out. The recipes are original code and run in [recipes.html](recipes.html). Sites 39 to 52 were studied in much more depth;
104 more effects from them, with full code, are in [effects/](effects/).

## 1. Ten decisions that make a site look designed

1. **One idea, repeated until it is the brand.** Building footprints cut every label, menu and page change [23]. Two dots from
   a logo become loader, menu icon and hover [21]. A logo's keyhole becomes the camera [29]. Everything behaves like folded
   paper [35]. One metal ring is the home page and its menu [44]. Choose yours before choosing fonts.
2. **One or two typefaces.** So do 32 of 49 sites; a third is usually for labels or accents. Mixing serif and sans in one
   line? Set the smaller-looking one larger, here 1.2 times, until both look equally tall [29].
3. **A huge jump in size.** The largest type is about nine times the body size, not two or three.
4. **Medium weight, not bold.** On 31 of 49 sites the largest type weighs 400–500; size makes the hierarchy. Exceptions go
   all the way to 900 [14][16][50], down to 100–300 [05][06][20][33], or mix both in one line [49].
5. **Tight big type, relaxed small type.** Line height .8–1 for headlines, 1.2–1.45 for text. Letter-spacing belongs to the size
   too: one site gives every step its own, tight below 18px, slightly open from 19 to 32px, tight again from 48px [52].
6. **Not quite white, not quite black.** Paper such as `#F3F2EC`, ink such as `#131313`, or an ink tinted navy or green.
7. **Colour is assigned, not sprinkled.** One accent in total [03][18][31][39][52], or one colour per product, section or type of page
   [04][14][20][27][30][43]. Or none, so that only the work has colour [48]. It can even carry data: one hue per feeling [24].
8. **One easing curve for everything**, one overshoot curve for playful moments, three durations.
9. **The first screen acts out the story.** Loaders turn into the logo [19][21][23]. Scattered cards file themselves into a
   tidy wall [38]. You see your name on the mountain before any form asks for it [34]. A griddle floats down on balloons and lands
   in a 3D kitchen [46].
10. **Something waits at the end.** A game under the footer [12][20], a giant wordmark [13][14], a burst stone that closes
    again [51], a scene behind a typed word [43], a 404 worth finding.

## 2. Numbers to start from

| At 1440px wide | Typical | Middle half of the sites | Extremes | Sites |
|---|---|---|---|---|
| Largest type | 144px | 62–187 | 18 to 575 | 49 |
| Body text | 17px | 15–18 | 13 to 22 | 49 |
| Largest ÷ body | 9× | 4–13× | 1 to 30 | 49 |
| Largest type on a phone (390px) | 60px (47% of desktop) | 40–85 | 18 to 234 | 49 |
| Line height, largest | 1 | .9–1.1 | .75 to 1.33 | 47 |
| Line height, body | 1.3 | 1.2–1.5 | .85 to 3.5 | 47 |
| Letter-spacing, largest | 0 | −.02–0em | −.06 to +.2em | 49 |
| Page length | 12 screens | 9–15 | 3 to 23 | 40 |
| Page weight | 6.5 MB | 3–14 | .1 to 81 | 49 |

Measured by script on each main page, then cleaned of cookie banners, so only a guide: "body" is the most frequent small text,
sometimes a button label (both line-height extremes), and type in a closed menu is missed [36].

Common breakpoints: 768 (29 sites) and 1024 (23), then 1025 (11), and 480, 992 and 1280 (10 each). Most-used timings: .3s, then .2, .4 and .6s in CSS;
1 and .5s in scripts.

## 3. Starter tokens
```css
:root{
  --paper:#f4f3ef; --ink:#16171a; --muted:#6b6a65; --accent:#ff4a21; --line:color-mix(in srgb,var(--ink),transparent 82%);
  /* one design pixel: scales with width AND height, so nothing overflows on a short laptop */
  --px:min(100vw/1440, 100svh/810);
  --display:clamp(56px, calc(160*var(--px)), 260px);      /* line-height .95; letter-spacing -.02em; weight 450 */
  --title:clamp(36px, calc(72*var(--px)), 120px);          /* line-height 1 */
  --lead:clamp(20px, calc(28*var(--px)), 44px);            /* line-height 1.25 */
  --body:clamp(16px, calc(18*var(--px)), 24px);            /* line-height 1.35 */
  --label:clamp(12px, calc(13*var(--px)), 16px);           /* uppercase */
  --gap:clamp(10px, calc(20*var(--px)), 32px); --radius:8px;
  --out:cubic-bezier(.215,.61,.355,1); --in-out:cubic-bezier(.645,.045,.355,1); --pop:cubic-bezier(.34,1.56,.64,1);
  --fast:.2s; --base:.4s; --slow:1s;
}
```
Keep the pixel minimum in every `clamp()`: text sized only by the window ignores browser zoom [28].

## 4. Free typefaces by mood
| Mood | Big type | Small type | Look at |
|---|---|---|---|
| Quiet luxury | Cormorant Light or Marcellus, capitals, `.15em` | Inter | 05 |
| Modern luxury | Albert Sans 400 with Marcellus in one line | Albert Sans 600 | 29 |
| Fashion magazine | Instrument Serif or Bodoni Moda, roman + italic | Figtree | 03, 22 |
| Adventure magazine | Barlow Condensed 500, capitals | Inter | 28 |
| Swiss and architectural | Inter Tight 400, capitals, line .9 | Geist Mono labels | 23 |
| Precise developer tool | Geist or Schibsted Grotesk, light | Geist Mono labels | 15 |
| Friendly product | Outfit 500, `-.02em` | Outfit | 08 |
| Characterful plain | Inter 500, `-.06em` | Inter `-.04em` | 10 |
| Loud poster | Archivo 900, or Big Shoulders capitals | Hanken Grotesk | 09, 16 |
| Storybook | Anton or Passion One, line .8 | Figtree | 12, 14 |
| Children, sport, toys | Fredoka 600 or Rubik 900 | Poppins or Inter | 17, 36 |
| Retro game | Chakra Petch | Space Mono | 11 |
| Science fiction | Saira ExtraLight, capitals, `.2em` | Nunito Sans 300 | 06 |
| Handmade | Amatic SC 700 | Nunito | 01 |
| Intimate documentary | Playfair Display 400 | Inter Tight, Roboto Mono labels | 24 |
| Heritage | Source Serif 4, light | Hanken Grotesk | 35 |
| Calm advice | Newsreader Light or Aleo | Inter or Hanken Grotesk | 37, 38 |
| Calm architecture | Inter Tight 400 | Hanken Grotesk | 25 |
| Deadpan and comic | Archivo Narrow 400 with Instrument Serif | Arimo 700 | 26 |
| Earthy, hand-cut | Fraunces | Roboto Mono | 27 |
| Racing and elegance | Mona Sans 700, capitals, with Playfair Display words slightly larger | Mona Sans | 39 |
| Big statement in a dark room | Anton or League Gothic | Host Grotesk, or JetBrains Mono for labels | 44, 50 |
| Office humour | Hanken Grotesk 400, huge capitals, line .8 | Newsreader for questions | 43 |
| Workspace and code | Archivo at its widest, 700, capitals | Hanken Grotesk, DM Mono labels | 47 |
| Artist's studio | Hanken Grotesk 400 | Geist Mono, small capitals | 48 |
| Friendly kitchen | Outfit or Jost 700 | the same | 46 |
| Quiet product film | Manrope 500, only the very largest words thinner (300) | Manrope, Azeret Mono labels | 45 |
| Clear product shop | Inter 600, sentence case, line 1.05–1.15 | Inter 400, 17px | 52 |
| Nothing but text | Inter 650, one size for everything | the same | 02 |

## 5. Colour schemes worth copying as ideas
- **Paper, ink and one shout**: greige + vermilion [03]; off-white + acid green [18]; orange kept for menu, contact and
  footer [31].
- **Tone on tone**: background, object and text from a single hue [05]; text in a darker shade of its own tile [17].
- **A world per product**: change one variable and the button, sticker and background follow [04][20][14].
- **Tinted ink**: navy or deep green text looks softer than black [08][15][21][23].
- **Each item brings its own light**: one gradient per letter, and background, labels and buttons follow it [24].
- **Dark stage, painted object**: everything wireframe, only the product in yellow [06].
- **White cards on moving colour**: a blurred film runs behind every page [32].
- **The page in the colour of the product**, with strong colour only as whole blocks [46].
- **Everything grey except the work**: walls, buttons and text stay neutral, the paintings bring the colour [48].
- **One hue for a whole world**: all of it dark blue, only the object is bright [45].
- **One colour that only says "press here"**: links and buttons are blue, all else is black, white or pale grey, and the tint of a
  page comes from its product [52].
- **Light instead of boxes**: a soft glow behind the text changes its colour from block to block [50].

Check text contrast: at least 4.5 for small text, 3 for large. Popular pairs that fail: white on yellow, pink, orange or tan;
sand on beige [37]; mid-grey on cream.

## 6. Layouts that recur
- 12 columns, 10–30px gutters, margins of 10–50px. Text often starts in the right half and leaves the left empty [19][23][30].
- Rounded tiles with 10px gaps [17]; or square corners and hairlines [23]. Pick one kind and keep it.
- Titles inside an empty grid cell, so items flow around them [22].
- Navigation somewhere unusual but fixed: a column on the right [18][28], a bar at the bottom [13], four corners [06].
- Sheets with round top corners that overlap: each unfolds as you reach it [35], or darkens as the next covers it [38].
- A pair: a narrow card with state and actions stays, the wide content scrolls [32].
- One full-screen scene per idea [04][05], or one scalable poster [34].
- A ruled frame: fixed rails left and right, 1px boxes [27], tiles that share their lines [26].
- The same items twice: a playful view and a plain list [24][25][31].
- A film first, a quiet document after: spend the drama in the first screens, then let people read [41][44].
- Cards like papers on a desk: drag, fold, and one button that puts everything back [47].
- Room for the hero object: sections of 130% of the window with the text on one side [49].
- Two widths on one page: 1260px for pictures and cards, 980px for facts, tables and small print [52].
- Three depths: a gallery for people with one minute, chapters for ten, windows and footnotes for those who want proof [52].
- The page as an instrument: corner brackets, a section track, a status line [50][51].

## 7. Motion
| Job | Curve | Time |
|---|---|---|
| Hover, colour, small moves | `cubic-bezier(.215,.61,.355,1)` (ease-out cubic, the most common: 22 of 49 sites) | .2–.6s |
| Things entering | same, or `cubic-bezier(.22,1,.36,1)` for a longer glide | .6–1s, 60–100ms apart |
| Curtains, menus, page changes | `cubic-bezier(.645,.045,.355,1)` (16 of 49), or `cubic-bezier(.83,0,.17,1)` for a harder start and stop [32] | .6–1.2s |
| Playful pops | `cubic-bezier(.34,1.56,.64,1)`; sites use `(.17,.67,.3,1.33)` [08][10] and `(.17,1.38,.35,.96)` [21][35] | .3–.75s |
| Endless drift | `linear` for marquees (35–60s), `ease-in-out` for floating (3–14s) | loop |

- 40 of 49 sites use GSAP, mostly `power2.out` to enter and `power2.inOut` or `power4.inOut` to travel.
- Text arrives by line, word or letter from behind an edge. Letters can start apart and still land together [29].
- Tie a photo to the scroll with a steep curve: a slit bursts open [30].
- Move a frame and its photo in opposite directions: the photo stands still while it is uncovered [37].
- One number runs the scene: turn the scroll into 0 to 1, close 5 to 10% of the gap per frame, and let camera, parts and
  words all read it [41][45][48][49][51].
- Spend the big moment in the first screen, stay quiet while people read, and close it at the thing you want them to do [51].
- Small things may blink, large things should glide [50]. A hover that waits 200ms ignores a pointer passing by [44].
- What people press answers in .25–.4s, colour under the pointer at once; only large pictures take close to a second [52].
- A film that follows the scroll needs a still picture behind it, and a plain section in its place when it loads too slowly [52].
  Tested code: `real-subjects.md`.
- An object that turns or changes as you scroll must be a real photo or 3D model, and must never jump or stick between
  pictures. Method and code: `real-subjects.md`.
- Smooth scrolling is usually Lenis (26 of 49) or home-made. It is optional.
- Always answer `prefers-reduced-motion`: show the final state, stop loops, in scripts as well as CSS. Better still is a
  visible "Stop animations" button that is remembered [26]; [09] has a pause button.

## 8. Where to look for each part
| Part | Best examples |
|---|---|
| Loader | becomes the logo 19, 21, 23 · boot log 11 · ring in the scene 01 · blobs 03 · skewed curtain 07 · logo becomes a window 39, 50 · headline flies to its place 41 · curtain lifted from below 43 |
| Hero | keyhole 29 · peephole 34 · cards that tidy themselves 38 · words that melt into the next 27 · liquid film 26 · pinned initials 25 · 3D object 12, 15, 20 · type only 02 · name around a portrait 03 · second picture painted on by the pointer 39 · film on scroll 41 · object between the words 43 · ring as menu 44 · product lands in its room 46 · a room you walk through 48 · burst and close 51 · frosted sheet over a still picture, picture that steps back into its screen 52 |
| Menu | cut-out shapes 23 · wave 12 · split screen 19 · tilted card 14 · panels 21 · dimmed words 05 · drawer in two beats 28 · giant words 31 · toy cars to push 36 · tile wall the first scroll teaches you 40 · pill that widens 41 · glass bar that grows 45 · the scene steps back 51 · links in a wave, product bar that comes loose 52 |
| Button | hinge 23 · press-down 20 · dots beside the label 21 · stretch 12 · fills from where the mouse enters 30 · arrow snaps off 32 · hold to dive in 06 · rides along the whole hero 26 · brackets at both ends 47 · corner marks that slide along the words 51 · two parts that split 50 |
| Moving text | several directions 28 · inks in as you read 13 · weight follows the scroll 33 · decoding 31 · squashing word swap 37 · photos as words 35 · block wipe 39 · letters from below and above 43 · soft wipe 45 · scramble 47, 48 · bad signal 50 |
| Cards | opens into a full page 24, 32 · dealt away 14 · stacked and rotated 10 · notched 17 · collector box 04 · hover changes the neighbour 35 · widen and push the neighbours 46 · drag, fold, reset 47 · cut corners with a real outline 51 · one sentence, the story in a window 52 |
| Lists | portrait on hover 18, 30 · active row grows 23 · scroll-spy 09, 15 · numbered rows, picture side alternating 16 · pictures fly from list to grid 31 · row floods with colour, photo follows 39 · a line runs from the chosen name to its panel 50 |
| Gallery | sideways row and endless draggable wall 25 · moving photo rail 22 · outline morphs between photos 32 · photo flies into the next section 37 · ring of portraits 41 · loose grid with holes 48 · cards to drag and turn 50 · control that splits in two, its dot is the clock 52 |
| Form | one question per step 24 · ruled rows 27 · one sentence with fields inside 31 · sign that spells your name 34 |
| Product page | object on the seam between photo and text 26 · configurator 12 · colour chips 21 · buy card that waits 28 · typeface you can test 33 · buy card that stays beside the story 43 · labels on a 3D object 45 · table that compares it with related products 46 · pills that open into explanations, one page order for every product 52 |
| Tools | price estimator 10 · cost sliders 15 · filters as plain text 19 · list and map linked 35 · type toolbar, colour squares, pictures you resize 40 · logo filter 51 · questions that lead to a price, comparison whose names stay in view 52 |
| Page change | shapes fill the screen 23 · weave 30 · torn paper 36 · card deck 08 · triangle wipe 14 · rising soil 27 · page shrinks to a card 38 · giant figure 39 · frame that closes in 41 · new page rises 43 · dive into the ball 44 |
| Footer | game 12, 20 · two-tone logo 23 · wordmark of people 14 · logo as a window 29 · tab on a glow 39 · column of phones just above it, one sharp 41 · logo in slices 50 |
| 404 | floating toys 09 · melted page 12 · ASCII 11 · a joke in the brand's voice 19, 22 · menu tiles in a pile 40 · glowing wheel 41 |

## 9. Recipes
Each one is running, with its code, in [recipes.html](recipes.html).

1. Fluid type from a design artboard [13][17][21][34][36]
2. Lines that rise from behind an edge [04][18][19][35][38]
3. Bar-then-text reveal [23]
4. Underline that enters left and leaves right [02]
5. Arrow and label swap [02][06][18][34][35]
6. Hinge button [23]
7. Press-down button [20]
8. Photo that grows out of a sentence [13]
9. Notched photo with soft inside corners [17]
10. Footprint labels with `clip-path` [23]
11. Stacking cards [10][14]
12. Letters filled with a picture [11][18][29]
13. Two-tone logo at a section edge [23]
14. Breathing gradient without WebGL [19]
15. Dimmed siblings [05][07]
16. One colour variable per section [04][14][20]
17. Peephole that opens to full screen [34]
18. Woven page change [30]
19. Torn paper page change [36]
20. Ring that fills before the next page [36]

**104 more** are complete pages in `effects/NN-name.md`, one file for each of the sites 39 to 52 (42 has none).
Good first picks: block reveal for text and a menu with a curved edge [39], a button that squashes as it travels [40], an object
between the words [43], a title that opens from its centre [44], soft-close panels [46], cards you can move and send home [47],
a button that splits [50], a menu that makes the scene step back [51], a gallery whose control splits in two [52].

More code is in the notes: keyhole [29], pictures that fly between layouts [31], unfolding sheets [35], word swap [37],
folder tabs [38].

## 10. Mistakes these sites make
- **Hiding content behind an entrance.** Pages stay blank until a script runs, about 7 seconds in one test [36]. Show text
  first, animate second.
- **Weight.** Autoplaying video takes some past 50 MB [08][19][21][31]. Use one short loop, a poster image, and nothing on
  phones. One site offers slow connections patterns instead of photos [30].
- **Pale text**, such as thin 10–13px grey on a mid-tone, or mid-grey on white at 3.6 to 1 [52].
- **Taking over.** One gesture = one screen only works with few screens and a visible menu. Wheeling past the end should not
  open the next page by itself [31][36].
- **Forgetting the keyboard.** Escape leaves panels stuck or does nothing [24][25][29][39][44][47][51]; swatches, sort buttons and
  galleries cannot be used from the keyboard [40][44][48]; Tab skips the hero [27]; the focus
  ring is gone [29][32][33][37]. A good example: every menu word has its own small button that shows when the keyboard reaches it [52].
- **Fake or sticking objects.** An object drawn in code looks cheap, and swapping photos of different objects looks like a
  jump. Use the real thing and blend it: `real-subjects.md`.
- **Half a calm version.** 30 of 49 sites mention reduced motion in their CSS, yet none from 28 on that could be opened calms everything:
  scripted movement usually carries on. The closest is [52]: still pictures instead of scroll films, plain sections instead of pinned ones.
- **Trusting that media will load.** Every video of one site now returns an error and leaves a hole [27].
- **Forgetting the dull pages.** Default 404s [16][43], a blank one [45], dead menu links [38], dates that read
  "INVALID DATE" [47], a page that works from the menu but crashes when opened by its address or reloaded [46]. Test every
  page all three ways after each change.
- **Covering the page.** A sign-up window opens about 15 seconds after loading, even on top of an error page [46]. Let people finish
  what they came for.
- **A loader without a limit.** A counter that stands at 0 looks broken [50]. Show the page once the first screen is ready.
- **3D everywhere.** Even legal pages load the 3D code [39][44][47]. Load it only where something is drawn.
- **Print nobody can read**: 6 to 8px labels [39][45][47][49][50]. Keep 12px as the floor, also when type scales with the window.
- **Fonts.** Most typefaces here need a paid licence. Use the free stand-ins.

### How a copied effect usually breaks
- **Tried on a wide window only.** Twelve wide letters overflow a phone [34]. Test at 390px, by touch, and in a low window.
- **A needed condition left unsaid.** A sticky card needs `align-items:flex-end` [28]; `overflow:hidden` on a parent stops
  sticky; a script must come after its HTML.
- **Text hidden from keyboard and screen readers.** Splitting a title into letters can lose the heading [34]. Keep the
  sentence in the heading's `aria-label`, use real buttons and links, and take closed panels out of the Tab order.
- **No reduced-motion version.** Add it when you paste the effect, then switch the setting on and look.
