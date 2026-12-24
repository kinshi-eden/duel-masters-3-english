"""patcher_page_it.py ENGLISH_PAGE.html ITALIAN_PAGE.html   translates the texts of the patcher page"""
import sys
h = open(sys.argv[1], encoding="utf-8").read()
T=[('<html lang="en">','<html lang="it">'),("<title>Duel Masters 3 English Patcher</title>","<title>Duel Masters 3 - Patch italiana</title>"),("<h1>Duel Masters 3 English Patcher</h1>","<h1>Duel Masters 3 - Patch italiana</h1>"),
("""Turns your Japanese Duel Masters 3 ROM into the English version. Both Japanese releases work; the
page finds out which one you have. Everything runs here in your browser, offline; nothing is uploaded.""","""Trasforma la tua ROM giapponese di Duel Masters 3 nella versione italiana. Vanno bene entrambe le edizioni
giapponesi: la pagina riconosce da sola quale hai. Tutto avviene qui nel browser, offline; nulla viene caricato in rete."""),
("""<b>This page cannot work here: it is shown without JavaScript.</b> Android: open the file with Chrome or
Firefox (not "HTML Viewer"). iPhone / iPad: the Files preview cannot run it; use a computer, or an app that runs
local web pages (for example Documents by Readdle).""","""<b>Qui questa pagina non può funzionare: è mostrata senza JavaScript.</b> Android: apri il file con Chrome o
Firefox (non con "HTML Viewer"). iPhone / iPad: l'anteprima dell'app File non la esegue; usa un computer o un'app che
esegue pagine web locali (per esempio Documents di Readdle)."""),
("""<b>This page does not add the 236 new cards (sets DM-09 to DM-12, password NEWCARDS).</b> For those use the
other page, "Duel Masters 3 English Patcher (New Cards).html", in the folder release/new-cards of
github.com/kinshi-eden/duel-masters-3-english.""","""<b>Questa pagina non aggiunge le 236 nuove carte (set DM-09 - DM-12, password NEWCARDS).</b> Per quelle usa
l'altra pagina, "Duel Masters 3 English Patcher (New Cards).html" (solo in inglese), nella cartella release/new-cards di
github.com/kinshi-eden/duel-masters-3-english."""),
("1. Your Duel Masters 3 ROM","1. La tua ROM di Duel Masters 3"),("The Japanese Game Boy Advance ROM, unpatched (either release).","La ROM giapponese per Game Boy Advance, non modificata (una delle due edizioni)."),
("2. Optional: your Duel Masters 2 ROM","2. Facoltativo: la tua ROM di Duel Masters 2"),
("""If you add it, the game also gets the cards of Sets 1-5 with
their pictures and English names, booster packs for those sets in the card shop, and a fifth "ultimate" deck for
every Free Duel rival. Without it you get the English translation of the game as it is. Skip this step if you
don't have the ROM.""","""Se la aggiungi, il gioco riceve anche le carte dei Set 1-5 con
le loro immagini e i nomi inglesi, le buste di quei set nel negozio e un quinto mazzo "finale" per
ogni rivale del Duello libero. Senza, ottieni la traduzione italiana del gioco così com'è. Salta questo passo se
non hai la ROM."""),
(">Remove</button>",">Rimuovi</button>"),("3. Create the English ROM","3. Crea la ROM italiana"),(">Create English ROM</button>",">Crea ROM italiana</button>"),
('"Wait until the file" + (reading[1] && reading[2] ? "s are" : " is") + " read..."','"Attendi la lettura dei file..."'),
("Your ROM is already in English. Add the Duel Masters 2 ROM to add the old cards, booster packs and ultimate decks.","La tua ROM è già in italiano. Aggiungi la ROM di Duel Masters 2 per avere le vecchie carte, le buste e i mazzi finali."),
("Your ROM is already complete. Nothing to do.","La tua ROM è già completa. Non c'è nulla da fare."),
("Ready: old cards, booster packs and ultimate decks (your ROM is already in English).","Pronto: vecchie carte, buste e mazzi finali (la tua ROM è già in italiano)."),
("Ready: English patch + old cards, booster packs and ultimate decks.","Pronto: patch italiana + vecchie carte, buste e mazzi finali."),("Ready: English patch (translation only).","Pronto: patch italiana (solo traduzione)."),
("Duel Masters 3, Japanese, Rev 1 (later release)","Duel Masters 3 giapponese, Rev 1 (seconda edizione)"),("Duel Masters 3, Japanese, Rev 0 (first release)","Duel Masters 3 giapponese, Rev 0 (prima edizione)"),
("Duel Masters 3, already patched to English","Duel Masters 3 già in italiano"),("Duel Masters 3, English with the old cards","Duel Masters 3 in italiano con le vecchie carte"),
('"Reading..."','"Lettura..."'),("This file could not be read","Impossibile leggere questo file"),('"Duel Masters 2 found ("','"Trovato: Duel Masters 2 ("'),
("This is Duel Masters 2. Put it in box 2 and your Duel Masters 3 ROM in box 1.","Questo è Duel Masters 2. Mettilo nel riquadro 2 e la ROM di Duel Masters 3 nel riquadro 1."),
('KINDS[c][1] + " found ("','"Trovato: " + KINDS[c][1] + " ("'),("This is a Duel Masters 3 ROM. Put it in box 1.","Questa è una ROM di Duel Masters 3. Mettila nel riquadro 1."),
("This is a .zip file. Unpack it first and pick the .gba file inside.","Questo è un file .zip. Estrailo e scegli il file .gba che contiene."),
("This is a changed copy of Duel Masters 3 (CRC32 ","Questa è una copia modificata di Duel Masters 3 (CRC32 "),
("): already patched with another version of the patch or with your own pictures, or a bad dump. Start again from your original Japanese ROM.","): già modificata con un'altra versione della patch o con immagini tue, oppure un dump difettoso. Riparti dalla tua ROM giapponese originale."),
("This is a changed copy of Duel Masters 2 (CRC32 ","Questa è una copia modificata di Duel Masters 2 (CRC32 "),
("), for example an already translated one. Box 2 needs the original Japanese ROM, CRC32 ","), per esempio già tradotta. Nel riquadro 2 serve la ROM giapponese originale, CRC32 "),
("This is Duel Masters 1. This page is for Duel Masters 3.","Questo è Duel Masters 1. Questa pagina è per Duel Masters 3."),
("This browser is too old for this page. Use a current Chrome, Edge, Firefox or Safari (2023 or later).","Questo browser è troppo vecchio per questa pagina. Usa una versione attuale di Chrome, Edge, Firefox o Safari (dal 2023 in poi)."),
("Unknown file (CRC32 ","File sconosciuto (CRC32 "),('toLocaleString("en") + " bytes). "','toLocaleString("it") + " byte). "'),
("Expected the Japanese Duel Masters 3 ROM: Rev 1 (","Serve la ROM giapponese di Duel Masters 3: Rev 1 ("),('") or Rev 0 ("','") o Rev 0 ("'),
("). Other copies (modified, trimmed or bad dumps) can't be patched.","). Altre copie (modificate, tagliate o difettose) non si possono usare."),
("Expected Duel Masters 2 - Kirifuda Shoubu Ver. (Japan), CRC32 ","Serve Duel Masters 2 - Kirifuda Shoubu Ver. (Japan), CRC32 "),
("Converting Rev 0 to Rev 1...","Conversione da Rev 0 a Rev 1..."),("Applying the English patch...","Applicazione della patch italiana..."),("the English ROM does not match (CRC32 ","la ROM italiana non corrisponde (CRC32 "),
('"English ROM created"','"ROM italiana creata"'),("Adding the old cards, booster packs and ultimate decks...","Aggiunta di vecchie carte, buste e mazzi finali..."),
("the old cards did not come out right (CRC32 ","le vecchie carte non sono corrette (CRC32 "),("Adding the old card pictures...","Aggiunta delle immagini delle vecchie carte..."),
("the old card pictures did not come out right (CRC32 ","le immagini delle vecchie carte non sono corrette (CRC32 "),('", expected "','", atteso "'),
(' with the old cards (" + n + " pictures), booster packs and ultimate decks"',' con le vecchie carte (" + n + " immagini), le buste e i mazzi finali"'),
("Duel Masters 3 (English).gba","Duel Masters 3 (Italian).gba"),('"Save " + a.download','"Salva " + a.download'),('", verified (CRC32 "','", verificata (CRC32 "'),
(", from the files that were chosen when you pressed the button",", con i file scelti quando hai premuto il pulsante"),('"Failed: " + e.message + ". Nothing was saved."','"Errore: " + e.message + ". Nessun file salvato."')]
for a, b in T:
    if a not in h: raise SystemExit("text not found in the page: " + a)
    h = h.replace(a, b)
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(h)
