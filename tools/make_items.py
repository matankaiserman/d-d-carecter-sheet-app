"""Builds items.json: magic items whose effect is a number the sheet can apply automatically
(AC, saves, spell attack/DC, weapon bonus, ability score, speed, initiative). Names + mechanical numbers only;
descriptions are short summaries in our own words. 'base' = the item wraps a weapon/armor/shield you pick."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
I = []
def add(name, kind='other', magic=0, attune=False, bon=None, setAb='', setVal=0, rarity='', note='', base='', who=''):
    I.append({k: v for k, v in dict(name=name, kind=kind, magic=magic, attune=attune, bon=bon or {}, setAb=setAb, setVal=setVal,
                                      rarity=rarity, note=note, base=base, who=who).items() if v not in ('', 0, False, {}, None)})
R = {1: 'Uncommon', 2: 'Rare', 3: 'Very Rare'}
RA = {1: 'Rare', 2: 'Very Rare', 3: 'Legendary'}
for n in (1, 2, 3):
    add(f'Weapon +{n}', 'weapon', n, rarity=R[n], base='weapon', note=f'+{n} to attack and damage rolls.')
    add(f'Armor +{n}', 'armor', n, rarity=RA[n], base='armor', note=f'+{n} to AC while worn.')
    add(f'Shield +{n}', 'shield', n, rarity=R[n], base='shield', note=f'+{n} to AC (on top of the Shield’s +2).')
    add(f'Ammunition +{n}', 'other', rarity=R[n], note=f'+{n} to attack and damage with this ammunition (add it to the ranged attack by hand).')
    for nm, who in [('Rod of the Pact Keeper', 'Warlock'), ('Arcane Grimoire', 'Wizard'), ('Amulet of the Devout', 'Cleric or Paladin'),
                    ('All-Purpose Tool', 'Artificer'), ('Bloodwell Vial', 'Sorcerer'), ("Rhythm-Maker's Drum", 'Bard'), ('Moon Sickle', 'Druid or Ranger')]:
        add(f'{nm} +{n}', 'weapon' if nm == 'Moon Sickle' else 'other', n if nm == 'Moon Sickle' else 0, True, {'spell': n}, rarity=R[n], who=who,
            note=f'+{n} to your spell attack rolls and spell save DC. Has its own once-per-Long-Rest power (see the book).')
    add(f'Wand of the War Mage +{n}', 'other', 0, True, {'spellatk': n}, rarity=R[n], who='Spellcaster',
        note=f'+{n} to spell attack rolls (not the DC); your spell attacks ignore Half Cover.')
add('Ring of Protection', attune=True, bon={'ac': 1, 'save': 1}, rarity='Rare', note='+1 AC and +1 to all saving throws.')
add('Cloak of Protection', attune=True, bon={'ac': 1, 'save': 1}, rarity='Uncommon', note='+1 AC and +1 to all saving throws.')
add('Ioun Stone of Protection', attune=True, bon={'ac': 1}, rarity='Rare', note='+1 AC while it orbits your head.')
add('Stone of Good Luck (Luckstone)', attune=True, bon={'save': 1, 'check': 1}, rarity='Uncommon', note='+1 to ability checks and saving throws.')
add('Bracers of Defense', attune=True, bon={'ac': 2}, rarity='Rare', note='+2 AC — only while you wear no armor and use no Shield (un-equip it otherwise).')
add('Robe of the Archmagi', attune=True, bon={'spell': 2, 'save': 0}, rarity='Legendary', who='Sorcerer, Warlock or Wizard',
    note='+2 spell attack and save DC; without armor your base AC is 15 + DEX; Advantage on saves against spells.')
add('Staff of Power', 'weapon', 2, True, {'ac': 2, 'save': 2, 'spellatk': 2}, rarity='Very Rare', who='Sorcerer, Warlock or Wizard',
    note='Quarterstaff +2; +2 AC, saves and spell attack rolls; charges for spells.')
add('Staff of the Magi', 'weapon', 2, True, {'spellatk': 2}, rarity='Legendary', who='Sorcerer, Warlock or Wizard', note='Quarterstaff +2; +2 spell attack rolls; Advantage on saves vs spells.')
add('Sun Blade', 'weapon', 2, True, rarity='Rare', note='Longsword of radiance (Finesse): +2 attack/damage; extra 1d8 Radiant vs Undead.')
add('Holy Avenger', 'weapon', 3, True, rarity='Legendary', who='Paladin', note='Weapon +3; extra 2d10 Radiant vs Fiends and Undead; aura of save Advantage vs spells.')
add('Defender', 'weapon', 3, True, rarity='Legendary', note='Weapon +3; move part of the bonus to AC each turn (adjust by hand).')
add('Dragon Slayer', 'weapon', 1, rarity='Rare', base='weapon', note='Weapon +1; extra 3d6 vs Dragons.')
add('Giant Slayer', 'weapon', 1, rarity='Rare', base='weapon', note='Weapon +1; extra 2d6 vs Giants and can knock them Prone.')
add('Flame Tongue', 'weapon', 0, True, rarity='Rare', base='weapon', note='Bonus Action: flames — extra 2d6 Fire on hits (add by hand).')
add('Frost Brand', 'weapon', 0, True, rarity='Very Rare', base='weapon', note='Extra 1d6 Cold on hits; Resistance to Fire.')
add('Vicious Weapon', 'weapon', 0, rarity='Rare', base='weapon', note='Critical hits deal an extra 2d6 of the weapon’s type.')
add('Weapon of Warning', 'weapon', 0, True, rarity='Uncommon', base='weapon', note='You and allies within 30 ft have Advantage on Initiative and can’t be surprised.')
add('Javelin of Lightning', 'weapon', 0, rarity='Uncommon', note='Once per dawn: 120-ft line, 4d6 Lightning (DEX save) plus the throw.')
add('Elven Chain', 'armor', 1, rarity='Rare', note='Chain Shirt +1; you count as proficient with it.')
add('Dragon Scale Mail', 'armor', 1, True, rarity='Very Rare', note='Scale Mail +1; Resistance to one damage type; Advantage vs dragon Frightful Presence.')
add('Dwarven Plate', 'armor', 2, rarity='Very Rare', note='Plate Armor +2; reduce forced movement by up to 10 ft.')
add('Animated Shield', 'shield', 0, True, rarity='Very Rare', note='Bonus Action: it floats and protects you for 1 minute, hands free.')
add('Sentinel Shield', 'shield', 0, rarity='Uncommon', note='Advantage on Initiative and Wisdom (Perception) checks.')
add('Spellguard Shield', 'shield', 0, True, rarity='Very Rare', note='Advantage on saves vs spells; spell attacks against you have Disadvantage.')
for nm, ab, v, r in [('Amulet of Health', 'con', 19, 'Rare'), ('Gauntlets of Ogre Power', 'str', 19, 'Uncommon'), ('Headband of Intellect', 'int', 19, 'Uncommon'),
                     ('Belt of Hill Giant Strength', 'str', 21, 'Rare'), ('Belt of Frost Giant Strength', 'str', 23, 'Very Rare'), ('Belt of Stone Giant Strength', 'str', 23, 'Very Rare'),
                     ('Belt of Fire Giant Strength', 'str', 25, 'Very Rare'), ('Belt of Cloud Giant Strength', 'str', 27, 'Legendary'), ('Belt of Storm Giant Strength', 'str', 29, 'Legendary')]:
    add(nm, attune=True, setAb=ab, setVal=v, rarity=r, note=f'Your {ab.upper()} score becomes {v} (no effect if it is already higher).')
add('Boots of Speed', attune=True, rarity='Rare', note='Bonus Action: double your Speed for 10 minutes (once per Long Rest). Not added automatically.')
add('Boots of Striding and Springing', attune=True, rarity='Uncommon', note='Your Speed is at least 30 ft; jump three times farther.')
add('Winged Boots', attune=True, rarity='Uncommon', note='Fly Speed equal to your Speed, 4 hours per day.')
add('Cloak of Displacement', attune=True, rarity='Rare', note='Attack rolls against you have Disadvantage until you take damage (resets each turn).')
add('Cloak of Elvenkind', attune=True, rarity='Uncommon', note='Hood up: Advantage on Stealth; Perception checks to see you have Disadvantage.')
add('Bracers of Archery', attune=True, bon={}, rarity='Uncommon', note='+2 damage with Longbows and Shortbows (add to those attacks by hand).')
I.sort(key=lambda x: x['name'])
(ROOT / 'items.json').write_text(json.dumps(I, ensure_ascii=False, separators=(',', ':')))
print(len(I), 'items')
