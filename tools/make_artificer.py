"""Adds the Artificer (2024 rules, Eberron: Forge of the Artificer) to rules.json, subclasses.json,
creation.json and spells-2024.json. Class table numbers are game facts; all feature texts are
SHORT SUMMARIES IN OUR OWN WORDS (not the book's text). Run after the other build scripts.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = "Eberron: Forge of the Artificer (2025) · summary in our words"

PREP = [2, 3, 4, 5, 6, 6, 7, 7, 9, 9, 10, 10, 11, 11, 12, 12, 14, 14, 15, 15]
CANT = [2] * 9 + [3] * 4 + [4] * 7
PLANS = [0, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8]
ITEMS = [0, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6]
SLOTS = [[2], [2], [3], [3], [4, 2], [4, 2], [4, 3], [4, 3], [4, 3, 2], [4, 3, 2], [4, 3, 3], [4, 3, 3], [4, 3, 3, 1], [4, 3, 3, 1], [4, 3, 3, 2], [4, 3, 3, 2], [4, 3, 3, 3, 1], [4, 3, 3, 3, 1], [4, 3, 3, 3, 2], [4, 3, 3, 3, 2]]
FEATS = {1: ["Spellcasting", "Tinker's Magic"], 2: ["Replicate Magic Item"], 3: ["Artificer Subclass"], 4: ["Ability Score Improvement"], 5: ["Artificer Subclass"],
         6: ["Magic Item Tinker"], 7: ["Flash of Genius"], 8: ["Ability Score Improvement"], 9: ["Artificer Subclass"], 10: ["Magic Item Adept"], 11: ["Spell-Storing Item"],
         12: ["Ability Score Improvement"], 14: ["Advanced Artifice"], 15: ["Artificer Subclass"], 16: ["Ability Score Improvement"], 18: ["Magic Item Master"], 19: ["Epic Boon"], 20: ["Soul of Artifice"]}
TXT = {
 "Spellcasting": "You cast Artificer spells through tools: Thieves' Tools, Tinker's Tools or Artisan's Tools you're proficient with are your spellcasting focus (so your spells always have an M component). INT is your spellcasting ability.\nCantrips: 2 (3 at level 10, 4 at 14); swap one after a Long Rest.\nPrepared spells: see the Prepared column (start with two level 1 spells, e.g. Cure Wounds and Grease); you can change the list after any Long Rest. Always-prepared spells from features don't count.\nSlots: half-caster table (2 level-1 slots at level 1, level 2 slots at 5, level 3 at 9, level 4 at 13, level 5 at 17); regain them on a Long Rest.",
 "Tinker's Magic": "You know Mending. Magic action with Tinker's Tools: create one ordinary item within 5 ft (ball bearings, basket, bedroll, bell, blanket, block and tackle, bottle, bucket, caltrops, candle, crowbar, flask, grappling hook, hunting trap, jug, lamp, manacles, net, oil, paper, parchment, pole, pouch, rope, sack, shovel, iron spikes, string, tinderbox, torch, vial). It vanishes after your next Long Rest. Uses = INT mod (min 1) per Long Rest.",
 "Replicate Magic Item": "You know magic item plans: 4 at level 2 (more per the Plans Known column; swap one each level). After a Long Rest, with Tinker's Tools, create items from different plans you know, up to the Magic Items column; you can attune to one instantly. Making a new one past the limit makes the oldest vanish. A Wand or Weapon you made can be your spellcasting focus. Items vanish 1d4 days after you die.\nLevel 2+ plans: Alchemy Jug, Bag of Holding, Cap of Water Breathing, a Common non-Potion/Scroll item, Goggles of Night, Manifold Tool, Repeating Shot, Returning Weapon, Rope of Climbing, Sending Stones, +1 Shield, Wand of Magic Detection, Wand of Secrets, +1 Wand of the War Mage, +1 Weapon, +1 Wraps of Unarmed Power.\nLevel 6+: +1 Armor, Boots of Elvenkind, Boots of the Winding Path, Cloak of Elvenkind, Cloak of the Manta Ray, Dazzling Weapon, Eyes of Charming, Eyes of Minute Seeing, Gloves of Thievery, Helm of Awareness, Lantern of Revealing, Mind Sharpener, Necklace of Adaptation, Pipes of Haunting, Repulsion Shield, Ring of Swimming, Ring of Water Walking, Sentinel Shield, Spell-Refueling Ring, Wand of Magic Missiles, Wand of Web, Weapon of Warning.\nLevel 10+: Armor of Resistance, Dagger of Venom, Elven Chain, Ring of Feather Falling, Ring of Jumping, Ring of Mind Shielding, +2 Shield, an Uncommon Wondrous Item, +2 Wand of the War Mage, +2 Weapon, +2 Wraps.\nLevel 14+: +2 Armor, Arrow-Catching Shield, Flame Tongue, a Rare Wondrous Item, Ring of Free Action, Ring of Protection, Ring of the Ram.",
 "Magic Item Tinker": "For items made with Replicate Magic Item:\n• Charge: Bonus Action, spend a slot to restore charges equal to its level.\n• Drain: Bonus Action, make an item vanish to gain a spell slot (level 1 for Common, 2 for Uncommon/Rare) that lasts until your Long Rest; once per Long Rest.\n• Transmute: Magic action, turn an item into another from a plan you know; once per Long Rest.",
 "Flash of Genius": "Reaction when you or a creature within 30 ft fails an ability check or save: add your INT mod (min +1). Uses = INT mod (min 1) per Long Rest.",
 "Magic Item Adept": "You can attune to up to four magic items.",
 "Spell-Storing Item": "After a Long Rest, store a level 1–3 Artificer spell (casting time an action, no consumed material) in a weapon or focus. Whoever holds it can use a Magic action to cast it with your modifier, once per turn, up to 2 × INT mod times.",
 "Advanced Artifice": "Attune to up to five magic items. You regain one Flash of Genius use after a Short Rest.",
 "Magic Item Master": "You can attune to up to six magic items.",
 "Soul of Artifice": "Cheat Death: when you drop to 0 HP (not killed outright), destroy any number of your Uncommon/Rare replicated items; your HP becomes 20 × the number destroyed. Magical Guidance: after a Short Rest, if attuned to a magic item, regain all Flash of Genius uses.",
 "Artificer Subclass": "Choose a specialty (Alchemist, Armorer, Artillerist, Battle Smith or Cartographer). You gain its features at levels 3, 5, 9 and 15.",
 "Ability Score Improvement": "Increase one ability by 2 or two by 1 (max 20), or take a feat you qualify for.",
 "Epic Boon": "Take an Epic Boon feat (or another feat you qualify for).",
}
R = json.loads((ROOT / 'rules.json').read_text())
levels = {}
for i in range(20):
    s = SLOTS[i] + [0] * (9 - len(SLOTS[i]))
    levels[str(i + 1)] = {"f": FEATS.get(i + 1, []), "cs": {"plans_known": PLANS[i], "magic_items": ITEMS[i]}, "cant": CANT[i], "prep": PREP[i], "slots": s}
R['classes']['artificer'] = {"name": "Artificer", "hd": 8, "levels": levels, "feat": {k: {str(min(l for l, v in FEATS.items() if k in v)): t} for k, t in TXT.items()}, "sub": None}
(ROOT / 'rules.json').write_text(json.dumps(R, ensure_ascii=False, separators=(',', ':')))

def S(name, desc, spells, feat, res=None, picks=None, companion=None):
    d = {"name": name, "src": SRC, "desc": desc, "spells": {str(k): v for k, v in spells.items()},
         "feat": {str(k): [{"name": n, "text": t} for n, t in v] for k, v in feat.items()}}
    if res: d['res'] = res
    if picks: d['picks'] = picks
    if companion: d['companion'] = companion
    return d
def Rr(n, mx, reset='long', lvl=3, note=''): return {"name": n, "max": mx, "reset": reset, "lvl": lvl, "note": note}
TOOLS = "Tools of the Trade"
subs = [
 S("Alchemist", "You brew magical elixirs that heal, protect and harm.", {3: ["Healing Word", "Ray of Sickness"], 5: ["Flaming Sphere", "Melf's Acid Arrow"], 9: ["Gaseous Form", "Mass Healing Word"], 13: ["Death Ward", "Vitriolic Sphere"], 17: ["Cloudkill", "Raise Dead"]}, {
   3: [(TOOLS, "Proficiency with Alchemist's Supplies and the Herbalism Kit (or other Artisan's Tools if you already have them). Brewing potions takes half the time."),
       ("Experimental Elixir", "After a Long Rest, with Alchemist's Supplies, make 2 elixirs (3 at level 5, 4 at 9, 5 at 15) and roll 1d6 for each; leftover elixirs vanish at your next Long Rest. Magic action: spend a spell slot to make one more, choosing its effect. Drinking (or giving) one is a Bonus Action.\n1 Healing: 2d8 + INT HP (3d8 at 9, 4d8 at 15) · 2 Swiftness: +10 ft Speed for 1 hour (15 at 9, 20 at 15) · 3 Resilience: +1 AC for 10 minutes (1 hour at 9, 8 hours at 15) · 4 Boldness: +1d4 to attacks and saves for 1 minute (10 minutes at 9, 1 hour at 15) · 5 Flight: Fly 10 ft for 10 minutes (20 at 9, 30 at 15) · 6 your choice.")],
   5: [("Alchemical Savant", "When a spell you cast through Alchemist's Supplies heals or deals Acid, Fire or Poison damage, add your INT mod (min +1) to one roll.")],
   9: [("Restorative Reagents", "Cast Lesser Restoration through Alchemist's Supplies without a slot or preparing it, INT mod (min 1) times per Long Rest.")],
   15: [("Chemical Mastery", "Once per turn, your Artificer spells that deal Acid, Fire or Poison add 2d8 Force. Resistance to Acid and Poison, immune to Poisoned. Once per Long Rest cast Tasha's Bubbling Cauldron free (no slot, no materials).")]},
   res=[Rr("Experimental Elixirs (free)", "2+(lvl>=5)+(lvl>=9)+(lvl>=15)"), Rr("Restorative Reagents", "int", lvl=9)]),
 S("Armorer", "You turn your armor into a magical second skin with a built-in weapon.", {3: ["Magic Missile", "Thunderwave"], 5: ["Mirror Image", "Shatter"], 9: ["Hypnotic Pattern", "Lightning Bolt"], 13: ["Fire Shield", "Greater Invisibility"], 17: ["Passwall", "Wall of Force"]}, {
   3: [(TOOLS, "Heavy armor training and proficiency with Smith's Tools (or other Artisan's Tools). Crafting armor takes half the time."),
       ("Arcane Armor", "Magic action with Smith's Tools: the armor you wear becomes Arcane Armor — no STR requirement, don or doff it as a Utilize action, it can't be removed against your will, and it's a spellcasting focus."),
       ("Armor Model", "Choose a model (change after a Short or Long Rest with Smith's Tools). Its special weapon uses INT for attack and damage.\n• Dreadnaught: Force Demolisher (simple melee, Reach, 1d10 Force; push or pull a smaller target 10 ft). Giant Stature: Bonus Action, 1 minute, +5 ft reach and become Large; INT-mod uses per Long Rest.\n• Guardian: Thunder Pulse (simple melee, 1d8 Thunder; the target has Disadvantage on attacks against others until your next turn). Defensive Field: while Bloodied, Bonus Action for Temp HP = Artificer level.\n• Infiltrator: Lightning Launcher (simple ranged 90/300, 1d6 Lightning, once per turn +1d6). +5 ft Speed. Advantage on Stealth.")],
   5: [("Extra Attack", "Attack twice when you take the Attack action.")],
   9: [("Improved Armorer", "Learn an extra Armor plan and create one extra Armor item with Replicate Magic Item. +1 to attack and damage with your model's weapon.")],
   15: [("Perfected Armor", "Dreadnaught: 2d6 Demolisher; Giant Stature gives +10 ft reach, Large or Huge, Advantage on STR checks/saves. Guardian: 1d10 Pulse; Reaction (INT-mod uses) to pull a creature ending its turn within 30 ft up to 25 ft (STR save) and attack it. Infiltrator: 2d6 Launcher, hit targets glow and have Disadvantage on attacks vs you; Bonus Action fly at 2 × Speed this turn (INT-mod uses).")]},
   picks=[{"id": "armor_model", "lvl": 3, "label": "Armor Model", "n": 1, "change": "long", "opts": [
     {"name": "Dreadnaught", "text": "Force Demolisher 1d10 Force (reach), Giant Stature."}, {"name": "Guardian", "text": "Thunder Pulse 1d8 Thunder, Defensive Field."}, {"name": "Infiltrator", "text": "Lightning Launcher 1d6 Lightning (90/300 ft), +5 ft Speed, Advantage on Stealth."}]}],
   res=[Rr("Giant Stature / model uses", "int")]),
 S("Artillerist", "You hurl destructive energy from afar with a magical cannon.", {3: ["Shield", "Thunderwave"], 5: ["Scorching Ray", "Shatter"], 9: ["Fireball", "Wind Wall"], 13: ["Ice Storm", "Wall of Fire"], 17: ["Cone of Cold", "Wall of Force"]}, {
   3: [(TOOLS, "Proficiency with Martial Ranged weapons and Woodcarver's Tools (or other Artisan's Tools). Crafting wands takes half the time."),
       ("Eldritch Cannon", "Magic action with Smith's or Woodcarver's Tools: create a Small or Tiny cannon within 5 ft for 1 hour (once per Long Rest, or spend a spell slot). Only one at a time. See the card in the Features tab for its stats and options.")],
   5: [("Arcane Firearm", "After a Long Rest, carve sigils into a rod, staff, wand or Martial Ranged weapon: it's a focus, and spells cast through it add 1d8 to one damage roll.")],
   9: [("Explosive Cannon", "Cannon damage and Protector Temp HP +1d8. Reaction when the cannon takes damage (within 60 ft): detonate it — DEX save within 20 ft, 3d10 Force (half on success).")],
   15: [("Fortified Position", "You can have two cannons (created with one action) and activate both with one Bonus Action. You and allies within 10 ft of a cannon have Cover.")]},
   companion={"name": "Eldritch Cannon", "formPick": "", "res": "Eldritch Cannon HP",
     "base": {"size": "Small or Tiny", "ac": "18", "hp": "5*lvl", "hd": "", "speed": "15 ft (if it has legs/wheels)", "immune": "Poison, Psychic damage; most conditions — see the book",
              "traits": ["Activate (Bonus Action, within 60 ft): choose Flamethrower — 15-ft cone, DEX save, 2d8 Fire (half on success) · Force Ballista — ranged spell attack 120 ft, 2d8 Force and push 5 ft · Protector — you and creatures within 10 ft gain 1d8 + INT Temp HP. (+1d8 from level 9.) Exact numbers: check the book."]},
     "forms": {}, "levels": {"9": "Explosive Cannon: +1d8; can detonate it (3d10 Force, 20 ft).", "15": "Two cannons; Cover within 10 ft."},
     "cmd": "It acts on your turn when you activate it with a Bonus Action; otherwise it doesn't act. Lasts 1 hour."},
   res=[Rr("Eldritch Cannon (free)", "1"), Rr("Eldritch Cannon HP", "5*lvl")]),
 S("Battle Smith", "A protector and medic who fights alongside a Steel Defender.", {3: ["Heroism", "Shield"], 5: ["Shining Smite", "Warding Bond"], 9: ["Aura of Vitality", "Conjure Barrage"], 13: ["Aura of Purity", "Fire Shield"], 17: ["Banishing Smite", "Mass Cure Wounds"]}, {
   3: [(TOOLS, "Proficiency with Smith's Tools (or other Artisan's Tools). Crafting weapons takes half the time."),
       ("Battle Ready", "Proficiency with Martial weapons; a proficient weapon can be your spellcasting focus. With magic weapons you can use INT for attack and damage."),
       ("Steel Defender", "You build a Steel Defender companion (see its card in the Features tab). It only Dodges unless you command it with a Bonus Action. If it died within the last hour, a Magic action and a spell slot revive it; after a Long Rest with Smith's Tools you can build a new one.")],
   5: [("Extra Attack", "Attack twice with the Attack action; you can give up one attack to have the Defender use Force-Empowered Rend.")],
   9: [("Arcane Jolt", "When you hit with a magic weapon or your Defender hits: +2d6 Force, or heal a creature within 30 ft of the target 2d6. INT-mod uses per Long Rest, once per turn.")],
   15: [("Improved Defender", "Arcane Jolt becomes 4d6. Deflect Attack also deals 1d4 + INT Force to the attacker.")]},
   companion={"name": "Steel Defender", "formPick": "", "res": "Steel Defender HP",
     "base": {"size": "Medium", "ac": "12+int", "hp": "5+5*lvl", "hd": "d8", "speed": "40 ft", "senses": "Darkvision 60 ft", "ab": [14, 12, 14, 4, 10, 6],
              "immune": "Poison damage; Charmed, Exhaustion, Poisoned", "traits": ["Steel Bond: adds your PB to its checks and saves."],
              "attacks": [{"name": "Force-Empowered Rend", "hit": "spell", "reach": "5 ft", "dmg": "1d8+2+int", "type": "Force"}],
              "bonus": ["Repair (3/day, action): it or a Construct/object within 5 ft regains 2d8 + INT HP.", "Deflect Attack (Reaction): a creature within 5 ft attacking someone else has Disadvantage."]},
     "forms": {}, "levels": {"9": "Arcane Jolt: its hits can add 2d6 Force or heal 2d6.", "15": "Jolt 4d6; Deflect Attack deals 1d4 + INT Force."},
     "cmd": "Acts on your turn. Only Dodges unless you use a Bonus Action to command it (or give up one attack from level 5). Acts freely if you're Incapacitated."},
   res=[Rr("Steel Defender HP", "5+5*lvl"), Rr("Arcane Jolt", "int", lvl=9)]),
 S("Cartographer", "A navigator who maps the battlefield and opens shortcuts through space.", {3: ["Faerie Fire", "Guiding Bolt", "Healing Word"], 5: ["Locate Object", "Mind Spike"], 9: ["Call Lightning", "Clairvoyance"], 13: ["Banishment", "Locate Creature"], 17: ["Scrying", "Teleportation Circle"]}, {
   3: [(TOOLS, "Proficiency with Calligrapher's Supplies and Cartographer's Tools (or other Artisan's Tools). Scribing scrolls takes half the time."),
       ("Adventurer's Atlas", "After a Long Rest with Cartographer's Tools, give magic maps to 2 to 1 + INT creatures (you can be one). Holders add 1d4 to Initiative, always know where the other holders are, and can target each other with spells regardless of sight or cover (if in range)."),
       ("Mapping Magic", "Cast Faerie Fire without a slot INT-mod times per Long Rest. Portal Jump: spend half your Speed to teleport 10 ft, or next to a map holder within 30 ft.")],
   5: [("Guided Precision", "Once per turn, add INT mod to a damage roll of a Cartographer spell or of an attack against a creature lit by your Faerie Fire. Damage can't break your Concentration on Faerie Fire.")],
   9: [("Ingenious Movement", "When you use Flash of Genius, you or a willing creature within 30 ft can also teleport up to 30 ft.")],
   15: [("Superior Atlas", "A map holder about to drop to 0 HP can destroy its map to instead have HP = 2 × your Artificer level and teleport next to you or another holder. Once per Long Rest, cast Find the Path free while you hold a map.")]},
   res=[Rr("Illuminated Cartography (free Faerie Fire)", "int")]),
]
SJ = json.loads((ROOT / 'subclasses.json').read_text())
SJ['classes']['artificer'] = subs
(ROOT / 'subclasses.json').write_text(json.dumps(SJ, ensure_ascii=False, indent=1))

C = json.loads((ROOT / 'creation.json').read_text())
C['classes']['artificer'] = {"saves": ["con", "int"], "armor": "Light, Medium, Shields", "weapons": "Simple", "tools": "Thieves' Tools, Tinker's Tools, one Artisan's Tools",
  "skills": {"n": 2, "from": ["arcana", "history", "investigation", "medicine", "nature", "perception", "sleight"]},
  "equip": {"A": "Studded Leather Armor, Dagger, Thieves' Tools, Tinker's Tools, Dungeoneer's Pack, 16 GP", "B": "150 GP"}, "spell": "int"}
C['res']['artificer'] = [{"name": "Tinker's Magic", "f": "int", "reset": "long", "lvl": 1}, {"name": "Flash of Genius", "f": "int", "reset": "long", "lvl": 7}]
C['freeSpells']['artificer'] = {"1": ["Mending"]}
(ROOT / 'creation.json').write_text(json.dumps(C, ensure_ascii=False, separators=(',', ':')))

SPL = ["acid splash", "aid", "alarm", "alter self", "animate objects", "arcane eye", "arcane lock", "arcane vigor", "bigby's hand", "blink", "blur", "catnap", "circle of power", "continual flame", "create food and water", "creation", "cure wounds", "dancing lights", "darkvision", "detect magic", "disguise self", "dispel magic", "distorted distance", "dragon's breath", "dueling ground", "elemental weapon", "elementalism", "enhance ability", "enlarge/reduce", "expeditious retreat", "fabricate", "faerie fire", "false life", "feather fall", "fire bolt", "fly", "freedom of movement", "glyph of warding", "grease", "greater restoration", "guidance", "haste", "heat metal", "homunculus servant", "identify", "invisibility", "jump", "leomund's secret chest", "lesser restoration", "levitate", "light", "longstrider", "mage hand", "magic mouth", "magic weapon", "message", "mordenkainen's faithful hound", "mordenkainen's private sanctum", "otiluke's resilient sphere", "poison spray", "prestidigitation", "protection from energy", "protection from poison", "purify food and drink", "ray of frost", "resistance", "revivify", "rope trick", "sanctuary", "see invisibility", "shocking grasp", "spare the dying", "spider climb", "spirit lantern", "stone shape", "stoneskin", "summon construct", "thorn whip", "thunderclap", "true strike", "uncertain footing", "wall of stone", "water breathing", "water walk", "web", "mending"]
SP = json.loads((ROOT / 'spells-2024.json').read_text())
SP['classAdd'] = {"artificer": SPL}
if not any(x[0] == "Homunculus Servant" for x in SP['spells']):
    SP['spells'].append(["Homunculus Servant", 2, "Conjuration", ["artificer"], "1 hour", "10 feet", "V, S, M (a gem worth 100+ GP)", "Instantaneous", 0, 1,
      "Summon a tiny homunculus helper (Homunculus Servant stat block: AC 13, HP 5 + 5 per spell level, fly 30 ft, Evasion; Force Strike uses your spell attack, 1d6 + spell level Force, reach 5 ft or 30 ft). It acts right after you and obeys you; it can deliver your touch spells within 120 ft. A new casting replaces the old one.\n  Using a Higher-Level Spell Slot. The stat block uses the slot's level.\n(Summary in our words — see the book for the full text.)", "Eberron: Forge of the Artificer (2025)"])
(ROOT / 'spells-2024.json').write_text(json.dumps(SP, ensure_ascii=False, separators=(',', ':')))
print('artificer added')
