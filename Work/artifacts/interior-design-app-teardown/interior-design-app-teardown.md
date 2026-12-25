# Interior design app: UI/UX teardown and proposed design

Dec 17, 2026 · @Rahul

## Summary

Build a browser app on three.js and react-three-fiber with a Blender-style layout: live 2D plan and 3D view side by side, library left, properties right, keyboard-first editing, and a Render button that path-traces a photoreal frame. Real products sit behind each item as links in a backend table, shown only in the shopping list.

**Three decisions for you**

1. **Personal and open-source, or keep the option to sell it later?** Personal or open-source lets us reuse Sweet Home 3D’s GPL code for walls and rooms and ship sooner. Keeping the option to sell means an MIT-only stack and writing our own wall editor.
2. **Where photoreal renders come from.** In-browser path tracing only (free, needs a WebGPU browser, speed depends on your GPU), or also a Blender Cycles render worker on a server (best quality, more setup and running cost).
3. **Which stores the real products come from, and how.** For example IKEA India, Amazon India or Pepperfry, added by hand, through affiliate feeds, or by scraping (fragile and can break store terms). This also sets how many exact 3D models you get versus same-size stand-ins.

## How the existing apps work

The consumer apps (Planner 5D, Homestyler, RoomSketcher, Coohom, Foyr Neo) all share one loop: draw walls in 2D, drag items from a left catalog, flip to 3D, pay for a cloud render. The pro tools (SketchUp, Blender) win on precision and speed of input, not on catalogs.

| App | Layout | 2D to 3D and drawing | Items, snapping, materials | Camera and render | Files | Best | Worst |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Planner 5D](https://support.planner5d.com/en/articles/5876855-catalogue-menu-web) | Catalog on the left, 2D/3D toggle in the top menu, edit toolbox at the bottom | Grid 2D editor, one toggle to 3D; also edit objects in 3D | Click or drag from catalog; double-click to set size, elevation, colour, style | Free quick snapshots; HD and 4K renders are paid packs | Own cloud format; import your own 3D model | Fastest start, very little to learn | Free tier hides most of the 5,000+ item catalog; web version is heavy |
| [Homestyler](https://www.homestyler.com/learn/floor-plan) | Catalog left, canvas centre, properties right, render as its own studio | Draw rooms or walls; multi-floor; curved and half walls, niches, arches | Big model library and asset market; upload models; images as tiles or materials | Separate render studio with lighting, 4K panoramas, video | Imports DWG and underlay images; exports 2D plans | Most realistic free renders; strong tile and ceiling tools | Dense, cluttered UI; lots of upsell |
| [RoomSketcher](https://help.roomsketcher.com/hc/en-us/articles/208845045) | One canvas plus a mode button: Walls, Windows etc, Materials, Furniture | Exterior and interior wall tools, click to click; rooms come from closed walls | Drag materials onto a whole room or one wall; furniture snaps to walls and other pieces | Camera eye marker on the plan; 3D floor plan export takes about 15 to 20 minutes | Printable 2D and 3D floor plans; trace an imported sketch | Clean modes mean one job at a time; best plan output | Slow 3D export; small catalog; modes add clicks |
| [Coohom](https://www.g2.com/products/coohom) | Toolbar top, library left, properties right | Draw or import CAD and fix it; one-click construction drawings | Huge brand library; upload brand models; kitchen and closet tools | Live render while designing, plus photo, video and 360 panorama | CAD in, construction drawings out | Live render and brand catalogs | Reviewers report slow performance and hard navigation; paywalled features |
| [Foyr Neo](https://foyr.com/neo-interior-design-software/) | Three stages in one browser app: plan, furnish, render | Trace an uploaded plan or draw to scale; elevations | 60,000+ products; upload textures; group objects to move together | Server-side 4K renders and walkthroughs; AI restyle and enhance | Exports plans and elevations; imports models and textures | Clear plan, furnish, render flow; AI polish | Formats not published; paid, aimed at pros |
| [SketchUp](https://help.sketchup.com/en/sketchup/user-interface) | Toolbars top and right, trays for panels, measurements box in the status bar | Draw lines and rectangles, then Push/Pull into 3D | Inference snaps to points, edges and axes; paint bucket for materials | Orbit, pan, scenes as saved views | SKP; huge 3D Warehouse | Typing exact numbers while you draw; inference | No room or furniture concepts; realism needs plugins |
| [Sweet Home 3D](https://www.sweethome3d.com/userGuide.html) | Four panes: catalog, furniture list, 2D plan, 3D view | Click wall points, Enter to type length and angle; double-click inside walls makes a room | Drop near a wall and it turns to face it; drop on a larger piece and it sits on top; corner handles for rotate, height, size, elevation | Aerial view or virtual visitor; offline photo renderer and camera-path video | SH3D; imports OBJ, DAE, 3DS, KMZ; exports OBJ, PDF, PNG | Plan and 3D side by side, both live; open source | Dated look; photo renders take minutes to hours |
| [Blender](https://docs.blender.org/manual/en/4.0/interface/window_system/regions.html) | Splittable areas; each has header, toolbar (T), sidebar (N), main region; asset shelf | General 3D modelling, no wall tool | Keyboard transforms with axis locks and typed values; asset browser; node materials | Eevee real-time and Cycles path tracing | Everything (glTF, OBJ, FBX, USD) | Fast, keyboard-first, any panel anywhere | Steep learning curve; nothing built for rooms or shopping |

## What to borrow and what to avoid

Borrow the live 2D plus 3D split from Sweet Home 3D, the typed-number input from SketchUp, and the keyboard and panel system from Blender. Avoid the mode switching and slow cloud renders of the consumer apps.

**Borrow**

- **Plan and 3D side by side, both editable** (Sweet Home 3D): every change shows in both at once, with no toggle.
- **Smart drops** (Sweet Home 3D, RoomSketcher): items turn to face the nearest wall, doors cut their own opening, a lamp dropped on a table sits on it.
- **Type the number while drawing** (SketchUp measurements box, Sweet Home 3D Enter key): draw a wall, type 3.6, press Enter.
- **Inference snapping** (SketchUp): snap to wall ends, midpoints, centre lines and other items, with a coloured guide line.
- **Drag a material onto a room or one wall** (RoomSketcher): the fastest way to try tiles and paint.
- **Live render while you design** (Coohom): a progressive path-traced view, not a 15-minute export.
- **Plan, furnish, render as three clear stages** (Foyr Neo): good for a makeover story.
- **Keyboard-first transforms and splittable panels** (Blender): G, R, S with axis locks; T and N toggle side panels.

**Avoid**

- **Modes that hide tools** (RoomSketcher): four modes means extra clicks for every change.
- **Paywalled catalog and renders** (Planner 5D, Homestyler): not relevant to a personal app, but don’t copy the clutter that comes with upsell.
- **Renders as a slow separate product** (RoomSketcher 15 to 20 minutes, Sweet Home 3D minutes to hours).
- **Blender’s empty start**: show a room template and the catalog on first open, not a blank grid.

## Open-source code to build on

Build on three.js, react-three-fiber and drei for the 3D side, three-gpu-pathtracer for realistic stills, and Poly Haven and ambientCG for free assets. No open-source floor-plan editor is both modern and permissively licensed, so we write our own 2D editor and borrow the data model from blueprint3d and react-planner. Stars and last-commit dates are from GitHub on 17 Dec 2026.

| Project | License, what it allows | Activity | Stack | Reusable parts | Reuse effort |
| --- | --- | --- | --- | --- | --- |
| [three.js](https://github.com/mrdoob/three.js) | MIT: use in anything, closed or open | 121k stars, commit today | JavaScript, WebGL and WebGPU | The whole 3D engine, glTF/OBJ loaders, GLTF/OBJ exporters | Low: the base layer |
| [react-three-fiber](https://github.com/pmndrs/react-three-fiber) | MIT | 34k stars, Dec 2026 | React renderer for three.js | Scene as React components, events, state | Low |
| [drei](https://github.com/pmndrs/drei) | MIT | 10k stars, Dec 2026 | React helpers for three.js | Orbit and pointer-lock controls, transform gizmo, environment maps, contact shadows, grid | Low |
| [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) | MIT | 2.2k stars, Dec 2026 | three.js, WebGPU, three-mesh-bvh | Progressive photoreal render of the same scene | Medium: needs WebGPU, and only standard and physical materials |
| [blueprint3d](https://github.com/furnishup/blueprint3d) | MIT | 2k stars, last commit Jan 2021 | TypeScript, old three.js | Wall graph (corners and walls), rooms from closed loops, item placement on walls and floors | Medium: copy the ideas, not the code; three.js version is years out of date |
| [react-planner](https://github.com/cvdlab/react-planner) | MIT | 1.5k stars, last commit Apr 2024 | React, Redux, SVG 2D, three.js 3D | Catalog element format (each item has a 2D and a 3D render), holes in walls, layers, JSON plan format | Medium: stale, but the plan schema and catalog pattern are worth copying |
| [Sweet Home 3D](https://www.sweethome3d.com/license/) (and its JS version) | GPL v2 or later: fine for a personal or open-source app; you can’t put its code in a closed, paid product | Active, desktop Java plus a JS online version | Java; JS port | Wall and room logic, magnetism rules, furniture catalog libraries (GPL, CC-BY, Free Art; usable commercially with credit), SH3D files | High to embed; low to import SH3D files and catalog models |
| [Blender](https://www.blender.org/support/faq/) | GPL; renders and exported files are yours; calling Blender as a separate program keeps your app free of GPL | 24k stars, commit today | C++, Python | Cycles for final renders on a server, batch conversion of models to GLB | Medium: run it headless as a render worker, don’t link it |
| [Poly Haven](https://www.polyhaven.com/license) | CC0: any use, can ship inside a paid product | Active | Assets | HDRIs for lighting, PBR textures, some furniture and props | Low |
| ambientCG | CC0 | Active | Assets | Thousands of PBR materials: wood, tiles, fabric, concrete, marble | Low |

Newer projects worth a look, not reviewed in depth: [openPlan3D](https://github.com/laanlabs/openPlan3D) (MIT, SvelteKit and three.js 2D/3D floor-plan editor, 415 stars, active this week), [neonplan3d](https://github.com/Mastershort/neonplan3d) (MIT, 1.4k stars, floor-plan editor for Home Assistant) and [3d-new-era-ai](https://github.com/3dneweraai/3d-new-era-ai) (Apache-2.0, Rust, pitched as a Sweet Home 3D alternative). openPlan3D is the closest match: worth reading its wall editor before we write ours.

**Recommended build-on stack**

- **App:** React, TypeScript and Vite, with Zustand for state and undo history.
- **2D plan:** our own SVG editor using the blueprint3d and react-planner data model (corners, walls, openings with an offset along the wall, rooms from closed loops).
- **3D view:** three.js with react-three-fiber and drei; walls extruded from the same plan data, so 2D and 3D never disagree.
- **Realism:** physically based materials, HDRI lighting from Poly Haven, baked-style contact shadows in the live view; a Render button that switches to three-gpu-pathtracer.
- **Assets:** GLB models with compressed textures; materials from ambientCG and Poly Haven; your own uploads.
- **Projects:** a JSON project file saved locally in the browser first, with optional cloud sync later.
- **Backend:** a product table (name, retailer, price, buy link, dimensions, model file) kept out of the design UI.

## Proposed UI/UX

One screen, Blender-style: a 2D plan and a live 3D view side by side, the library on the left, properties on the right, a timeline of makeover stages at the bottom. Every panel can be resized, swapped or hidden.

**Layout**

- **Top bar:** project name, Undo/Redo, stage tabs (Empty, Before, After), Render, Export.
- **Left toolbar (T):** Select, Wall, Room, Door, Window, Measure, Paint, Camera.
- **Library panel (left):** tabs for Items, Materials, My uploads; search; filters by room, style, size and colour.
- **Centre:** 2D plan and 3D view split 50/50; drag the divider; press a key to make either full screen.
- **Properties panel (N, right):** for the selection: size in cm, position, rotation, elevation, material per part, colour, and a linked-product card.
- **Status bar (bottom):** tool hints and a measurement box you can type into, as in SketchUp.

**Key interactions**

1. **Draw walls:** click corner to corner; type a length and press Enter; walls snap to 15 degree angles and to other corners; Esc ends.
2. **Rooms:** close a loop and the room, floor and ceiling appear; double-click inside walls to make a room.
3. **Doors and windows:** drop on a wall; they cut the opening and slide only along that wall.
4. **Furniture:** drag from the library into either view; it faces the nearest wall and sits on whatever is below it.
5. **Move and edit:** guides show alignment to walls and other items, with live distance labels in cm.
6. **Materials:** drag a tile, paint or wood onto a floor, a single wall, or one part of an item (bed frame vs. bedding).
7. **Look around:** orbit by default; walk mode at 160 cm eye height for a home-tour feel; saved camera shots for before and after.
8. **Render:** the 3D view refines into a photoreal frame while you wait; save as PNG.

**Shortcuts (Blender-style)**

| Key | Action |
| --- | --- |
| G, R, S | Move, rotate, scale the selection; then X or Y to lock an axis, type a number, Enter |
| Shift+A | Add item (search the library) |
| Shift+D | Duplicate |
| X or Delete | Delete |
| H, Alt+H | Hide, show all |
| T, N | Toggle toolbar, toggle properties |
| F3 | Search any command |
| Numpad 7, 1, 3 | Top, front, side view |
| Numpad . | Frame the selection |
| Ctrl+Space | Maximise the panel under the mouse |
| Tab | Switch the focused view between 2D plan and 3D |
| W | Wall tool |
| Shift+F | Walk mode |
| Ctrl+Z, Ctrl+Shift+Z | Undo, redo |
| Ctrl hold | Snap to grid and angle steps while moving |

Blender itself uses Tab for Edit Mode; here Tab swaps 2D and 3D focus, since there is no mesh editing.

## Draft feature list

Version 1 is a single-home editor with a starter library, real products linked behind the scenes, local save, and GLB, PNG and PDF export. The makeover features are what make it feel like a home-tour video rather than a CAD tool.

**Item library**

- **Furniture:** sofas, chairs, dining and coffee tables, beds, bedside tables.
- **Storage:** drawers, wardrobes, shelves, TV units, shoe racks; parametric, so width, height and depth match any real product.
- **Kitchen and bath:** cabinets, counters, sink, hob, chimney, fridge, WC, basin, shower.
- **Lighting:** ceiling, pendant, floor and table lamps, LED strips; each one actually lights the scene.
- **Tech:** monitors, desks, TVs, speakers, consoles, PC towers, routers; with real screen sizes.
- **Decor:** rugs, curtains, plants, art, mirrors, cushions.
- **Building parts:** doors, windows, stairs, columns, false ceilings, skirting.

**Materials, colours and textures**

- PBR materials: wood, tiles, marble, concrete, fabric, leather, metal, glass, wallpaper.
- Paint by colour code; tile size, grout colour and laying pattern (straight, brick, herringbone).
- Upload a photo of a tile or fabric and use it as a material.

**Real products, kept in the backend**

- Each library item can link to one or more real products: retailer, price, buy link, dimensions, date last checked.
- The design UI shows only the item and its size; links appear in the Shopping list view and export.
- Where the retailer has no 3D model, a stand-in with the exact dimensions and a matching material is used.

**Makeover mode**

- Stages (Empty, Before, After) on the same plan; same camera shots for each.
- Before and after slider on a saved shot; recorded walkthrough along a camera path.
- Running total of the After stage cost.

**Projects**

- Save, re-open, re-edit, duplicate, rename, delete; version snapshots; autosave.
- Templates: 1BHK, 2BHK, studio, bedroom, home office.

**Import and export**

| Format | Import | Export | Why |
| --- | --- | --- | --- |
| Project file (JSON in a zip with assets) | Yes | Yes | Full save, re-edit and share |
| GLB / glTF | Yes | Yes | Standard 3D format for models and whole scenes |
| OBJ + MTL | Yes | Yes | Older models; Sweet Home 3D and many free sites use it |
| SH3D (Sweet Home 3D) | Yes | Later | Bring in existing plans and its free catalog |
| DXF | Later | Yes | 2D plan lines for CAD and contractors |
| PNG / JPG / PDF image | Yes, as a tracing underlay | PNG renders, PDF plan | Trace a builder’s plan; print a dimensioned plan |
| CSV / PDF shopping list | No | Yes | Items, prices, buy links |
| FBX, SKP | Later, through a Blender worker | No | Common on paid model sites; needs conversion |

## Honest limits

Expect most real products to appear as dimension-accurate stand-ins, not exact 3D replicas, and expect photoreal output only from the Render button, not the live view.

- **Few real products have usable 3D models.** IKEA serves GLB files for products with a View in 3D button, but they are simplified, with 512 to 1024 px textures, and IKEA publishes no terms allowing reuse ([source](https://bigdragon.neocities.org/posts/gltf2/gltf2)). Wayfair’s 3D model API offered 100 to 200 models to registered developers and 30,000+ only to enterprise partners, as of a 2019 post; current status unknown ([source](https://www.aboutwayfair.com/tech-blog/welcome-to-wayfairs-realtime-3d-model-api)). Most retailers publish photos and dimensions only; I haven’t checked which Indian retailers offer 3D files.
- **So the library is generic models plus real-product links.** A Rs 25,000 sofa from a given store shows as a sofa of the same size, shape and fabric colour. That is how most consumer apps work too.
- **Prices and links go stale.** Each product needs a last-checked date; automatic scraping can break retailers’ terms, so start with manual entry or official affiliate feeds.
- **Live view realism ceiling.** A browser with PBR materials, an HDRI and soft shadows looks like a good game, not a photo. Fine for layout and colour choices.
- **Photoreal needs a path tracer.** three-gpu-pathtracer needs a WebGPU browser and supports only standard and physical materials; speed depends on the GPU, and I have no measured times. For the very best stills, a Blender Cycles worker on a server is the fallback.
- **Performance.** Dozens of 4K textures will stutter on a laptop GPU; we need compressed textures and lighter models for the live view.
- **The wall editor is the hard part.** Corners, wall joins, openings and rooms from closed loops are where most of the code effort goes; furniture placement is easy by comparison.

## Version 1 spec

Version 1 is a personal web app for one-floor homes: draw or trace a plan, furnish it from a starter library, try finishes, walk through it, render photoreal stills, compare before and after, and get a shopping list with links from four Indian stores.

**Decisions (17 Dec 2026)**

| Decision | Choice | What it means |
| --- | --- | --- |
| Who it’s for | Just for you | GPL code is fine: we can port Sweet Home 3D’s wall-join and room logic and use its free furniture libraries with credit |
| Photoreal renders | In the browser only | three-gpu-pathtracer behind a Render button; needs a WebGPU browser such as desktop Chrome; Blender server can be added later |
| Product stores | IKEA India, Amazon India, Pepperfry, Urban Ladder | Products added by hand through a small form in version 1; no scraping |

**Assumptions to confirm**

- The app runs on your computer (vicky) as a local web app, with products in a local SQLite file behind a small API. A hosted version can come later.
- Version 1 covers one floor with many rooms (a full 1BHK or 2BHK), not multi-storey houses.
- Units are centimetres, with feet and inches as a display option.

**In version 1**

- 2D plan editor: walls with typed lengths, snapping, rooms from closed walls, doors and windows, dimensions, a traced underlay image.
- 3D view: live, side by side with the plan; orbit and walk modes; saved camera shots.
- Library: about 150 starter items across furniture, storage, beds, kitchen and bath, lighting, tech and decor; parametric wardrobes, drawers, desks and shelves; about 100 materials.
- Materials: drag onto a floor, one wall or one part of an item; tile size, grout and pattern; paint colours.
- Makeover: Before and After stages on one plan; slider on a saved shot; After-stage total in rupees.
- Render: progressive path-traced still from any saved shot, saved as PNG.
- Projects: save, autosave, duplicate, rename, delete, snapshots; templates.
- Products: a backend table and an entry form; item-to-product links; shopping list as a screen, CSV and PDF.
- Files: project zip in and out, GLB and OBJ export, PNG and PDF plan export, SH3D import.

**Later**

- Walkthrough video export, DXF export, multi-storey homes, Blender server renders, FBX and SKP import, affiliate feeds, phone layout.

## Architecture

*Diagram: Every view is drawn from one project document (app architecture · 5 interface panels, 1 store, 6 engine parts)*

Browser app: what you see\
Library · items, finishes\
2D plan · walls, rooms\
3D view · three.js scene\
Properties · size, finish\
Shopping list · links, total\
edits go in, views redraw\
Project store · one JSON document, undo history\
computed and saved by\
Engine and data\
Geometry core · wall joins, openings, rooms\
Assets · GLB models, materials, HDRIs\
Path tracer · photoreal stills, WebGPU\
Local storage · projects and snapshots\
Import and export · zip, GLB, OBJ, SH3D, PDF, CSV\
Product API on vicky · SQLite, 4 Indian stores

The 2D plan and 3D view never hold their own copies of the home: both redraw from the project store, so they can’t disagree. Products sit behind a small local API and reach the interface only through the properties card and the shopping list.

## Data model

A project is one JSON document; everything in 2D and 3D is computed from it, and products live in a separate backend table that items only point to.

| Entity | Key fields | Notes |
| --- | --- | --- |
| Project | id, name, createdAt, updatedAt, units, stages\[\], cameras\[\], snapshots\[\] | Saved locally; exported as a zip with its assets |
| Corner | id, x, y (cm) | Walls share corners, so moving one corner moves every wall that meets there |
| Wall | id, startCorner, endCorner, thickness, height, materialLeft, materialRight | Joins are mitred from the corner graph |
| Opening | id, wallId, type (door, window, arch), offset along wall, width, height, sill, modelId | Cuts its own hole; can only slide along its wall |
| Room | id, cornerIds\[\] (closed loop), name, floorMaterial, ceilingMaterial, ceilingHeight | Area computed, shown on the plan |
| Item | id, catalogId, stage, x, y, elevation, rotation, width, depth, height, materialOverrides{part: materialId}, productId | One record per placed piece |
| Catalog entry | id, name, category, tags, model (GLB or parametric generator), default size, parts\[\], thumbnail, licence, credit | Starter items from Poly Haven, Sweet Home 3D libraries and our own generators |
| Material | id, name, kind (tile, paint, wood, fabric, stone, metal, glass), maps (colour, normal, roughness), tile size, pattern, licence | ambientCG and Poly Haven, plus your uploads |
| Product (backend) | id, store, name, url, price (INR), dimensions (cm), colour, image, catalogId, lastChecked | IKEA India, Amazon India, Pepperfry, Urban Ladder; never shown in the editor except as a small card |
| Stage | id, name (Empty, Before, After), visible item ids | Items carry their stage; the plan is shared |

## Build plan

Each milestone ends with something you can open and use; the wall editor comes first because everything else sits on it.

1. **Skeleton:** Vite, React and TypeScript app; Blender-style panel layout; project store with undo; empty 2D and 3D views in sync.
2. **Walls and rooms:** corner graph, typed lengths, snapping, mitred joins ported from Sweet Home 3D, rooms from closed loops, dimensions, traced underlay.
3. **Doors, windows and 3D shell:** openings on walls; walls, floors and ceilings extruded in 3D with default materials and HDRI lighting.
4. **Library and placement:** catalog panel, drag into either view, wall-facing drops, stacking, move, rotate and scale with G, R, S and typed values; parametric storage.
5. **Materials:** material panel; drag onto floors, walls and item parts; tile size, grout and pattern; paint colours.
6. **Camera and makeover:** orbit and walk modes, saved shots, Before and After stages, comparison slider.
7. **Render:** path-traced stills from saved shots, PNG save.
8. **Products and shopping list:** SQLite table, entry form, item-to-product links, shopping list screen with CSV and PDF export.
9. **Files:** project zip, GLB and OBJ export, PNG and PDF plan, SH3D import, templates.

## Sources

Pages read on 15 to 17 Dec 2026; GitHub figures from the GitHub search API on 17 Dec 2026.

- [Sweet Home 3D user’s guide](https://www.sweethome3d.com/userGuide.html) and [license](https://www.sweethome3d.com/license/)
- [Planner 5D catalogue menu (web)](https://support.planner5d.com/en/articles/5876855-catalogue-menu-web), [3D mode (web)](https://support.planner5d.com/en/articles/5876719-using-3d-mode-web), [JustCreative Planner 5D review](https://justcreative.com/planner-5d-review/)
- [RoomSketcher first steps](https://help.roomsketcher.com/hc/en-us/articles/208845045)
- [Homestyler floor plan help](https://www.homestyler.com/learn/floor-plan) and [FAQ](https://www.homestyler.com/learn/faq)
- [Coohom help center](https://www.coohom.com/helpcenter) and [G2 reviews](https://www.g2.com/products/coohom)
- [Foyr Neo product page](https://foyr.com/neo-interior-design-software/) and [new features](https://foyr.com/whats-new/new-features)
- [SketchUp user interface](https://help.sketchup.com/en/sketchup/user-interface) and [toolbars](https://help.sketchup.com/en/sketchup/toolbars)
- [Blender regions](https://docs.blender.org/manual/en/4.0/interface/window_system/regions.html), [Blender FAQ on the GPL](https://www.blender.org/support/faq/)
- [three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer), [Poly Haven license](https://www.polyhaven.com/license)
- [IKEA glTF models write-up](https://bigdragon.neocities.org/posts/gltf2/gltf2), [Wayfair 3D model API post](https://www.aboutwayfair.com/tech-blog/welcome-to-wayfairs-realtime-3d-model-api)

Blender shortcuts listed are its default keymap from general knowledge; the keymap page could not be fetched.
