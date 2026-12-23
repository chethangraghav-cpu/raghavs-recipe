# 05 · Prior Holdings "Discover" — Japanese wedding & hospitality group
https://prior.co.jp/discover/en · **the live site is gone** (the domain no longer resolves, 2026-12-22).
Studied as the Internet Archive's copy, which still runs, 3D included:
https://web.archive.org/web/20200415143920if_/https://prior.co.jp/discover/en (if it stays blank, reload: its scripts load
unreliably). Built by Immersive Garden: https://immersive-g.com/projects/prior-holding

## Concept & art direction
One white silk ribbon in 3D travels through five company values. It flies, folds into loops, then settles behind the
word. Each value has its own pastel air: sage, powder blue, dusty rose, taupe, moss. English headline, tiny Japanese above it.
Almost no interface, no photos on the main path, slow and quiet.

## Typography
| Use | Font | Desktop → phone |
|---|---|---|
| Value word | Roxborough CF Thin 100, UPPER | 100.8px/1 (7vw) → 39px, tracking .15em |
| Menu words | same | 72px → 31px, tracking .05em |
| Index "1 — 5" (60% opacity), Japanese word | Graphik 500, 400 | 13px → 10px, tracking .15em |
| Links | Graphik 400, UPPER, `#474949` | 12px → 10px, tracking .15em |
| "Scroll" | Graphik 400, UPPER | 10px, tracking .15em |
| Intro sentence, lead paragraph | Graphik 400 | 23px → 16px, no tracking |

Desktop = 1440px wide; above 1799px the value word stops at 130px. Both fonts are paid
(Connary Fagen; Commercial Type). Stand-ins: Cormorant Light or Marcellus + Inter.

## Colour
Ink `#1C1C1C`, loading screen `#889CAE`. Each scene is one hue, dark top right to light bottom right (sampled from screenshots):
sage `#879794 → #BCCDC7` · blue `#88A9BE → #BDD9E7` · rose `#BA9897 → #DFC3C0` · taupe `#988F86 → #C8C2B8` · moss
`#8E9D8C → #BAC6B6`. The ribbon is a paler tint of the same hue.

## Layout
Full-screen scenes, everything centred: index, Japanese word, giant word, one link. Menu top left, logo top centre, sound ring
top right, "scroll" at the bottom.

## Components
- **Menu**: five words stacked on the left; hover one and the others drop to 30% while it shows its number sideways. The two-line
  icon bends like a piece of ribbon when open.
- **Link**: only the first word or two are underlined ("more about", "back to").
- **Value page**: logo gains the value's name, a "back to navigation" link, a lead paragraph on the left and a small one lower
  right; scattered photos; ends with "continue to" the next value.
- **Sound**: a small open ring instead of a speaker icon.
- **Ribbon as screen**: faint images of people showed through the cloth on Connection and Ambition in two of our visits.

## Motion
| What | How |
|---|---|
| Entering | text fades, the ribbon flies in, folds up, then the letters arrive (about 5s) |
| Changing value | one scroll = one value: the ribbon unwinds and refolds, the air changes colour (3–4s) |
| Letters | out: fade and rise 80px in .65s ease-in; in: from 80px below in 1.5s `cubic-bezier(0,0,0,1)`, after a 2s wait. One starts every .1s, in shuffled order |
| Value page | the ribbon grows as you scroll until it fills the screen and becomes the page background |
| Air | fine dust drifts, one soft light moves around |
| CSS curves | `cubic-bezier(0,0,0,1)` by far the most used; also `cubic-bezier(0,0,.25,1)`, `cubic-bezier(.5,0,.5,1)` |
| Link hover | underline shrinks away, a second one draws itself .25s later |

## Tech
Vue with a WebGL scene; 1.2 MB of scripts. Main breakpoints 1799, 1023 and 579px.

## Mobile
The same scenes, cropped closer; the value word is 10vw. Menu words stack at the left with the language switch
and credits below.

## Corners explored
Welcome screen, all five values, menu and its hover, the Connection page, phone home and menu.

## Steal this
1. **Letters that leave one by one, in a scene of one hue.** The word is split by script, but screen readers still get it whole:
   ```html
   <main class="scene"><h1 class="word"></h1><button>Next</button></main>
   <style>
   body{margin:0}
   .scene{min-height:100vh;display:grid;place-content:center;justify-items:center;gap:88px;overflow:hidden;color:#1c1c1c;
     background:radial-gradient(circle at 85% 85%,#fff7,#fff0 60%) var(--hue,#879794);transition:background-color 3s}
   .word{margin:0;font:300 7vw/1 "Cormorant",serif;letter-spacing:.15em;margin-right:-.15em;text-transform:uppercase;white-space:nowrap}
   .word span{display:inline-block;transition:1.5s cubic-bezier(0,0,0,1) calc(var(--i)*.1s);transition-property:transform,opacity}
   .word.above span,.word.below span{opacity:0;transform:translateY(-80px);transition-duration:.65s;transition-timing-function:ease-in}
   .word.below span{transform:translateY(80px)}
   @media (prefers-reduced-motion:reduce){.scene,.word span{transition:none}}
   </style>
   <script>
   const scenes=[['Connection','#879794'],['Hospitality','#88a9be'],['Emotion','#ba9897']]
   const word=document.querySelector('.word'),button=document.querySelector('button');let n=0
   const calm=matchMedia('(prefers-reduced-motion:reduce)').matches
   function show(){
     const [text,hue]=scenes[n],order=[...text].map((_,i)=>i).sort(()=>Math.random()-.5)
     word.innerHTML=[...text].map((c,i)=>`<span aria-hidden="true" style="--i:${order[i]}">${c}</span>`).join('')
     word.setAttribute('aria-label',text)
     document.querySelector('.scene').style.setProperty('--hue',hue)
   }
   show()
   button.onclick=()=>{
     if(word.classList.contains('above'))return
     word.classList.add('above')
     setTimeout(()=>{n=(n+1)%scenes.length;word.className='word below';show();word.offsetWidth;word.className='word'},calm?0:1800)
   }
   </script>
   ```
   Load the font yourself (Cormorant 300 on Google Fonts). 1800 ms = .65s plus .1s for each letter after the first, for 12 letters.
2. **One object, many rooms.** Keep a single 3D element on screen and change only its pose and the background hue.
3. **Tone-on-tone**: corner = dark, glow = light, object = lightest of the same hue.
4. Let the object grow until it fills the screen: it is then the next page's background, so there is no page change to see.
5. Set a second language tiny above the headline as a texture, with its own `lang` attribute (`lang="ja"`).

## Watch out
13px and 10px text in a mid-tone scene is hard to read. One scroll moves one whole scene, so there is no quick way through except
the menu.

## Not verified
Photos on the value pages were not archived. Sound not heard. The Japanese version was not opened. What brings up the images
on the ribbon is unknown. The recipes are ours, tested in Chrome only.
