"""Adds the 2024-rules subclasses from other recent books (Arcana Unleashed, Forgotten Realms: Heroes of Faerun,
and others) to subclasses.json, plus resource counters (res) for subclasses that track uses.
Texts are SHORT SUMMARIES IN OUR OWN WORDS of the game mechanics (not the books' text).
Run after tools/phb_subclasses.py:  python3 tools/more_subclasses.py
res.max is a formula: numbers, pb, lvl (class level), str/dex/con/int/wis/cha (modifier, min 1), comparisons like (lvl>=7).
res.lvl = class level at which the counter appears (default 3).
"""
import json, pathlib

def S(name, src, desc, feat, res=None):
    d = {"name": name, "src": src + " · summary in our words", "desc": desc,
         "feat": {str(k): [{"name": n, "text": t} for n, t in v] for k, v in feat.items()}}
    if res: d["res"] = res
    return d

def R(name, mx, reset='long', note='', lvl=3):
    return {"name": name, "max": mx, "reset": reset, "note": note, "lvl": lvl}

AU, FR, RHW = "Arcana Unleashed (2026)", "Forgotten Realms: Heroes of Faerûn (2025)", "Ravenloft: The Horrors Within (2026)"

NEW = {
"warlock": [
 S("Vestige Patron", AU, "Your patron is a dying god — a forgotten deity who lost its worshippers and now shares its last power with you so it can rise again.", {
  3: [("Vestige Companion", "The vestige manifests as a small floating companion (a sigil-covered skull, a ring of runes, a shifting shape — your call). Pick its type: Celestial, Fiend or Undead (you can re-summon it in a new form after each Long Rest).\nStats: AC 13 + your CHA mod · HP 4 + 4 × Warlock level (d6 Hit Dice = Warlock level) · Speed 5 ft, Fly 30 ft (hover) · Darkvision 60 ft · immune to Charmed, Frightened, Prone · adds your PB to its checks and saves · Resistance: Radiant (Celestial) / Fire (Fiend) / Necrotic (Undead).\nVestige's Strike (attack, uses your spell attack bonus, reach 5 ft or range 60 ft): 1d6 + 3 + your CHA mod — Radiant (Celestial), Fire (Fiend) or Necrotic (Undead).\nDivine Power (Bonus Action, once per day):\n• Celestial – Healing Touch: a touched creature regains 2d8 + CHA mod HP and ends Blinded, Deafened or Poisoned.\n• Fiend – Fiendish Swap: you and the vestige swap places by teleport (within 60 ft of each other).\n• Undead – Cursed Invocation: a creature within 30 ft of it has Disadvantage on attacks against you and the vestige for 1 minute.\nIn combat it acts on your turn; it only Dodges unless you spend a Bonus Action to command it (or give up one of your attacks to have it use Vestige's Strike). If you're Incapacitated it acts freely. At 0 HP it vanishes (and drops what it carried); a 1-minute ceremony brings it back at full HP. Magic action: send it to a pocket dimension, or call it back within 30 ft."),
      ("Vestige Spells", "Choose one Cleric domain: Life, Light, Trickery or War. That domain's spells count as Warlock spells for you, and you always have them prepared at the matching Warlock level (3, 5, 7, 9). Example – War: Guiding Bolt, Magic Weapon, Shield of Faith, Spiritual Weapon at level 3.")],
  6: [("Vestige Power", "The vestige's Divine Power also recharges on a Short Rest and when you use Magical Cunning. While within 30 ft of the vestige, you share its damage Resistance.")],
  10: [("Vestige Recovery", "When the vestige would drop to 0 HP, you can use your Reaction and spend a Pact Magic slot to restore it to full HP instead; it then teleports up to 30 ft to a space you can see. Once per Long Rest.")],
  14: [("Semblance of Life", "Magic action, vestige within 90 ft: for 1 hour it becomes the spirit from Summon Celestial / Summon Fiend / Summon Undead (matching its type), cast at a level equal to half your Warlock level (max 9). It keeps its personality, Divine Power, HP and Hit Dice, and gains Temporary HP equal to the spirit form's HP; the form ends early when those Temp HP run out. Once per Long Rest.")]},
  res=[R("Vestige Companion HP", "4+4*lvl", 'long', "Its HP; Hit Dice: d6 × Warlock level"), R("Divine Power (vestige)", "1", 'long', "Bonus Action; from level 6 also recharges on a Short Rest or Magical Cunning")]),
 S("Undead Patron", RHW, "Your patron is a lich, vampire or other being that cheated death, and it lends you a form of dread.", {
  3: [("Undead Spells", "Always prepared: Bane, Blindness/Deafness, Phantasmal Force, Ray of Sickness (lvl 3) · Speak with Dead, Summon Undead (lvl 5) · Greater Invisibility, Phantasmal Killer (lvl 7) · Antilife Shell, Cloudkill (lvl 9)."),
      ("Form of Dread", "Bonus Action: transform for 1 minute (ends if Incapacitated). Uses = CHA mod per Long Rest. While transformed:\n• Temporary HP = 1d10 + Warlock level.\n• Immune to Frightened (ends it if you had it).\n• Once per turn when you hit with an attack roll, the target makes a WIS save or is Frightened until the end of your next turn.")],
  6: [("Grave Touched", "• Necrotic damage from your attacks, Warlock spells and features ignores Resistance; once per turn you can turn a damaging spell's type into Necrotic.\n• In Form of Dread, once per turn when you hit and deal Necrotic damage, roll one extra damage die.\n• You don't need to sleep (and can't be magically put to sleep), and you suffer no Exhaustion from lack of food, water or air.")],
  10: [("Necrotic Husk", "Resistance to Necrotic (Immunity while in Form of Dread). When you drop to 0 HP but don't die, you can explode with death energy: creatures of your choice within 30 ft make a CON save, 2d10 + CHA mod Necrotic (half on success); your HP becomes 2 × Warlock level and you gain 1 Exhaustion level. Once per Short or Long Rest.")],
  14: [("Superior Dread", "While in Form of Dread: Resistance to Bludgeoning, Piercing and Slashing; Fly Speed equal to your Speed (hover) and you can move through creatures/objects as Difficult Terrain (1d10 Force if you end your turn inside one); your Conjuration and Necromancy Warlock spells need no V/S/M components (except costly or consumed ones).")]},
  res=[R("Form of Dread", "cha", 'long')]),
],
"cleric": [
 S("Arcana Domain", AU, "You treat magic itself as a divine gift to be studied and shared.", {
  3: [("Arcana Domain Spells", "Always prepared: Detect Magic, Magic Missile, Magic Weapon, Nystul's Magic Aura (lvl 3) · Counterspell, Dispel Magic (lvl 5) · Arcane Eye, Leomund's Secret Chest (lvl 7) · Bigby's Hand, Teleportation Circle (lvl 9)."),
      ("Student of Arcana", "Proficiency in Arcana (or another Cleric skill). You learn two Wizard cantrips (swap one when you gain a Cleric level)."),
      ("Modify Magic", "When you cast a spell you can spend a Channel Divinity use to alter it:\n• Fortifying Spell: one target gains 2d8 + Cleric level Temporary HP.\n• Tenacious Spell: if a creature succeeds on its save against the spell, roll 1d6 and subtract it from its first save against the spell's effect.")],
  6: [("Dispelling Recovery", "Right after you cast a slotted spell that heals or ends a condition, you can also cast Dispel Magic as part of the same action without a slot. Once per Short/Long Rest, or spend a Channel Divinity to use it again.")],
  17: [("Magical Mastery", "Learn four Wizard spells — one each of levels 6, 7, 8 and 9 — always prepared. You can swap one for another Wizard spell of the same level when you gain a Cleric level.")]}),
 S("Knowledge Domain", FR, "You prize learning above all and draw power from secrets and the mind.", {
  3: [("Knowledge Domain Spells", "Always prepared: Command, Comprehend Languages, Detect Magic, Detect Thoughts, Identify, Mind Spike (lvl 3) · Dispel Magic, Nondetection, Tongues (lvl 5) · Arcane Eye, Banishment, Confusion (lvl 7) · Legend Lore, Scrying, Synaptic Static (lvl 9)."),
      ("Blessings of Knowledge", "Proficiency with one Artisan's Tools, and proficiency plus Expertise in two of Arcana, History, Nature or Religion."),
      ("Mind Magic", "Magic action, spend a Channel Divinity: cast one Divination spell from your domain list that you have prepared, without a slot or Material components.")],
  6: [("Unfettered Mind", "Telepathy 60 ft, reaching up to WIS-mod creatures at once. Proficiency in INT saves (or another save you lack).")],
  17: [("Divine Foreknowledge", "Bonus Action: for 1 hour you have Advantage on D20 Tests. Once per Long Rest, or spend a level 6+ slot.")]}),
 S("Grave Domain", RHW, "You guard the line between life and death: you shepherd the dying and destroy the undead.", {
  3: [("Grave Domain Spells", "Always prepared: Detect Evil and Good, False Life, Gentle Repose, Ray of Enfeeblement, Spare the Dying (lvl 3) · Revivify, Vampiric Touch (lvl 5) · Blight, Death Ward (lvl 7) · Dispel Evil and Good, Raise Dead (lvl 9)."),
      ("Circle of Mortality", "• Once per turn, when you damage a creature that is missing HP (spell or attack), add 1d4 Necrotic (1d6 from level 11).\n• Spare the Dying as a Bonus Action.\n• Healing dice you roll for a creature at 0 HP (spell or Channel Divinity) are automatically maximized."),
      ("Path to the Grave", "Bonus Action, spend a Channel Divinity: curse a creature within 30 ft until the start of your next turn — it has Disadvantage on attacks and saves. When you or an ally hits it, you can end the curse to add Necrotic or Radiant damage equal to your Cleric level.")],
  6: [("Sentinel at Death's Door", "Reaction when you or a Bloodied creature within 60 ft is hit: halve the damage; if it was a Critical Hit, cancel the crit's extra effects. Uses = WIS mod per Long Rest.")],
  17: [("Divine Reaper", "• Spend a Channel Divinity when casting a single-target Necromancy spell (level 5 or lower) or a Grave Domain spell to add a second target.\n• When an enemy dies within 60 ft, you or a creature within 60 ft regains 2 × Cleric level HP. Once per Short/Long Rest, or spend a level 6+ slot.")]},
  res=[R("Sentinel at Death's Door", "wis", 'long', lvl=6)]),
],
"fighter": [
 S("Arcane Archer", AU, "You weave elven arcane techniques into your ranged attacks.", {
  3: [("Arcane Archer Lore", "Learn Druidcraft or Prestidigitation (INT). Proficiency in Arcana and Nature (if you already have one, pick another Fighter skill)."),
      ("Arcane Shot", "Learn 2 Arcane Shot options (+1 at levels 7, 10, 15, 18; swap one each time). Once per turn, when you hit and deal damage with a ranged attack using an ammunition weapon, apply one option. Uses = INT mod per Short/Long Rest. Arcane Shot Die: d6 (d8 at 10, d10 at 15, d12 at 18). Save DC 8 + INT mod + PB.\nOptions:\n• Banishing: +1 die Psychic; CHA save or banished until the end of its next turn (Incapacitated, Speed 0).\n• Beguiling: +2 dice Psychic; WIS save or Charmed by you or an ally within 30 ft until your next turn (ends if the charmer harms it).\n• Bursting: target and creatures within 10 ft take 2 dice Force.\n• Enfeebling: +2 dice Necrotic; CON save or Poisoned until the end of its next turn, and its hits deal 1 die less damage.\n• Grasping: +1 die Slashing; STR save or Restrained by brambles for 1 minute (an action and an Athletics check frees it).\n• Piercing: no attack roll — a 30-ft line through cover; DEX save: normal hit damage + 2 dice Piercing (half on success).\n• Seeking: no attack roll — hits a creature you saw in the last minute around corners and cover; DEX save: hit damage + 2 dice Force and you learn where it is (half on success).\n• Shadow: +1 die Psychic; WIS save or Blinded until the end of its next turn.")],
  7: [("Curving Shot", "When you miss with a ranged weapon attack, Bonus Action: redirect it to another creature within 60 ft of the first target and roll a new attack."),
      ("Magical Ammunition", "Magic action: fire enchanted ammunition at a surface — Darkening (15-ft area of shadow, −5 Perception, puts out flames, 1 minute), Unlocking (unlocks one lock/bar in 15 ft, loud knock), or Vine (a 120-ft climbable vine for 10 minutes). Once per Short/Long Rest, or spend a Second Wind use.")],
  10: [("Ever-Ready Shot", "When you roll Initiative, regain one Arcane Shot use.")],
  15: [("Indomitable Teleport", "When Indomitable makes you succeed on a save, you can also teleport up to 60 ft.")],
  18: [("Masterful Shots", "Reaction when a creature misses you: move up to half your Speed away without provoking, then make a ranged attack against it.")]},
  res=[R("Arcane Shot", "int", 'short')]),
 S("Banneret", FR, "A knightly leader who rallies allies and speaks for a noble cause.", {
  3: [("Group Recovery", "When you use Second Wind, up to CHA-mod allies within 30 ft each regain 1d4 + Fighter level HP. Once per Short/Long Rest."),
      ("Knightly Envoy", "Cast Comprehend Languages as a Ritual (CHA). Learn one language (you can swap it after a Long Rest for one you met in the last 24 hours). Proficiency in Insight, Intimidation, Persuasion or Performance.")],
  7: [("Team Tactics", "Allies helped by Group Recovery have Advantage on D20 Tests until the start of your next turn.")],
  10: [("Rallying Surge", "When you Action Surge, up to CHA-mod allies within 30 ft can use their Reaction to attack once or move half their Speed without provoking.")],
  15: [("Shared Resilience", "Reaction when an ally within 60 ft fails a save: spend an Indomitable use so it rerolls with a bonus equal to your Fighter level.")],
  18: [("Inspiring Commander", "Group Recovery and Rallying Surge reach 60 ft. Immunity to Charmed and Frightened.")]}),
],
"monk": [
 S("Warrior of the Mystic Arts", AU, "A monk who blends martial focus with sorcerous spellcasting.", {
  3: [("Spellcasting", "You cast Sorcerer spells using WIS (third-caster table like an Eldritch Knight). 2 Sorcerer cantrips (3 at level 10), start with 3 level-1 spells; swap one each Monk level. Arcane Focus allowed.")],
  6: [("Mystic Fighting Style", "When you take the Attack action, you can replace one Unarmed Strike with a Sorcerer cantrip that takes an action."),
      ("Mystic Focus", "Spend a spell slot to regain Focus Points equal to its level. After a Short Rest or Uncanny Metabolism, turn Focus Points into one spell slot: level 1 = 2 FP (Monk 6+), level 2 = 3 FP (7+), level 3 = 5 FP (13+), level 4 = 6 FP (19+).")],
  11: [("Focused Strike", "After you use Stunning Strike (success or fail), the target has Disadvantage on saves against your spells until the start of your next turn.")],
  17: [("Improved Mystic Fighting Style", "With Flurry of Blows you can replace two strikes with a level 1 or 2 Sorcerer spell that takes an action, cast as part of the same Bonus Action.")]}),
],
"wizard": [
 S("Conjurer", AU, "You bend distance and summon creatures from thin air.", {
  3: [("Conjuration Savant", "Two free Conjuration spells (level 2 or lower) in your spellbook, plus one free Conjuration spell each new spell-slot level."),
      ("Benign Transposition", "Bonus Action: teleport up to 30 ft, or swap places with a willing Medium-or-smaller creature in range. Uses = INT mod per Long Rest.")],
  6: [("Distant Transposition", "Benign Transposition range becomes 60 ft; spend a level 3+ slot to restore a use."),
      ("Durable Summons", "Creatures you summon/create with a slotted Conjuration spell get Temporary HP = 2 × Wizard level, and while they have them, Resistance to all damage except Force, Necrotic, Psychic, Radiant.")],
  10: [("Focused Conjuration", "Taking damage can't break your Concentration on Conjuration spells.")],
  14: [("Splintered Summons", "When you cast a slotted Conjuration spell that summons a spirit with its own stat block (e.g. Summon Aberration), summon two of them, each with half HP. Once per Long Rest, or spend a level 5+ slot.")]},
  res=[R("Benign Transposition", "int", 'long')]),
 S("Enchanter", AU, "You beguile and captivate minds with your magic.", {
  3: [("Enchantment Savant", "Two free Enchantment spells (level 2 or lower), plus one free Enchantment spell each new spell-slot level."),
      ("Enchanting Conversationalist", "Proficiency in Deception, Intimidation or Persuasion, and add your INT mod (min +1) to checks with it."),
      ("Hypnotic Presence", "Magic action: a creature within 10 ft that can see or hear you makes a WIS save or is Charmed for 1 minute (Incapacitated, Speed 0); ends if it moves more than 10 ft away, loses sight and hearing of you, or takes damage. Uses = INT mod per Long Rest.")],
  6: [("Split Enchantment", "When you cast a slotted Enchantment spell that gains extra targets at higher levels, treat it as one level higher. Uses = INT mod per Long Rest.")],
  10: [("Instinctive Charm", "Reaction when a creature within 30 ft hits you: WIS save or the attack misses and is redirected to another creature in range (you choose). Recharges on a Long Rest or when you cast a slotted Enchantment spell.")],
  14: [("Alter Memories", "When a slotted Enchantment spell charms creatures, one of them doesn't realize it was charmed. Once before the spell ends, Magic action: INT save or it forgets up to 1 + INT mod hours (no more than the spell's duration).")]},
  res=[R("Hypnotic Presence", "int", 'long')]),
 S("Necromancer", AU, "You study the energies of life, death and undeath.", {
  3: [("Necromancy Savant", "Two free Necromancy spells (level 2 or lower), plus one free Necromancy spell each new spell-slot level."),
      ("Necromancy Spellbook", "• Resistance to Necrotic.\n• Find Familiar is in your spellbook; the familiar can be a Skeleton or Zombie (or any form as an Undead). When you Attack, you can give up one attack so the familiar attacks with its Reaction.\n• When you cast a slotted Necromancy spell, an Undead within 60 ft regains HP = slot level + Wizard level.")],
  6: [("Grave Power", "While holding your spellbook: Arcane Recovery also removes 1 Exhaustion level; your Wizard spells and features ignore Necrotic Resistance."),
      ("Undead Thralls", "Animate Dead always prepared; cast it once per Long Rest without a slot, and cast it one level higher. With your spellbook in hand, Undead you create gain extra HP = INT mod + half Wizard level, and deal extra Necrotic = INT mod (min 1) when they hit (within 60 ft of you).")],
  10: [("Harvest Undead", "When you become Bloodied (but not 0 HP), Reaction: drop one of your Undead you can see to 0 HP and regain HP = Wizard level.")],
  14: [("Death's Master", "While holding your spellbook:\n• Bonus Action: your created/summoned Undead within 60 ft gain Temp HP = Wizard level (once per Long Rest).\n• When an Undead you can see drops to 0 HP, make it explode: d6s = half its remaining Hit Dice (min 1d6), DEX save in 10 ft, Necrotic and no Reactions until their next turn (half on success). For an Undead you don't control, this costs your Reaction and a level 5+ slot.")]}),
 S("Transmuter", AU, "You reshape matter and energy at reality's forge.", {
  3: [("Transmutation Savant", "Two free Transmutation spells (level 2 or lower), plus one free Transmutation spell each new spell-slot level."),
      ("Transmuter's Stone", "After a Long Rest, create a stone (also a spellcasting focus). Its holder gains proficiency in CON saves plus one: Darkvision 60 ft (or +60), Resistance to Acid/Cold/Fire/Lightning/Poison/Thunder (pick one), or +10 ft Speed. Change the benefit when you cast a slotted Transmutation spell."),
      ("Wondrous Alteration", "Alter Self always prepared, once per Long Rest without a slot. Extras: Aquatic Adaptation – Dash as a Bonus Action underwater; Change Appearance – Advantage on Deception; Natural Weapons – 2d6 damage and Advantage on Concentration saves.")],
  6: [("Empowered Transmutation", "Cast a slotted Transmutation spell that has no attack roll or save (e.g. Fly, Magic Weapon) as if one level higher. Uses = INT mod per Long Rest.")],
  10: [("Potent Stone", "The stone holds two benefits; new options: Mighty Build (Advantage on STR saves, counts one size larger for carrying) and Tremorsense 30 ft."),
       ("Shape-Shifter", "Polymorph always prepared, once per Long Rest without a slot. Once per Long Rest when you target yourself, you keep your mind, INT/WIS/CHA, proficiencies, class features and feats, and can cast Transmutation spells (no costly components).")],
  14: [("Master Transmuter", "Magic action: use up the stone for one effect — transform a nonmagical object (up to a 10-ft cube) into another of similar size and equal or lower value; heal a touched creature for half its max HP and remove curses, magical diseases, Poisoned and Petrified; cast Raise Dead without a slot; or make a willing creature 3d10 years younger and clear its Exhaustion. The stone crumbles unless you spend a level 7+ slot.")]},
  res=[R("Empowered Transmutation", "int", 'long', lvl=6)]),
 S("Bladesinger", FR, "An elven tradition that fuses swordplay, dance and spellcasting.", {
  3: [("Training in War and Song", "Proficiency with Melee Martial weapons that aren't Two-Handed or Heavy; use them as a spellcasting focus. Proficiency in Acrobatics, Athletics, Performance or Persuasion."),
      ("Bladesong", "Bonus Action (no armor or Shield): 1 minute — +INT mod (min +1) AC, +10 ft Speed, Advantage on Acrobatics; you can use INT for attack and damage with proficient weapons; add INT mod to Concentration saves. Ends if Incapacitated, you don armor/Shield, or attack two-handed. Uses = INT mod per Long Rest; Arcane Recovery restores one.")],
  6: [("Extra Attack", "Attack twice with the Attack action; you can replace one attack with a Wizard cantrip that takes an action.")],
  10: [("Song of Defense", "While in Bladesong, Reaction when you take damage: spend a spell slot to reduce the damage by 5 × the slot's level.")],
  14: [("Song of Victory", "After casting a spell that takes an action, make one weapon attack as a Bonus Action.")]},
  res=[R("Bladesong", "int", 'long')]),
],
"bard": [
 S("College of the Moon", FR, "Bards of the Moonshae druid tradition who weave fey moon-magic into their tales.", {
  3: [("Primal Lore", "Learn Druidic and one Druid cantrip (extra, swappable on level-up). Proficiency in Animal Handling, Insight, Medicine, Nature, Perception or Survival."),
      ("Moon's Inspiration", "• Inspired Eclipse: when you give Bardic Inspiration with a Bonus Action, you can also teleport 30 ft and turn Invisible until the start of your next turn (ends when you attack, deal damage or cast).\n• Lunar Vitality: once per turn when you heal with a spell, spend a Bardic Inspiration die to add its roll; the creature also gets +10 ft Speed until the end of its next turn.")],
  6: [("Blessing of Moonlight", "Moonbeam always prepared. Once per Long Rest, cast it so you glow: whenever a creature fails its save against that Moonbeam, a creature you choose within 60 ft regains 2d4 HP.")],
  14: [("Eventide's Splendor", "Inspired Eclipse can also make the inspired creature Invisible and let it teleport 30 ft with its Reaction. Lunar Vitality can use a d6 instead of spending a die.")]}),
 S("College of Spirits", RHW, "You call on the spirits of the dead and channel their stories.", {
  3: [("Channeler", "You know Guidance (range 60 ft). Proficiency with playing cards; cards, a crystal/orb, a candle or an ink pen can be your spellcasting focus."),
      ("Spirits from Beyond", "When you give Bardic Inspiration (Bonus Action), you can also channel a random spirit: roll your Bardic Inspiration die. Or spend a use as a Bonus Action to pick one (up to your die's size). Magic action: unleash it on a creature within 30 ft (save DC = your spell DC).\n1 Beloved – heal 1 die + CHA · 2 Sharpshooter – 1 die + CHA Force · 3 Avenger – melee attackers of the target take 1 die Force · 4 Renegade – target teleports 30 ft with its Reaction · 5 Fortune Teller – Advantage on D20 Tests · 6 Wayfarer – Temp HP 1 die + Bard level and +10 ft Speed · 7 Trickster – WIS save, 2 dice Psychic and Charmed · 8 Shade – Invisible, then a 5-ft burst of 2 dice Necrotic (CON) · 9 Arsonist – DEX save, 4 dice Fire · 10 Coward – 30-ft WIS save or Frightened and slowed · 11 Brute – 30-ft STR save, 3 dice Thunder and Prone · 12 Priest – heal 2 dice and end one condition.")],
  6: [("Empowered Channeling", "Once per turn, when a slotted Bard spell deals damage or heals, add 1d6. Spirit Guardians always prepared, once per Long Rest without a slot; once per Short/Long Rest it also gives you and allies inside Cover.")],
  14: [("Mystical Connection", "When you roll for Spirits from Beyond, roll twice and choose; on doubles, pick any spirit.")]}),
],
"paladin": [
 S("Oath of the Noble Genies", FR, "You draw on the splendor of the four genie lords of the Elemental Planes.", {
  3: [("Genie Spells", "Always prepared: Chromatic Orb, Elementalism, Thunderous Smite (lvl 3) · Mirror Image, Phantasmal Force (lvl 5) · Fly, Gaseous Form (lvl 9) · Conjure Minor Elementals, Summon Elemental (lvl 13) · Banishing Smite, Contact Other Plane (lvl 17)."),
      ("Genie's Splendor", "Without armor: AC = 10 + DEX mod + CHA mod (Shield allowed). Proficiency in Acrobatics, Intimidation, Performance or Persuasion."),
      ("Elemental Smite", "Right after you cast Divine Smite, spend a Channel Divinity for one effect:\n• Dao's Crush: target is Grappled (escape DC = spell DC) and Restrained while grappled.\n• Djinni's Escape: teleport 30 ft and become semi-incorporeal until your next turn ends — Resistance to B/P/S, immune to Grappled, Prone, Restrained.\n• Efreeti's Fury: +2d4 Fire to the target and 2d4 Fire to another creature within 30 ft.\n• Marid's Surge: the target and chosen creatures within 10 ft make a STR save or are pushed 15 ft and knocked Prone.")],
  7: [("Aura of Elemental Shielding", "You and allies in your aura have Resistance to one of Acid, Cold, Fire, Lightning or Thunder (change at the start of each turn).")],
  15: [("Elemental Rebuke", "Reaction when hit: halve the damage, and the attacker makes a DEX save or takes 2d10 + CHA mod of an elemental type (half on success). Uses = CHA mod per Long Rest.")],
  20: [("Noble Scion", "Bonus Action, 10 minutes: Fly 60 ft (hover), and when you or an ally in your aura fails a D20 Test, use your Reaction to make it succeed. Once per Long Rest, or spend a level 5 slot.")]},
  res=[R("Elemental Rebuke", "cha", 'long', lvl=15)]),
],
"ranger": [
 S("Winter Walker", FR, "Hunters of the frozen north who become icy terrors themselves.", {
  3: [("Winter Walker Spells", "Always prepared: Ice Knife (lvl 3) · Hold Person (lvl 5) · Remove Curse (lvl 9) · Ice Storm (lvl 13) · Cone of Cold (lvl 17)."),
      ("Frigid Explorer", "Resistance to Cold. Your weapon attacks, Ranger spells and features ignore Cold Resistance. When you hit with a weapon, add 1d4 Cold (1d6 from level 11), once per turn per creature."),
      ("Hunter's Rime", "When you cast Hunter's Mark, gain 1d10 + Ranger level Temporary HP. A marked creature can't take the Disengage action.")],
  7: [("Fortifying Soul", "Magic action: up to WIS-mod creatures regain 1d10 + Ranger level HP and have Advantage on saves against Frightened for 1 hour. Once per Long Rest.")],
  11: [("Chilling Retribution", "Reaction when a creature hits you: WIS save or it's Stunned (and Speed 0) until the end of your next turn. Uses = WIS mod per Long Rest.")],
  15: [("Frozen Haunt", "When you cast Hunter's Mark, take a ghostly snow form while it lasts: Immunity to Cold; creatures you choose within 15 ft take 2d4 Cold at the start of your turns; immune to Grappled, Prone, Restrained; move through creatures/objects (1d10 Force if you end inside). Once per Long Rest, or spend a level 4+ slot.")]},
  res=[R("Chilling Retribution", "wis", 'long', lvl=11)]),
 S("Hollow Warden", RHW, "You draw power from ancient, terrible beings of the wild and become a monstrous guardian.", {
  3: [("Hollow Warden Spells", "Always prepared: Wrathful Smite (lvl 3) · Alter Self (lvl 5) · Phantom Steed (lvl 9) · Dominate Beast (lvl 13) · Steel Wind Strike (lvl 17)."),
      ("Wrath of the Wild", "Bonus Action, spend a Favored Enemy use: transform for 1 minute — +1 AC (+2 from level 11); when a creature within 5 ft damages you or an ally, you can make an Opportunity Attack against it; when you transform and at the start of your turns, chosen creatures within 10 ft make a WIS save or are Frightened until your next turn.")],
  7: [("Hungering Might", "Add your WIS mod (min +1) to CON saves. While transformed and Bloodied, once per turn when you hit, regain 1d10 + WIS mod HP.")],
  11: [("Rot and Violence", "While transformed: creatures that fail against your aura also can't heal or take Reactions until your next turn; your weapon hits can add the Sap or Slow mastery on top of the weapon's own.")],
  15: [("Ancient Might", "Hits against Frightened creatures add WIS mod damage. If you drop to 0 HP while transformed (not killed outright), your HP becomes 2 × Ranger level instead (once per Long Rest, or spend a level 4+ slot). Immune to Exhaustion.")]}),
],
"rogue": [
 S("Scion of the Three", FR, "An agent empowered by the Dead Three — Bane, Bhaal and Myrkul.", {
  3: [("Dread Allegiance", "Choose a god (change after a Long Rest): Bane – Resistance to Psychic + Minor Illusion; Bhaal – Poison + Blade Ward; Myrkul – Necrotic + Chill Touch (INT for the cantrip)."),
      ("Bloodthirst", "Reaction when an enemy within 30 ft becomes Bloodied (not killed): teleport next to it and make one melee attack. Uses = INT mod per Long Rest.")],
  9: [("Strike Fear", "New Cunning Strike – Terrify (cost 1d6): WIS save or Frightened for 1 minute (save each turn); you have Advantage on attacks against it.")],
  13: [("Aura of Malevolence", "When Bloodthirst teleports you, chosen creatures within 10 ft of where you left or arrived take damage = INT mod, of your Dread Allegiance type, ignoring Resistance.")],
  17: [("Dread Incarnate", "Regain one Bloodthirst use on a Short Rest. On Sneak Attack dice, treat 1s and 2s as 3s.")]},
  res=[R("Bloodthirst", "int", 'long')]),
 S("Phantom", RHW, "You walk between life and death and carry fragments of departed souls.", {
  3: [("Whispers of the Dead", "After a Short or Long Rest, gain one skill or tool proficiency you lack (it changes when you use this again)."),
      ("Wails from the Grave", "Right after you deal Sneak Attack damage on your turn, a second creature within 30 ft of the first takes Necrotic damage = half your Sneak Attack dice (round up). Uses = DEX mod per Long Rest.")],
  9: [("Tokens of the Departed", "You keep 2 soul trinkets (3 at level 13, 4 at 17); they return to you if more than 30 ft away. Reaction when a creature dies within 30 ft: gain one. Use them: destroy one for a free Wails from the Grave; while you hold any, Advantage on Death Saves and CON saves; destroy one (Magic action) to cast Augury or ask its spirit one question. You refill to 2 after a Long Rest."),
      ("Voice of Death", "Cast Speak with Dead once per Short/Long Rest without a slot or components (DEX); you can target a soul trinket instead of a corpse.")],
  13: [("Ghost Walk", "Bonus Action, 10 minutes: Fly 10 ft (hover), attacks against you have Disadvantage, move through creatures/objects (1d10 Force if you end inside). Once per Long Rest, or destroy a soul trinket.")],
  17: [("Death's Friend", "Wails from the Grave hits both creatures. When you roll Initiative with no trinkets, gain one.")]},
  res=[R("Wails from the Grave", "dex", 'long'), R("Soul trinkets", "2+(lvl>=13)+(lvl>=17)", 'long', "Refill to 2 after a Long Rest", lvl=9)]),
],
"sorcerer": [
 S("Spellfire Sorcery", FR, "You wield spellfire — raw magic from the Weave itself.", {
  3: [("Spellfire Spells", "Always prepared: Cure Wounds, Guiding Bolt, Lesser Restoration, Scorching Ray (lvl 3) · Aura of Vitality, Dispel Magic (lvl 5) · Fire Shield, Wall of Fire (lvl 7) · Greater Restoration, Flame Strike (lvl 9)."),
      ("Spellfire Burst", "Once per turn, when you spend at least 1 Sorcery Point as part of a Magic action or Bonus Action, choose: Bolstering Flames – you or a creature within 30 ft gains 1d4 + CHA mod Temp HP; or Radiant Fire – a creature within 30 ft takes 1d4 Fire or Radiant.")],
  6: [("Absorb Spells", "Counterspell always prepared. When a target fails its save against your Counterspell, regain 1d4 Sorcery Points.")],
  14: [("Honed Spellfire", "Bolstering Flames adds your Sorcerer level; Radiant Fire becomes 1d8.")],
  18: [("Crown of Spellfire", "When you activate Innate Sorcery you can also: once per turn when hit, spend up to CHA-mod Hit Dice to reduce the damage by their roll; Fly 60 ft (hover); take no damage on successful DEX-style half-damage saves (half on failure). Once per Long Rest, or 5 Sorcery Points.")]}),
 S("Shadow Sorcery", RHW, "Your magic comes from the Shadowfell or another source of supernatural darkness.", {
  3: [("Shadow Spells", "Always prepared: Bane, Darkness, Inflict Wounds, Pass without Trace (lvl 3) · Hunger of Hadar, Nondetection (lvl 5) · Greater Invisibility, Phantasmal Killer (lvl 7) · Contagion, Creation (lvl 9)."),
      ("Power of Shadow", "Darkvision 120 ft and Blindsight 10 ft; you see through Darkness from your own spells. Strength of the Grave: when you'd drop to 0 HP (not killed outright), make a CHA save (DC 5 + damage); on a success your HP becomes CHA mod + Sorcerer level. Once per Long Rest after a success.")],
  6: [("Beasts of Ill Omen", "Spend 3 Sorcery Points: cast Summon Beast as a Bonus Action without a slot, preparation or materials; it's a shadow beast, and enemies within 5 ft of it have Disadvantage on saves against your spells. You can skip Concentration (then it lasts 1 minute).")],
  14: [("Shadow Walk", "In Dim Light or Darkness, Bonus Action: teleport up to 120 ft to another dim/dark space you can see.")],
  18: [("Umbral Form", "When you use Innate Sorcery, take a shadow form while it lasts: move through creatures/objects (1d10 Force if you end inside) and Resistance to all damage except Force and Radiant. Once per Long Rest, or 6 Sorcery Points.")]}),
],
}

# counters for PHB subclasses already in subclasses.json
PHB_RES = {
 ("warlock", "Archfey Patron"): [R("Steps of the Fey (free Misty Step)", "cha")],
 ("warlock", "Celestial Patron"): [R("Healing Light dice (d6)", "1+lvl")],
 ("cleric", "Light Domain"): [R("Warding Flare", "wis", 'long', "From level 6: Short or Long Rest")],
 ("cleric", "War Domain"): [R("War Priest", "wis", 'short')],
 ("druid", "Circle of the Stars"): [R("Star Map: free Guiding Bolt", "wis"), R("Cosmic Omen", "wis", 'long', lvl=6)],
 ("druid", "Circle of the Moon"): [R("Moonlight Step", "wis", 'long', lvl=10)],
 ("ranger", "Gloom Stalker"): [R("Dreadful Strike", "wis")],
 ("ranger", "Fey Wanderer"): [R("Misty Wanderer", "wis", 'long', lvl=15)],
 ("fighter", "Battle Master"): [R("Superiority Dice", "4+(lvl>=7)+(lvl>=15)", 'short')],
 ("fighter", "Psi Warrior"): [R("Psionic Energy Dice", "4+2*(lvl>=5)+2*(lvl>=9)+2*(lvl>=13)+2*(lvl>=17)", 'long', "Regain one on a Short Rest")],
 ("rogue", "Soulknife"): [R("Psionic Energy Dice", "4+2*(lvl>=5)+2*(lvl>=9)+2*(lvl>=13)+2*(lvl>=17)", 'long', "Regain one on a Short Rest")],
 ("barbarian", "Path of the Zealot"): [R("Warrior of the Gods (d12)", "4+(lvl>=6)+(lvl>=12)+(lvl>=17)")],
 ("sorcerer", "Clockwork Sorcery"): [R("Restore Balance", "cha")],
 ("bard", "College of Glamour"): [],
 ("paladin", "Oath of Glory"): [R("Glorious Defense", "cha", 'long', lvl=15)],
 ("monk", "Warrior of Mercy"): [R("Flurry of Healing and Harm", "wis", 'long', lvl=11)],
}

p = pathlib.Path(__file__).resolve().parent.parent / 'subclasses.json'
D = json.loads(p.read_text())
D['classes']['warlock'] = [x for x in D['classes']['warlock'] if x['name'] != 'The Vestiges']  # homebrew removed (we play the official Vestige Patron)
for k, lst in NEW.items():
    names = {s['name'] for s in lst}
    D['classes'][k] = [s for s in D['classes'].get(k, []) if s['name'] not in names]
    # put 2024-rules subclasses right after the PHB ones (before 2014-era third-party ones)
    cur = D['classes'][k]
    i = max([j + 1 for j, s in enumerate(cur) if "Player's Handbook" in s.get('src', '') or s.get('src', '').startswith('Homebrew')] or [0])
    D['classes'][k] = cur[:i] + lst + cur[i:]
for (k, n), res in PHB_RES.items():
    for s in D['classes'][k]:
        if s['name'] == n and res:
            s['res'] = res
def rank(x):
    src = x.get('src', '')
    return 0 if src.startswith('Homebrew') else 1 if "Player's Handbook" in src else 3 if '2014-era' in src else 4 if x.get('stub') else 2
for k in D['classes']:
    D['classes'][k].sort(key=rank)
p.write_text(json.dumps(D, ensure_ascii=False, indent=1))
print({k: len(v) for k, v in NEW.items()}, sum(len(v) for v in NEW.values()))
