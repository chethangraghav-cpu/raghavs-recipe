---
name: raghavs-recipe
description: Design reference drawn from a close study of 52 standout websites, with measured type sizes, palettes, easing curves, layouts, 124 working effects with code, and a note on each site. Use when designing, building, redesigning or restyling a website, landing page or portfolio, when choosing fonts, colours, layouts or motion for one, when the user wants a page to look distinctive instead of templated, when a site needs a 3D object, product or scroll-driven image change, or when they mention Raghav's Recipe or one of the studied sites.
---

# Raghav's Recipe

Use this library to make design decisions, then build something original. It teaches techniques; it is not a set of pages to clone.

## Workflow

1. **Read `references/playbook.md` first.** It holds the shared decisions, starting numbers, tokens, free typefaces by mood, colour ideas, layouts, motion and common mistakes.
2. **Choose one idea for the site** that comes from its subject, before fonts or colours. Repeat it in the loader, menu, hover states and page changes.
3. **Find two to four relevant sites** in `references/site-index.md` or section 8 of the playbook ("Where to look for each part"). Read only those notes.
4. **Pull exact values and code** with the script below.
5. **If the site shows a physical object, read `references/real-subjects.md` before building it.** Use a real photo, a film of it or a real 3D model, blended into the page, with changes that never jump or stick.
6. **Build with your own content and art**, then check it against section 10 of the playbook: 390px wide, a low window, keyboard only, and reduced motion.

If the project already has a design system or brand, that wins. Use the library only for what it leaves open.

## Looking things up

Run from this skill's folder. Needs only Python 3.

```bash
python3 scripts/lookup.py search "keyhole"   # which notes mention it, with the line
python3 scripts/lookup.py site 23            # measured fonts, sizes, colours, curves, timings
python3 scripts/lookup.py recipes            # list the 20 effects in recipes.html
python3 scripts/lookup.py recipe 6           # full code of one of them
python3 scripts/lookup.py effects            # list the 104 effects from sites 39 to 52
python3 scripts/lookup.py effect 44.2        # one of them: how it works, key numbers, a complete page
```

| File | Contents |
|---|---|
| `references/playbook.md` | What the sites share, and numbers to start from |
| `references/real-subjects.md` | How to use real photos, 3D models and films that follow the scroll, blend them into one subject and keep the motion smooth |
| `references/site-index.md` | All 52 sites in one table |
| `references/sites/NN-*.md` | One note per site: concept, type, colour, layout, components, motion, tech, mobile, code to rebuild its ideas, pitfalls |
| `references/recipes.html` | The 20 effects running; open in a browser to see them |
| `references/effects/NN-*.md` | 104 more effects, one file for each of the sites 39 to 52 (42 has none). Long files: print one effect at a time with the script |
| `references/library.json` | All measurements. Large, so query it with the script instead of reading it whole |

## Rules

- **Every 3D subject must be real.** Whenever a site features an object, use a real photograph or a real 3D model of it. Never draw it in CSS, SVG, canvas or shader code. If none can be found, ask the user. The shapes in the example effects are placeholders for such a subject.
- **Every change must flow.** When the subject changes picture, colour, angle or state, it must read as one object changing: no jumps, no pauses in the scroll, no freezes. Follow `references/real-subjects.md` and measure it before finishing.
- Do not copy a studied site's text, images, logo, fonts, source code or whole look. The code in this library is original and can be used.
- Most fonts on these sites need a paid licence. Use the free alternatives named in the notes and playbook.
- Never invent clients, reviews or figures for the site you build.
- Every effect needs a reduced-motion version, and text must be readable before scripts run.

## How reliable it is

- Studied in December 2026. The live sites may have changed since.
- 49 sites were measured live. Site 07 never loaded and was studied from its code and a case study; site 05 from an archived copy; site 42 asks automated visitors to stay out, so its note comes from published articles only.
- Notes 10 to 27 did not get a second check, so confirm a detail there before relying on it.
- Sites 39 to 52, except 42, were studied in more depth. Each of their notes ends with what could not be verified.
- Site 52 has more than 450 pages; 21 were measured in full. Apple's terms of use do not allow automatic visits, so open it by hand and do not point scripts at it. Apple also asks others not to imitate its website design, logos or typefaces: take the reasoning, not the look.
- The effects were run in desktop Chrome, also at phone width and with reduced motion, but not in Safari, Firefox or on real phones.
- Measurements come from a script. "Body" is the most frequent small text and is occasionally a button label.
