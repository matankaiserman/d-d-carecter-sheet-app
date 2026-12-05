"""2024-rules spells that are not in the SRD (Player's Handbook 2024, Arcana Unleashed, Heroes of Faerûn):
spell facts (level, school, classes, time, range, components, duration) plus a SHORT SUMMARY IN OUR OWN WORDS
of what the spell does (not the books' text). Writes spells-2024.json in the same format as spells.json:
[name, level, school, classes, time, range, components, duration, concentration, ritual, text, source]
Also: SRD spells renamed in the SRD get their Player's Handbook name (ALIASES) — applied in the app.
"""
import json, pathlib

AU, FR, PHB = "Arcana Unleashed (2026)", "Heroes of Faerûn (2025)", "Player's Handbook (2024)"
C = 'Concentration, up to '
SP = []
def s(name, lvl, school, classes, time, rng, comp, dur, text, src, rit=0):
    SP.append([name, lvl, school, classes.split(), time, rng, comp, dur, 1 if dur.startswith('Concentration') else 0, rit, text + "\n(Summary in our words — see the book for the full text.)", src])

BSW = "bard sorcerer warlock wizard"
SWW = "sorcerer warlock wizard"

# ---------------- Arcana Unleashed ----------------
s("Aura of Evasion", 7, "Abjuration", SWW, "Action", "Self (30-ft emanation)", "V, S", C+"1 minute",
  "You and allies in the aura have Advantage on DEX saves, and on a DEX save for half damage take none on a success and half on a failure. Incapacitated creatures don't benefit.", AU)
s("Battle Familiar", 2, "Conjuration", "druid warlock wizard", "Action", "10 feet", "V, S, M (a diamond worth 25+ GP)", "1 hour",
  "Summon a combat familiar (Celestial, Fey or Fiend shaped like an animal) using the Battle Familiar stat block in Brute, Flyer or Stalker form; it rolls its own Initiative and fights as your ally. If you already have a Find Familiar familiar, it takes this stat block instead (keeping its HP) and gains the battle form's HP as Temporary HP; the spell ends when those run out.\n  Using a Higher-Level Spell Slot. The stat block uses the slot's level.", AU)
s("Catnap", 3, "Enchantment", "bard sorcerer wizard", "Action", "30 feet", "S, M (a pinch of sand)", "10 minutes",
  "Up to three willing creatures fall Unconscious. Damage or someone shaking them wakes them. A creature that sleeps the full 10 minutes gets the benefits of a Short Rest (once per Long Rest per creature).\n  Using a Higher-Level Spell Slot. One more creature per slot level above 3.", AU)
s("Detonate", 9, "Evocation", SWW, "Action", "500 feet", "V, S, M (a piece of tinder)", "Instantaneous",
  "A creature you can see makes a CON save: 10d10 Fire (half on success). Then it explodes: every other creature within 60 ft of it makes a DEX save (with Disadvantage if the target dropped to 0 HP) for 10d10 Fire, half on success. Unattended objects are damaged and flammables ignite.", AU)
s("Disruptive Tune", 2, "Abjuration", "bard sorcerer wizard", "Action", "120 feet", "V, S", C+"1 minute",
  "Creatures in a 20-ft-radius sphere make a CON save. On a failure they lose Concentration and have Disadvantage on Concentration saves while the spell lasts.", AU)
s("Distorted Distance", 4, "Illusion", "bard warlock wizard", "Action", "120 feet", "V, S", C+"10 minutes",
  "A 60-ft-radius sphere warps space. For each creature in it (and each that enters or ends its turn there), choose: INT save or 2d10 Psychic and the area is Difficult Terrain for it this turn; or +20 ft Speed until the end of its next turn. Once per turn per creature.", AU)
s("Dueling Ground", 2, "Abjuration", "bard cleric druid paladin ranger sorcerer warlock wizard", "10 minutes", "Touch", "V, S, M (a silk flag worth 100+ GP)", "1 hour",
  "Mark a 15-ft-radius dueling circle with two willing duelists. A duelist who drops to 0 HP (or would die instantly) inside is instead Stable and teleported outside. It ends if anyone else enters. The last duelist inside gets a glowing crown of runes.\n  Using a Higher-Level Spell Slot. One more duelist per slot level above 2.", AU, rit=1)
s("Enervation", 5, "Necromancy", SWW, "Action", "60 feet", "V, S", C+"1 minute",
  "DEX save: 6d8 Necrotic, and on later turns a Bonus Action deals 2d8 Necrotic automatically (ends if the target leaves range or has Cover). On a success: half the first damage and the spell ends. You heal half the Necrotic damage dealt.\n  Using a Higher-Level Spell Slot. Initial damage +1d8 per slot level above 5.", AU)
s("Entrancing Mirrors", 8, "Illusion", "bard sorcerer warlock wizard", "Action", "90 feet", "V, S, M (a mirror shard)", C+"1 minute",
  "Up to three creatures make an INT save: 7d6 Psychic and Stunned (Speed halved), repeating the save each turn; half damage only on a success.", AU)
s("Festering Blast", 4, "Necromancy", "druid sorcerer warlock wizard", "Action", "Self (60-ft line)", "V, S", "1 minute",
  "Creatures in a 60×10-ft line make a CON save: 4d10 Necrotic and Poisoned; while Poisoned they take 2d10 Poison at the start of each turn and repeat the save at the end of each turn.\n  Using a Higher-Level Spell Slot. Initial damage +1d10 per slot level above 4.", AU)
s("Fractured Awareness", 7, "Divination", "bard sorcerer warlock wizard", "Action", "120 feet", "V, S", C+"1 minute",
  "INT save: 12d10 Psychic and Disadvantage on D20 Tests (repeat the save each turn). Half damage and no other effect on a success.", AU)
s("Grave Ground", 5, "Necromancy", "cleric warlock wizard", "Action", "120 feet", "V, S, M (a handful of grave dirt)", C+"1 minute",
  "Up to four connected 10-ft squares fill with skeletal hands (Difficult Terrain for enemies). Enemies there when cast, entering, or ending their turn there make a STR save: 6d6 Necrotic and −1d6 to their damage rolls until the end of their next turn. Once per turn.\n  Using a Higher-Level Spell Slot. +1d6 per slot level above 5.", AU)
s("Hindsight", 9, "Divination", "wizard", "10 minutes", "500 feet", "V, S, M (a tiny hourglass worth 500+ GP, consumed)", C+"1 hour",
  "See visions of everything that happened in range over the past 10 years, about a day per second; you can pause, rewind and fast-forward.", AU)
s("Illusory Dragon", 8, "Illusion", "wizard", "Action", "120 feet", "S", C+"1 minute",
  "A Huge, tangible shadow dragon appears (immune to damage and conditions). Enemies that see it make a WIS save or drop what they hold and are Frightened. Bonus Action: move it 60 ft and breathe a 60-ft cone (INT save, 6d6 of a damage type chosen at casting, half on success). Studying it (Investigation vs your DC) reveals the illusion.", AU)
s("Inflict Doubt", 3, "Enchantment", BSW, "Action", "120 feet", "V, S", C+"1 minute",
  "WIS save or the target has Disadvantage on D20 Tests; it repeats the save at the end of each turn.", AU)
s("Invulnerability", 9, "Abjuration", "wizard", "Action", "Self", "V, S, M (adamantine worth 500+ GP, consumed)", C+"10 minutes",
  "You have Immunity to all damage.", AU)
s("Iron Body", 8, "Transmutation", SWW, "Action", "Touch", "V, S, M (diamond dust worth 250+ GP, consumed)", C+"1 hour",
  "A willing creature becomes living metal: Resistance to Bludgeoning, Fire, Piercing, Slashing; Immunity to Poison damage and Paralyzed, Petrified, Poisoned (ending them); its Exhaustion can't increase.", AU)
s("Lightning Ring", 8, "Evocation", "druid sorcerer warlock wizard", "Bonus Action", "Self (10-ft emanation)", "V, S, M (a bit of fur and a glass ring)", C+"10 minutes",
  "A 10-ft ring of electricity: when it touches a creature or one enters/ends its turn in it, CON save for 3d6 Lightning + 3d6 Thunder and Deafened 1 minute (half damage on success). Magic action: shoot a 60×5-ft line, DEX save, 6d6 Lightning (half on success).", AU)
s("Moment of Prescience", 8, "Divination", "wizard", "Reaction, when you fail a D20 Test or are hit by an attack roll", "Self", "V, S", "Instantaneous",
  "Turn your failed roll into a 20, or the attacker's roll into a 1.", AU)
s("Mordenkainen's Lucubration", 5, "Divination", "wizard", "Action", "Self", "V, S", "Instantaneous",
  "Recover up to two expended spell slots of level 2 or lower.\n  Using a Higher-Level Spell Slot. Up to level 3 slots with a level 6–7 slot, level 4 with level 8+.", AU)
s("Negative Energy Flood", 5, "Necromancy", "warlock wizard", "Action", "60 feet", "V, M (a broken bone and black silk)", "Instantaneous",
  "A non-Undead target makes a CON save: 3d10 + 25 Necrotic (half on success). A Humanoid it kills rises as your Zombie for 24 hours. An Undead target instead gains 3d10 Temporary HP.\n  Using a Higher-Level Spell Slot. +1d10 per slot level above 5.", AU)
s("Power Word Pain", 7, "Enchantment", BSW, "Action", "60 feet", "V", "1 minute",
  "The target takes 6d8 Force. If it had 100 HP or fewer it is also Charmed: Speed max 10 ft, Disadvantage on D20 Tests except CON saves, and it must pass a CON save to cast spells (failed spell is wasted, slot kept). It repeats a CON save each turn to end it.", AU)
s("Reweave Fate", 7, "Divination", "bard cleric warlock wizard", "Reaction, when a creature within 60 ft fails a D20 Test", "60 feet", "S", "Instantaneous",
  "The creature rerolls with Advantage and must use the new roll; if it now succeeds, it gains 6d10 Temporary HP.", AU)
s("Spirit Lantern", 5, "Necromancy", "cleric warlock wizard", "Action", "Self", "V, S, M (a black lantern)", "10 minutes",
  "A ghostly lantern sheds Dim Light 60 ft and stores the soul of each enemy that dies in it (up to your spellcasting modifier). Bonus Action, spend a soul: Drain Life (CON save, 4d8 + mod Necrotic, half on success), Repair Undead (an Undead heals 4d8 + mod), or Ward Ally (attacks against an ally have Disadvantage until your next turn).", AU)
s("Summon Dinosaur", 6, "Conjuration", "druid", "Action", "90 feet", "V, S, M (a polished scale worth 600+ GP)", C+"1 hour",
  "Summon a Dinosaur Spirit (Ankylosaur, Triceratops or Tyrannosaur form). It acts right after you on your Initiative and obeys your verbal commands; otherwise it Dodges.\n  Using a Higher-Level Spell Slot. The stat block uses the slot's level.", AU)
s("Summon Plant", 5, "Conjuration", "druid ranger", "Action", "90 feet", "V, S, M (herbs worth 500+ GP)", C+"1 hour",
  "Summon a Plant Spirit (Fungus, Tree or Vine form) that acts right after you and obeys your verbal commands.\n  Using a Higher-Level Spell Slot. The stat block uses the slot's level.", AU)
s("Transfix", 7, "Enchantment", "bard warlock wizard", "Action", "Self", "V, S", C+"1 minute",
  "A creature within 60 ft makes a CHA save or is Charmed: Incapacitated, it walks straight toward you, and takes 4d8 Psychic if it ends its turn within 5 ft of you (it gets a new save before entering dangerous terrain). Magic action on later turns: target another creature (not one that already saved).\n  Using a Higher-Level Spell Slot. +1d8 per slot level above 7.", AU)
s("Uncertain Footing", 2, "Illusion", "bard warlock wizard", "Action", "120 feet", "V, S, M (a distorted lens)", C+"1 minute",
  "Up to three creatures make an INT save or have their Speed halved and can't Dash; they repeat the save each turn.", AU)
s("Vision of Elapsing Eons", 9, "Illusion", "bard sorcerer warlock wizard", "Action", "120 feet", "V, S", "1 minute",
  "INT save or 10d12 Psychic and Paralyzed. Each turn it saves again: failure adds 1 Exhaustion level, success ends it. Someone within 5 ft can use an action to shake it free.", AU)
s("Wail of the Banshee", 9, "Necromancy", SWW, "Action", "60 feet", "V", "Instantaneous",
  "Up to ten creatures that can hear you: those with 50 HP or fewer die; others make a CON save, 12d10 Psychic and Deafened 1 hour (half damage only on success).", AU)
s("Waves of Exhaustion", 5, "Necromancy", SWW, "Bonus Action", "Self (60-ft cone)", "V, S, M (a piece of dried meat)", C+"1 minute",
  "Magic action while it lasts: a 60-ft cone, CON save or gain 1 Exhaustion level (can't go above 4). Those levels go away when the spell ends.", AU)
s("Wither and Bloom", 2, "Necromancy", "druid sorcerer wizard", "Action", "60 feet", "V, S, M (a withered vine loop)", "Instantaneous",
  "Chosen creatures in a 10-ft-radius sphere make a CON save: 3d6 Necrotic (half on success); plants wither. One creature in the area can spend a Hit Point Die and heal its roll + your spellcasting modifier.\n  Using a Higher-Level Spell Slot. +1d6 damage and one more Hit Die per slot level above 2.", AU)
s("Zone of Amicability", 4, "Enchantment", "bard warlock", "Action", "Self (60-ft emanation)", "V, S", "10 minutes",
  "When you make an ability check to influence a creature in the zone, treat a d20 roll of 9 or lower as 10.", AU)

# ---------------- Heroes of Faerûn ----------------
s("Alustriel's Mooncloak", 5, "Abjuration", "bard druid ranger wizard", "Action", "Self (20-ft emanation)", "V, S, M (a moonstone worth 50+ GP)", C+"1 minute",
  "Moonlight (Dim Light) fills 20 ft around you; you and allies in it have Cover and Resistance to Cold, Lightning and Radiant. You can end the spell early for one effect: Liberation (Reaction: succeed on a failed save against Frightened, Grappled or Restrained) or Respite (Magic action: you or an ally there heals 4d10 + your spellcasting modifier).", FR)
s("Backlash", 4, "Abjuration", BSW, "Reaction, when you take damage", "60 feet", "V", "Instantaneous",
  "Reduce the damage by 4d6 + your spellcasting modifier. If a creature within range caused it, it makes a CON save: 4d6 Force (half on success).\n  Using a Higher-Level Spell Slot. Both +4d6 per slot level above 4.", FR)
s("Blade of Disaster", 9, "Conjuration", SWW, "Bonus Action", "60 feet", "V, S", C+"1 minute",
  "A blade-shaped rift appears; make two melee spell attacks against targets within 5 ft of it, 10d6 Force each, critical on 18–20. Bonus Action on later turns: move it 60 ft and attack twice again. It passes through barriers like Wall of Force.", FR)
s("Cacophonic Shield", 3, "Evocation", "bard sorcerer wizard", "Action", "Self (10-ft emanation)", "V, S", C+"10 minutes",
  "A 10-ft thunder aura: creatures it touches or that enter/end their turn in it make a CON save, 3d6 Thunder and Deafened until your next turn (half damage only on success); once per turn, and you can exclude creatures. You have Resistance to Thunder and ranged attacks against you have Disadvantage.\n  Using a Higher-Level Spell Slot. +3d6 per slot level above 3.", FR)
s("Conjure Constructs", 3, "Conjuration", "wizard", "Action", "60 feet", "V, S, M (a brass cog)", C+"10 minutes",
  "Intangible construct spirits appear. On casting and as a Magic action later, target one creature/object within 5 ft of them: Clockwork Force (DEX save, 3d6 Force, half on success) or Orderly Ward (1d6 + your spellcasting modifier Temp HP). Move them 30 ft when you move.\n  Using a Higher-Level Spell Slot. +3d6 to both per slot level above 3.", FR)
s("Death Armor", 2, "Necromancy", "sorcerer wizard", "Action", "Touch", "V, S, M (an onyx worth 50+ GP, consumed)", "1 hour",
  "The target has Advantage on Death Saving Throws, and once per turn a creature within 5 ft that hits it with a melee attack takes 2d4 Necrotic.", FR)
s("Deryan's Helpful Homunculi", 2, "Conjuration", "cleric wizard", "Action", "Self", "V, S, M (gem powder worth 100+ GP, consumed, and Artisan's Tools you're proficient with)", "8 hours",
  "Invulnerable helper spirits (proficient in Arcana and the tools used) assist you, halving your crafting time.", FR, rit=1)
s("Dirge", 6, "Enchantment", "bard cleric", "Action", "Self (60-ft emanation)", "V", C+"1 minute",
  "Creatures you don't exclude can't regain HP in the 60-ft area. When it touches them or they enter/end their turn in it: CON save, 3d10 Necrotic and Prone; on success half damage and Speed halved. Once per turn. As a Circle spell (2+ helpers with level 4+ slots): lasts up to 10 minutes, failures add Exhaustion, and Long Rests don't heal those creatures while exhausted.", FR)
s("Doomtide", 4, "Conjuration", "bard cleric warlock", "Action", "120 feet", "V, S, M (soot and a dried eel)", C+"1 minute",
  "A 20-ft-radius sphere of magical Darkness fog drifts 10 ft away from you each turn. Creatures in or entering it make a WIS save: 5d6 Psychic and −1d6 to saves until their next turn (half damage only on success); once per turn. Wind disperses it. Circle version: 1-mile range, lasts until dispelled.", FR)
s("Elminster's Effulgent Spheres", 6, "Evocation", "druid sorcerer wizard", "Action", "Self", "V, S, M (an opal worth 1,000+ GP)", "1 hour",
  "Six colored spheres orbit you. Spend one: Absorb Energy (Reaction when you take Acid/Cold/Fire/Lightning/Thunder damage: Resistance to it until your next turn) or Energy Blast (Bonus Action ranged spell attack within 120 ft, 3d6 of one of those types).\n  Using a Higher-Level Spell Slot. One more sphere per slot level above 6.", FR)
s("Elminster's Elusion", 2, "Abjuration", "wizard", "Bonus Action", "Self", "V, S", C+"10 minutes",
  "Advantage on saves against spells and magical effects, and when such a save would halve damage, a success means no damage.", FR)
s("Holy Star of Mystra", 8, "Evocation", "cleric wizard", "Bonus Action", "Self", "V, S", C+"1 minute",
  "A glowing mote above you (light 5 ft). On casting and as a Bonus Action: ranged spell attack within 120 ft for 4d10 + your spellcasting modifier Force or Radiant. While it lasts you have Cover, and when you save against a single-target spell of level 7 or lower, your Reaction can reflect it back at its caster.", FR)
s("Laeral's Silver Lance", 3, "Evocation", "cleric sorcerer wizard", "Action", "Self (120-ft line)", "V, S, M (a silver pin worth 250+ GP)", "Instantaneous",
  "Chosen creatures in a 120×5-ft line make a STR save: 3d10 Force and Prone (half damage only on success).\n  Using a Higher-Level Spell Slot. +3d10 per slot level above 3.", FR)
s("Simbul's Synostodweomer", 7, "Transmutation", "sorcerer wizard", "Action", "Touch", "V, S", "1 hour",
  "Whenever the touched creature casts a slotted spell, it can spend Hit Point Dice equal to the slot's level and heal their total + your spellcasting modifier.", FR)
s("Songal's Elemental Suffusion", 5, "Transmutation", "druid sorcerer wizard", "Action", "Self", "V, S, M (a pearl worth 100+ GP)", C+"1 minute",
  "Resistance to one of Acid/Cold/Fire/Lightning/Thunder; Fly 30 ft (hover); on casting and at the start of each turn, chosen creatures within 15 ft make a DEX save: 2d6 elemental damage and Prone (half damage only on success). Circle version: 10 minutes and extra creatures get the benefits.", FR)
s("Spellfire Flare", 1, "Evocation", "sorcerer wizard", "Action", "60 feet", "V, S", "Instantaneous",
  "Ranged spell attack that ignores Cover: 2d10 Radiant.\n  Using a Higher-Level Spell Slot. One more blast (separate attack) per slot level above 1.", FR)
s("Spellfire Storm", 4, "Evocation", "sorcerer wizard", "Action", "60 feet", "V, S", C+"1 minute",
  "A 20-ft-radius, 20-ft-high pillar of spellfire (Bright Light): CON save on appearing, entering or ending a turn there, 4d10 Radiant (half on success), once per turn. Creatures in it must pass a CON save to cast spells or the spell fizzles (slot kept). You can exclude creatures. Circle version: bigger, longer, 1-mile range.\n  Using a Higher-Level Spell Slot. +4d10 per slot level above 4.", FR)
s("Syluné's Viper", 3, "Conjuration", "druid wizard", "Bonus Action", "Self", "V, S, M (a snake fang)", "1 hour",
  "A spectral snake wraps around you: 15 Temp HP (the spell ends when they're gone), Climb Speed, and as a Magic action a ranged spell attack within 50 ft: 1d6 Force and Poisoned (and Incapacitated) until your next turn.\n  Using a Higher-Level Spell Slot. +5 Temp HP and +1d6 per slot level above 3.", FR)
s("Wardaway", 1, "Abjuration", "bard cleric paladin wizard", "Action", "60 feet", "V, S, M (a miniature clay hand)", "Instantaneous",
  "CON save (Constructs and Undead auto-succeed): 2d4 Force, Speed halved until your next turn and only an action or a Bonus Action on its next turn; half damage only on success.\n  Using a Higher-Level Spell Slot. +2d4 per slot level above 1.", FR)

# ---------------- Player's Handbook (2024), not in the SRD ----------------
s("Arcane Gate", 6, "Conjuration", SWW, "Action", "500 feet", "V, S", C+"10 minutes",
  "Open two linked one-sided portals (one within range, one within 10 ft of you). Anything entering one's open side exits the other. Bonus Action: change which sides are open.", PHB)
s("Arcane Vigor", 2, "Abjuration", "sorcerer wizard", "Bonus Action", "Self", "V, S", "Instantaneous",
  "Spend one or two of your Hit Point Dice and heal their roll + your spellcasting modifier.\n  Using a Higher-Level Spell Slot. One more die per slot level above 2.", PHB)
s("Armor of Agathys", 1, "Abjuration", "warlock", "Bonus Action", "Self", "V, S, M (a shard of blue glass)", "1 hour",
  "Gain 5 Temporary HP; a creature that hits you with a melee attack takes 5 Cold. Ends when the Temp HP are gone.\n  Using a Higher-Level Spell Slot. +5 Temp HP and +5 Cold per slot level above 1.", PHB)
s("Arms of Hadar", 1, "Conjuration", "warlock", "Action", "Self (10-ft emanation)", "V, S", "Instantaneous",
  "Creatures within 10 ft make a STR save: 2d6 Necrotic and no Reactions until their next turn (half damage only on success).\n  Using a Higher-Level Spell Slot. +2d6 per slot level above 1.", PHB)
s("Aura of Purity", 4, "Abjuration", "cleric paladin", "Action", "Self (30-ft emanation)", "V", C+"10 minutes",
  "You and allies within 30 ft have Resistance to Poison and Advantage on saves against Blinded, Charmed, Deafened, Frightened, Paralyzed, Poisoned and Stunned effects.", PHB)
s("Aura of Vitality", 3, "Abjuration", "cleric druid paladin", "Action", "Self (30-ft emanation)", "V", C+"1 minute",
  "On casting and at the start of each of your turns, heal one creature in the 30-ft aura for 2d6.", PHB)
s("Banishing Smite", 5, "Conjuration", "paladin", "Bonus Action, right after you hit with a melee weapon or Unarmed Strike", "Self", "V", C+"1 minute",
  "+5d10 Force. If the target is left with 50 HP or fewer, it makes a CHA save or is sent to a harmless demiplane (Incapacitated) until the spell ends.", PHB)
s("Beast Sense", 2, "Divination", "druid ranger", "Action", "Touch", "S", C+"1 hour",
  "Perceive through a willing Beast's senses (including its special senses) as well as your own.", PHB, rit=1)
s("Blade Ward", 0, "Abjuration", BSW, "Action", "Self", "V, S", C+"1 minute",
  "Attackers subtract 1d4 from attack rolls against you.", PHB)
s("Blinding Smite", 3, "Evocation", "paladin", "Bonus Action, right after you hit with a melee weapon or Unarmed Strike", "Self", "V", "1 minute",
  "+3d8 Radiant and the target is Blinded; it makes a CON save at the end of each turn to end it.\n  Using a Higher-Level Spell Slot. +3d8 per slot level above 3.", PHB)
s("Circle of Power", 5, "Abjuration", "cleric paladin wizard", "Action", "Self (30-ft emanation)", "V", C+"10 minutes",
  "You and allies within 30 ft have Advantage on saves against spells and magical effects, and take no damage on a successful save that would halve it.", PHB)
s("Cloud of Daggers", 2, "Conjuration", BSW, "Action", "60 feet", "V, S, M (a sliver of glass)", C+"1 minute",
  "A 5-ft cube of spinning daggers: 4d4 Slashing to creatures in it, entering it, ending their turn there, or when it moves onto them (once per turn). Magic action: teleport it 30 ft.\n  Using a Higher-Level Spell Slot. +4d4 per slot level above 2.", PHB)
s("Compelled Duel", 1, "Enchantment", "paladin", "Bonus Action", "30 feet", "V", C+"1 minute",
  "WIS save or the target has Disadvantage on attacks against anyone but you and can't willingly move more than 30 ft from you. Ends if you attack or cast on another enemy, an ally damages it, or you end your turn more than 30 ft away.", PHB)
s("Conjure Barrage", 3, "Conjuration", "ranger", "Action", "Self (60-ft cone)", "V, S, M (a weapon worth at least 1 CP)", "Instantaneous",
  "Chosen creatures in a 60-ft cone make a DEX save: 5d8 Force (half on success).\n  Using a Higher-Level Spell Slot. +5d8 per slot level above 3.", PHB)
s("Conjure Volley", 5, "Conjuration", "ranger", "Action", "150 feet", "V, S, M (a weapon worth at least 1 CP)", "Instantaneous",
  "Chosen creatures in a 40-ft-radius, 20-ft-high cylinder make a DEX save: 8d8 Force (half on success).", PHB)
s("Cordon of Arrows", 2, "Transmutation", "ranger", "Action", "Touch", "V, S, M (four or more arrows or bolts)", "8 hours",
  "Plant up to four arrows/bolts. When a creature you didn't exclude first enters or ends its turn within 30 ft, one flies at it: DEX save or 2d4 Piercing, and that ammo is used up.\n  Using a Higher-Level Spell Slot. Two more pieces per slot level above 2.", PHB)
s("Crown of Madness", 2, "Enchantment", BSW, "Action", "120 feet", "V, S", C+"1 minute",
  "A Humanoid makes a WIS save or is Charmed: before moving each turn it must make a melee attack against a creature you choose. It saves again each turn. You must use a Magic action on later turns to keep control.", PHB)
s("Crusader's Mantle", 3, "Evocation", "paladin", "Action", "Self (30-ft emanation)", "V", C+"1 minute",
  "You and allies within 30 ft deal +1d4 Radiant on weapon and Unarmed Strike hits.", PHB)
s("Destructive Wave", 5, "Evocation", "paladin", "Action", "Self (30-ft emanation)", "V", "Instantaneous",
  "Chosen creatures within 30 ft make a CON save: 5d6 Thunder + 5d6 Radiant or Necrotic and Prone (half damage only on success).", PHB)
s("Elemental Weapon", 3, "Transmutation", "druid paladin ranger", "Action", "Touch", "V, S", C+"1 hour",
  "A nonmagical weapon becomes +1 and deals +1d4 Acid, Cold, Fire, Lightning or Thunder.\n  Using a Higher-Level Spell Slot. +2 and 2d4 with a level 5–6 slot; +3 and 3d4 with level 7+.", PHB)
s("Feign Death", 3, "Necromancy", "bard cleric druid wizard", "Action", "Touch", "V, S, M (a pinch of graveyard dirt)", "1 hour",
  "A willing creature appears dead to all inspection and magic: Blinded, Incapacitated, Speed 0, Resistance to all damage except Psychic, immune to Poisoned.", PHB, rit=1)
s("Fount of Moonlight", 4, "Evocation", "bard druid", "Action", "Self", "V, S", C+"10 minutes",
  "You shine (Bright Light 20 ft); Resistance to Radiant; your melee attacks deal +2d6 Radiant. Reaction when a creature within 60 ft damages you: CON save or Blinded until the end of your next turn.", PHB)
s("Friends", 0, "Enchantment", BSW, "Action", "10 feet", "S, M (some makeup)", C+"1 minute",
  "A Humanoid you're not fighting makes a WIS save or is Charmed. Ends if it takes damage or you attack, deal damage or force a save; afterwards it knows. Can't target the same creature again within 24 hours.", PHB)
s("Grasping Vine", 4, "Conjuration", "druid ranger", "Bonus Action", "60 feet", "V, S", C+"1 minute",
  "A vine sprouts; melee spell attack against a creature within 30 ft of it: 4d8 Bludgeoning, pulled 30 ft toward the vine and Grappled (escape DC = your spell DC) if Huge or smaller. Bonus Action on later turns: attack again.\n  Using a Higher-Level Spell Slot. It can grapple one more creature per slot level above 4.", PHB)
s("Hail of Thorns", 1, "Conjuration", "ranger", "Bonus Action, right after you hit with a Ranged weapon", "Self", "V", "Instantaneous",
  "The target and creatures within 5 ft of it make a DEX save: 1d10 Piercing (half on success).\n  Using a Higher-Level Spell Slot. +1d10 per slot level above 1.", PHB)
s("Hunger of Hadar", 3, "Conjuration", "warlock", "Action", "150 feet", "V, S, M (a pickled tentacle)", C+"1 minute",
  "A 20-ft-radius sphere of unlightable Darkness (Difficult Terrain; creatures inside are Blinded). Starting a turn inside: 2d6 Cold. Ending a turn inside: DEX save or 2d6 Acid.\n  Using a Higher-Level Spell Slot. Cold or Acid damage +2d6 per slot level above 3.", PHB)
s("Jallarzi's Storm of Radiance", 5, "Evocation", "warlock wizard", "Action", "120 feet", "V, S, M (a pinch of phosphorus)", C+"1 minute",
  "A 10-ft-radius, 40-ft-high storm: creatures inside are Blinded, Deafened and can't cast Verbal spells; on appearing, entering or ending a turn there: CON save, 2d10 Radiant + 2d10 Thunder (half on success), once per turn.\n  Using a Higher-Level Spell Slot. +2d10 of each per slot level above 5.", PHB)
s("Lightning Arrow", 3, "Transmutation", "ranger", "Bonus Action, as your ranged weapon attack hits or misses", "Self", "V, S", "Instantaneous",
  "Instead of the attack's normal effect, the target takes 4d8 Lightning on a hit (half on a miss), and creatures within 10 ft of it make a DEX save for 2d8 Lightning (half on success).\n  Using a Higher-Level Spell Slot. +1d8 to each part per slot level above 3.", PHB)
s("Mind Sliver", 0, "Enchantment", SWW, "Action", "60 feet", "V", "1 round",
  "INT save or 1d6 Psychic and −1d4 on its next save before the end of your next turn.\n  Cantrip Upgrade. 2d6 at level 5, 3d6 at 11, 4d6 at 17.", PHB)
s("Nystul's Magic Aura", 2, "Illusion", "wizard", "Action", "Touch", "V, S, M (a small square of silk)", "24 hours",
  "Mask a willing creature so magic treats it as another creature type, or give an unworn object a false magical aura (magical, nonmagical, or a different school). Cast daily for 30 days and it becomes permanent until dispelled.", PHB)
s("Power Word Fortify", 7, "Enchantment", "bard cleric", "Action", "60 feet", "V", "Instantaneous",
  "Split 120 Temporary HP among up to six creatures you can see.", PHB)
s("Staggering Smite", 4, "Enchantment", "paladin", "Bonus Action, right after you hit with a melee weapon or Unarmed Strike", "Self", "V", "Instantaneous",
  "+4d6 Psychic, and WIS save or Stunned until the end of your next turn.\n  Using a Higher-Level Spell Slot. +4d6 per slot level above 4.", PHB)
s("Steel Wind Strike", 5, "Conjuration", "ranger wizard", "Action", "30 feet", "S, M (a melee weapon worth 1+ SP)", "Instantaneous",
  "Melee spell attack against up to five creatures in range, 6d10 Force each on a hit; then teleport next to one of them.", PHB)
for nm, lvl, cls, comp, form, stat in [
    ("Summon Aberration", 4, "warlock wizard", "a pickled tentacle and an eyeball in a vial worth 400+ GP", "Beholderkin, Mind Flayer or Slaad", "Aberrant Spirit"),
    ("Summon Beast", 2, "druid ranger", "feather, fur and fish tail in a gilded acorn worth 200+ GP", "Air, Land or Water", "Bestial Spirit"),
    ("Summon Celestial", 5, "cleric paladin", "a reliquary worth 500+ GP", "Avenger or Defender", "Celestial Spirit"),
    ("Summon Construct", 4, "wizard", "a lockbox worth 400+ GP", "Clay, Metal or Stone", "Construct Spirit"),
    ("Summon Elemental", 4, "druid ranger wizard", "air, a pebble, ash and water in a vial worth 400+ GP", "Air, Earth, Fire or Water", "Elemental Spirit"),
    ("Summon Fey", 3, "druid ranger warlock wizard", "a gilded flower worth 300+ GP", "Fuming, Mirthful or Tricksy", "Fey Spirit"),
    ("Summon Fiend", 6, "warlock wizard", "a bloody vial worth 600+ GP", "Demon, Devil or Yugoloth", "Fiendish Spirit"),
    ("Summon Undead", 3, "warlock wizard", "a gilded skull worth 300+ GP", "Ghostly, Putrid or Skeletal", "Undead Spirit")]:
    s(nm, lvl, "Necromancy" if nm == "Summon Undead" else "Conjuration", cls, "Action", "90 feet", f"V, S, M ({comp})", C+"1 hour",
      f"Summon a spirit using the {stat} stat block (in the book) — choose {form}. It acts right after you on your Initiative and obeys your verbal commands; otherwise it Dodges. It vanishes at 0 HP or when the spell ends.\n  Using a Higher-Level Spell Slot. The stat block uses the slot's level.", PHB)
s("Swift Quiver", 5, "Transmutation", "ranger", "Bonus Action", "Self", "V, S, M (a quiver worth 1+ GP)", C+"1 minute",
  "On casting and as a Bonus Action each turn, make two attacks with a bow or crossbow; the spell creates the (nonmagical) ammunition.", PHB)
s("Synaptic Static", 5, "Enchantment", BSW, "Action", "120 feet", "V, S", "Instantaneous",
  "Creatures in a 20-ft-radius sphere make an INT save: 8d6 Psychic (half on success). On a failure they also subtract 1d6 from attack rolls, ability checks and Concentration saves for 1 minute (INT save each turn ends it).", PHB)
s("Tasha's Bubbling Cauldron", 6, "Conjuration", "warlock wizard", "Action", "5 feet", "V, S, M (a gilded ladle worth 500+ GP)", "10 minutes",
  "A fixed cauldron brews copies of one Common or Uncommon potion; you or allies take one with a Bonus Action, up to your spellcasting modifier (min 1). Unused potions vanish if you cast it again.", PHB)
s("Telepathy", 8, "Divination", "wizard", "Action", "Unlimited", "V, S, M (a pair of linked silver rings)", "24 hours",
  "A telepathic link with a familiar willing creature anywhere on the same plane: share words, images and sensations, understood regardless of language.", PHB)
s("Thorn Whip", 0, "Transmutation", "druid", "Action", "30 feet", "V, S, M (a thorny plant stem)", "Instantaneous",
  "Melee spell attack: 1d6 Piercing, and pull a Large-or-smaller target up to 10 ft toward you.\n  Cantrip Upgrade. 2d6 at level 5, 3d6 at 11, 4d6 at 17.", PHB)
s("Thunderclap", 0, "Evocation", "bard druid sorcerer warlock wizard", "Action", "Self (5-ft emanation)", "S", "Instantaneous",
  "Each creature within 5 ft makes a CON save or takes 1d6 Thunder; heard 100 ft away.\n  Cantrip Upgrade. 2d6 at level 5, 3d6 at 11, 4d6 at 17.", PHB)
s("Thunderous Smite", 1, "Evocation", "paladin", "Bonus Action, right after you hit with a melee weapon or Unarmed Strike", "Self", "V", "Instantaneous",
  "+2d6 Thunder (heard 300 ft away); a creature makes a STR save or is pushed 10 ft and knocked Prone.\n  Using a Higher-Level Spell Slot. +2d6 per slot level above 1.", PHB)
s("Toll the Dead", 0, "Necromancy", "cleric warlock wizard", "Action", "60 feet", "V, S", "Instantaneous",
  "WIS save or 1d8 Necrotic — 1d12 if the target is missing any HP.\n  Cantrip Upgrade. One more die at levels 5, 11, 17.", PHB)
s("Witch Bolt", 1, "Evocation", SWW, "Action", "60 feet", "V, S, M (a twig struck by lightning)", C+"1 minute",
  "Ranged spell attack: 2d12 Lightning. On later turns a Bonus Action deals 1d12 Lightning automatically (even if the first attack missed). Ends if the target leaves range or has Total Cover.\n  Using a Higher-Level Spell Slot. Initial damage +2d12 per slot level above 1.", PHB)
s("Word of Radiance", 0, "Evocation", "cleric", "Action", "Self (5-ft emanation)", "V, M (a sunburst token)", "Instantaneous",
  "Chosen creatures within 5 ft make a CON save or take 1d6 Radiant.\n  Cantrip Upgrade. 2d6 at level 5, 3d6 at 11, 4d6 at 17.", PHB)
s("Wrathful Smite", 1, "Necromancy", "paladin", "Bonus Action, right after you hit with a melee weapon or Unarmed Strike", "Self", "V", "1 minute",
  "+1d6 Necrotic, and WIS save or Frightened (save again at the end of each turn).\n  Using a Higher-Level Spell Slot. +1d6 per slot level above 1.", PHB)
s("Yolande's Regal Presence", 5, "Enchantment", "bard wizard", "Action", "Self (10-ft emanation)", "V, S, M (a miniature tiara)", C+"1 minute",
  "When the 10-ft aura touches a creature or it enters/ends its turn there, you can force a WIS save: 4d6 Psychic, Prone and pushed up to 10 ft (half damage only on success). Once per turn.", PHB)

# SRD spells whose Player's Handbook name differs
ALIASES = {"Instant Summons": "Drawmij's Instant Summons", "Black Tentacles": "Evard's Black Tentacles", "Secret Chest": "Leomund's Secret Chest",
  "Tiny Hut": "Leomund's Tiny Hut", "Acid Arrow": "Melf's Acid Arrow", "Faithful Hound": "Mordenkainen's Faithful Hound",
  "Magnificent Mansion": "Mordenkainen's Magnificent Mansion", "Private Sanctum": "Mordenkainen's Private Sanctum",
  "Freezing Sphere": "Otiluke's Freezing Sphere", "Resilient Sphere": "Otiluke's Resilient Sphere", "Irresistible Dance": "Otto's Irresistible Dance",
  "Telepathic Bond": "Rary's Telepathic Bond", "Hideous Laughter": "Tasha's Hideous Laughter", "Floating Disk": "Tenser's Floating Disk",
  "Arcane Hand": "Bigby's Hand", "Arcane Sword": "Mordenkainen's Sword"}

out = pathlib.Path(__file__).resolve().parent.parent / 'spells-2024.json'
out.write_text(json.dumps({"aliases": ALIASES, "spells": sorted(SP, key=lambda x: (x[1], x[0]))}, ensure_ascii=False, separators=(',', ':')))
from collections import Counter
print(len(SP), Counter(x[11] for x in SP))
