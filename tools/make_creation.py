"""Builds creation.json — data for the New Character wizard (2024 rules):
classes (saves, proficiencies, skill choices, starting equipment, level-1 choices, class resources),
backgrounds (ability options, origin feat, skills, tool, equipment) and species (traits, choices).
Facts are game data; trait/background descriptions are short summaries in our own words.
"""
import json, pathlib

SK = {"animal handling": "animal", "sleight of hand": "sleight"}
def sk(n): n = n.strip().lower(); return SK.get(n, n)

CLASSES = {
 "barbarian": dict(saves=["str", "con"], armor="Light, Medium, Shields", weapons="Simple, Martial", tools="", skills=[2, ["animal handling", "athletics", "intimidation", "nature", "perception", "survival"]],
   equip={"A": "Greataxe, 4 Handaxes, Explorer's Pack, 15 GP", "B": "75 GP"}, spell=None),
 "bard": dict(saves=["dex", "cha"], armor="Light", weapons="Simple", tools="Three Musical Instruments", skills=[3, "any"],
   equip={"A": "Leather Armor, 2 Daggers, a Musical Instrument, Entertainer's Pack, 19 GP", "B": "90 GP"}, spell="cha"),
 "cleric": dict(saves=["wis", "cha"], armor="Light, Medium, Shields", weapons="Simple", tools="", skills=[2, ["history", "insight", "medicine", "persuasion", "religion"]],
   equip={"A": "Chain Shirt, Shield, Mace, Holy Symbol, Priest's Pack, 7 GP", "B": "110 GP"}, spell="wis"),
 "druid": dict(saves=["int", "wis"], armor="Light, Shields", weapons="Simple", tools="Herbalism Kit", skills=[2, ["arcana", "animal handling", "insight", "medicine", "nature", "perception", "religion", "survival"]],
   equip={"A": "Leather Armor, Shield, Sickle, Druidic Focus, Explorer's Pack, Herbalism Kit, 9 GP", "B": "50 GP"}, spell="wis"),
 "fighter": dict(saves=["str", "con"], armor="Light, Medium, Heavy, Shields", weapons="Simple, Martial", tools="", skills=[2, ["acrobatics", "animal handling", "athletics", "history", "insight", "intimidation", "persuasion", "perception", "survival"]],
   equip={"A": "Chain Mail, Greatsword, Flail, 8 Javelins, Dungeoneer's Pack, 4 GP", "B": "Studded Leather Armor, Scimitar, Shortsword, Longbow, 20 Arrows, Quiver, Dungeoneer's Pack, 11 GP", "C": "155 GP"}, spell=None),
 "monk": dict(saves=["str", "dex"], armor="", weapons="Simple, Martial weapons with the Light property", tools="One Artisan's Tools or Musical Instrument", skills=[2, ["acrobatics", "athletics", "history", "insight", "religion", "stealth"]],
   equip={"A": "Spear, 5 Daggers, Artisan's Tools or Musical Instrument, Explorer's Pack, 11 GP", "B": "50 GP"}, spell=None),
 "paladin": dict(saves=["wis", "cha"], armor="Light, Medium, Heavy, Shields", weapons="Simple, Martial", tools="", skills=[2, ["athletics", "insight", "intimidation", "medicine", "persuasion", "religion"]],
   equip={"A": "Chain Mail, Shield, Longsword, 6 Javelins, Holy Symbol, Priest's Pack, 9 GP", "B": "150 GP"}, spell="cha"),
 "ranger": dict(saves=["str", "dex"], armor="Light, Medium, Shields", weapons="Simple, Martial", tools="", skills=[3, ["animal handling", "athletics", "insight", "investigation", "nature", "perception", "stealth", "survival"]],
   equip={"A": "Studded Leather Armor, Scimitar, Shortsword, Longbow, 20 Arrows, Quiver, Druidic Focus (sprig of mistletoe), Explorer's Pack, 7 GP", "B": "150 GP"}, spell="wis"),
 "rogue": dict(saves=["dex", "int"], armor="Light", weapons="Simple, Martial weapons with the Finesse or Light property", tools="Thieves' Tools", skills=[4, ["acrobatics", "athletics", "deception", "insight", "intimidation", "investigation", "perception", "persuasion", "sleight of hand", "stealth"]],
   equip={"A": "Leather Armor, 2 Daggers, Shortsword, Shortbow, 20 Arrows, Quiver, Thieves' Tools, Burglar's Pack, 8 GP", "B": "100 GP"}, spell=None),
 "sorcerer": dict(saves=["con", "cha"], armor="", weapons="Simple", tools="", skills=[2, ["arcana", "deception", "insight", "intimidation", "persuasion", "religion"]],
   equip={"A": "Spear, 2 Daggers, Arcane Focus (crystal), Dungeoneer's Pack, 28 GP", "B": "50 GP"}, spell="cha"),
 "warlock": dict(saves=["wis", "cha"], armor="Light", weapons="Simple", tools="", skills=[2, ["arcana", "deception", "history", "intimidation", "investigation", "nature", "religion"]],
   equip={"A": "Leather Armor, Sickle, 2 Daggers, Arcane Focus (orb), Book (occult lore), Scholar's Pack, 15 GP", "B": "100 GP"}, spell="cha"),
 "wizard": dict(saves=["int", "wis"], armor="", weapons="Simple", tools="", skills=[2, ["arcana", "history", "insight", "investigation", "medicine", "nature", "religion"]],
   equip={"A": "2 Daggers, Quarterstaff, Robe, Spellbook, Scholar's Pack, 5 GP", "B": "55 GP"}, spell="int"),
}
for k, v in CLASSES.items():
    n, frm = v['skills']; v['skills'] = {"n": n, "from": "any" if frm == "any" else [sk(x) for x in frm]}

# class level-1 choices that the level-up wizard doesn't already cover
ORDERS = {
 "cleric": {"id": "divine_order", "label": "Divine Order", "opts": [
    {"name": "Protector", "text": "Proficiency with Martial weapons and training with Heavy armor.", "prof": {"armor": "Heavy", "weapons": "Martial"}},
    {"name": "Thaumaturge", "text": "One extra Cleric cantrip, and add your WIS modifier (min +1) to INT (Arcana or Religion) checks.", "cant": 1}]},
 "druid": {"id": "primal_order", "label": "Primal Order", "opts": [
    {"name": "Magician", "text": "One extra Druid cantrip, and add your WIS modifier (min +1) to INT (Arcana or Nature) checks.", "cant": 1},
    {"name": "Warden", "text": "Proficiency with Martial weapons and training with Medium armor.", "prof": {"armor": "Medium", "weapons": "Martial"}}]},
}
# class resources: f = formula (resEval) or "@column" from the class table; lvl = class level it appears
RES = {
 "barbarian": [{"name": "Rage", "f": "@rage_count", "reset": "long", "lvl": 1, "note": "Regain one use on a Short Rest"}],
 "bard": [{"name": "Bardic Inspiration", "f": "cha", "reset": "long", "lvl": 1, "note": "From level 5: Short or Long Rest"}],
 "cleric": [{"name": "Channel Divinity", "f": "@channel_divinity_charges", "reset": "short", "lvl": 2, "note": "Regain one on a Short Rest, all on a Long Rest"}],
 "druid": [{"name": "Wild Shape", "f": "@wild_shape_uses", "reset": "short", "lvl": 2, "note": "Regain one on a Short Rest, all on a Long Rest"}],
 "fighter": [{"name": "Second Wind", "f": "@second_wind_uses", "reset": "short", "lvl": 1, "note": "Regain one on a Short Rest, all on a Long Rest"},
             {"name": "Action Surge", "f": "1+(lvl>=17)", "reset": "short", "lvl": 2},
             {"name": "Indomitable", "f": "1+(lvl>=13)+(lvl>=17)", "reset": "long", "lvl": 9}],
 "monk": [{"name": "Focus Points", "f": "@focus_points", "reset": "short", "lvl": 2}],
 "paladin": [{"name": "Lay on Hands (HP pool)", "f": "5*lvl", "reset": "long", "lvl": 1},
             {"name": "Channel Divinity", "f": "@channel_divinity_charges", "reset": "short", "lvl": 3, "note": "Regain one on a Short Rest, all on a Long Rest"}],
 "ranger": [{"name": "Favored Enemy (free Hunter's Mark)", "f": "@favored_enemies", "reset": "long", "lvl": 1}],
 "sorcerer": [{"name": "Innate Sorcery", "f": "2", "reset": "long", "lvl": 1}],
 "warlock": [{"name": "Magical Cunning", "f": "1", "reset": "long", "lvl": 2}],
 "wizard": [{"name": "Arcane Recovery", "f": "1", "reset": "long", "lvl": 1}],
}
FREE_SPELLS = {"ranger": {"1": ["Hunter's Mark"]}}

BG = [  # name, source, abilities, origin feat, skills, tool, equipment A
 ("Acolyte", "PHB", "int wis cha", "Magic Initiate (Cleric)", "insight religion", "Calligrapher's Supplies", "Book (prayers), Calligrapher's Supplies, Holy Symbol, 10 Parchment, Robe, 8 GP"),
 ("Artisan", "PHB", "str dex int", "Crafter", "investigation persuasion", "One Artisan's Tools", "Artisan's Tools, 2 Pouches, Traveler's Clothes, 32 GP"),
 ("Charlatan", "PHB", "dex con cha", "Skilled", "deception sleight", "Forgery Kit", "Forgery Kit, Costume, Fine Clothes, 15 GP"),
 ("Criminal", "PHB", "dex con int", "Alert", "sleight stealth", "Thieves' Tools", "2 Daggers, Thieves' Tools, Crowbar, 2 Pouches, Traveler's Clothes, 16 GP"),
 ("Entertainer", "PHB", "str dex cha", "Musician", "acrobatics performance", "One Musical Instrument", "Musical Instrument, 2 Costumes, Mirror, Perfume, Traveler's Clothes, 11 GP"),
 ("Farmer", "PHB", "str con wis", "Tough", "animal nature", "Carpenter's Tools", "Sickle, Carpenter's Tools, Healer's Kit, Iron Pot, Shovel, Traveler's Clothes, 30 GP"),
 ("Guard", "PHB", "str int wis", "Alert", "athletics perception", "One Gaming Set", "Spear, Light Crossbow, 20 Bolts, Gaming Set, Hooded Lantern, Manacles, Quiver, Traveler's Clothes, 12 GP"),
 ("Guide", "PHB", "dex con wis", "Magic Initiate (Druid)", "stealth survival", "Cartographer's Tools", "Shortbow, 20 Arrows, Cartographer's Tools, Bedroll, Quiver, Tent, Traveler's Clothes, 3 GP"),
 ("Hermit", "PHB", "con wis cha", "Healer", "medicine religion", "Herbalism Kit", "Quarterstaff, Herbalism Kit, Bedroll, Book (philosophy), Lamp, 3 Oil, Traveler's Clothes, 16 GP"),
 ("Merchant", "PHB", "con int cha", "Lucky", "animal persuasion", "Navigator's Tools", "Navigator's Tools, 2 Pouches, Traveler's Clothes, 22 GP"),
 ("Noble", "PHB", "str int cha", "Skilled", "history persuasion", "One Gaming Set", "Gaming Set, Fine Clothes, Perfume, 29 GP"),
 ("Sage", "PHB", "con int wis", "Magic Initiate (Wizard)", "arcana history", "Calligrapher's Supplies", "Quarterstaff, Calligrapher's Supplies, Book (history), 8 Parchment, Robe, 8 GP"),
 ("Sailor", "PHB", "str dex wis", "Tavern Brawler", "acrobatics perception", "Navigator's Tools", "Dagger, Navigator's Tools, Rope, Traveler's Clothes, 20 GP"),
 ("Scribe", "PHB", "dex int wis", "Skilled", "investigation perception", "Calligrapher's Supplies", "Calligrapher's Supplies, Fine Clothes, Lamp, 3 Oil, 12 Parchment, 23 GP"),
 ("Soldier", "PHB", "str dex con", "Savage Attacker", "athletics intimidation", "One Gaming Set", "Spear, Shortbow, 20 Arrows, Gaming Set, Healer's Kit, Quiver, Traveler's Clothes, 14 GP"),
 ("Wayfarer", "PHB", "dex wis cha", "Lucky", "insight stealth", "Thieves' Tools", "2 Daggers, Thieves' Tools, Gaming Set, Bedroll, 2 Pouches, Traveler's Clothes, 16 GP"),
 # Arcana Unleashed
 ("Agent of the Ninth Quill", "AU", "dex int cha", "Arcane Infiltrator", "arcana sleight", "Thieves' Tools", "Dagger, Light Hammer, Thieves' Tools, Iron Spikes, Rope, Traveler's Clothes, 17 GP"),
 ("Bejeweled Conclave Spy", "AU", "dex wis cha", "Arcane Eloquence", "deception perception", "Disguise Kit", "Disguise Kit, Fine Clothes, Perfume, 5 GP"),
 ("Cosmic Dawn Experiment", "AU", "str dex con", "Transmuted Anatomy", "athletics survival", "One Artisan's Tools", "Artisan's Tools, Backpack, Robe, Traveler's Clothes, 30 GP"),
 ("Covenant of the Grave Recruit", "AU", "str int wis", "Arcane Undertaker", "history medicine", "Herbalism Kit", "Dagger, Herbalism Kit, Book, Shovel, 16 GP"),
 ("Crucible Storm Chaser", "AU", "str con int", "Arcane Overload", "athletics nature", "Glassblower's Tools", "Glassblower's Tools, Backpack, Rope, Traveler's Clothes, 15 GP"),
 ("Familiar Trainer", "AU", "con int wis", "Familiar Friend", "animal arcana", "One Gaming Set", "Quarterstaff, Gaming Set, Bedroll, Bell, String, Tinderbox, Traveler's Clothes, Waterskin, 44 GP"),
 ("Horizon Weaver Initiate", "AU", "dex con wis", "Portal Jumper", "acrobatics survival", "Weaver's Tools", "Shortbow, 20 Arrows, Weaver's Tools, Map, Quiver, Rope, Traveler's Clothes, 18 GP"),
 ("Phantasmic Circus Trouper", "AU", "dex con cha", "Arcane Artist", "deception performance", "Disguise Kit", "Disguise Kit, Gaming Set, Costume, Mirror, Traveler's Clothes, 12 GP"),
 ("Seer Apprentice", "AU", "int wis cha", "Arcane Omens", "history insight", "Navigator's Tools", "Navigator's Tools, 8 Candles, Ink, Ink Pen, 9 Parchment, Pouch, Tinderbox, Traveler's Clothes, 11 GP"),
 ("Ward of the Sheltering Hands", "AU", "con wis cha", "Arcane Safeguard", "insight medicine", "Cook's Utensils", "Cook's Utensils, Blanket, Healer's Kit, Lamp, 3 Oil, Tinderbox, Traveler's Clothes, Waterskin, 40 GP"),
 # Heroes of Faerûn
 ("Chondathan Freebooter", "FR", "str dex wis", "Skilled", "athletics sleight", "Weaver's Tools", "Dagger, Weaver's Tools, Backpack, Ball Bearings, Basket, Bedroll, Bucket, 3 Rations, Rope, Signal Whistle, Traveler's Clothes, 38 GP"),
 ("Dead Magic Dweller", "FR", "str con wis", "Healer", "medicine survival", "Leatherworker's Tools", "Greatclub, Leatherworker's Tools, Bedroll, Blanket, Healer's Kit, Pole, 3 Rations, Tent, Tinderbox, 5 Torches, Traveler's Clothes, Waterskin, 32 GP"),
 ("Dragon Cultist", "FR", "dex con int", "Cult of the Dragon Initiate", "deception stealth", "Calligrapher's Supplies", "Calligrapher's Supplies, Dagger, Glass Bottle, Lamp, Manacles, Oil, 2 Pouches, Robe, Rope, 30 GP"),
 ("Emerald Enclave Caretaker", "FR", "con int wis", "Emerald Enclave Fledgling", "nature survival", "Herbalism Kit", "Shortbow, 20 Arrows, Herbalism Kit, Bedroll, Blanket, Pouch, Tent, Traveler's Clothes, 13 GP"),
 ("Flaming Fist Mercenary", "FR", "str con cha", "Tough", "intimidation perception", "Smith's Tools", "Mace, Smith's Tools, Fine Clothes, Manacles, Portable Ram, 4 GP"),
 ("Genie Touched", "FR", "dex wis cha", "", "perception persuasion", "Glassblower's Tools", "Light Hammer, Glassblower's Tools, Fine Clothes, Lamp, Oil, Waterskin, 2 GP"),
 ("Harper", "FR", "dex int cha", "Harper Agent", "performance sleight", "Disguise Kit", "Disguise Kit, Bedroll, Costume, Grappling Hook, Rope, Traveler's Clothes, 14 GP"),
 ("Ice Fisher", "FR", "str dex con", "Alert", "animal athletics", "Woodcarver's Tools", "Woodcarver's Tools, Basket, Block and Tackle, Chain, Hunting Trap, Net, Pole, 3 Rations, Traveler's Clothes, 32 GP"),
 ("Knight of the Gauntlet", "FR", "str int wis", "Tyro of the Gauntlet", "athletics medicine", "Smith's Tools", "Spear, Smith's Tools, Bullseye Lantern, Holy Symbol, Manacles, Oil, Tinderbox, Traveler's Clothes, 9 GP"),
 ("Lords' Alliance Vassal", "FR", "str int cha", "Lords' Alliance Agent", "insight persuasion", "Calligrapher's Supplies", "2 Javelins, Calligrapher's Supplies, Fine Clothes, Ink, 5 Ink Pens, Parchment, 13 GP"),
 ("Moonwell Pilgrim", "FR", "con wis cha", "Magic Initiate (Druid)", "nature performance", "Painter's Supplies", "Quarterstaff, Painter's Supplies, Bedroll, Bell, Pouch, Robe, String, Traveler's Clothes, Waterskin, 38 GP"),
 ("Mulhorandi Tomb Raider", "FR", "dex con int", "Lucky", "investigation religion", "Mason's Tools", "Dagger, Light Hammer, Mason's Tools, Backpack, Bedroll, Crowbar, Ladder, Pole, 2 Pouches, Rope, String, Tinderbox, 5 Torches, Traveler's Clothes, Waterskin"),
 ("Mythalkeeper", "FR", "int wis cha", "Crafter", "arcana history", "Jeweler's Tools", "Quarterstaff, Jeweler's Tools, Perfume, Pouch, Robe, Shovel, String, Waterskin, 16 GP"),
 ("Purple Dragon Squire", "FR", "str wis cha", "Purple Dragon Rook", "animal insight", "Navigator's Tools", "Spear, Navigator's Tools, Fine Clothes, 9 GP"),
 ("Rashemi Wanderer", "FR", "str con cha", "Tough", "intimidation perception", "Cartographer's Tools", "Cartographer's Tools, Backpack, Bedroll, Hooded Lantern, Oil, Rope, Tinderbox, Traveler's Clothes, Waterskin, 23 GP"),
 ("Shadowmasters Exile", "FR", "dex int cha", "Savage Attacker", "acrobatics stealth", "Thieves' Tools", "2 Daggers, Thieves' Tools, Caltrops, Costume, Grappling Hook, Iron Spikes, Mirror, 2 Pouches, Rope, Traveler's Clothes, 3 GP"),
 ("Spellfire Initiate", "FR", "con int cha", "Spellfire Spark", "arcana perception", "One Gaming Set", "Gaming Set, Arcane Focus, 2 Pouches, Traveler's Clothes, 36 GP"),
 ("Zhentarim Mercenary", "FR", "str dex cha", "Zhentarim Ruffian", "intimidation perception", "Forgery Kit", "Club, Dagger, Forgery Kit, Fine Clothes, Hooded Lantern, Oil, 2 Pouches, String, Tinderbox, 11 GP"),
 # Ravenloft
 ("Haunted One", "RHW", "con wis cha", "Survivor", "arcana survival", "One Gaming Set", "Gaming Set, Crowbar, Holy Water, Mirror, Oil, Signal Whistle, Tinderbox, Traveler's Clothes, 5 Torches, Waterskin, 14 GP"),
 ("Investigator", "RHW", "int wis cha", "Sharp Eye", "insight investigation", "Disguise Kit", "Disguise Kit, Manacles, Shovel, Traveler's Clothes, 3 Vials, 16 GP"),
 ("Mist Wanderer", "RHW", "dex con wis", "a Dark Gift", "survival stealth", "One Artisan's Tools", "Artisan's Tools, Lamp, Oil, Pouch, Rope, Tinderbox, Traveler's Clothes, 30 GP"),
 ("Spirit Medium", "RHW", "con int wis", "a Dark Gift", "insight religion", "One Gaming Set", "Dagger, Gaming Set, Basket, Bell, 8 Candles, Ink, Ink Pen, Paper, Tinderbox, Traveler's Clothes, 32 GP"),
 # Eberron (non-dragonmark ones)
 ("Archaeologist", "EFA", "dex int wis", "Skilled", "history survival", "Cartographer's Tools", "Cartographer's Tools, Bullseye Lantern, Map, Map or Scroll Case, Shovel, Tent, Traveler's Clothes, 17 GP"),
 ("House Agent", "EFA", "str int cha", "Lucky", "investigation persuasion", "One Artisan's Tools", "Artisan's Tools, Fine Clothes, 20 GP"),
 ("Inquisitive", "EFA", "con int cha", "Alert", "insight investigation", "Thieves' Tools", "Thieves' Tools, Bullseye Lantern, Crowbar, 10 Oil, Traveler's Clothes, 10 GP"),
]
SRCN = {"PHB": "Player's Handbook (2024)", "AU": "Arcana Unleashed", "FR": "Heroes of Faerûn", "RHW": "Ravenloft", "EFA": "Eberron: Forge of the Artificer"}
backgrounds = [{"name": n, "src": SRCN[s], "ab": a.split(), "feat": f, "skills": k.split(), "tool": t, "equip": {"A": e, "B": "50 GP"}} for n, s, a, f, k, t, e in BG]

S = "summary in our words"
species = [
 {"name": "Aasimar", "size": ["Medium", "Small"], "speed": 30, "dv": 60, "traits": [
   ("Celestial Resistance", "Resistance to Necrotic and Radiant damage."),
   ("Healing Hands", "Magic action: touch a creature, it regains HP = PB d4s. Once per Long Rest."),
   ("Light Bearer", "You know the Light cantrip (CHA)."),
   ("Celestial Revelation", "From character level 3, Bonus Action once per Long Rest: transform for 1 minute. Once per turn add PB damage (Necrotic or Radiant) to one target. Choose each time: Heavenly Wings (Fly = Speed), Inner Radiance (shed light; creatures within 10 ft take PB Radiant at the end of your turns) or Necrotic Shroud (enemies within 10 ft make a CHA save or are Frightened until your next turn).")],
  "spells": {"1": ["Light"]}, "res": [{"name": "Healing Hands", "f": "1", "reset": "long"}, {"name": "Celestial Revelation", "f": "1", "reset": "long", "lvl": 3}]},
 {"name": "Dragonborn", "size": ["Medium"], "speed": 30, "dv": 60, "traits": [
   ("Breath Weapon", "Replace one attack with a 15-ft cone or 30-ft line: DEX save (DC 8 + CON + PB), 1d10 of your ancestry's type (2d10 at level 5, 3d10 at 11, 4d10 at 17), half on success. PB uses per Long Rest."),
   ("Damage Resistance", "Resistance to your ancestry's damage type."),
   ("Draconic Flight", "From character level 5, Bonus Action once per Long Rest: spectral wings, Fly Speed = Speed for 10 minutes.")],
  "choice": {"label": "Draconic Ancestry", "opts": [{"name": f"{d} ({t})", "text": f"{t} breath and Resistance to {t}."} for d, t in [("Black", "Acid"), ("Blue", "Lightning"), ("Brass", "Fire"), ("Bronze", "Lightning"), ("Copper", "Acid"), ("Gold", "Fire"), ("Green", "Poison"), ("Red", "Fire"), ("Silver", "Cold"), ("White", "Cold")]]},
  "res": [{"name": "Breath Weapon", "f": "pb", "reset": "long"}, {"name": "Draconic Flight", "f": "1", "reset": "long", "lvl": 5}]},
 {"name": "Dwarf", "size": ["Medium"], "speed": 30, "dv": 120, "hpPerLevel": 1, "traits": [
   ("Dwarven Resilience", "Resistance to Poison; Advantage on saves against Poisoned."),
   ("Dwarven Toughness", "+1 HP per level (already added)."),
   ("Stonecunning", "Bonus Action while touching stone: Tremorsense 60 ft for 10 minutes. PB uses per Long Rest.")],
  "res": [{"name": "Stonecunning", "f": "pb", "reset": "long"}]},
 {"name": "Elf", "size": ["Medium"], "speed": 30, "dv": 60, "traits": [
   ("Fey Ancestry", "Advantage on saves against Charmed."),
   ("Keen Senses", "Proficiency in Insight, Perception or Survival (pick it in the skills step)."),
   ("Trance", "You don't sleep and can't be magically put to sleep; a Long Rest takes 4 hours of meditation.")],
  "extraSkill": ["insight", "perception", "survival"],
  "choice": {"label": "Elven Lineage", "opts": [
    {"name": "Drow", "text": "Darkvision 120 ft; Dancing Lights cantrip; Faerie Fire at level 3 and Darkness at level 5 (each once per Long Rest free).", "dv": 120, "spells": {"1": ["Dancing Lights"], "3": ["Faerie Fire"], "5": ["Darkness"]}},
    {"name": "High Elf", "text": "Prestidigitation cantrip (swap for another Wizard cantrip after a Long Rest); Detect Magic at level 3 and Misty Step at level 5 (once per Long Rest free).", "spells": {"1": ["Prestidigitation"], "3": ["Detect Magic"], "5": ["Misty Step"]}},
    {"name": "Wood Elf", "text": "Speed 35 ft; Druidcraft cantrip; Longstrider at level 3 and Pass without Trace at level 5 (once per Long Rest free).", "speed": 35, "spells": {"1": ["Druidcraft"], "3": ["Longstrider"], "5": ["Pass without Trace"]}}]}},
 {"name": "Gnome", "size": ["Small"], "speed": 30, "dv": 60, "traits": [("Gnomish Cunning", "Advantage on INT, WIS and CHA saves.")],
  "choice": {"label": "Gnomish Lineage", "opts": [
    {"name": "Forest Gnome", "text": "Minor Illusion cantrip; Speak with Animals always prepared, PB times per Long Rest without a slot.", "spells": {"1": ["Minor Illusion", "Speak with Animals"]}},
    {"name": "Rock Gnome", "text": "Mending and Prestidigitation cantrips; spend 10 minutes to build up to three Tiny clockwork gadgets that each reproduce one Prestidigitation effect (last 8 hours).", "spells": {"1": ["Mending", "Prestidigitation"]}}]}},
 {"name": "Goliath", "size": ["Medium"], "speed": 35, "dv": 0, "traits": [
   ("Large Form", "From character level 5, Bonus Action once per Long Rest: become Large for 10 minutes (Advantage on STR checks, +10 ft Speed)."),
   ("Powerful Build", "Advantage on checks to end Grappled; count as one size larger for carrying.")],
  "choice": {"label": "Giant Ancestry (PB uses per Long Rest)", "opts": [
    {"name": "Cloud's Jaunt", "text": "Bonus Action: teleport 30 ft."}, {"name": "Fire's Burn", "text": "When you hit, +1d10 Fire."},
    {"name": "Frost's Chill", "text": "When you hit, +1d6 Cold and −10 ft Speed until your next turn."}, {"name": "Hill's Tumble", "text": "When you hit a Large-or-smaller creature, knock it Prone."},
    {"name": "Stone's Endurance", "text": "Reaction when damaged: reduce it by 1d12 + CON."}, {"name": "Storm's Thunder", "text": "Reaction when a creature within 60 ft damages you: 1d8 Thunder to it."}]},
  "res": [{"name": "Giant Ancestry", "f": "pb", "reset": "long"}, {"name": "Large Form", "f": "1", "reset": "long", "lvl": 5}]},
 {"name": "Halfling", "size": ["Small"], "speed": 30, "dv": 0, "traits": [
   ("Brave", "Advantage on saves against Frightened."), ("Halfling Nimbleness", "Move through the space of larger creatures."),
   ("Luck", "Reroll a natural 1 on a D20 Test (must use the new roll)."), ("Naturally Stealthy", "You can Hide behind a creature at least one size larger.")]},
 {"name": "Human", "size": ["Medium", "Small"], "speed": 30, "dv": 0, "traits": [
   ("Resourceful", "You gain Heroic Inspiration after each Long Rest."), ("Skillful", "Proficiency in one extra skill (pick it in the skills step)."),
   ("Versatile", "An extra Origin feat of your choice (Skilled is a good pick).")], "extraSkill": "any", "extraFeat": True},
 {"name": "Orc", "size": ["Medium"], "speed": 30, "dv": 120, "traits": [
   ("Adrenaline Rush", "Dash as a Bonus Action and gain PB Temporary HP. PB uses per Short/Long Rest."),
   ("Relentless Endurance", "When reduced to 0 HP (not killed outright), drop to 1 HP instead. Once per Long Rest.")],
  "res": [{"name": "Adrenaline Rush", "f": "pb", "reset": "short"}, {"name": "Relentless Endurance", "f": "1", "reset": "long"}]},
 {"name": "Tiefling", "size": ["Medium", "Small"], "speed": 30, "dv": 60, "traits": [("Otherworldly Presence", "You know the Thaumaturgy cantrip.")],
  "choice": {"label": "Fiendish Legacy", "opts": [
    {"name": "Abyssal", "text": "Resistance to Poison; Poison Spray cantrip; Ray of Sickness at level 3, Hold Person at level 5 (once per Long Rest free).", "spells": {"1": ["Thaumaturgy", "Poison Spray"], "3": ["Ray of Sickness"], "5": ["Hold Person"]}},
    {"name": "Chthonic", "text": "Resistance to Necrotic; Chill Touch cantrip; False Life at level 3, Ray of Enfeeblement at level 5.", "spells": {"1": ["Thaumaturgy", "Chill Touch"], "3": ["False Life"], "5": ["Ray of Enfeeblement"]}},
    {"name": "Infernal", "text": "Resistance to Fire; Fire Bolt cantrip; Hellish Rebuke at level 3, Darkness at level 5.", "spells": {"1": ["Thaumaturgy", "Fire Bolt"], "3": ["Hellish Rebuke"], "5": ["Darkness"]}}]}},
]
for s_ in species:
    s_['traits'] = [{"name": n, "text": t} for n, t in s_['traits']]
    s_['src'] = "Player's Handbook (2024) · " + S

WEAPONS = [["Battleaxe", "m", "1d8", "Slashing", "V", "", "1d10", "Topple", "M"], ["Blowgun", "m", "1", "Piercing", "A LD", "25/100", "", "Vex", "R"], ["Club", "s", "1d4", "Bludgeoning", "L", "", "", "Slow", "M"], ["Dagger", "s", "1d4", "Piercing", "F L T", "20/60", "", "Nick", "M"], ["Dart", "s", "1d4", "Piercing", "F T", "20/60", "", "Vex", "R"], ["Flail", "m", "1d8", "Bludgeoning", "", "", "", "Sap", "M"], ["Glaive", "m", "1d10", "Slashing", "H R 2H", "", "", "Graze", "M"], ["Greataxe", "m", "1d12", "Slashing", "H 2H", "", "", "Cleave", "M"], ["Greatclub", "s", "1d8", "Bludgeoning", "2H", "", "", "Push", "M"], ["Greatsword", "m", "2d6", "Slashing", "H 2H", "", "", "Graze", "M"], ["Halberd", "m", "1d10", "Slashing", "H R 2H", "", "", "Cleave", "M"], ["Hand Crossbow", "m", "1d6", "Piercing", "A L LD", "30/120", "", "Vex", "R"], ["Handaxe", "s", "1d6", "Slashing", "L T", "20/60", "", "Vex", "M"], ["Heavy Crossbow", "m", "1d10", "Piercing", "A H LD 2H", "100/400", "", "Push", "R"], ["Javelin", "s", "1d6", "Piercing", "T", "30/120", "", "Slow", "M"], ["Lance", "m", "1d10", "Piercing", "H R 2H", "", "", "Topple", "M"], ["Light Crossbow", "s", "1d8", "Piercing", "A LD 2H", "80/320", "", "Slow", "R"], ["Light Hammer", "s", "1d4", "Bludgeoning", "L T", "20/60", "", "Nick", "M"], ["Longbow", "m", "1d8", "Piercing", "A H 2H", "150/600", "", "Slow", "R"], ["Longsword", "m", "1d8", "Slashing", "V", "", "1d10", "Sap", "M"], ["Mace", "s", "1d6", "Bludgeoning", "", "", "", "Sap", "M"], ["Maul", "m", "2d6", "Bludgeoning", "H 2H", "", "", "Topple", "M"], ["Morningstar", "m", "1d8", "Piercing", "", "", "", "Sap", "M"], ["Musket", "m", "1d12", "Piercing", "A LD 2H", "40/120", "", "Slow", "R"], ["Pike", "m", "1d10", "Piercing", "H R 2H", "", "", "Push", "M"], ["Pistol", "m", "1d10", "Piercing", "A LD", "30/90", "", "Vex", "R"], ["Quarterstaff", "s", "1d6", "Bludgeoning", "V", "", "1d8", "Topple", "M"], ["Rapier", "m", "1d8", "Piercing", "F", "", "", "Vex", "M"], ["Scimitar", "m", "1d6", "Slashing", "F L", "", "", "Nick", "M"], ["Shortbow", "s", "1d6", "Piercing", "A 2H", "80/320", "", "Vex", "R"], ["Shortsword", "m", "1d6", "Piercing", "F L", "", "", "Vex", "M"], ["Sickle", "s", "1d4", "Slashing", "L", "", "", "Nick", "M"], ["Sling", "s", "1d4", "Bludgeoning", "A", "30/120", "", "Slow", "R"], ["Spear", "s", "1d6", "Piercing", "T V", "20/60", "1d8", "Sap", "M"], ["Trident", "m", "1d8", "Piercing", "T V", "20/60", "1d10", "Topple", "M"], ["War Pick", "m", "1d8", "Piercing", "V", "", "1d10", "Sap", "M"], ["Warhammer", "m", "1d8", "Bludgeoning", "V", "", "1d10", "Push", "M"], ["Whip", "m", "1d4", "Slashing", "F R", "", "", "Slow", "M"]]  # name, simple/martial, dice, type, properties, range, versatile, mastery, melee/ranged
out = {"weapons": WEAPONS, "classes": CLASSES, "orders": ORDERS, "res": RES, "freeSpells": FREE_SPELLS, "backgrounds": backgrounds, "species": species,
       "pointBuy": {"8": 0, "9": 1, "10": 2, "11": 3, "12": 4, "13": 5, "14": 7, "15": 9}, "standard": [15, 14, 13, 12, 10, 8]}
p = pathlib.Path(__file__).resolve().parent.parent / 'creation.json'
p.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
print(len(backgrounds), 'backgrounds,', len(species), 'species')
