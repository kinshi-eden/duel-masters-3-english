# Duel Masters 3 (GBA) – English translation

Fan translation of the Japan-only Game Boy Advance game **Duel Masters 3**. This repository holds the translated
script and the tools that build the English ROM and the `.bps` patch. It contains no ROM, and the game's Japanese
script is not included (only the Japanese card names, which the tools use as keys, and a few strings the translation
leaves alone); everything else game-specific is read from your own copy of the Japanese ROM during the build.

Just want to play?

1. **[Download the patcher page](https://github.com/kinshi-eden/duel-masters-3-english/releases/latest/download/Duel.Masters.3.English.Patcher.html)** (one file, 7 MB).
2. Open the downloaded file in Chrome, Edge, Firefox or Safari and follow the steps. It works offline.

On Android open the file with Chrome or Firefox, not with "HTML Viewer". On an iPhone or iPad the page does not run in
the Files preview; use a computer, or an app that runs local web pages (for example Documents by Readdle). Or [download the zip](https://github.com/kinshi-eden/duel-masters-3-english/releases/latest/download/Duel.Masters.3.English.zip)
and apply the `.bps` patch for your ROM with a patcher of your own; the README in the zip has the details.

**Italiano:** there is also an Italian version: [download the Italian patcher page](https://github.com/kinshi-eden/duel-masters-3-english/releases/latest/download/Duel.Masters.3.Italian.Patcher.html)
and open it in your browser, or [download the Italian zip](https://github.com/kinshi-eden/duel-masters-3-english/releases/latest/download/Duel.Masters.3.Italian.zip)
and apply the `.bps` patch for your ROM (instructions in Italian: `LEGGIMI.txt` in the zip).

All versions and what changed: [Releases](https://github.com/kinshi-eden/duel-masters-3-english/releases). The same files, with screenshots, are in [`release/`](release).

**New cards (optional):** the same page can also add 236 newer cards (sets DM-09 to DM-12): tick "Add the 236 new
cards" in step 3. It works with or without a Duel Masters 2 ROM: without one, the new cards
and 300 of the old cards (sets 1-5) show a "?" as picture. You can put your own pictures on the new cards. To get the new cards in the game, go
to DM Center > Password, press the R button twice until the ABC tab (capital letters) is lit, and enter `NEWCARDS`: you get four of
every new card. The details are in [`release/new-cards/`](release/new-cards).
The tools that make these cards, and a card editor for making your own, are in
[duel-masters-3-card-editor](https://github.com/kinshi-eden/duel-masters-3-card-editor).

Related: [Duel Masters 1](https://github.com/kinshi-eden/duel-masters-1-english) and [Duel Masters 2](https://github.com/kinshi-eden/duel-masters-2-english).

## Building

You need:

- **Python 3.10+** (no extra packages for the build itself; Pillow is only needed by some analysis tools)
- **armips v0.11** – download it from https://github.com/Kingcom/armips and put `armips.exe` into `tools/armips/`
- your own Japanese ROM, saved in the repository root as **`Duel Masters 3.gba`**
  (Rev 1: 8,388,608 bytes, CRC32 `D2B9CFB6`)

Then, from the `tools` folder:

```
python extract.py "../Duel Masters 3.gba" ../script_jp     # Japanese text banks, used for card name lookups
python build.py ../script_en DM3_EN                       # -> build/DM3_EN_base.gba, build/DM3_EN.bps, ...
```

The build makes two ROMs. `build/DM3_EN_base.gba` is the translation-only ROM, 16 MB, CRC32 `93079AC9` (the release
build); `build/DM3_EN.bps` is the release patch that produces it. `build/DM3_EN_main.gba` (CRC32 `C5597D23`) also has
the old cards (Sets 1-5), booster packs for them and a fifth "ultimate" deck per Free Duel rival;
`build/DM3_EN_extras.bps` turns the first ROM into the second. Players get these extras through the patcher
page (see below): with their own Duel Masters 2 ROM, or together with the new cards.

### Optional: patch for the first release (Rev 0)

The build uses Rev 1 (`D2B9CFB6`, header version byte 1). If a copy of the first release, Rev 0 (CRC32 `D65E3E03`),
is in the repository root as well (any file name), the build also writes `build/DM3_EN_rev0.bps`, which turns Rev 0
into the same English ROM, and `build/rev0_to_rev1.bps` (Rev 0 -> Rev 1) for the patcher page. Rev 1 moved code early in the ROM, so this patch is made by `tools/bps_any.py`, which
also copies data that moved.

### Optional: the Duel Masters 2 art

300 of the 360 old cards (Sets 1-5) have no picture of their own in Duel Masters 3; Duel Masters 2 has them, and
pack designs for the five old sets. If `Duel Masters 2 - Kirifuda Shoubu Ver. (Japan).gba` (CRC32 `4D6A5E1D`) is in
the repository root as well, the last build steps (`tools/oldart_gfx.py`, `tools/oldpacks_art.py`) copy them into
`build/DM3_EN.gba` (big pictures with the English names drawn on, small duel pictures, list thumbnails, pack
pictures), which then has CRC32 `07A1FCFC`; the other ROMs and the `.bps` files stay without them. The build also
writes `build/oldcards_addon.json` (only the English-name pixels and addresses, no DM2 data). With that and the Rev 0
converter (see above) present, the build runs `tools/make_patcher_html.py`, which makes `build/share/Duel Masters 3
English Patcher.html`: the offline page players use to patch either Japanese release. With their own Duel Masters 2
ROM the page also applies the extras patch and adds that ROM's art; without it, it gives the translation-only ROM.
The page itself is `tools/patcher_page.html`, its texts are in `tools/patcher_text.json`, and
`node tools/test_patcher_page.js` tests it. The page in `release/` is the same one with the step for the new cards: it
is made by `newcards/make_share.py` in
[duel-masters-3-card-editor](https://github.com/kinshi-eden/duel-masters-3-card-editor).

## Layout

| Folder | Contents |
|---|---|
| `script_en/` | The English script, one file per text bank (what the build inserts) |
| `translation/` | Translation sources (story, menus, battle text, card names and card text); `tools/merge.py` applies them to `script_en/` (run `build.py` once first: it makes the font width tables that `merge.py` reads) |
| `tools/` | Build pipeline: `build.py` runs text insertion, the VWF assembly (`vwf.asm`), and the graphics scripts (`*_gfx.py`, `imgtext.py`) |
| `tools/art/` | Hand-drawn replacement graphics (WIN! oval, classroom sign); see `tools/art/README.txt` |
| `italian/` | The files of the Italian version and its build script (see below) |
| `release/` | The patches and patcher pages (no ROM data: they only work with your own ROMs) |
| `tools/banner_masks.json` | Cached banner letter shapes, so the build needs neither Pillow nor the Arial Black font |

## Notes

- Card names and rules text follow the official English Duel Masters cards; cards that only exist in this game use
  the names from the English Duel Masters Wiki.
- This is a non-commercial fan project and is not affiliated with Takara Tomy, Shogakukan or Wizards of the Coast.
  Please don't share ROMs or patched ROMs.

## Italian version

`italian/` holds only the files that differ from the English version: the Italian text
(`italian/translation/zzz_italian.txt`, applied after the English sources) and Italian copies of the tools that draw
words into the graphics. With everything from "Building" in place, run from the repository root:

```
python italian/build_italian.py
```

It copies the repository to `build/italian/`, puts the Italian files over it and builds there. The result is
`build/italian/build/DM3_IT_base.gba` (CRC32 `5F19A35B`), `DM3_IT.bps` and, with the optional ROMs of the sections above,
the Rev 0 patch, `DM3_IT.gba` (CRC32 `A146FC51`) and the Italian patcher page. `node build/italian/tools/test_patcher_page.js DM3_IT`
tests that page.

A change to an English tool that also exists in `italian/tools/` has to be made there too, and a new text of the patcher
page has to be added to `italian/tools/patcher_text.json`. Card, race, character, deck
and set names stay in English. The translation was only partly checked in an emulator and has not been
proofread by a native speaker yet, so corrections are welcome. The new cards are only in the English
patcher page.

## Licence

The tools and the translation text in this repository are under the MIT licence (see `LICENSE`). That does not cover
the games themselves or anything derived from them.
