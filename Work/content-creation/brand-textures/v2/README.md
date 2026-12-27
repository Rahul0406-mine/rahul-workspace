# Brand textures, second round

Art styles Rahul kept, tried on his 12 small element categories: a plain version and 3 styles each (48 images), then 3 full sets (6 images). Still images only.

## Fixed section (only Rahul changes this)

(empty)

## Rules he gave

- "extract the texture with code and then with code try the iterations of elements"
- "only extract what makes that art different rather than trying to extract what it contains, maybe the color texture, maybe the lines, maybe the shapes etc"
- "try 2-3 iterations per element category"
- "Objects and figures only": never his own face
- Picasso, Dali, Kahlo, Basquiat, Hopper, Magritte, Warhol, Haring and Jamini Roy are reference only. Nothing here comes from them.

## Files

- `versions.csv`: one row per version, with category, style, source picture, license and file
- `index.json`: one entry per style, with its signature and the parts taken from the picture
- `iterations/`: 48 images, named category-style.png
- `sets/`: 3 sets, each a 1080x1350 post and a 1920x1080 cover
- `dropped/`: 6 versions that are not shown, with reasons below
- `textures/`: tiles, masks, single strokes, 482 single mosaic tiles, measurements (`strokes_and_measurements.json`)
- `patches/`, `previews/`: the source patches
- `src/`: scripts. Order: `extract.py` (first 15 textures, in the parent folder), `extract2.py`, `strips.py`, `rast3d.py` (statues), `cats.py`, `sets.py`, `index.py`. Paths inside point at the machine they ran on.
- The source pictures are in `Work/content-creation/style-library/images/art/`.

## Versions

- **Lines**: 1 Red chalk (gesture drawing), 2 Engraving, 3 Monoline line art. Pick: 2. It gives every arrow and rule a trace of old print without hurting clarity.
- **Shapes**: 1 Mosaic, 2 Etching with aquatint, 3 Pointillism (Signac). Pick: 2. It separates values with tone alone, so one ink is enough.
- **Marks and signs**: 1 Acrylic, 2 Japanese gold leaf (Rinpa), 3 Whiteboard doodle. Pick: 2. Gold only on the thing to look at gives the whole brand one clear rule.
- **Text**: 1 Renaissance and fresco, 2 Engraving, 3 Vermeer, cracked old oil. Pick: 1. It is the clearest sign of a modern Renaissance brand.
- **Pictures and figures**: 1 Stipple portrait hedcut, 2 Etching with aquatint, 3 Scratchboard. Pick: 2. It keeps the most detail and matches the shading of the shapes.
- **Surface effects**: 1 Vermeer, cracked old oil, 2 Renaissance and fresco, 3 Pointillism (Signac). Pick: 2. It is calm enough to sit under text all day.
- **Boxes and labels**: 1 Engraving, 2 Ukiyo-e woodblock, 3 Blue and white porcelain. Pick: 1. The frame is the same line as the arrows, so boxes and lines belong together.
- **Text groups**: 1 Leonardo notebooks, 2 Stipple portrait hedcut, 3 Ukiyo-e woodblock. Pick: 1. It shows the work behind the claim, which fits an idea bank.
- **Numbers and progress**: 1 Mosaic, 2 Acrylic, 3 Engraving. Pick: 3. It needs no photo credit, and Numbers 1 does. If you like the tiles more, take Numbers 1.
- **Chart pieces**: 1 Etching with aquatint, 2 Pointillism (Signac), 3 Ukiyo-e woodblock. Pick: 1. Tone does the ranking and leaves gold free for one bar.
- **Connectors**: 1 Kintsugi, 2 Monoline line art, 3 Leonardo notebooks. Pick: 3. It fits the light ground. Alone, Connectors 1 looks the best, but it needs a dark ground and a photo credit.
- **Screens and devices**: 1 Scratchboard, 2 Etching with aquatint, 3 Monoline line art. Pick: 2. A redrawn screen stops looking like every other tool post.

## Sets

### Renaissance

One brown ink, one plaster ground, one gold. Gold goes only on the thing to look at. This is the one I would take. It follows your note on a modern Renaissance brand, every part comes from public domain art, and it needs no photo credits.

- Lines: Lines 2, engraving
- Shapes: Shapes 2, etching
- Marks and signs: Marks and signs 2, gold leaf
- Text: Text 1, roman capitals
- Pictures and figures: Pictures and figures 2, etching
- Surface effects: Surface effects 2, plaster cracks and gold flakes
- Boxes and labels: Boxes and labels 1, engraved frame
- Text groups: Text groups 1, Leonardo
- Numbers and progress: Numbers and progress 3, engraving, with gold leaf from Marks 2
- Chart pieces: Chart pieces 1, etching
- Connectors: Connectors 3, Leonardo pen
- Screens and devices: Screens and devices 2, etching

### Night

One cream ink, one cracked dark ground, one gold. The strongest in a feed and on video. The mosaic and the gold seams come from photos that ask for credit and the same license, so each post with them needs a credit line, or those two parts swapped out.

- Lines: Lines 2, engraving in cream
- Shapes: Shapes 1, mosaic
- Marks and signs: Marks and signs 2, gold leaf
- Text: Text 3, cracked oil
- Pictures and figures: Pictures and figures 3, scratchboard
- Surface effects: Surface effects 1, Vermeer cracks
- Boxes and labels: Boxes and labels 1, engraved frame in cream
- Text groups: Text groups 2, newspaper
- Numbers and progress: Numbers and progress 1, mosaic
- Chart pieces: Chart pieces 1, etching in cream
- Connectors: Connectors 1, gold seams
- Screens and devices: Screens and devices 1, scratchboard

### Daylight

One blue ink, one cream paper, one red. The lightest and easiest to read. It feels more like a poster than Renaissance.

- Lines: Lines 3, single line
- Shapes: Shapes 3, Signac dabs in red
- Marks and signs: Marks and signs 1, acrylic brush
- Text: Text 2, engraved letters
- Pictures and figures: Pictures and figures 1, stipple
- Surface effects: Surface effects 3, dab by dab fade
- Boxes and labels: Boxes and labels 2, woodblock
- Text groups: Text groups 3, woodblock
- Numbers and progress: Numbers and progress 2, acrylic brush
- Chart pieces: Chart pieces 3, woodblock
- Connectors: Connectors 2, single line
- Screens and devices: Screens and devices 3, single line

## Dropped, do not repeat

- `shapes-mosaic-as-one-tile.png`: one repeating tile cut from a photo looked like cracked mud or bark. Mosaic needs near-square tiles in rows, light gaps, and a color change from tile to tile.
- `marks-derain.png`: single dabs are about 20 pixels in the picture, so they turn into blurry blobs when larger.
- `text-lautrec.png`: looked like a comic font on burlap, not like his lettering.
- `surface-klimt.png`: a ground full of gold flakes, no text stays readable on it. The flakes work only for a glow or a fade.
- `figures-engrave.png`, `figures-greek.png`: both work, but three other figure styles came first because he asked for them in his notes. Not failures.

## Other things learned

- Check that a file is big enough before cutting. Banknote lines are 2 to 3 pixels apart here, so gap and weight were measured and the lines drawn.
- A repeating tile shows its repeat. Use many small pieces, or bend a real stroke along the path.
- Shading lines must follow the form. A flat hatch over a statue looks like a filter.
- Lines crowd into rings where a form turns away. Halve or double the line count there.
- Keep small text solid. Texture only on large letters.
- No text straight on a busy texture without lightening the texture first.
- One ink, one ground, one accent hold a set together.

## Licenses

- Mosaic photos by Petar Milosevic and the kintsugi cup photo by Chiara Lorenzetti are CC BY-SA 4.0. Everything made from them (mosaic versions, gold seams, the night set) needs that credit and the same license.
- The other source pictures are public domain or CC0, see `versions.csv`.
- Statues: Poly Haven 3D scans, CC0. Fonts: Google Fonts, open licenses, not stored here.
