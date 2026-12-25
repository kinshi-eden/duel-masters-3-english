Duel Masters 3 - English translation patch (fan translation)
=============================================================

Build date: 25 December 2026

How to patch (the easy way)
  1. Open "Duel Masters 3 English Patcher.html" in your browser (on GitHub: click the file, then "Download
     raw file", and open the downloaded file). It works offline; nothing is uploaded.
  2. Follow the steps on the page:
     Step 1: choose your Japanese Duel Masters 3 ROM. Both Japanese releases work; the page finds out
             which one you have.
     Step 2: choose your Duel Masters 2 ROM, or click "Continue without it". With it the game also gets
             the old cards, the old booster packs and the ultimate decks (see below).
     Step 3: tick "Add the 236 new cards" if you want them (sets DM-09 to DM-12). The password NEWCARDS
             works only in a game that was made with this box ticked. Without a Duel Masters 2 ROM
             this also adds the old cards (300 of them with a "?" as picture), the old booster packs
             and the ultimate decks. Details: folder new-cards.
     Step 4: click "Create English ROM". The page saves "Duel Masters 3 (English).gba", or
             "Duel Masters 3 (English) (New Cards).gba" if you ticked the box.
  The page checks every step; if your ROM isn't one it knows, it tells you instead of making a broken file.
  It needs a current browser (Chrome, Edge, Firefox or Safari from 2023 or later).
  Android: open the page with Chrome or Firefox, not with "HTML Viewer". iPhone / iPad: the Files preview
  cannot run it; use a computer, or an app that runs local web pages (for example Documents by Readdle).

The English ROM is 16 MB (16,777,216 bytes), CRC32 93079AC9 (07A1FCFC with the Duel Masters 2 extras).
With the new cards it is 32 MB; its CRC32 is in the folder new-cards.

Patching by hand (BPS patcher)
  If you prefer your own patcher (Rom Patcher JS, Floating IPS / Flips), use the patch for your release.
  Both are 8,388,608-byte Japanese ROMs and both patches give exactly the same English ROM:

      Rev 1 (later release)   -> "Duel Masters 3 (English).bps"
        CRC32   D2B9CFB6
        MD5     9f06bd310c8d20249b745e38104067d9
        SHA-1   05ad843564c663a050e137ae0ec07d09f585c714

      Rev 0 (first release)   -> "Duel Masters 3 (English) (Rev 0).bps"
        CRC32   D65E3E03
        MD5     0635910eceb7b59722a49c9d7d12bbc2
        SHA-1   07617a0c443010fff99fdf292e3dd556b2c5d406

  A patcher refuses a file the patch was not made for (other dump, already patched, headered copy).
  These patches give the English translation of the game as it is. The extras that need Duel Masters 2
  (old cards, old booster packs, ultimate decks) are only available through the patcher page.

Optional: the extras that need Duel Masters 2
  Without a Duel Masters 2 ROM you get the English translation of Duel Masters 3 as the game is: its own
  395 cards, its own booster packs, four decks per Free Duel rival. (Exception: if you tick the new
  cards, the three things below are in the game too, but 300 of the old cards then have a "?" as picture.)
  If you own
    Duel Masters 2 - Kirifuda Shoubu Ver. (Japan), 8,388,608 bytes, CRC32 4D6A5E1D
  choose it in step 2 of the patcher page. Then the page also adds the three things below. If you already
  made the translation-only ROM with this version of the page, you can choose it in step 1 to add them.
  Save files keep working when you add the extras: a save of the translation-only ROM works in the
  ROM with them. Not the other way round: once a save holds old cards, keep playing it with the ROM
  with the extras (the translation-only ROM has no list rows or pictures for those cards).
  Use the save file (.sav), not a quick save (save state) of the emulator: a quick save of another ROM can
  lose all your cards. Save inside the game before you change the ROM, and give a copy of the .sav file the
  same name as the new ROM.
  (The earlier edition, Duel Masters 2 - Invincible Advance, is a different ROM and is not supported.)

  The old cards
    The 360 cards of Sets 1-5 (the cards of the earlier games) with their original pictures and English
    names: in the card file, the deck editor, the lists and in duels. 60 of them are in Duel Masters 3
    anyway, so the game grows from 395 to 695 cards. The password OLDCARDS gives four
    of each, once.

  Booster packs for the old sets
    The card shop sells five more packs, DM-01 to DM-05, one for each of the first five sets, with the
    pack designs of Duel Masters 2. On the pack screen press DOWN to switch to them and UP to go back;
    LEFT / RIGHT pick the set. A pack costs 150 DP and holds five cards of its set.

  Ultimate decks in Free Duel
    Every rival in Free Duel has a fifth deck. The 20 decks are built from tournament decks of the
    real card game for these sets (for example the Astral Reef deck that won the 2003 national
    tournament) and fitted to each character's civilizations and signature cards. They use all cards,
    the old sets included. The ultimate deck is always the entry after the decks you have unlocked;
    with all four unlocked, press DOWN on the fourth deck to switch its box to the ultimate deck (UP
    switches back). The story is not changed. A win
    over an ultimate deck is counted like a win over that rival's first deck.

Good to know
  - Start a new game with the English ROM, and type your name on the abc or ABC tab (small and capital
    letters). (Saves of an older version of this patch keep working.)
  - Still in Japanese: the staff credits of the ending, and the kana tabs of the keyboard (you need them for the
    original Japanese passwords). If you find anything else in Japanese, please report it.

Changes since the release of 15 December 2026
  Saves keep working.
  - Duel messages with long card names no longer run out of the box or lose their first letters, and long lines no
    longer erase a piece of the box's right frame.
  - Now in English: the tournament titles on the duel status screen, the titles of the badge shop, the prize card and
    the link error screen, the card trade screens and the values in the Card Changer.
  - The names and round labels in the Battle Arena are no longer garbled. The Talk button says Talk (it was Auto).
  - Free Duel rival screen: the label says YOUR DECK (it was PUZZLE DECK), and the win rate has its decimal point.
  - The names of the Survivors in the duel window are bright and easy to read.
  - Big card pictures: the name bars of Dark Hydra and Ultimate Dragon are whole again, and many other cards lose
    a black dot next to the name.
  - Card names in duel messages, help and Arena tips now match the cards. About 20 card texts, several names in the
    story and the messages of five tap abilities are corrected.
  - One patcher page instead of two: the 236 new cards are now a box to tick in this page. The page has a new
    design that leads you through the steps, and it says more clearly what is wrong with a file (zip file, changed
    ROM, another game). You can drop several files at once; it finds the right ones.

Changes since the release of 26 November 2026
  New
  - A patcher page ("Duel Masters 3 English Patcher.html"): patch in the browser, offline, with every
    step checked.
  - Both Japanese releases work now: a second patch for the first release (Rev 0).
  - Optional, with your own Duel Masters 2 ROM (see above): the 360 old cards of Sets 1-5 with their
    pictures and the password OLDCARDS, booster packs DM-01 to DM-05 in the card shop with the pack
    designs of Duel Masters 2, and an ultimate fifth deck for every Free Duel rival.
  Fixed
  - Passwords: after FIREHERO had been used, every other password was refused as "already entered",
    the repeatable WANTDP and GETBADGES too. Saves made with the old version need no repair.
  - Card texts with a tap ability showed stray characters around "Tap" ("this creature's {{Tap}}
    ability"): they now show the game's tap symbol.
  - Rival 6 is now called Jamira (was "Jabira").
  - The card pictures' name bars keep their original look: the Japanese name is now covered by the
    bar's own pattern instead of a plain colour.
  - Free Duel rival screen: the small label above your deck had leftover pixels of the Japanese text under it.
    (fixed 15 December 2026; saves keep working)

Passwords
  Enter them at the DM Center > Password: press the R button twice until the ABC tab (capital letters) is lit. The
  original Japanese passwords still work too. Card passwords work once; NEWCARDS, WANTDP and GETBADGES can be
  used again.

  FIREHERO   4x Valborg
  ROARING    4x Zaschack
  DARKLORD   4x Giliam
  DARKBLADE  4x Amnis
  DEVOURER   4x Olgate
  DRAGONCRY  4x Velyrika Dragon
  INFINITY   4x Ultimate Dragon
  SHIFTER    4x Saberfili
  DRAGONOID  4x Baham
  GUARDIAN   4x Dyno Mantis
  HADESLORD  4x Dark Hydra
  ALLATTACK  4x Mirror F. Dragon
  DRAWNOW    4x Astral Warper
  ALLIES     4x Balga Geyser
  UNDYING    4x Elena
  FIREWATCH  4x Pearl Carras
  SHIELDFIX  4x Kazamira
  NOBEASTS   4x Aqua Hunter
  READYGO    4x Emperor Aloera
  LIGHTBANE  4x Twilight Terror
  SUPPLYCUT  4x Millstone Man
  FISHERMAN  4x Ganzo
  UNBEATEN   4x Galberius Dragon
  GHOSTBUST  4x Verdant Hammer
  REGROWTH   4x Parthia
  SEIZEIT    4x Natalia
  COMEBACK   4x Nolka Solka
  BACKFORTH  4x Hurricane Fish
  DRAWORNOT  4x Cannabis
  PRINCESS   4x Aioria
  TOUGHONE   4x Hakanage
  REVIVAL    4x Calamity Dragon
  WEAKWINS   4x Gett's Sling
  TRYHARD    4x Entropy Giant
  MASTERIT   4x Flipull
  SOULDASH   all Set 6 cards x4
  DADADAN7   all Set 7 cards x4
  DONDON8    all Set 8 cards x4
  BOOM9      all Set 9 cards x4
  OLDCARDS   all old cards (Sets 1-5) x4 (only with Duel Masters 2 or the new cards; see below)
  NEWCARDS   all 236 new cards x4 (repeatable; only in a ROM made with the new cards)
  WANTDP     +5000 DP (repeatable)
  GETBADGES  +100 badges (repeatable)

  OLDCARDS is new to this patch. It exists in a ROM made with the Duel Masters 2 ROM or with the new cards;
  in the translation-only ROM it is refused as wrong. In a ROM with the new cards it gives four of every new
  card too. The old cards then count as owned and work like every other card:
  they have their own rows in the deck editor and the deck lists, and five new pages in the card
  file (DM-01 to DM-05, one page per civilization).
