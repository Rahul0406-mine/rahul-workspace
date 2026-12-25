# GPT — Batch 1: Lines, Shapes, Marks and signs

## 1. Check words

- `styles-1.jpg`: **HARBOR**
- `styles-2.jpg`: **LANTERN**
- `styles-3.jpg`: **COPPER**
- `styles-4.jpg`: **WILLOW**
- `already-tried-1.jpg`: **MARBLE**
- `real-posts-1.jpg`: **TIMBER**

All six sheets were opened and read as pictures.

## 2. Versions

All six versions were drawn with code. The source pictures were opened from the batch zip, cropped to abstract surface/mark patches in `parts/`, and used as low-opacity surface references or measured palette/shape references. No image-tool output was used. Contrast values below are the contrast of the main text ink against the flat base ground, sampled at the top-left ground pixel (not a claim that every textured pixel or every colored mark has been measured). Text is kept off the busy texture areas.

| File | Signature; parts taken | Why it suits | Method | Lowest measured contrast | Credit |
|---|---|---|---|---:|---|
| `lines-1-sumi-e.png` | Sumi-e: dry-brush taper, pale ink wash and empty paper. Sampled grayscale ink/paper from `sumi-e-real-2.jpg`; curved arrow and rules redrawn with variable line weight. | Makes direction feel quiet and deliberate; strong whitespace preserves the hierarchy of 571 → 124 → 18 topics. | code | 10.58:1 | Public domain; source image by its credited artist in `credits.csv`. |
| `lines-2-kintsugi-and-leonardo-notebooks.png` | Hybrid: branching gold seam from `kintsugi-real-1.jpg` plus aged paper/ink construction texture from `leonardo-notebooks-real-2.jpg`. | The gold branch gives the curved leader a distinct material identity; notebook-like rules reinforce measured information. | code | 11.57:1 | Both source pictures are public domain / credited as listed in `credits.csv`; no CC BY-SA asset used. |
| `shapes-1-stained-glass.png` | Stained-glass: dark lead divisions and jewel-color panes; sampled palette/segmentation from `stained-glass-real-2.jpg`. | Bars, circle and ring become legible separate panes; the dark ground gives the shapes a strong system. | code | 16.89:1 | Public domain; artist and source are in `credits.csv`. |
| `shapes-2-risograph.png` | Risograph: three inks, visible coarse dots and overlap; sampled from `risograph-made.jpg`. | Dot texture distinguishes it from the flat stained-glass version while retaining clear geometric silhouettes. | code | 11.90:1 | Made for the style library; no external artist credit required. |
| `marks-1-wpa-poster.png` | WPA poster: flat three-ink palette, diagonal block and hard-edged sign geometry from `wpa-poster-2.jpg`. | Checks and crosses read quickly as bold symbols; the marker block sits behind the complete phrase. | code | 9.36:1 | Public domain; artist/source recorded in `credits.csv`. |
| `marks-2-fauvism.png` | Fauvism: high-contrast red/blue/green planes sampled from `fauvism-2.jpg`; loose, assertive vector marks. | Color carries the yes/no distinction without relying on texture or a decorative font. | code | 9.46:1 | Public domain; artist/source recorded in `credits.csv`. |

The hybrid in Lines 2 is the required cross-style combination: kintsugi supplies the branching seam; Leonardo notebooks supply the measured paper/line language.

## 3. My pick

- **Lines:** `lines-1-sumi-e.png`. It gives the eye a clear route and leaves the numeric sequence quiet. The kintsugi/notebook hybrid is a stronger decorative alternative, but less restrained.
- **Shapes:** `shapes-1-stained-glass.png`. The thick lead boundaries keep each shape distinct, and the dark ground is unlike Claude's cream mosaic/etching/pointillist set.
- **Marks and signs:** `marks-1-wpa-poster.png`. Its flat high-contrast signs are the fastest to parse at phone size. Fauvism is the more expressive alternative.

## 4. Dropped

None. Both versions in each category are retained as usable alternatives; no finished version was rejected.

## 5. What I couldn't do or check

- The phone-sheet and individual outputs were checked locally with the supplied script. Contrast numbers are foreground-on-flat-base-ground checks only; they do not measure every individual glyph or every pixel of the texture blend. I have not claimed exhaustive per-glyph contrast sampling.
- The source pictures used for texture/palette were opened. Textures are kept as abstract patches in `parts/`; no recognizable person, figure, or painting subject is used as a fill.
- I did not access or modify the GitHub repository. All work is local to this batch.
- The six pictures are code-drawn; there is no image-tool dependency.

## 6. For the next batch

- Distinguish categories through the actual mark-making trait, not merely a different palette.
- Keep high-energy textures inside shapes or behind quiet plates; don't put detail through words.
- Coarse dots and large divisions survive reduction better than fine surface noise.
- A coherent set can share ink and paper while varying the signature mark.
- Recheck the phone sheet before treating a visually interesting version as finished.
