# 32 · Karma Foundation — charity of the Montréal agency Tux
https://tuxkarma.co/en/ · captured 2026-12-23
White paper cards on a coloured liquid. Website by Tux (footer; site 31), listed in Louis Paquet's portfolio (site 2).

## Concept & art direction
A blurred colour film runs behind every page; mouse, clicks and scrolling cards ripple it. Each project shrinks to a
300px code; point at a letter and a tag shows its word. Photos come in seven soft silhouettes, reshuffled on every load.

## Typography
| Use | Font, case | Size/line, desktop → phone |
|---|---|---|
| Project codes, step numbers | Parabole capitals, -0.02em | 300px/.8 (20.83vw) → 125 |
| Page titles; board names | Parabole mixed with Basis Grotesque Pro (small words, first names), capitals, -0.02em | 190px/.8 (13.19vw); 200px/.8 → both 55 |
| Project statements; card titles (capitals) | Editorial New Light | 50px/1.05 → 32; 30px/1 → 24 |
| Lead text; FAQ questions; body, pills | Neue Montreal | 40px/1 → 28; 26px/1 → 22; 20px/1.5 → 18 |
| Labels | Neue Montreal 500 capitals, .07em | 12px/1 → 12 |

Weight 400, serif 300; phone sizes are fixed minimums. Free stand-ins: Allerta Stencil for Parabole (ECAL Typefaces;
heavier), Instrument Serif for Editorial New, Inter Tight for Neue Montreal (both Pangram Pangram), Hanken Grotesk for
Basis (Colophon).

## Colour
Ink `#181818`, white cards, action blue `#4021FF`; pink `#C65D8B` only in the intro. Film (sampled from screenshots):
orange `#E3472B`, violet `#9C66CA`, magenta `#B04A9D`, navy `#1F4688`. Footer text on white shows the film through its
letters: black on white, parent `mix-blend-mode:lighten`.

## Layout
12 columns (phones 6), 5px gutters and margins, 25px radius. A project is a pair: 3 columns of state and actions, sticky
at 5px, and 9 of content. Project pages stack white blocks with 60px padding.

## Components
- **Header**: 50px white pills; a 7px dot marks a submenu, which drops as more pills.
- **State card**: status, dotted progress bar, topic, three action pills.
- **Button**: on hover (mouse only) its arrow end snaps off as a circle; the word stands still.
- **Overlay** (share, forms, biographies): white right half, blurred page left; the close button, a 50px bar as tall as
  the window, follows the mouse sideways.
- **Photo slider**: the picture fades while its outline morphs into the next silhouette.
- **Board**: 80vw-tall portraits; a "Biography" pill rides on the pointer.
- **Footer**: giant logo; two outlined ovals fill white on hover.

## Motion
| What, trigger | How |
|---|---|
| House curve | GSAP power4.inOut, 1s (slider, FAQ rows .6s), ≈ `cubic-bezier(.83,0,.17,1)` |
| Intro | after 2.5s the white panel leaves upwards, 1.5s, while the tagline travels into the header, turning from pink to white at the panel's edge |
| Ripples, mouse | every 4px a soft 450px ring: scale .7, growing; opacity .55, ×.98 per frame |
| Ripples, click; scroll | 10 rings in .2s; each card drags a wake |
| Header, first scroll | links slide out right, .5s; return at the top |
| Page change | every block leaves by its nearest edge |
| Card → project | row slides left, card widens; .3s later it drops until 270px show and the photo rises behind it |
| Parabole titles | letters in shuffled order: rise 40%, fade in, .3s power4.out, .1s apart |
| Hover | buttons .15s; submenu pills .1s, .05s apart |
| Overlay | panel rises from 100% below, its content from -90% |
| Close bar, Biography pill | 20% of the remaining distance per frame at 60Hz: `x+=(target-x)*.2` |
| Scroll-tied | asterisk turns 760° per card; project photo blurs within 500px |

## Tech
WordPress, GSAP 3.10.1 (ScrollTrigger, MorphSVG), three.js r135, Lenis 1.0.5, own page loader. One WebGL canvas, at half
resolution on desktop (blur hides it), bends a 14.6s, 1.1 MB film with hidden ring pictures. 3.4 MB; 236 requests,
mostly tab-icon frames.

## Mobile
One column; no state card on home. Below 900px the burger widens into a close bar while a white panel unrolls, 1s.
Overlays fill the width, close bar on top.

## Corners explored
Home, three projects, mission, approach, FAQ, 404 (number hangs on the pointer), French, overlays, sliders, keyboard,
phone. Selected text cycles 65 colours in 3.25s.

## Steal this
1. **Liquid ground.** Rings on a hidden canvas bend the colours of a full-screen shader. Paste before `</body>`.
   ```html
   <script type="module">
   import * as T from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js'
   const map = new OffscreenCanvas(480,300), c = map.getContext('2d'), time = {value:0}
   let rings = []
   addEventListener('pointermove', e =>
     rings.push({x:e.clientX/innerWidth*480, y:e.clientY/innerHeight*300, r:50, o:.55}))
   const gl = new T.WebGLRenderer(), tex = new T.CanvasTexture(map)
   gl.setPixelRatio(.5); gl.setSize(innerWidth,innerHeight)
   gl.domElement.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;z-index:-1'
   document.body.append(gl.domElement)
   const quad = new T.Mesh(new T.PlaneGeometry(2,2), new T.ShaderMaterial({
     uniforms:{map:{value:tex}, time},
     vertexShader:'varying vec2 v; void main(){v=uv; gl_Position=vec4(position.xy,0,1);}',
     fragmentShader:`varying vec2 v; uniform sampler2D map; uniform float time;
     void main(){
       float r=texture2D(map,v).r, a=r*6.28;
       vec2 p=v+vec2(sin(a),cos(a))*r*.2;
       vec3 warm=mix(vec3(.89,.28,.17),vec3(.69,.29,.62),sin(p.x*5.+time)*.5+.5);
       vec3 cold=mix(vec3(.61,.4,.79),vec3(.12,.27,.53),sin(p.y*4.-time)*.5+.5);
       gl_FragColor=vec4(mix(warm,cold,smoothstep(-.3,1.,sin(p.x*4.-p.y*3.+time))),1);
     }`})), eye = new T.Camera()
   gl.setAnimationLoop(t => {
     c.globalAlpha=1; c.fillStyle='#000'; c.fillRect(0,0,480,300)
     rings = rings.filter(d => d.o>.01)
     rings.forEach(d => {
       const g = c.createRadialGradient(d.x,d.y,0,d.x,d.y,d.r+=1.5)
       g.addColorStop(.3,'#f000'); g.addColorStop(.7,'#f00'); g.addColorStop(1,'#f000')
       c.globalAlpha=d.o*=.96; c.fillStyle=g; c.fillRect(0,0,480,300)
     })
     tex.needsUpdate=true; time.value=t/3000; gl.render(quad,eye)
   })
   </script>
   ```
2. **Wipe that recolours text.** Two copies of one line: the panel moves up, its inside equally far down. The page needs
   a dark or strong colour, or the white copy is invisible.
   ```html
   <style>
   body { background:#b04a9d }
   .line { position:absolute; top:40vh; left:30px; color:#fff }
   .wipe { position:fixed; inset:0; z-index:9; overflow:hidden; background:#fff;
     animation:up 1.5s 2.5s cubic-bezier(.83,0,.17,1) both }
   .wipe div { position:relative; height:100%; animation:down 1.5s 2.5s cubic-bezier(.83,0,.17,1) both }
   .wipe .line { color:#c65d8b }
   @keyframes up { to { translate:0 -100% } }
   @keyframes down { to { translate:0 100% } }
   </style>
   <b class="line">We plant trees</b>
   <div class="wipe" aria-hidden="true"><div><b class="line">We plant trees</b></div></div>
   ```
3. **Button that snaps.** `<a class="split" href="/more">Discover <span>→</span></a>`
   ```css
   .split { position:relative; isolation:isolate; display:flex; justify-content:space-between; width:300px;
     box-sizing:border-box; padding:0 16px 0 20px; line-height:50px; color:#fff; text-decoration:none }
   .split::before, .split::after { content:""; position:absolute; inset:0; z-index:-1; background:#4021ff;
     clip-path:inset(0 round 25px); transition:clip-path .15s }
   .split::after { left:auto; width:50px }
   .split:is(:hover,:focus-visible)::before { clip-path:inset(0 55px 0 0 round 25px) }
   ```
4. **Card becomes page.** The browser can do it (not the site's method): put this CSS in both pages and `class="card"`
   on the clicked card and on the next page's first block, one per page. Works on a web server, not on double-clicked
   files; browsers without it just change page.
   ```css
   @view-transition { navigation:auto }
   .card { view-transition-name:card }
   ::view-transition-group(card) { animation-duration:1s; animation-timing-function:cubic-bezier(.83,0,.17,1) }
   ```

## Watch out
- No reduced-motion version, no visible focus; submenus need hover: Tab skips them.
- Ripples fade per frame, so faster at 120Hz (inferred).
- Floating logo and burger cover text.

## Not verified
Sent forms (code: thank-you panel, falling stars), donation page, fourth project, Safari, real phones.
