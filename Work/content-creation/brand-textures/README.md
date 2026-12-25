# Brand textures

Textures pulled with code out of real pictures in the style library, for the graphic elements. This is the first set, from Dec 25, 2026. The work started again on Dec 26 with a second set, which is not in this copy.

## FIXED (only Rahul changes this section)
None yet.

## What is where
- `patches/`: the piece cut from each picture.
- `textures/`: the finished textures. `_tile.png` repeats without a seam, `_thr.png` and `_thr.npy` say where ink sits at each darkness, folders hold single brush marks.
- `textures/index.json`: the full record, with patch position, size and colors.
- `src/`: the code that made them. `extract.py` and `sw.sh` hold paths of the cloud machine they ran on, so change those before a new run.

## Where each texture came from
The picture files are in `Work/content-creation/style-library/images/art/` on branch `content/style-library-real-art-2026-12-22`. License is the one recorded in the style library.

| Texture | Files | How | Picture | Artist | Style in the library | Picture file | License |
| --- | --- | --- | --- | --- | --- | --- | --- |
| conte | `conte_tile.png`, `conte_thr.png`, `conte_thr.npy` | extracted tile | [The walking man (Georges seurat en marche022300)](<https://commons.wikimedia.org/wiki/File:Georges_seurat_en_marche022300).jpg>) | Georges Seurat | Pencil and charcoal | `pencil-charcoal-2.jpg` | Public domain |
| litho | `litho_tile.png`, `litho_thr.png`, `litho_thr.npy` | extracted tile | [Divan Japonais, 1893](<https://commons.wikimedia.org/wiki/File:Henri_de_Toulouse-Lautrec_-_Divan_Japonais_-_Google_Art_Project.jpg>) | Henri de Toulouse-Lautrec | Belle Epoque poster | `belle-epoque-poster-1.jpg` | Public domain |
| signac | `signac_tile.png`, `signac_thr.png`, `signac_thr.npy` | extracted tile | [The Port of Saint-Tropez, 1901](<https://commons.wikimedia.org/wiki/File:Paul_Signac_-_The_Port_of_Saint-Tropez_-_Google_Art_Project.jpg>) | Paul Signac | Pointillism | `pointillism-2.jpg` | Public domain |
| signac_water | `signac_water_tile.png`, `signac_water_thr.png`, `signac_water_thr.npy` | extracted tile | [The Port of Saint-Tropez, 1901](<https://commons.wikimedia.org/wiki/File:Paul_Signac_-_The_Port_of_Saint-Tropez_-_Google_Art_Project.jpg>) | Paul Signac | Pointillism | `pointillism-2.jpg` | Public domain |
| munch | `munch_tile.png`, `munch_thr.png`, `munch_thr.npy` | extracted tile | [The Scream, 1893](<https://commons.wikimedia.org/wiki/File:Edvard_Munch,_1893,_The_Scream,_oil,_tempera_and_pastel_on_cardboard,_91_x_73_cm,_National_Gallery_of_Norway.jpg>) | Edvard Munch | Edvard Munch | `expressionism-2.jpg` | Public domain |
| vangogh | `vangogh_tile.png`, `vangogh_thr.png`, `vangogh_thr.npy` | extracted tile | [The Starry Night, 1889](<https://commons.wikimedia.org/wiki/File:Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg>) | Vincent van Gogh | Post-Impressionism | `post-impressionism-1.jpg` | Public domain |
| canvas | `canvas_tile.png`, `canvas_thr.png`, `canvas_thr.npy` | extracted tile | [Supremus 55, 1916](<https://commons.wikimedia.org/wiki/File:Supremus_55_(Malevich,_1916).jpg>) | Kazimir Malevich | Suprematism | `suprematism-2.jpg` | Public domain |
| redon_dark | `redon_dark_tile.png`, `redon_dark_thr.png`, `redon_dark_thr.npy` | extracted tile | [The Eye, Like a Strange Balloon, 1882](<https://commons.wikimedia.org/wiki/File:To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg>) | Odilon Redon | Surrealism (an 1882 print) | `surrealism-2.jpg` | Public domain |
| redon_pale | `redon_pale_tile.png`, `redon_pale_thr.png`, `redon_pale_thr.npy` | extracted tile | [The Eye, Like a Strange Balloon, 1882](<https://commons.wikimedia.org/wiki/File:To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg>) | Odilon Redon | Surrealism (an 1882 print) | `surrealism-2.jpg` | Public domain |
| redon_sky | `redon_sky_tile.png`, `redon_sky_thr.png`, `redon_sky_thr.npy` | extracted tile | [The Eye, Like a Strange Balloon, 1882](<https://commons.wikimedia.org/wiki/File:To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg>) | Odilon Redon | Surrealism (an 1882 print) | `surrealism-2.jpg` | Public domain |
| redon_scratch | `redon_scratch_tile.png`, `redon_scratch_thr.png`, `redon_scratch_thr.npy` | extracted tile | [The Eye, Like a Strange Balloon, 1882](<https://commons.wikimedia.org/wiki/File:To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg>) | Odilon Redon | Surrealism (an 1882 print) | `surrealism-2.jpg` | Public domain |
| blockprint | `blockprint_tile.png`, `blockprint_thr.png`, `blockprint_thr.npy` | extracted tile | [The Great Wave, about 1830](<https://commons.wikimedia.org/wiki/File:Tsunami_by_hokusai_19th_century.jpg>) | Katsushika Hokusai | Ukiyo-e | `ukiyo-e-1.jpg` | Public domain |
| derain | `derain/` | extracted sprites | [Charing Cross Bridge, 1906](<https://commons.wikimedia.org/wiki/File:Derain_CharingCrossBridge.png>) | Andre Derain | Fauvism | `fauvism-1.jpg` | Public domain |
| monet | `monet/` | extracted sprites | [Impression, Sunrise, 1872](<https://commons.wikimedia.org/wiki/File:Monet_-_Impression,_Sunrise.jpg>) | Claude Monet | Impressionism | `impressionism-1.jpg` | Public domain |
| foam | `foam/` | extracted sprites | [The Great Wave, about 1830](<https://commons.wikimedia.org/wiki/File:Tsunami_by_hokusai_19th_century.jpg>) | Katsushika Hokusai | Ukiyo-e | `ukiyo-e-1.jpg` | Public domain |
| rain | `rain_mask.png` | extracted mask and measurements | [Sudden Shower over Shin-Ohashi Bridge, 1857](<https://commons.wikimedia.org/wiki/File:Hiroshige_Atake_sous_une_averse_soudaine.jpg>) | Utagawa Hiroshige | Ukiyo-e | `ukiyo-e-2.jpg` | Public domain |
| banknote | none | measured, then drawn | [US five dollar note, series 2003A](<https://commons.wikimedia.org/wiki/File:US_$5_series_2003A_obverse.jpg>) | Bureau of Engraving and Printing | Engraving | `engraving-2.jpg` | Public domain |
| raphael | none | sampled palette | [The School of Athens, 1511](<https://commons.wikimedia.org/wiki/File:%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg>) | Raphael | Renaissance | `renaissance-1.jpg` | Public domain |
| vaneyck | none | sampled palette | [The Arnolfini Portrait, 1434](<https://commons.wikimedia.org/wiki/File:Van_Eyck_-_Arnolfini_Portrait.jpg>) | Jan van Eyck | Renaissance | `renaissance-2.jpg` | Public domain |
| hokusai_pal | none | sampled palette | [The Great Wave, about 1830](<https://commons.wikimedia.org/wiki/File:Tsunami_by_hokusai_19th_century.jpg>) | Katsushika Hokusai | Ukiyo-e | `ukiyo-e-1.jpg` | Public domain |
| lautrec_pal | none | sampled palette | [Divan Japonais, 1893](<https://commons.wikimedia.org/wiki/File:Henri_de_Toulouse-Lautrec_-_Divan_Japonais_-_Google_Art_Project.jpg>) | Henri de Toulouse-Lautrec | Belle Epoque poster | `belle-epoque-poster-1.jpg` | Public domain |
