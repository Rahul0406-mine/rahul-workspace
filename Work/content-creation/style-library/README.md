# Visual style library

A set of looks to choose Rahul's brand design from: art and illustration, photography, film looks and color grades, graphic design, video motion. It collects options. It does not choose.

## FIXED: Rahul's rules (only Rahul changes this section)

- "I want you to curate all the art styles, all the photograph styles, all different kind of faous luts that people use, all kinds of design varialtiosn etc and then create a library with atleast 1 or 2 examples each. we are doing this because we will iterate them and then finalize our brand design and how we move forward" (Rahul, Dec 22)
- "yes vicky for this task, it has better plugins and connections to use. but mostly rely on web fetch only and browser tools" (Rahul, Dec 22)
- The look is for my videos and articles on LinkedIn and X, where I want my name known in the GTM space. (Rahul, Dec 22)

## What is here

| Folder | What it holds |
|---|---|
| `entries/` | The styles as data, one or more JSON files per group. Order in a file: best known and most usable first. |
| `images/` | Example images and clips. |
| `luts/` | 31 color looks as `.cube` files for DaVinci Resolve, CapCut or Premiere. Our own approximations. |
| `renders/` | HTML source of every example we made. Change the words and render again to get a real post. |
| `page/` | The browse page. |
| `tools/` | `find.py` (free images), `render.mjs` (HTML to image or clip), `luts.py` (color looks), `check.py` (format check), `build.py` (page data). |

## How many

| Group | Styles | With two examples | With one | Found pictures | Made by us |
|---|---|---|---|---|---|
| Art and illustration | 44 | 22 | 22 | 43 | 23 |
| Art: artists (`art-d.json`) | 35 | 16 | 10 | 38 | 4 |
| Art: tools and materials (`art-e.json`) | 20 | 8 | 12 | 24 | 4 |
| Art: Japanese and world traditions (`art-f.json`) | 30 | 21 | 9 | 50 | 1 |
| Photography | 36 | 32 | 4 | 68 | 0 |
| Film looks and color grades | 31 | 31 | 0 | 0 | 62 |
| Graphic design | 52 | 21 | 31 | 8 | 65 |
| Video and motion | 18 | 0 | 18 | 0 | 18 |
| All | 266 | 151 | 106 | 231 | 177 |

9 artists have no picture, because their work is still in copyright: they link to a museum or the artist's official site.

## What one entry holds

Name, one line, how to recognize it (color, type, light, shape), where it is used well, how it could look in a GTM post or video, effort from 1 to 5 for one person, a prompt, a recipe with free tools, what goes wrong, close neighbors, links, and 1 or 2 examples.

Most pictures are stored here, including 55 free Wikimedia pictures for artists, tools and traditions (`storedFrom` holds the address each came from). The remaining 57 free pictures, for 36 entries, are still linked: the example has a `url` (a direct Wikimedia address) in place of a `file`. An entry with no free picture has an empty `examples` list and a `noPicture` reason. `tools/store-linked.py` stores linked pictures for the entries in its list.

Each example has a kind:
- `real`: a found image, public domain or Creative Commons, with author, source link and license.
- `made`: made for this library with HTML, SVG or canvas. Found photos inside it are credited under `uses`.
- `approximation`: a color look applied by `luts.py` to the same two free photos. The portrait is lifted evenly before every look so the face is readable. Grain, red glow and dark corners in a preview are added after the LUT, so the `.cube` file alone gives the color only.

Images that are not free are never stored, only linked.

## Working with it

Run from this folder:

```bash
python3 tools/check.py --links
```

```bash
node tools/render.mjs design swiss-international-style
```

To add a style: add an entry, add its picture with `find.py add` or a render, look at the picture, run the check.

## Left out

- Paid preset and LUT packs, and exact copies of any brand's film simulation. Ours are approximations.
- Art: Minimalist painting, Dada and Surrealist paintings still in copyright, street murals, tattoo flash, graphic novel noir.
- Photography: wedding, food, sports, wildlife, fashion editorial, underwater, star trails, tilt-shift, pinhole, cyanotype.
- Film and color: CineStill 50D, Ilford HP5, Kodak Vision3 stocks, Polaroid variants, split toning as its own look.
- Design: Victorian and Art Nouveau lettering, corporate slide template look, skeuomorphic app icons, acid graphics, Frutiger Aero, solarpunk, fluid blob shapes.
- Video: talking head on its own (a format, not a look), drone reel, reaction split, hyperlapse, whip-pan travel edit, character animation, full visual effects.

Reason for all of these: less known, hard to do alone, close to an entry that is already here, or no free example that shows it clearly.
