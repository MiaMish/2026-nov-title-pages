# Elements gallery: relevant title-page illustrations

Visual audit, 23 November 2026, requested by the author. Research-only interpretation; no release table or established classification changed.

## Population and inputs

The linked live gallery, filtered to `tp_nov_26_elements`, lists 278 editions. Membership matches the 278 active Elements items in `dataset/data/items.csv`, excluding the fixed temporary holds. All retained reprints count independently. This audit does not use the historical 286-representative or 320-edition research populations.

Source gallery: https://euclides.huma-num.fr/resourcebox/gallery?filters=%7B%22study_corpora%22%3A%5B%7B%22label%22%3A%22Title%20Pages%20(November%202026%2C%20Elements)%22%2C%22value%22%3A%22tp_nov_26_elements%22%7D%5D%7D

All 278 gallery cards were inventoried. The 247 displayed image filenames were matched to the local source archive at `/Users/mia/dev/personal/elements-dh/ocrflow/store/data/tps/imgs/`. Each image was visually inspected in a contact sheet; potentially qualifying and ambiguous details were enlarged. The 31 cards marked Not Available remain unassessed. `manifest.json` and `decisions.csv` retain exact filenames, SHA-256 hashes and public image URLs, plus decisions and reasons. The source archive is read-only evidence for this investigation, not a replacement for frozen research metadata. Images themselves are not added to the release or committed here.

## Rule and result

Count a leaf when it has recognizable subject-bearing pictorial imagery: Euclid/mathematical practitioners, cosmology, mathematical arts, instruments, or prominently represented geometrical solids. A frame qualifies only where its imagery carries that subject. Exclude generic figural surrounds, floral ornament, arms alone, religious emblems, and printer/publisher devices, even when the device depicts a sphere or compass. Count the selected leaf shown in the gallery, not additional frontispieces or plates elsewhere in the book. This is a visual relevance classification, not proof that an image was newly commissioned or unique to one edition.

| Decision | Items |
|---|---:|
| Relevant pictorial illustration | 21 |
| Uncertain whether relevant study scene is a printer device | 1 |
| Diagram-only opening/title leaves | 9 |
| Available images without qualifying illustration | 216 |
| Gallery image unavailable | 31 |
| Total active Elements items | 278 |

**Strict pictorial count: 21 of 247 available images (8.5%).** The numerator includes reprints and repeated compositions as separate items. It does not establish that the 31 unavailable leaves lack illustrations.

Cologne 1602 is the one unresolved additional pictorial case: the image clearly shows mathematical study and instruments, but legacy metadata calls it a printer device. That flag is not sufficient evidence by itself (the same metadata misleadingly flags the Rome 1545 Euclid portraits). Keep this case outside the strict count pending device identification; including it gives 22.

If mathematical diagrams are included as illustrations, eight further conventional title pages qualify: Paris 1612, Rotterdam 1632, Uppsala 1642, Antwerp 1654, Antwerp 1665, Antwerp 1672, Amsterdam 1683 and Amsterdam 1701b. That produces **29**, or 30 if Cologne 1602 is accepted. Venice 1482 adds a diagram-bearing opening text leaf rather than a conventional title page; count it separately. Mathematical motto designs in the five Tacquet editions are treated as diagrams/emblems in this optional total, not as pictorial scenes.

Close boundary decisions are explicit in the CSV: Messina 1558's large labelled spherical illustration, Alcala 1637's polyhedra, Rome 1680's mathematical instruments within a trophy, and Venice 1647's displayed engraved title are included. Lyon 1557's generic classical surround and Oxford 1703's institutional Athena vignette are excluded. Blaeu, Waesberge and Gaesbeeck devices are excluded despite their scientific imagery.

For the Rome 1545 portrait identification, the University of Utah Library explicitly describes the Italian leaf as replacing Blado's eagle device with a portrait of Euclid: https://lib.utah.edu/collections/rarebooks/exhibits/past/laparolascritta . The Greek leaf visibly uses the same portrait block. Other decisions are the present visual readings, not claims inherited from the existing illustration flags.

## Verification

The CSV and JSON agree row for row; 278 unique IDs match the current active Elements membership; all 247 inspected source-image hashes were verified. `python3 research/scripts/check_base_keys.py` passed, preserving the independent frozen historical populations. No manuscript claim or release category is revised by this research audit; author acceptance and any promotion remain separate work.
