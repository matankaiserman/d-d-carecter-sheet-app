# D&D 2024 Character Companion

Offline mobile character sheet (PWA). Open https://matankaiserman.github.io/d-d-carecter-sheet-app/ and add it to your home screen.

## Credits
Spell data: System Reference Document 5.2 by Wizards of the Coast LLC, licensed under CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/). JSON via 5e-bits/5e-database (MIT).
Class features, subclasses, Eldritch Invocations, Metamagic and feats (rules.json): System Reference Document 5.2.1 by Wizards of the Coast LLC, CC-BY-4.0, converted from downfallx/dnd-5e-srd-markdown. Rebuild with tools/make_rules.py.
Subclass picker (subclasses.json): SRD subclasses with full text; other Player's Handbook (2024) subclasses are short summaries of their mechanics written in our own words (tools/phb_subclasses.py), not the book's text.

PDF reading: Mozilla PDF.js (Apache-2.0), bundled as pdf.min.mjs / pdf.worker.min.mjs. roll20.js parses the Roll20 D&D 2024 sheet export.
Extra spells (spells-extra.json, 921 spells) and 96 third-party subclasses in subclasses.json: Open Game Content from Kobold Press, Green Ronin and Open5e under the OGL 1.0a, and Spells That Don't Suck under CC-BY-4.0, via the Open5e project. See LICENSE-OGL.txt. Rebuild with tools/make_extra.py.
Extra feats (feats-extra.json): Player's Handbook (2024) feats that are not in the SRD, as short summaries of their mechanics in our own words (not the book's text); Tome of Heroes and Tal'Dorei feats as Open Game Content under the OGL 1.0a (see LICENSE-OGL.txt). Rebuild with tools/make_feats.py.
Subclasses from other 2024-rules books (Arcana Unleashed, Heroes of Faerûn, etc.) and subclass use-counters: short summaries of the mechanics in our own words (tools/more_subclasses.py). PHB subclass summaries and class tables were cross-checked against a reference site in December 2026.
spells-2024.json: 2024-rules spells that are not in the SRD (Player's Handbook 2024, Arcana Unleashed, Heroes of Faerûn) — spell facts plus short summaries in our own words (tools/spells_2024.py); it also restores the Player's Handbook names of SRD spells (e.g. Hideous Laughter → Tasha's Hideous Laughter). feats-extra.json now also covers Arcana Unleashed, Heroes of Faerûn and Ravenloft feats, in our own words.
Subclass choices and always-prepared subclass spells (tools/sub_choices.py): e.g. the Vestige Patron's domain and vestige type, Circle of the Land's land type, Battle Master maneuvers, Arcane Archer shots; the spells are added to the sheet automatically (★) and don't count against prepared spells. Existing characters: Features tab → subclass choices.
New Character wizard (creation.json, tools/make_creation.py): class, species (2024 Player's Handbook), 51 backgrounds (PHB 2024, Arcana Unleashed, Heroes of Faerûn, Ravenloft, Eberron), ability scores (standard array / point buy / manual) with background bonuses, skills, origin feats, starting equipment, AC; then the level-up screen runs for each level up to the chosen starting level. Species/background texts are short summaries in our own words.
Artificer (2024 rules, Eberron: Forge of the Artificer): class table, features, 5 subclasses (Alchemist, Armorer, Artillerist, Battle Smith, Cartographer), Steel Defender / Eldritch Cannon cards, artificer spell list tags — tools/make_artificer.py; texts are short summaries in our own words.
