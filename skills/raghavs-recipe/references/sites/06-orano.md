# 06 · Orano "Innovation" — nuclear fuel-cycle group's tech showcase
https://www.orano.group/experience/innovation/en (+ /fr) · captured 2026-12-22 · four technologies told as a
holographic 3D tour: Protect (gamma camera on a rover), Validate (AR checks), Training (crane simulator),
Investigate (mining drones).

## Concept & art direction
"Blueprint hologram": glowing white wireframes on near-black navy, and only the product is painted yellow.
Data-glitch transitions, thin wide-tracked capitals, sound everywhere.

## Typography
| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Home and chapter titles, menu items, pull quote | Blender Pro Thin 100 (paid) | 50–52px / 1.1–1.2, .2em, UPPER | home 40px, .12em; chapter 37px, .15em |
| Big figures ("USB 300") | Blender Pro Thin | 65px / .9, no tracking | |
| Buttons | Blender Pro Medium 500 | 16px, .1em, UPPER | 15px |
| Kickers ("Scroll to discover") | Nunito Sans ExtraLight 200 (OFL) | 14px, .2–.25em, UPPER, yellow | |
| Top bar labels | Nunito Sans ExtraLight 200 | 12px, .15em, UPPER | hidden |
| Body | Nunito Sans Light 300 | 16px / 1.8, `#CFCFCF` | 14px / 1.6 |
| Footer micro | Nunito Sans 300 | 10px, .15em, UPPER | |
Free stand-ins for Blender Pro: Saira ExtraLight or Rajdhani Light.

## Colour
Ground `#05070F` · white · body `#CFCFCF` · muted `#8E8E8E` · accent `#FFE600`. The open menu recolours the whole
world electric blue. Photos: full colour on the home page, dark monochrome in the chapters.
Glitch fringes red `#FF0000` / green `#0AFF15`.
Edge fades over the canvas: `linear-gradient(90deg,rgba(5,7,15,.75),rgba(5,7,15,0))`, 300px wide, left and right; top and
bottom 140px high, starting at .5.

## Layout
- Fixed full-screen canvas, faint ruled grid behind text.
- **Frame of fixed links** that never moves (after the home page): yellow tick + kicker (top-left), "Live the experiences" menu
  (top-right), logo (bottom-left), EN · FR + sound wave (bottom-centre), return link (bottom-right).
- Chapter slider: object left, title + paragraph + Enter right, "01 — 02" counter (this one — next one) top, round arrows at sides.
- Chapter page (long scroll): hero object with hotspots → photo + text blocks, offset → numbered cards 2-up
  (yellow hairline on top, boxed number) → 3×3 spec grid with yellow labels → giant tracked pull quote.

## Components
- **Enter button** (230×50px): a white sheet over a yellow block, moved 10px right so a yellow bar shows. Hover: the white slides
  off to the right (.5s) and leaves the button yellow, label shifts 50px, a 31px black line draws in front of it, then grain and
  red/green copies 1px off fade in (.8s).
- Round arrow (70px): a copy slides in from 65px left, the first arrow leaves to the right .1s later (.5s,
  `cubic-bezier(0,0,.25,1)`).
- Hotspot: thin pulsing circle; hover shows a two-line note.
- **Click and hold**: camera dives onto the object while a progress ring follows the cursor.
- Round close and "try it" buttons with progress ring → mini-experiences (scan barrels for radiation; drag a
  tablet to verify a part, with a yellow instruction bar).
- Menu: full screen, four right-aligned words with yellow 01–04, "Close —— ×".

## Motion
- Intro (~4 s): yellow cursor block → headline letters appear in random order with RGB split → photo assembles
  from offset tiles with chromatic aberration.
- Chapter change: camera flies sideways through the wireframe city with streak lines, ~3 s (judged from screenshots).
- Main curve `cubic-bezier(.75,0,.25,1)` at .5–.6s; opacity .15–.3s with .15/.3s delays.
- Title letters: red, green and yellow copies sit on each white one and flash for .5s; the button's grain jitters in a .1s loop.

## Tech
Vue (client routes per chapter), Three.js + post-processing, custom GLSL (reveal, tile, wave, terrain
uniforms), OBJ models (largest 1.2 MB), GSAP, Howler. ~9 MB, 71 requests, 2 MB of it music loops.

## Mobile
Home stacks photo → title → button → paragraph, with a bottom bar (EN | FR | wave | return link). The 3D stays: object on top,
text below, logo and menu icon in a top bar, arrows about 50px. Chapter pages become one column and keep hotspots and "try it".

## Corners explored
Intro, home EN + FR, slider, menu, all four chapter pages, hotspot note, click-and-hold, two mini-experiences,
404 (framework default); on a phone the home page, slider and Protect chapter.

## Steal this
1. **Wireframe + one accent object.** Lines that get brighter where they cross, and one yellow thing. Three.js comes from a
   public address, so you need to be online:
   ```html
   <canvas id="world" aria-hidden="true"></canvas>
   <style>body{margin:0;background:#05070f}#world{position:fixed;inset:0;z-index:-1}</style>
   <script type="module">
   import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js'
   const canvas=document.querySelector('#world'),renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true})
   const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(40,1,.1,100),group=new THREE.Group();scene.add(group)
   const wire=(shape,color,opacity,x,y,z)=>{
     const lines=new THREE.LineSegments(new THREE.WireframeGeometry(shape),new THREE.LineBasicMaterial(
       {color,opacity,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}))
     lines.position.set(x,y,z);group.add(lines)
   }
   for(const x of [-1.5,1.5])for(const z of [-1,1])wire(new THREE.CylinderGeometry(.7,.7,.5,20,2).rotateX(Math.PI/2),0xffffff,.4,x,0,z)
   wire(new THREE.BoxGeometry(3,.3,1.4,8,1,4),0xffffff,.4,0,.3,0)
   wire(new THREE.BoxGeometry(.8,1.1,.8,3,4,3),0xffe600,1,0,1,0)
   const still=matchMedia('(prefers-reduced-motion:reduce)').matches
   const draw=t=>{group.rotation.y=still?.6:.6+Math.sin(t/3000)*.3;renderer.render(scene,camera)}
   const fit=()=>{
     renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(innerWidth,innerHeight)
     camera.aspect=innerWidth/innerHeight;camera.position.set(0,2,camera.aspect<1?17:8);camera.lookAt(0,.5,0)
     camera.updateProjectionMatrix();draw(0)
   }
   addEventListener('resize',fit);fit();if(!still)renderer.setAnimationLoop(draw)
   </script>
   ```
   `WireframeGeometry` draws every triangle; `EdgesGeometry` keeps only the outline edges. The site's models look like squares,
   without the diagonals.
2. **Glitch title.** On `<h1 class="title">`, put the whole title in `aria-label` and each letter in an `aria-hidden` span with
   its own random `animation-delay` (0–.6s, in its `style`):
   ```css
   .title span{animation:glitch .5s both}
   @keyframes glitch{0%{opacity:0}30%{opacity:1;text-shadow:2px -1px #f00,-2px 1px #0aff15}100%{opacity:1;text-shadow:none}}
   @media (prefers-reduced-motion:reduce){.title span{animation:none}}
   ```
3. Persistent links in the corners to frame a 3D site; camera travel between sections so chapters feel like places.
4. End a feature page with a 20-second "try it" toy.

## Watch out
10px thin grey text on navy is hard to read; 9 MB before you have seen much; the loader asks you to turn the sound on. Fixed
links overlap the text that scrolls under them.

## Not verified
Sound not heard; mini-experiences not finished; Training/Investigate toys not launched; click-and-hold, hotspots and toys not
tried on a phone. The recipes are ours, tested in Chrome only.
