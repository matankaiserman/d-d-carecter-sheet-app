"""Adds always-prepared subclass spells ("spells") and subclass choices ("picks") to subclasses.json.
spells: {class level: [spell names]} — added to the sheet automatically, always prepared.
picks:  [{id, lvl, label, n, per:{level: extra picks}, change, opts:[{name, text, spells?}]}]
        change='long' means the choice can be changed after a Long Rest (from the Features tab).
SRD subclasses (they live in rules.json) get the same data through "patch".
Run after more_subclasses.py:  python3 tools/sub_choices.py
"""
import json, pathlib

def sp(d): return {str(k): v for k, v in d.items()}

DOMAIN = {
 "Life": {3: ["Aid", "Bless", "Cure Wounds", "Lesser Restoration"], 5: ["Mass Healing Word", "Revivify"], 7: ["Aura of Life", "Death Ward"], 9: ["Greater Restoration", "Mass Cure Wounds"]},
 "Light": {3: ["Burning Hands", "Faerie Fire", "Scorching Ray", "See Invisibility"], 5: ["Daylight", "Fireball"], 7: ["Arcane Eye", "Wall of Fire"], 9: ["Flame Strike", "Scrying"]},
 "Trickery": {3: ["Charm Person", "Disguise Self", "Invisibility", "Pass without Trace"], 5: ["Hypnotic Pattern", "Nondetection"], 7: ["Confusion", "Dimension Door"], 9: ["Dominate Person", "Modify Memory"]},
 "War": {3: ["Guiding Bolt", "Magic Weapon", "Shield of Faith", "Spiritual Weapon"], 5: ["Crusader's Mantle", "Spirit Guardians"], 7: ["Fire Shield", "Freedom of Movement"], 9: ["Hold Monster", "Steel Wind Strike"]},
}
DOMAIN_TXT = {"Life": "healing and support (Aid, Bless, Cure Wounds, Revivify, Death Ward…)",
              "Light": "fire and radiant blasting plus scouting (Burning Hands, Scorching Ray, Fireball, Wall of Fire, Scrying…)",
              "Trickery": "stealth, disguise and control (Invisibility, Pass without Trace, Hypnotic Pattern, Dimension Door…)",
              "War": "weapon support and frontline magic (Shield of Faith, Spiritual Weapon, Spirit Guardians, Steel Wind Strike…)"}

def fmt_spells(d): return " · ".join(f"lvl {k}: {', '.join(v)}" for k, v in d.items())

MANEUVERS = [
 ("Ambush", "Add a Superiority Die to a Stealth check or an Initiative roll."),
 ("Bait and Switch", "On your turn, spend 5 ft of movement to swap places with a willing creature within 5 ft (no Opportunity Attacks); you or it gains AC equal to the die until your next turn."),
 ("Commander's Strike", "Replace one of your attacks: a willing ally who sees or hears you uses its Reaction to attack, adding the die to damage."),
 ("Commanding Presence", "Add the die to a CHA (Intimidation, Performance or Persuasion) check."),
 ("Disarming Attack", "On a hit, add the die to damage; the target makes a STR save or drops one held object of your choice."),
 ("Distracting Strike", "On a hit, add the die to damage; the next attack against the target by someone else before your next turn has Advantage."),
 ("Evasive Footwork", "Bonus Action: Disengage and add the die to your AC until your next turn."),
 ("Feinting Attack", "Bonus Action: Advantage on your next attack this turn against a creature within 5 ft; add the die to damage if it hits."),
 ("Goading Attack", "On a hit, add the die to damage; WIS save or the target has Disadvantage on attacks against anyone but you until the end of your next turn."),
 ("Lunging Attack", "Bonus Action: Dash; if you move 5+ ft straight before a melee hit this turn, add the die to damage."),
 ("Maneuvering Attack", "On a hit, add the die to damage; an ally uses its Reaction to move half its Speed without provoking the target."),
 ("Menacing Attack", "On a hit, add the die to damage; WIS save or the target is Frightened until the end of your next turn."),
 ("Parry", "Reaction when a melee attack damages you: reduce the damage by the die + STR or DEX mod."),
 ("Precision Attack", "When you miss, add the die to the attack roll, possibly turning it into a hit."),
 ("Pushing Attack", "On a hit, add the die to damage; a Large-or-smaller target makes a STR save or is pushed up to 15 ft."),
 ("Rally", "Bonus Action: an ally within 30 ft gains Temp HP equal to the die + half your Fighter level."),
 ("Riposte", "Reaction when a creature misses you with a melee attack: attack it, adding the die to damage on a hit."),
 ("Sweeping Attack", "On a melee hit, another creature within 5 ft of the target (and your reach) takes the die as damage if your roll would hit it."),
 ("Tactical Assessment", "Add the die to an INT (History, Investigation) or WIS (Insight) check."),
 ("Trip Attack", "On a hit, add the die to damage; a Large-or-smaller target makes a STR save or falls Prone."),
]
SHOTS = [
 ("Banishing Shot", "+1 die Psychic; CHA save or banished until the end of its next turn."),
 ("Beguiling Shot", "+2 dice Psychic; WIS save or Charmed by you or an ally until your next turn."),
 ("Bursting Shot", "The target and creatures within 10 ft take 2 dice Force."),
 ("Enfeebling Shot", "+2 dice Necrotic; CON save or Poisoned and deals 1 die less damage."),
 ("Grasping Shot", "+1 die Slashing; STR save or Restrained for 1 minute."),
 ("Piercing Shot", "No attack roll: 30-ft line through cover, DEX save, hit damage + 2 dice Piercing."),
 ("Seeking Shot", "No attack roll: hits a creature seen in the last minute, DEX save, hit damage + 2 dice Force."),
 ("Shadow Shot", "+1 die Psychic; WIS save or Blinded until the end of its next turn."),
]

SPELLS = {  # subclass name -> always-prepared spells by class level
 ("cleric", "Light Domain"): DOMAIN["Light"], ("cleric", "Trickery Domain"): DOMAIN["Trickery"], ("cleric", "War Domain"): DOMAIN["War"],
 ("cleric", "Knowledge Domain"): {3: ["Command", "Comprehend Languages", "Detect Magic", "Detect Thoughts", "Identify", "Mind Spike"], 5: ["Dispel Magic", "Nondetection", "Tongues"], 7: ["Arcane Eye", "Banishment", "Confusion"], 9: ["Legend Lore", "Scrying", "Synaptic Static"]},
 ("cleric", "Grave Domain"): {3: ["Detect Evil and Good", "False Life", "Gentle Repose", "Ray of Enfeeblement", "Spare the Dying"], 5: ["Revivify", "Vampiric Touch"], 7: ["Blight", "Death Ward"], 9: ["Dispel Evil and Good", "Raise Dead"]},
 ("cleric", "Arcana Domain"): {3: ["Detect Magic", "Magic Missile", "Magic Weapon", "Nystul's Magic Aura"], 5: ["Counterspell", "Dispel Magic"], 7: ["Arcane Eye", "Leomund's Secret Chest"], 9: ["Bigby's Hand", "Teleportation Circle"]},
 ("druid", "Circle of the Moon"): {3: ["Cure Wounds", "Moonbeam", "Starry Wisp"], 5: ["Conjure Animals"], 7: ["Fount of Moonlight"], 9: ["Mass Cure Wounds"]},
 ("druid", "Circle of the Sea"): {3: ["Fog Cloud", "Gust of Wind", "Ray of Frost", "Shatter", "Thunderwave"], 5: ["Lightning Bolt", "Water Breathing"], 7: ["Control Water", "Ice Storm"], 9: ["Conjure Elemental", "Hold Monster"]},
 ("druid", "Circle of the Stars"): {3: ["Guidance", "Guiding Bolt"]},
 ("paladin", "Oath of Glory"): {3: ["Guiding Bolt", "Heroism"], 5: ["Enhance Ability", "Magic Weapon"], 9: ["Haste", "Protection from Energy"], 13: ["Compulsion", "Freedom of Movement"], 17: ["Legend Lore", "Yolande's Regal Presence"]},
 ("paladin", "Oath of the Ancients"): {3: ["Ensnaring Strike", "Speak with Animals"], 5: ["Misty Step", "Moonbeam"], 9: ["Plant Growth", "Protection from Energy"], 13: ["Ice Storm", "Stoneskin"], 17: ["Commune with Nature", "Tree Stride"]},
 ("paladin", "Oath of Vengeance"): {3: ["Bane", "Hunter's Mark"], 5: ["Hold Person", "Misty Step"], 9: ["Haste", "Protection from Energy"], 13: ["Banishment", "Dimension Door"], 17: ["Hold Monster", "Scrying"]},
 ("paladin", "Oath of the Noble Genies"): {3: ["Chromatic Orb", "Elementalism", "Thunderous Smite"], 5: ["Mirror Image", "Phantasmal Force"], 9: ["Fly", "Gaseous Form"], 13: ["Conjure Minor Elementals", "Summon Elemental"], 17: ["Banishing Smite", "Contact Other Plane"]},
 ("ranger", "Fey Wanderer"): {3: ["Charm Person"], 5: ["Misty Step"], 9: ["Summon Fey"], 13: ["Dimension Door"], 17: ["Mislead"]},
 ("ranger", "Gloom Stalker"): {3: ["Disguise Self"], 5: ["Rope Trick"], 9: ["Fear"], 13: ["Greater Invisibility"], 17: ["Seeming"]},
 ("ranger", "Winter Walker"): {3: ["Ice Knife"], 5: ["Hold Person"], 9: ["Remove Curse"], 13: ["Ice Storm"], 17: ["Cone of Cold"]},
 ("ranger", "Hollow Warden"): {3: ["Wrathful Smite"], 5: ["Alter Self"], 9: ["Phantom Steed"], 13: ["Dominate Beast"], 17: ["Steel Wind Strike"]},
 ("sorcerer", "Aberrant Sorcery"): {3: ["Arms of Hadar", "Calm Emotions", "Detect Thoughts", "Dissonant Whispers", "Mind Sliver"], 5: ["Hunger of Hadar", "Sending"], 7: ["Evard's Black Tentacles", "Summon Aberration"], 9: ["Rary's Telepathic Bond", "Telekinesis"]},
 ("sorcerer", "Clockwork Sorcery"): {3: ["Aid", "Alarm", "Lesser Restoration", "Protection from Evil and Good"], 5: ["Dispel Magic", "Protection from Energy"], 7: ["Freedom of Movement", "Summon Construct"], 9: ["Greater Restoration", "Wall of Force"]},
 ("sorcerer", "Spellfire Sorcery"): {3: ["Cure Wounds", "Guiding Bolt", "Lesser Restoration", "Scorching Ray"], 5: ["Aura of Vitality", "Dispel Magic"], 6: ["Counterspell"], 7: ["Fire Shield", "Wall of Fire"], 9: ["Greater Restoration", "Flame Strike"]},
 ("sorcerer", "Shadow Sorcery"): {3: ["Bane", "Darkness", "Inflict Wounds", "Pass without Trace"], 5: ["Hunger of Hadar", "Nondetection"], 7: ["Greater Invisibility", "Phantasmal Killer"], 9: ["Contagion", "Creation"]},
 ("warlock", "Archfey Patron"): {3: ["Calm Emotions", "Faerie Fire", "Misty Step", "Phantasmal Force", "Sleep"], 5: ["Blink", "Plant Growth"], 7: ["Dominate Beast", "Greater Invisibility"], 9: ["Dominate Person", "Seeming"]},
 ("warlock", "Celestial Patron"): {3: ["Aid", "Cure Wounds", "Guiding Bolt", "Lesser Restoration", "Light", "Sacred Flame"], 5: ["Daylight", "Revivify"], 7: ["Guardian of Faith", "Wall of Fire"], 9: ["Greater Restoration", "Summon Celestial"]},
 ("warlock", "Great Old One Patron"): {3: ["Detect Thoughts", "Dissonant Whispers", "Phantasmal Force", "Tasha's Hideous Laughter"], 5: ["Clairvoyance", "Hunger of Hadar"], 7: ["Confusion", "Summon Aberration"], 9: ["Modify Memory", "Telekinesis"], 10: ["Hex"]},
 ("warlock", "Undead Patron"): {3: ["Bane", "Blindness/Deafness", "Phantasmal Force", "Ray of Sickness"], 5: ["Speak with Dead", "Summon Undead"], 7: ["Greater Invisibility", "Phantasmal Killer"], 9: ["Antilife Shell", "Cloudkill"]},
 ("bard", "College of Glamour"): {3: ["Charm Person", "Mirror Image"], 6: ["Command"]},
 ("bard", "College of the Moon"): {6: ["Moonbeam"]},
 ("bard", "College of Spirits"): {3: ["Guidance"], 6: ["Spirit Guardians"]},
 ("wizard", "Abjurer"): {10: ["Counterspell", "Dispel Magic"]},
 ("wizard", "Illusionist"): {3: ["Minor Illusion"], 6: ["Summon Beast", "Summon Fey"]},
 ("wizard", "Necromancer"): {3: ["Find Familiar"], 6: ["Animate Dead"]},
 ("wizard", "Transmuter"): {3: ["Alter Self"], 10: ["Polymorph"]},
 ("fighter", "Psi Warrior"): {18: ["Telekinesis"]},
 ("rogue", "Arcane Trickster"): {3: ["Mage Hand"]},
}
PICKS = {
 ("warlock", "Vestige Patron"): [
   {"id": "vestige_domain", "lvl": 3, "label": "Vestige Spells – domain", "n": 1,
    "opts": [{"name": d, "text": f"{DOMAIN_TXT[d]}. Always prepared: {fmt_spells(DOMAIN[d])}.", "spells": sp(DOMAIN[d])} for d in DOMAIN]},
   {"id": "vestige_type", "lvl": 3, "label": "Vestige type", "n": 1, "change": "long",
    "opts": [{"name": "Celestial", "text": "Strike deals Radiant; Divine Power = Healing Touch (heal 2d8 + CHA and end Blinded/Deafened/Poisoned). Radiant Resistance."},
             {"name": "Fiend", "text": "Strike deals Fire; Divine Power = Fiendish Swap (you and the vestige trade places within 60 ft). Fire Resistance."},
             {"name": "Undead", "text": "Strike deals Necrotic; Divine Power = Cursed Invocation (a creature has Disadvantage on attacks vs you and the vestige for 1 minute). Necrotic Resistance."}]}],
 ("fighter", "Battle Master"): [
   {"id": "maneuvers", "lvl": 3, "label": "Maneuver", "n": 3, "per": {"7": 2, "10": 2, "15": 2}, "opts": [{"name": n, "text": t} for n, t in MANEUVERS]}],
 ("fighter", "Arcane Archer"): [
   {"id": "arcane_shots", "lvl": 3, "label": "Arcane Shot", "n": 2, "per": {"7": 1, "10": 1, "15": 1, "18": 1}, "opts": [{"name": n, "text": t} for n, t in SHOTS]}],
 ("rogue", "Scion of the Three"): [
   {"id": "dread_allegiance", "lvl": 3, "label": "Dread Allegiance", "n": 1, "change": "long",
    "opts": [{"name": "Bane", "text": "Resistance to Psychic; Minor Illusion cantrip.", "spells": {"3": ["Minor Illusion"]}},
             {"name": "Bhaal", "text": "Resistance to Poison; Blade Ward cantrip.", "spells": {"3": ["Blade Ward"]}},
             {"name": "Myrkul", "text": "Resistance to Necrotic; Chill Touch cantrip.", "spells": {"3": ["Chill Touch"]}}]}],
 ("paladin", "Oath of the Noble Genies"): [
   {"id": "elemental_shield", "lvl": 7, "label": "Aura of Elemental Shielding – starting type", "n": 1, "change": "turn",
    "opts": [{"name": t, "text": f"Resistance to {t} for you and allies in your aura (change at the start of each turn)."} for t in ["Acid", "Cold", "Fire", "Lightning", "Thunder"]]}],
}
PATCH = {  # SRD subclasses (from rules.json)
 "cleric": {"Life Domain": {"spells": sp(DOMAIN["Life"])}},
 "druid": {"Circle of the Land": {"picks": [{"id": "land", "lvl": 3, "label": "Land type", "n": 1, "change": "long", "opts": [
    {"name": "Arid", "text": "Fire and desert magic.", "spells": sp({3: ["Blur", "Burning Hands", "Fire Bolt"], 5: ["Fireball"], 7: ["Blight"], 9: ["Wall of Stone"]})},
    {"name": "Polar", "text": "Cold and ice magic.", "spells": sp({3: ["Fog Cloud", "Hold Person", "Ray of Frost"], 5: ["Sleet Storm"], 7: ["Ice Storm"], 9: ["Cone of Cold"]})},
    {"name": "Temperate", "text": "Mobility and lightning.", "spells": sp({3: ["Misty Step", "Shocking Grasp", "Sleep"], 5: ["Lightning Bolt"], 7: ["Freedom of Movement"], 9: ["Tree Stride"]})},
    {"name": "Tropical", "text": "Poison and jungle magic.", "spells": sp({3: ["Acid Splash", "Ray of Sickness", "Web"], 5: ["Stinking Cloud"], 7: ["Polymorph"], 9: ["Insect Plague"]})}]}]}},
 "paladin": {"Oath of Devotion": {"spells": sp({3: ["Protection from Evil and Good", "Shield of Faith"], 5: ["Aid", "Zone of Truth"], 9: ["Beacon of Hope", "Dispel Magic"], 13: ["Freedom of Movement", "Guardian of Faith"], 17: ["Commune", "Flame Strike"]})}},
 "sorcerer": {"Draconic Sorcery": {"spells": sp({3: ["Alter Self", "Chromatic Orb", "Command", "Dragon's Breath"], 5: ["Fear", "Fly"], 7: ["Arcane Eye", "Charm Monster"], 9: ["Legend Lore", "Summon Dragon"]}),
     "picks": [{"id": "draconic_affinity", "lvl": 6, "label": "Elemental Affinity", "n": 1,
                "opts": [{"name": t, "text": f"Resistance to {t}; add CHA mod to one damage roll of your {t} spells."} for t in ["Acid", "Cold", "Fire", "Lightning", "Poison"]]}]}},
 "warlock": {"Fiend Patron": {"spells": sp({3: ["Burning Hands", "Command", "Scorching Ray", "Suggestion"], 5: ["Fireball", "Stinking Cloud"], 7: ["Fire Shield", "Wall of Fire"], 9: ["Geas", "Insect Plague"]})}},
 "ranger": {"Hunter": {"picks": [
    {"id": "hunters_prey", "lvl": 3, "label": "Hunter's Prey", "n": 1, "change": "long", "opts": [
      {"name": "Colossus Slayer", "text": "Once per turn, +1d8 damage on a weapon hit against a creature that's missing HP."},
      {"name": "Horde Breaker", "text": "Once per turn, make an extra attack with the same weapon against another creature within 5 ft of your target."}]},
    {"id": "defensive_tactics", "lvl": 7, "label": "Defensive Tactics", "n": 1, "change": "long", "opts": [
      {"name": "Escape the Horde", "text": "Opportunity Attacks against you have Disadvantage."},
      {"name": "Multiattack Defense", "text": "When a creature hits you with an attack roll, it has Disadvantage on its other attack rolls against you this turn."}]}]}},
}

p = pathlib.Path(__file__).resolve().parent.parent / 'subclasses.json'
D = json.loads(p.read_text())
for (k, n), v in SPELLS.items():
    for s in D['classes'][k]:
        if s['name'] == n: s['spells'] = sp(v)
for (k, n), v in PICKS.items():
    for s in D['classes'][k]:
        if s['name'] == n: s['picks'] = v
D['patch'] = PATCH
p.write_text(json.dumps(D, ensure_ascii=False, indent=1))
missing = [(k, n) for (k, n) in list(SPELLS) + list(PICKS) if not any(s['name'] == n for s in D['classes'][k])]
print('ok; not found:', missing)

# ---------------- companions: stats computed live from the character ----------------
# formulas: numbers, lvl, pb, str..cha (character's modifier). hit:'spell' = your spell attack bonus.
COMP = {
 ("warlock", "Vestige Patron"): {"name": "Vestige Companion", "formPick": "vestige_type", "res": "Vestige Companion HP",
   "base": {"size": "Small", "ac": "13+cha", "hp": "4+4*lvl", "hd": "d6", "speed": "5 ft, fly 30 ft (hover)", "senses": "Darkvision 60 ft",
            "ab": [1, 14, 10, 15, 15, 16], "immune": "Charmed, Frightened, Prone", "lang": "the languages you know",
            "traits": ["Pact Bond: adds your Proficiency Bonus to its ability checks and saving throws."]},
   "forms": {
     "Celestial": {"resist": "Radiant", "attacks": [{"name": "Vestige's Strike", "hit": "spell", "reach": "5 ft or range 60 ft", "dmg": "1d6+3+cha", "type": "Radiant"}],
                   "bonus": ["Divine Power – Healing Touch (1/day): touch a creature; it regains 2d8 + {cha} HP and ends Blinded, Deafened or Poisoned."]},
     "Fiend": {"resist": "Fire", "attacks": [{"name": "Vestige's Strike", "hit": "spell", "reach": "5 ft or range 60 ft", "dmg": "1d6+3+cha", "type": "Fire"}],
               "bonus": ["Divine Power – Fiendish Swap (1/day): you and the vestige (within 60 ft of each other) teleport, swapping places."]},
     "Undead": {"resist": "Necrotic", "attacks": [{"name": "Vestige's Strike", "hit": "spell", "reach": "5 ft or range 60 ft", "dmg": "1d6+3+cha", "type": "Necrotic"}],
                "bonus": ["Divine Power – Cursed Invocation (1/day): a creature within 30 ft of the vestige has Disadvantage on attacks against you and the vestige for 1 minute."]}},
   "levels": {"6": "Divine Power also recharges on a Short Rest or Magical Cunning; within 30 ft of it you share its Resistance.",
              "10": "Vestige Recovery: Reaction + Pact slot when it would drop to 0 HP → full HP and teleport 30 ft (1/Long Rest).",
              "14": "Semblance of Life: Magic action → becomes the Summon Celestial/Fiend/Undead spirit (spell level = half Warlock level) for 1 hour (1/Long Rest)."},
   "cmd": "Acts on your turn. Only Dodges unless you use a Bonus Action to command it, or give up one of your attacks for Vestige's Strike. Acts freely if you're Incapacitated."},
 ("ranger", "Beast Master"): {"name": "Primal Companion", "formPick": "primal_form", "res": "Primal Companion HP",
   "base": {"ac": "13+wis", "senses": "", "traits": ["Primal Bond: adds your Proficiency Bonus to its ability checks and saving throws."]},
   "forms": {
     "Beast of the Land": {"size": "Medium", "hp": "5+5*lvl", "hd": "d8", "speed": "40 ft, climb 40 ft", "senses": "Darkvision 60 ft", "ab": [14, 14, 15, 8, 14, 11],
        "attacks": [{"name": "Beast's Strike", "hit": "spell", "reach": "5 ft", "dmg": "1d8+2+wis", "type": "Bludgeoning/Piercing/Slashing (choose)", "note": "If it moved 20+ ft straight first: +1d6 and Large-or-smaller target falls Prone."}]},
     "Beast of the Sea": {"size": "Medium", "hp": "5+5*lvl", "hd": "d8", "speed": "5 ft, swim 60 ft", "senses": "Darkvision 90 ft", "ab": [14, 14, 15, 8, 14, 11], "traits": ["Amphibious."],
        "attacks": [{"name": "Beast's Strike", "hit": "spell", "reach": "5 ft", "dmg": "1d6+2+wis", "type": "Bludgeoning or Piercing", "note": "The target is Grappled (escape DC = your spell save DC)."}]},
     "Beast of the Sky": {"size": "Small", "hp": "4+4*lvl", "hd": "d6", "speed": "10 ft, fly 60 ft", "senses": "Darkvision 60 ft", "ab": [6, 16, 13, 8, 14, 11], "traits": ["Flyby: doesn't provoke Opportunity Attacks when flying out of reach."],
        "attacks": [{"name": "Beast's Strike", "hit": "spell", "reach": "5 ft", "dmg": "1d4+3+wis", "type": "Slashing"}]}},
   "levels": {"7": "Exceptional Training: when you command it with a Bonus Action it can also Dash, Disengage, Dodge or Help; its hits can deal Force damage.",
              "11": "Bestial Fury: Beast's Strike twice per command; first hit each turn on your Hunter's Mark target adds that spell's damage as Force.",
              "15": "Share Spells: spells you cast on yourself can also affect it (within 30 ft)."},
   "cmd": "Acts on your turn. Only Dodges unless you use a Bonus Action to command it, or give up one of your attacks for Beast's Strike. If it died within the last hour: Magic action + a spell slot revives it."},
}
D = json.loads(p.read_text())
for (k, n), v in COMP.items():
    for s in D['classes'][k]:
        if s['name'] == n:
            s['companion'] = v
            if n == "Beast Master":
                s['picks'] = [{"id": "primal_form", "lvl": 3, "label": "Primal Companion", "n": 1, "change": "long",
                               "opts": [{"name": f, "text": "Speed " + d['speed'] + "; " + d['attacks'][0]['dmg'].replace('wis', 'WIS') + " " + d['attacks'][0]['type'] + "."} for f, d in v['forms'].items()]}]
                s['res'] = [{"name": "Primal Companion HP", "max": "5+5*lvl", "reset": "long", "note": "Its HP (the card in Features shows its full stats)", "lvl": 3}]
p.write_text(json.dumps(D, ensure_ascii=False, indent=1))
print('companions ok')
