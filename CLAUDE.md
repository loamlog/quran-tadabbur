# How to edit this notebook
Working on the app itself: read docs/TASTE.md (what the owner likes and refuses) and docs/ROUND22.md (what to do now; docs/ROUND21.md, 20, 19, 18, 17, 16 and 15 are what was done before it) first; PROJECT_HANDOFF.md for how the code is laid out. Translating pages: docs/TRANSLATE.md.

One hand-edited `index.html`, no build. The same file runs on GitHub Pages and in the Claude artifact
(de1f5161-8406-4c4a-8655-406f241771f5); the artifact is an old version and is no longer updated (owner, 1 Jan 2027): publish to GitHub only. `IN` (window.claude present) tells them apart.

Clone without the 480 MB of audio: `git clone --filter=blob:none --sparse <url>` (add `data` or `bk` with `git sparse-checkout add`).

## Never break saved notes
Readers' notes live in their browser: localStorage `td-*` plus IndexedDB `td-notebook` (stores `n`, `bak`).
- Never rename or clear those keys, the database, its stores, or the ids `n### k### i###[-n] s0-6 h0-6 links cats marks days plan place`.
- Never change the meaning of existing fields (`t`, `p`, `s`, `l`, `c`, `m`, `u`); only add new ones. New ids must also match `DID`.
- Keep the site at the same address: another address is another, empty notebook.
- Never commit a reader's notes or a `tadabbur-notes-*.json` backup: this repository is public.
- Before pushing: write a note with the old version, open the new one in the same browser profile, check it is still there.

## Files
`data/acts.json` which ayah each practice and guidance belongs to, from the ayah the book prints after it; change only with `python3 tools/ties.py` after reading the picture, never by guess.
`tools/terms.txt` the Arabic behind each technical term; `tools/build.py` puts it into `data/tr.json`, so never edit that file by hand
`fonts/ar-*.woff2` Amiri (OFL), only for Arabic and ﷺ inside Thai text
`data/` text and word data · `bk/0-60.json` book pages, ten each · `au/SSSAAA.mp3` recitation · `qpc.woff2` mushaf font

`data/waqf.json` where Sheikh al-Husary stopped and went on: built from `waqf/` by `python3 tools/waqf.py`, never by hand or by guess; run it before every push to `main` (the source's terms: an app must follow its versions)
`data/waqf-app.json` the few stops this app found itself, apart from the source's; add one only with the evidence written in `docs/waqf-check.md` (`tools/waqf_listen.py`)

Thai names of the surahs (`sur[i][1]` in `data/meta.json`; `[4]` = the one used before, for searching) come from the same app by the same tool
`data/topics.json` the division by story, titles and limits copied from the owner's own app, and the parts this app cuts long ones into: `node tools/topics.js <clone of juz-amma-tracker-plus>/index.html` and then `python3 tools/parts_apply.py` (the changes of parts the owner approved), never by hand · the grounds of the stories (`TNC`): `python3 tools/tones.py` · `data/kinds.json` the kind of content of each story, read from the words of its title, checked by nobody yet: `python3 tools/kinds.py`, never by hand, never called confirmed (docs/kinds-check.md); kept as evidence, the app no longer reads it · `data/colours.json` the app's own four colours, which it does read: `python3 tools/colours.py` · `tools/parts_check.py` the parts against outside divisions, whose files and full tables never go into this public repository (docs/parts-check.md) · `python3 tools/topics_check.py` looks the division over · `fonts/surah.woff2` `mushaf/band.svg` copied outlines: `tools/mushaf/plates.*`

Tafsir (field `m` in `data/q*.json`, version in `tf` of `data/meta.json`) is QuranEnc.com's `thai_mokhtasar`, word for word: never edit, respell or shorten it. Update only with `python3 tools/tafsir.py`, which stops if anything is missing; `new` asks for a newer version, `check` compares.

`data/twin.json` which ayat are alike: built from the notebook's own words by `node tools/twin.js`, never by hand; run it after any change to the Arabic words or roots in `data/q*.json`, then `node tools/test/twin-data.js`. `tools/twin-src/notes.json` holds what named books say about a pair: add one only after reading the place itself, with its address; its summaries are for checking and are never shown: the site shows the original text or a whole translation that was let out, under the name of its writer. `data/phrase.json` which part of the Thai answers which words: places only, made by `python3 tools/phrase.py`; run it after any change to the translation. `data/gram.json` what kind of word each is (`tools/gram.py`, Quranic Arabic Corpus: its name and link must stay among the sources). `books/karmani/` a book for translation, its translation goes in `src/km/` only and `data/book*` is made by `tools/book.py`, never by hand; only the owner lets a sheet out. `twin/` the room that compares (docs/MUTASHABIHAT.md); its class names start with x, k or tw and stay inside #twn.

`data/th.json` is a copy of the translation of every ayah, for the page of a word; `data/find-m.json` is a copy of the tafsir and footnotes for searching: run `python3 tools/find.py` after any change to `data/q*.json`, never edit either.

What comes up by itself is glass: `--up --upb --ups --ug` on `#toast #ays.pop #sheet #mtip` only, never on the paper or behind the Quran's text. To see it in a test, `from h import *` (tools/test/h.py asks for GPU compositing; the software path draws blur wrongly at the edges).

One stylesheet, short names: `grep` a class or `--variable` before adding it. Three bugs of round 3.6 were names used twice.

## App install
`manifest.webmanifest` names the icon (`icons/na..nd-*.png`, `icon.png` for iPhone/iPad). `sw.js` is network-first; bump `C` only if its own logic changes.

## nabr/
A separate app (the mushaf with the dots where the voice is raised, for the owner's own checking): read `nabr/README.md`. It reads `data/` of this site live, so keep the shape of `meta` `q*` `find` `topics` `colours` `waqf` `audio` files.
