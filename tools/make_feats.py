"""Build feats-extra.json.
 - Player's Handbook (2024) feats that are NOT in the SRD: short summaries of the mechanics in our own words.
 - Tome of Heroes (Kobold Press) and Tal'Dorei (Green Ronin) feats: Open Game Content (OGL 1.0a) via Open5e.
Usage: python3 tools/make_feats.py /path/to/open5e-api
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PHB = "Player's Handbook (2024) · summary in our words"
AU, FR, RHW, EFA = "Arcana Unleashed (2026)", "Heroes of Faerûn (2025)", "Ravenloft: The Horrors Within (2026)", "Eberron: Forge of the Artificer (2025)"
ALL = ['str', 'dex', 'con', 'int', 'wis', 'cha']
MENT = ['int', 'wis', 'cha']

def F(name, cat, ab, pre, text, rep=False, src=None):
    lvl = {'origin': 1, 'general': 4, 'fighting style': 1, 'epic boon': 19}[cat]
    pre = {'general': 'Level 4+' + (', ' + pre if pre else ''), 'epic boon': 'Level 19+' + (', ' + pre if pre else ''),
           'fighting style': 'Fighting Style Feature' + (' · ' + pre if pre else ''), 'origin': pre}[cat]
    if ab:
        names = '/'.join(a.upper() for a in ab) if len(ab) < 6 else 'any ability'
        text = f"+1 to {names} (max {30 if cat == 'epic boon' else 20}).\n\n" + text
    return {'name': name, 'cat': cat, 'pre': pre, 'lvl': lvl, 'ab': ab, 'max': 30 if cat == 'epic boon' else 20,
            'rep': rep, 'text': text, 'src': (src + ' · summary in our words') if src else PHB}

FEATS = [
 # ---- Origin ----
 F('Crafter', 'origin', [], '', "Tool Proficiency: three Artisan's Tools of your choice.\nDiscount: nonmagical items you buy cost you 20% less.\nFast Crafting: when you finish a Long Rest, craft one item with tools you're proficient with; it falls apart after your next Long Rest. Carpenter's: ladder, torch · Leatherworker's: bolt case, map/scroll case, pouch · Mason's: block and tackle · Potter's: jug, lamp · Smith's: ball bearings, bucket, caltrops, grappling hook, iron pot · Tinker's: bell, shovel, tinderbox · Weaver's: basket, rope, net, tent · Woodcarver's: club, greatclub, quarterstaff."),
 F('Healer', 'origin', [], '', "Battle Medic: with a Healer's Kit, take the Utilize action and spend one use of the kit: a creature within 5 ft can spend one of its Hit Point Dice; you roll it and it regains that many HP + your PB.\nHealing Rerolls: when you roll dice to restore HP (spell or this feat), you can reroll any die that shows a 1 and must use the new roll."),
 F('Lucky', 'origin', [], '', "You have Luck Points equal to your PB, regained on a Long Rest.\n• Advantage: spend 1 to give yourself Advantage on a D20 Test.\n• Disadvantage: when a creature rolls a d20 to attack you, spend 1 to give it Disadvantage."),
 F('Musician', 'origin', [], '', "Proficiency with three Musical Instruments.\nEncouraging Song: when you finish a Short or Long Rest, play a song and give Heroic Inspiration to a number of allies equal to your PB who hear it."),
 F('Tavern Brawler', 'origin', [], '', "Enhanced Unarmed Strike: your Unarmed Strikes deal 1d4 + STR mod Bludgeoning.\nDamage Rerolls: when you roll Unarmed Strike damage, reroll 1s once.\nImprovised Weaponry: proficiency with improvised weapons.\nPush: once per turn, when you hit with an Unarmed Strike as part of the Attack action, you can also push the target 5 ft away."),
 F('Tough', 'origin', [], '', "Your HP maximum increases by 2 × your character level when you take this feat, and by 2 more every time you gain a level."),
 # ---- General ----
 F('Actor', 'general', ['cha'], 'CHA 13+', "Impersonation: while disguised as a real or fictional person, Advantage on CHA (Deception/Performance) checks to convince others you're that person.\nMimicry: you can mimic sounds and other people's speech; a listener needs a WIS (Insight) check vs DC 8 + CHA mod + PB to tell it's fake."),
 F('Athlete', 'general', ['str', 'dex'], 'STR or DEX 13+', "Climb Speed equal to your Speed. Standing up from Prone costs only 5 ft of movement. You can make a running jump after moving only 5 ft."),
 F('Charger', 'general', ['str', 'dex'], 'STR or DEX 13+', "Improved Dash: when you Dash, your Speed increases by 10 ft for that action.\nCharge Attack: if you move at least 10 ft in a straight line toward a target right before hitting it with a melee attack as part of the Attack action, choose: +1d8 damage, or push it up to 10 ft (if it's no more than one size larger than you). Once per turn."),
 F('Chef', 'general', ['con', 'wis'], '', "Proficiency with Cook's Utensils.\nReplenishing Meal: during a Short Rest you can cook for up to 4 + PB creatures; each regains an extra 1d8 HP when it spends Hit Point Dice in that rest.\nBolstering Treats: with an hour of work (or when you finish a Long Rest) make treats equal to your PB; a creature can eat one as a Bonus Action to gain Temporary HP equal to your PB. Treats go stale after 8 hours."),
 F('Crossbow Expert', 'general', ['dex'], 'DEX 13+', "Ignore the Loading property of crossbows. Being within 5 ft of an enemy doesn't give you Disadvantage on crossbow attacks. When you make the extra attack from two-weapon fighting with a Light crossbow, you add your ability modifier to its damage."),
 F('Crusher', 'general', ['str', 'con'], '', "Push: once per turn, when you hit with Bludgeoning damage, move the target 5 ft to a space within reach (if it's no more than one size larger than you).\nEnhanced Critical: when you score a Critical Hit with Bludgeoning damage, attack rolls against that creature have Advantage until the start of your next turn."),
 F('Defensive Duelist', 'general', ['dex'], 'DEX 13+', "While holding a Finesse weapon, when another creature hits you with a melee attack, you can use your Reaction to add your PB to your AC, possibly turning it into a miss. The bonus lasts until the start of your next turn."),
 F('Dual Wielder', 'general', ['str', 'dex'], 'STR or DEX 13+', "Enhanced Dual Wielding: when you take the Attack action and attack with a Light weapon, you can make the extra Bonus Action attack with a different melee weapon even if it isn't Light (but not Two-Handed).\nQuick Draw: draw or stow two one-handed weapons at once."),
 F('Durable', 'general', ['con'], '', "Defy Death: Advantage on Death Saving Throws.\nSpeedy Recovery: as a Bonus Action, spend one Hit Point Die, roll it and regain that many HP."),
 F('Elemental Adept', 'general', MENT, 'Spellcasting or Pact Magic', "Choose Acid, Cold, Fire, Lightning or Thunder. Your spells ignore Resistance to that damage type, and when you roll damage of that type for a spell, treat any 1 on a die as a 2. You can take this feat more than once with a different type.", rep=True),
 F('Fey-Touched', 'general', MENT, '', "You always have Misty Step and one level 1 Divination or Enchantment spell of your choice prepared. You can cast each once per Long Rest without a slot, and also with slots. The ability you raise with this feat is your spellcasting ability for them."),
 F('Great Weapon Master', 'general', ['str'], 'STR 13+', "Heavy Weapon Mastery: when you hit with a Heavy weapon as part of the Attack action, add your PB to the damage.\nHew: right after you score a Critical Hit with a melee weapon or drop a creature to 0 HP with one, you can make one attack with the same weapon as a Bonus Action."),
 F('Heavily Armored', 'general', ['str', 'con'], 'Medium armor training', "You gain training with Heavy armor."),
 F('Heavy Armor Master', 'general', ['str', 'con'], 'Heavy armor training', "While wearing Heavy armor, Bludgeoning, Piercing and Slashing damage you take from attacks is reduced by your PB."),
 F('Inspiring Leader', 'general', ['wis', 'cha'], 'WIS or CHA 13+', "When you finish a Short or Long Rest, give an inspiring speech: up to six allies (you included) within 30 ft gain Temporary HP equal to your character level + the modifier of the ability you raised with this feat."),
 F('Keen Mind', 'general', ['int'], 'INT 13+', "Lore Knowledge: proficiency in one of Arcana, History, Investigation, Nature or Religion (Expertise if already proficient).\nQuick Study: you can take the Study action as a Bonus Action."),
 F('Lightly Armored', 'general', ['str', 'dex'], '', "You gain training with Light armor and Shields."),
 F('Mage Slayer', 'general', ['str', 'dex'], '', "Concentration Breaker: when you damage a creature that is concentrating, it has Disadvantage on the save to keep Concentration.\nGuarded Mind: if you fail an INT, WIS or CHA save, you can succeed instead. Once per Short or Long Rest."),
 F('Martial Weapon Training', 'general', ['str', 'dex'], '', "You gain proficiency with Martial weapons."),
 F('Medium Armor Master', 'general', ['str', 'dex'], 'Medium armor training', "While wearing Medium armor, you can add up to +3 (instead of +2) from DEX to your AC."),
 F('Moderately Armored', 'general', ['str', 'dex'], 'Light armor training', "You gain training with Medium armor and Shields."),
 F('Mounted Combatant', 'general', ['str', 'dex', 'wis'], '', "Mounted Strike: while mounted, Advantage on attacks against unmounted creatures within 5 ft of your mount that are smaller than it.\nLeap Aside: when your mount makes a DEX save for half damage, it takes none on a success and half on a failure.\nVeer: while mounted, you can make an attack that hits your mount hit you instead."),
 F('Observant', 'general', ['int', 'wis'], 'INT or WIS 13+', "Keen Observer: proficiency in one of Insight, Investigation or Perception (Expertise if already proficient).\nQuick Search: you can take the Search action as a Bonus Action."),
 F('Piercer', 'general', ['str', 'dex'], '', "Puncture: once per turn, when you hit with Piercing damage, reroll one of the damage dice and use either result.\nEnhanced Critical: when you score a Critical Hit with Piercing damage, roll one extra damage die."),
 F('Poisoner', 'general', ['dex', 'int'], '', "Potent Poison: your poison damage ignores Resistance to Poison.\nBrew Poison: proficiency with the Poisoner's Kit; with 1 hour of work and 50 GP of materials, make doses equal to your PB. As a Bonus Action, coat a weapon or ammunition (lasts 1 minute or until it deals damage); a creature damaged by it makes a CON save (DC 8 + mod + PB) or takes 2d8 Poison damage and is Poisoned until the end of your next turn."),
 F('Polearm Master', 'general', ['str', 'dex'], 'STR or DEX 13+', "Pole Strike: right after you attack with a Quarterstaff, Spear, or a Heavy weapon with Reach, you can make a Bonus Action attack with the other end (1d4 Bludgeoning).\nReactive Strike: while holding such a weapon, you can make an Opportunity Attack when a creature enters your reach."),
 F('Resilient', 'general', ALL, '', "Choose the ability you raise: you gain saving throw proficiency in it.", rep=True),
 F('Ritual Caster', 'general', MENT, 'INT, WIS or CHA 13+', "Ritual Spells: choose level 1 spells with the Ritual tag, a number equal to your PB; they're always prepared and you can cast them with your spell slots (or as Rituals). You learn another one each time your PB increases.\nQuick Ritual: once per Long Rest, cast one of these rituals in its normal casting time without a slot."),
 F('Sentinel', 'general', ['str', 'dex'], 'STR or DEX 13+', "Guardian: right after a creature within 5 ft of you takes the Disengage action or hits a target other than you, you can make an Opportunity Attack against it.\nHalt: when you hit with an Opportunity Attack, the creature's Speed becomes 0 for the rest of the turn."),
 F('Shadow-Touched', 'general', MENT, '', "You always have Invisibility and one level 1 Illusion or Necromancy spell of your choice prepared. You can cast each once per Long Rest without a slot, and also with slots. The ability you raise is your spellcasting ability for them."),
 F('Sharpshooter', 'general', ['dex'], 'DEX 13+', "Your ranged weapon attacks ignore Half and Three-Quarters Cover. Being within 5 ft of an enemy doesn't give you Disadvantage on ranged weapon attacks. Attacking at long range doesn't give you Disadvantage."),
 F('Shield Master', 'general', ['str'], 'Shield training', "Shield Bash: when you hit with a melee weapon as part of the Attack action, you can bash with your Shield: the target makes a STR save (DC 8 + STR mod + PB) or is pushed 5 ft or knocked Prone (your choice). Once per turn.\nInterpose Shield: when you make a DEX save for half damage while holding a Shield, you can use your Reaction to take none on a success."),
 F('Skill Expert', 'general', ALL, '', "Proficiency in one skill of your choice, and Expertise in one skill you're proficient in."),
 F('Skulker', 'general', ['dex'], 'DEX 13+', "Blindsight 10 ft.\nFog of War: when you take the Hide action in combat, you have Advantage on the DEX (Stealth) check.\nSniper: if you're hidden and miss with an attack roll, the attack doesn't reveal where you are."),
 F('Slasher', 'general', ['str', 'dex'], '', "Hamstring: once per turn, when you hit with Slashing damage, reduce the target's Speed by 10 ft until the start of your next turn.\nEnhanced Critical: when you score a Critical Hit with Slashing damage, the target has Disadvantage on attack rolls until the start of your next turn."),
 F('Speedy', 'general', ['dex', 'con'], 'DEX or CON 13+', "Your Speed increases by 10 ft. When you Dash, Difficult Terrain doesn't cost you extra movement this turn. Opportunity Attacks against you have Disadvantage."),
 F('Spell Sniper', 'general', MENT, 'Spellcasting or Pact Magic', "Your spell attacks ignore Half and Three-Quarters Cover. Being within 5 ft of an enemy doesn't give you Disadvantage on spell attack rolls. Spells with an attack roll and a range of 10 ft or more get +60 ft range."),
 F('Telekinetic', 'general', MENT, '', "You know Mage Hand (no components needed, can be Invisible, +30 ft range).\nTelekinetic Shove: Bonus Action, a creature within 30 ft makes a STR save (DC 8 + mod + PB) or is moved 5 ft toward or away from you."),
 F('Telepathic', 'general', MENT, '', "You can speak telepathically to any creature you can see within 60 ft (it must know your language, and can't reply telepathically).\nYou always have Detect Thoughts prepared and can cast it once per Long Rest without a slot or components (and with slots)."),
 F('War Caster', 'general', MENT, 'Spellcasting or Pact Magic', "Concentration: Advantage on CON saves to keep Concentration.\nReactive Spell: when a creature provokes an Opportunity Attack from you, you can cast a spell (casting time: an action, targeting only it) instead.\nSomatic Components: you can do Somatic components with weapons or a Shield in your hands."),
 F('Weapon Master', 'general', ['str', 'dex'], '', "You can use the Mastery property of one kind of Simple or Martial weapon of your choice. You can change the choice after a Long Rest."),
 # ---- Fighting styles ----
 F('Blind Fighting', 'fighting style', [], '', "You have Blindsight with a range of 10 ft."),
 F('Dueling', 'fighting style', [], '', "+2 to damage rolls with a melee weapon held in one hand when you hold no other weapons."),
 F('Interception', 'fighting style', [], '', "When a creature you can see hits another creature within 5 ft of you, you can use your Reaction to reduce the damage by 1d10 + your PB. You must be holding a Shield or a Simple or Martial weapon."),
 F('Protection', 'fighting style', [], '', "When a creature you can see attacks a target other than you within 5 ft of you, you can use your Reaction to give Disadvantage to that attack and to other attacks against that target until the start of your next turn, while you stay within 5 ft of it. You must be holding a Shield."),
 F('Thrown Weapon Fighting', 'fighting style', [], '', "When you hit with a ranged attack using a weapon with the Thrown property, +2 to the damage roll."),
 F('Unarmed Fighting', 'fighting style', [], '', "Your Unarmed Strikes deal 1d6 + STR mod Bludgeoning (1d8 if you hold no weapons or Shield). At the start of each of your turns, deal 1d4 Bludgeoning to one creature you're Grappling."),
 # ---- Epic boons ----
 F('Boon of Energy Resistance', 'epic boon', ALL, '', "Resistance to two of: Acid, Cold, Fire, Lightning, Necrotic, Poison, Psychic, Radiant, Thunder (change after a Long Rest). When you take damage of one of those types, you can use your Reaction to make a creature within 60 ft (not behind Cover) make a DEX save (DC 8 + CON mod + PB) or take 2d12 + CON mod damage of that type."),
 F('Boon of Fortitude', 'epic boon', ALL, '', "Your HP maximum increases by 40. When you regain HP, you can add your CON mod to it (once per turn)."),
 F('Boon of Recovery', 'epic boon', ALL, '', "Last Stand: when you'd drop to 0 HP, you drop to 1 HP instead and regain HP equal to half your maximum. Once per Long Rest.\nRecover Vitality: you have a pool of ten d10s; as a Bonus Action spend some of them to regain HP. Refills on a Long Rest."),
 F('Boon of Skill', 'epic boon', ALL, '', "Proficiency in all skills, and Expertise in one skill of your choice."),
 F('Boon of Speed', 'epic boon', ALL, '', "Your Speed increases by 30 ft.\nEscape Artist: as a Bonus Action, take the Disengage action, which also ends the Grappled condition on you."),
 # ---- PHB fighting styles for Paladin / Ranger ----
 F('Blessed Warrior', 'fighting style', [], '', "Paladin only. Learn two Cleric cantrips (e.g. Guidance, Sacred Flame); they're Paladin spells for you, using CHA. Swap one when you gain a Paladin level."),
 F('Druidic Warrior', 'fighting style', [], '', "Ranger only. Learn two Druid cantrips (e.g. Guidance, Starry Wisp); they're Ranger spells for you, using WIS. Swap one when you gain a Ranger level."),
 # ---- Arcana Unleashed ----
 *[F(n + ' Adept', 'general', MENT, 'Spellcasting', f"Always prepared as you gain slots of each level: {sp}.\n{extra}", src=AU) for n, sp, extra in [
   ('Abjuration', "Shield (1), Lesser Restoration (2), Protection from Energy (3), Banishment (4), Mass Cure Wounds (5)", "Protective Ward: when you cast a slotted Abjuration spell, you or a creature within 30 ft gains Temp HP = 2 × the slot level."),
   ('Conjuration', "Entangle (1), Misty Step (2), Conjure Animals (3), Dimension Door (4), Conjure Elemental (5)", "Persistent Conjuration: add the raised ability's modifier to Concentration saves for Conjuration spells."),
   ('Divination', "Detect Evil and Good (1), Mind Spike (2), Clairvoyance (3), Divination (4), Scrying (5)", "Prescient Intervention: Reaction when a creature within 60 ft makes a D20 Test, give it Advantage or Disadvantage. Once per Long Rest, or regain it by casting a slotted Divination spell."),
   ('Enchantment', "Dissonant Whispers (1), Enthrall (2), Hold Person (3), Dominate Beast (4), Modify Memory (5)", "Subtle Enchantments: slotted Enchantment spells need no V/S/M components (except costly or consumed ones)."),
   ('Evocation', "Chromatic Orb (1), Shatter (2), Fireball (3), Vitriolic Sphere (4), Wall of Force (5)", "Fueled Evocation: once per turn when an Evocation spell deals damage, spend up to two Hit Point Dice and add their roll to one damage roll."),
   ('Illusion', "Silent Image (1), Phantasmal Force (2), Major Image (3), Hallucinatory Terrain (4), Seeming (5)", "Masterful Illusions: slotted Illusion spells need no V/S/M components (except costly/consumed), and Investigation checks to see through your illusions have Disadvantage."),
   ('Necromancy', "Inflict Wounds (1), Ray of Enfeeblement (2), Vampiric Touch (3), Blight (4), Raise Dead (5)", "Life Manipulation: when you cast a slotted Necromancy spell, spend up to two Hit Point Dice and heal their roll + the slot level."),
   ('Transmutation', "Jump (1), Spider Climb (2), Slow (3), Polymorph (4), Animate Objects (5)", "Magical Augmentation: when you cast a slotted Transmutation spell on your turn, +5 ft Speed per slot level this turn.")]],
 F('Arcane Artist', 'origin', [], '', "Learn Minor Illusion (INT, WIS or CHA). Once per Long Rest, when you cast an Illusion spell, give Heroic Inspiration to an ally within 30 ft who sees you.", src=AU),
 F('Arcane Eloquence', 'origin', [], '', "Learn Vicious Mockery (INT, WIS or CHA). Add 1d4 to CHA (Deception, Intimidation, Persuasion) checks.", src=AU),
 F('Arcane Infiltrator', 'origin', [], '', "Learn Friends (INT, WIS or CHA). Take the Dodge action as a Bonus Action, PB times per Long Rest.", src=AU),
 F('Arcane Omens', 'origin', [], '', "Learn Guidance (INT, WIS or CHA). Reaction when you or a creature within 30 ft fails a save: add 1d4. PB times per Long Rest.", src=AU),
 F('Arcane Overload', 'origin', [], '', "Learn Fire Bolt (INT, WIS or CHA). Once per Long Rest, add your PB to one damage roll of an Evocation spell.", src=AU),
 F('Arcane Safeguard', 'origin', [], '', "Learn Resistance (INT, WIS or CHA) and cast it as a Bonus Action PB times per Long Rest. When you Help an ally's ability check, it gains Temp HP = your PB.", src=AU),
 F('Arcane Undertaker', 'origin', [], '', "Learn a Necromancy cantrip from the Cleric or Wizard list (INT, WIS or CHA). Add 1d4 to INT (History) and WIS (Medicine) checks. Once per Long Rest, stabilizing a creature with Help gives you Heroic Inspiration.", src=AU),
 F('Arcane Warrior', 'fighting style', [], '', "Learn two Wizard cantrips (e.g. Mage Hand, Ray of Frost) using INT, WIS or CHA; swap one when you gain a level.", src=AU),
 F('Familiar Friend', 'origin', [], '', "Find Familiar always prepared; cast it once per Long Rest without a slot or materials (INT, WIS or CHA). Your familiar gets +2 × your level HP. With your familiar within 5 ft, Advantage on a proficient skill check, PB times per Long Rest.", src=AU),
 F('Portal Jumper', 'origin', [], '', "Resistance to Necrotic, Psychic or Radiant (choose). Spend 15 ft of movement to teleport 15 ft, once per turn, PB times per Long Rest.", src=AU),
 F('Transmuted Anatomy', 'origin', [], '', "+5 ft Speed. Advantage on saves against forced shape-shifting. Reaction when you fail a CON save: add 1d4, PB times per Long Rest.", src=AU),
 F('Elemental Familiar', 'general', ALL, 'Familiar Friend feat', "When you cast Find Familiar, pick Acid, Cold, Fire, Lightning or Thunder: the familiar resists it, and as a Bonus Action you can have it (within 120 ft, using its Reaction) burst: creatures within 5 ft of it make a DEX save (DC 8 + your casting mod + PB) or take 2d4 of that type and, if Medium or smaller, fall Prone.", src=AU),
 F('Otherworldly Familiar', 'general', ALL, 'Familiar Friend feat', "When you cast Find Familiar, it gains Resistance to Necrotic, Poison, Psychic, Radiant or Thunder, and can move through creatures and objects as Difficult Terrain.", src=AU),
 F('Soothing Familiar', 'general', ALL, 'Familiar Friend feat', "While your familiar is within 120 ft, allies within 5 ft of it treat 1s and 2s on healing dice as 3s.", src=AU),
 F('Warlike Familiar', 'general', ALL, 'Familiar Friend feat', "Battle Familiar always prepared, once per Long Rest without a slot. Your familiar can use its Reaction to add your PB to the AC of a creature within 5 ft of it that's hit.", src=AU),
 F('Magic Connoisseur', 'general', MENT, 'Magic Initiate feat', "Choose a level 1 and a level 2 spell from your Magic Initiate list: always prepared, each once per Long Rest without a slot (and with slots). Swap one when you gain a level.", src=AU),
 F('Spell Resistant', 'general', ['con', 'dex'], '', "Resistance to Necrotic, Psychic, Radiant or Thunder (choose). When you'd fail a save against a spell or magical effect, add 1d6, PB times per Long Rest.", src=AU),
 F('Spell Subterfuge', 'general', MENT, 'Spellcasting', "After casting a slotted spell that takes an action, take Dash and Hide as a Bonus Action (uses = the raised ability's modifier per Long Rest). While hidden (Invisible), Verbal spells and spell attacks don't reveal you if you end the turn behind cover.", src=AU),
 F('Boon of Erupting Spellpower', 'epic boon', MENT, 'Spellcasting', "When a slotted spell deals damage, treat 1s and 2s on its damage dice as 3s, and creatures it damages fall Prone. Recharges when you roll Initiative or finish a Short/Long Rest.", src=AU),
 F('Boon of Magic School Mastery', 'epic boon', MENT, 'Spellcasting', "Pick a school: a level 1 spell of it from your class list is always prepared and castable without slot or components; a level 7-or-lower spell of it is always prepared and castable once per Long Rest without a slot. Repeatable (different school).", rep=True, src=AU),
 F('Boon of the Iron Mind', 'epic boon', ALL, '', "Your Concentration only breaks if you start another Concentration effect, become Petrified or Unconscious, or die.", src=AU),
 # ---- Heroes of Faerûn ----
 F('Cult of the Dragon Initiate', 'origin', [], '', "Learn Draconic (or another language). Magic action: a creature within 30 ft makes a WIS save (DC 8 + WIS mod + PB) or is Frightened until the end of your next turn; then it's immune for 24 hours. Once per Short/Long Rest, frightening a creature gives you Heroic Inspiration.", src=FR),
 F('Emerald Enclave Fledgling', 'origin', [], '', "Speak with Animals always prepared (INT, WIS or CHA; 8 hours as a Ritual). When you Help, you can swap places with a willing ally within 5 ft.", src=FR),
 F('Harper Agent', 'origin', [], '', "Learn Thieves' Cant and one Musical Instrument. When you Help an ally's attack, the enemy can be up to 30 ft from you (if it sees or hears you).", src=FR),
 F("Lords' Alliance Agent", 'origin', [], '', "Once per turn when you crit, an ally within 30 ft gains Heroic Inspiration. When an enemy damages an ally within 5 ft of you, you have Advantage on your next attack against it before the end of your next turn.", src=FR),
 F('Purple Dragon Rook', 'origin', [], '', "Proficiency in Insight, Performance or Persuasion. Once per Long Rest, when you roll Initiative, up to PB creatures within 30 ft gain Heroic Inspiration.", src=FR),
 F('Spellfire Spark', 'origin', [], '', "Once per turn, reduce damage from a spell or magical effect by 1d4. Learn Sacred Flame (INT, WIS or CHA) and cast it as a Bonus Action PB times per Long Rest.", src=FR),
 F('Tyro of the Gauntlet', 'origin', [], '', "Reaction: stop an ally within 5 ft from being pushed or pulled. When you Ready an action, the next attack against you before your next turn has Disadvantage.", src=FR),
 F('Zhentarim Ruffian', 'origin', [], '', "Roll Opportunity Attack damage twice and use either. When you roll Initiative with Heroic Inspiration, spend it to give you and allies Advantage on Initiative.", src=FR),
 F('Cold Caster', 'general', MENT, '', "Learn Ray of Frost (or another Wizard cantrip). Once per turn when you hit and deal Cold damage, the target subtracts 1d4 from its next save before the end of your next turn.", src=FR),
 F('Dragonscarred', 'general', ['cha', 'con'], 'Cult of the Dragon Initiate feat', "Resistance to Acid, Cold, Fire, Lightning or Poison (choose). When you damage a creature with the Attack or Magic action, you can use Dragon's Terror as a Bonus Action that turn.", src=FR),
 F('Enclave Magic', 'general', MENT, 'Emerald Enclave Fledgling feat', "Advantage on Influence checks with Beasts. Beast Sense always prepared; once per Long Rest without a slot and without Concentration.", src=FR),
 F('Fairy Trickster', 'general', ['cha', 'dex'], '', "When you Disengage, ignore Difficult Terrain that turn. When you hit, the target makes a WIS save or has Disadvantage on saves until the end of your next turn; PB times per Long Rest.", src=FR),
 F('Genie Magic', 'general', MENT, '', "Once per Long Rest, Magic action: cast any level 1 Sorcerer spell that takes an action (as level 2 from character level 11, level 3 from 17).", src=FR),
 F('Harper Teamwork', 'general', ['cha', 'dex'], 'Harper Agent feat', "When you Help an ally's attack, the enemy also has Disadvantage on its next save before your next turn. When you shake off Frightened or Paralyzed, end the same condition on an ally within 30 ft.", src=FR),
 F('Lordly Resolve', 'general', ['cha', 'str'], "Lords' Alliance Agent feat", "Once per Long Rest, Bonus Action: up to three creatures within 60 ft can stand up with their Reaction and for 1 minute can't be possessed, Charmed or Frightened (Advantage on saves against existing effects).", src=FR),
 F('Mythal Touched', 'general', MENT, '', "Reaction when a spell attack hits you or you fail a save against a spell: roll a d20 for a random wild effect (force burst, telepathic link, reverse gravity, stun, +2 AC, flames, or on a 20 the spell fizzles). PB times per Long Rest.", src=FR),
 F("Order's Resilience", 'general', ['cha', 'str', 'wis'], 'Tyro of the Gauntlet feat', "Stand up from Prone with 5 ft of movement. While within 5 ft of an active ally, you and that ally have Advantage on STR saves.", src=FR),
 F('Purple Dragon Commandant', 'general', ['dex', 'str'], 'Purple Dragon Rook feat or Martial weapon proficiency', "Bonus Action: an ally within 30 ft gains 2d6 + the raised ability's modifier Temp HP, PB times per Long Rest. Advantage on attacks while you're Bloodied.", src=FR),
 F('Spellfire Adept', 'general', MENT, 'Spellfire Spark feat or Spellcasting', "Once per turn when your spell deals Radiant damage, spend up to two Hit Point Dice and add their roll. Your Radiant damage ignores Resistance.", src=FR),
 F('Street Justice', 'general', ['dex', 'str'], '', "Allies have Advantage on attacks against creatures you're grappling. Add your PB to the escape DC of ropes, chains and manacles you tie. Hostile attitude doesn't give you Disadvantage on Intimidation.", src=FR),
 F('Zhentarim Tactics', 'general', ['cha', 'dex'], 'Zhentarim Ruffian feat', "When a creature within 5 ft hits you with a melee attack, make an Opportunity Attack against it. After each Long Rest, gain Expertise in one proficient skill until the next.", src=FR),
 F('Boon of Bloodshed', 'epic boon', ALL, '', "When an enemy drops to 0 HP, Advantage on your next attack before the end of your next turn. Once per turn while Bloodied, add your PB to an attack's damage.", src=FR),
 F('Boon of Bountiful Health', 'epic boon', ALL, '', "Whenever you gain Temp HP, gain 5 more. Hit Point Dice you spend always roll maximum.", src=FR),
 F('Boon of Communication', 'epic boon', MENT, '', "No Disadvantage influencing Hostile creatures; you understand any spoken, signed or written language; telepathy 120 ft.", src=FR),
 F('Boon of Desperate Resilience', 'epic boon', ['con', 'str'], '', "While Bloodied, Resistance to all damage except Force.", src=FR),
 F('Boon of Exquisite Radiance', 'epic boon', ALL, '', "Creatures you drop to 0 HP can't become Undead. Once per Long Rest, maximize the dice of a Radiant damage roll.", src=FR),
 F('Boon of Fluid Forms', 'epic boon', MENT, '', "Once per Long Rest, Magic action: shape-shift for 1 hour into a Beast, Humanoid or Monstrosity of CR 10 or lower, gaining its HP + 20 as Temp HP; you keep your mind, INT/WIS/CHA, proficiencies and spellcasting.", src=FR),
 F("Boon of Fortune's Favor", 'epic boon', ALL, '', "When you fail a save, reroll it (must use the new roll). Once per round (until the start of your next turn).", src=FR),
 F('Boon of Poison Mastery', 'epic boon', ALL, '', "Immunity to Poison damage and Poisoned. Once per turn, maximize the dice of Poison damage you deal.", src=FR),
 F('Boon of Revelry', 'epic boon', MENT, '', "Otto's Irresistible Dance always prepared, once per Long Rest without a slot; no components and damage can't break your Concentration on it. Dancing victims can't cast Verbal spells.", src=FR),
 F('Boon of Terror', 'epic boon', ['cha'], '', "Immune to Frightened. Proficiency and Expertise in Intimidation. Once per Short/Long Rest, Reaction when a Frightened creature within 60 ft starts its turn: WIS save (DC 8 + CHA + PB) or it spends the turn fleeing.", src=FR),
 F('Boon of the Bright Sun', 'epic boon', ['cha', 'con', 'wis'], '', "Bonus Action: radiate 30 ft of sunlight (dispels overlapping magical Darkness); while active, you and visible allies in it gain 10 Temp HP at the start of each of your turns.", src=FR),
 F('Boon of the Furious Storm', 'epic boon', MENT, 'Spellcasting', "Resistance to Lightning and Thunder (Immunity while Bloodied). Creatures have Disadvantage on saves against your Lightning or Thunder spells.", src=FR),
 F('Boon of the Soul Drinker', 'epic boon', ALL, '', "Resistance to Cold and Necrotic. Once per Short/Long Rest, Reaction when an enemy within 120 ft drops to 0 HP: regain 50 HP.", src=FR),
 # ---- Ravenloft: The Horrors Within ----
 F('Sharp Eye', 'origin', [], '', "When you Search or Study, give yourself Advantage on the check; PB times per Long Rest (a failed check doesn't use it up).", src=RHW),
 F('Survivor', 'origin', [], '', "Reroll Initiative d20s of 9 or lower (use the new roll). Once per Long Rest, Reaction when you fail a save against Charmed or Frightened: add your PB.", src=RHW),
 *[F(n, 'origin', [], 'Dark Gift (Ravenloft campaign)', t, src=RHW) for n, t in [
   ('Aberrant Anatomy', "Hold your breath for 1 hour. Proficiency and Expertise in Perception; Blindsight 15 ft.\nDrawback: when you roll a 1 on a D20 Test, CON save (DC 13 + PB) or Stunned until the end of your next turn."),
   ('Echoing Soul', "Proficiency in two skills, Expertise in one proficient skill (change after a Long Rest), and one extra language.\nDrawback: on a natural 1, CON save (DC 13 + PB) or Incapacitated (Speed halved) until the end of your next turn."),
   ('Gathered Whispers', "Learn Message (no material). Augury always prepared, once per Long Rest free. Reaction when hit: add PB to AC, PB times per Long Rest. (INT, WIS or CHA.)\nDrawback: on a natural 1, WIS save (DC 13 + PB) or Deafened with Disadvantage on checks and attacks until the end of your next turn."),
   ('Living Shadow', "Learn Mage Hand (no components). Your melee attacks can reach 10 ft farther, PB times per Long Rest.\nDrawback: on a natural 1, WIS save (DC 13 + PB) or your shadow takes over your next turn (random wander, attack or fall Prone)."),
   ('Mist Walker', "You can navigate the Mists to a named domain. Reaction when you take damage or fail a save against Grappled/Restrained: teleport 15 ft, PB times per Long Rest.\nDrawback: after a Long Rest, Short Rests within 10 miles may give no benefit (CON save DC 13 + PB)."),
   ('Second Skin', "Alter Self always prepared, once per Long Rest free and without Concentration (INT, WIS or CHA).\nDrawback: a personal trigger (moon phase, a scent, bells…) can force a CHA save (DC 13 + PB) or you transform (or are Stunned if the free use is spent)."),
   ('Symbiotic Being', "A symbiote shares your body: proficiency in one of several knowledge/social skills and one language. Reaction when you fail a save: spend a Hit Die and add its roll, PB times per Long Rest.\nDrawback: on a natural 1, CHA save (DC 13 + PB) or Charmed by the symbiote for 1d12 hours."),
   ('Touch of Death', "Learn Chill Touch (no components; its Necrotic ignores Resistance).\nDrawback: Disadvantage on Death Saving Throws."),
   ('Watchers', "Beast Sense and Speak with Animals always prepared, each once per Long Rest free. Add 1d4 to Search checks.\nDrawback: Disadvantage on saves against Scrying; on a natural 1, WIS save (DC 13 + PB) or Disadvantage on D20 Tests for 1 minute.")]],
]

# ---------- Open Game Content (OGL 1.0a) via Open5e ----------
O5 = pathlib.Path(sys.argv[1]) / 'data' / 'v2' if len(sys.argv) > 1 else None
OGL = [('kobold-press/toh', 'Tome of Heroes (Kobold Press) · 2014-era 5e'), ('green-ronin/tdcs', "Tal'Dorei Campaign Setting (Green Ronin) · 2014-era 5e")]
ABN = {'strength': 'str', 'dexterity': 'dex', 'constitution': 'con', 'intelligence': 'int', 'wisdom': 'wis', 'charisma': 'cha'}
def md(t): return re.sub(r'\*{1,3}([^*\n]+?)\*{1,3}', r'\1', (t or '').replace('\r', '')).strip()
if O5:
    for d, label in OGL:
        ben = json.loads((O5 / d / 'FeatBenefit.json').read_text())
        for f in json.loads((O5 / d / 'Feat.json').read_text()):
            bs = [md(b['fields']['desc']) for b in ben if b['fields']['parent'] == f['pk']]
            ab = []
            for b in bs:
                m = re.match(r'Increase your (.+?) score by 1', b)
                if m:
                    ab = [ABN[w.lower()] for w in re.findall(r'[A-Z][a-z]+', m.group(1)) if w.lower() in ABN]
            text = md(f['fields']['desc']) + ('\n' + '\n'.join('• ' + b for b in bs) if bs else '')
            FEATS.append({'name': f['fields']['name'], 'cat': 'general', 'pre': 'Level 4+' + (', ' + md(f['fields'].get('prerequisite')) if f['fields'].get('prerequisite') else ''),
                          'lvl': 4, 'ab': ab, 'max': 20, 'rep': False, 'text': text, 'src': label})

srd = {f['name'].lower() for f in json.loads((ROOT / 'rules.json').read_text())['feats']}
out, seen = [], set(srd)
for f in FEATS:
    if f['name'].lower() in seen:
        continue
    seen.add(f['name'].lower()); out.append(f)
(ROOT / 'feats-extra.json').write_text(json.dumps(out, ensure_ascii=False, indent=0))
from collections import Counter
print(len(out), Counter(f['cat'] for f in out), Counter(f['src'] for f in out))
