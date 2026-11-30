"""Build feats-extra.json.
 - Player's Handbook (2024) feats that are NOT in the SRD: short summaries of the mechanics in our own words.
 - Tome of Heroes (Kobold Press) and Tal'Dorei (Green Ronin) feats: Open Game Content (OGL 1.0a) via Open5e.
Usage: python3 tools/make_feats.py /path/to/open5e-api
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PHB = "Player's Handbook (2024) · summary in our words"
ALL = ['str', 'dex', 'con', 'int', 'wis', 'cha']
MENT = ['int', 'wis', 'cha']

def F(name, cat, ab, pre, text, rep=False):
    lvl = {'origin': 1, 'general': 4, 'fighting style': 1, 'epic boon': 19}[cat]
    pre = {'general': 'Level 4+' + (', ' + pre if pre else ''), 'epic boon': 'Level 19+' + (', ' + pre if pre else ''),
           'fighting style': 'Fighting Style Feature', 'origin': pre}[cat]
    if ab:
        names = '/'.join(a.upper() for a in ab) if len(ab) < 6 else 'any ability'
        text = f"+1 to {names} (max {30 if cat == 'epic boon' else 20}).\n\n" + text
    return {'name': name, 'cat': cat, 'pre': pre, 'lvl': lvl, 'ab': ab, 'max': 30 if cat == 'epic boon' else 20,
            'rep': rep, 'text': text, 'src': PHB}

FEATS = [
 # ---- Origin ----
 F('Crafter', 'origin', [], '', "Tool Proficiency: three Artisan's Tools of your choice.\nDiscount: nonmagical items you buy cost you 20% less.\nFast Crafting: when you finish a Long Rest, you can craft one simple piece of gear (from the list in the book) using Artisan's Tools you're proficient with; it lasts until your next Long Rest."),
 F('Healer', 'origin', [], '', "Battle Medic: with a Healer's Kit, take the Utilize action and spend one use of the kit: a creature within 5 ft can spend one of its Hit Point Dice; you roll it and it regains that many HP + your PB.\nHealing Rerolls: when you roll dice to restore HP (spell or this feat), you can reroll any die that shows a 1 and must use the new roll."),
 F('Lucky', 'origin', [], '', "You have Luck Points equal to your PB, regained on a Long Rest.\n• Advantage: spend 1 to give yourself Advantage on a D20 Test.\n• Disadvantage: when a creature rolls a d20 to attack you, spend 1 to give it Disadvantage."),
 F('Musician', 'origin', [], '', "Proficiency with three Musical Instruments.\nEncouraging Song: when you finish a Short or Long Rest, play a song and give Heroic Inspiration to a number of allies equal to your PB who hear it."),
 F('Tavern Brawler', 'origin', [], '', "Enhanced Unarmed Strike: your Unarmed Strikes deal 1d4 + STR mod Bludgeoning.\nDamage Rerolls: when you roll Unarmed Strike damage, reroll 1s once.\nImprovised Weaponry: proficiency with improvised weapons.\nPush: once per turn, when you hit with an Unarmed Strike as part of the Attack action, you can also push the target 5 ft away."),
 F('Tough', 'origin', [], '', "Your HP maximum increases by 2 × your character level when you take this feat, and by 2 more every time you gain a level."),
 # ---- General ----
 F('Actor', 'general', ['cha'], 'CHA 13+', "Impersonation: while disguised as a real or fictional person, Advantage on CHA (Deception/Performance) checks to convince others you're that person.\nMimicry: you can mimic sounds and other people's speech; a listener needs a WIS (Insight) check vs DC 8 + CHA mod + PB to tell it's fake."),
 F('Athlete', 'general', ['str', 'dex'], 'STR or DEX 13+', "Climb Speed equal to your Speed. Standing up from Prone costs only 5 ft of movement. You can make a running jump after moving only 5 ft."),
 F('Charger', 'general', ['str', 'dex'], 'STR or DEX 13+', "Improved Dash: when you Dash, your Speed increases by 10 ft for that action.\nCharge Attack: if you move at least 10 ft in a straight line toward a target right before hitting it with a melee attack as part of the Attack action, choose: +1d8 damage, or push it up to 10 ft (Large or smaller). Once per turn."),
 F('Chef', 'general', ['con', 'wis'], '', "Proficiency with Cook's Utensils.\nReplenishing Meal: during a Short Rest you can cook for up to 4 + PB creatures; each regains an extra 1d8 HP when it spends Hit Point Dice in that rest.\nBolstering Treats: with an hour of work (or when you finish a Long Rest) make treats equal to your PB; a creature can eat one as a Bonus Action to gain Temporary HP equal to your PB. Treats go stale after 8 hours."),
 F('Crossbow Expert', 'general', ['dex'], 'DEX 13+', "Ignore the Loading property of crossbows. Being within 5 ft of an enemy doesn't give you Disadvantage on crossbow attacks. When you make the extra attack from two-weapon fighting with a Light crossbow, you add your ability modifier to its damage."),
 F('Crusher', 'general', ['str', 'con'], '', "Push: once per turn, when you hit with Bludgeoning damage, move the target 5 ft to a space within reach (if it's no more than one size larger than you).\nEnhanced Critical: when you score a Critical Hit with Bludgeoning damage, attack rolls against that creature have Advantage until the start of your next turn."),
 F('Defensive Duelist', 'general', ['dex'], 'DEX 13+', "While holding a Finesse weapon, when another creature hits you with a melee attack, you can use your Reaction to add your PB to your AC, possibly turning it into a miss. The bonus lasts until the start of your next turn."),
 F('Dual Wielder', 'general', ['str', 'dex'], 'STR or DEX 13+', "Enhanced Dual Wielding: when you take the Attack action and attack with a Light weapon, you can make the extra Bonus Action attack with a different melee weapon even if it isn't Light (but not Two-Handed).\nQuick Draw: draw or stow two one-handed weapons at once."),
 F('Durable', 'general', ['con'], '', "Defy Death: Advantage on Death Saving Throws.\nSpeedy Recovery: as a Bonus Action, spend one Hit Point Die, roll it and regain that many HP."),
 F('Elemental Adept', 'general', MENT, 'Spellcasting or Pact Magic', "Choose Acid, Cold, Fire, Lightning or Thunder. Your spells ignore Resistance to that damage type, and when you roll damage of that type for a spell, treat any 1 on a die as a 2. You can take this feat more than once with a different type.", rep=True),
 F('Fey Touched', 'general', MENT, '', "You always have Misty Step and one level 1 Divination or Enchantment spell of your choice prepared. You can cast each once per Long Rest without a slot, and also with slots. The ability you raise with this feat is your spellcasting ability for them."),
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
 F('Poisoner', 'general', ['dex', 'int'], '', "Potent Poison: your poison damage ignores Resistance to Poison.\nBrew Poison: proficiency with the Poisoner's Kit; with 1 hour of work and 50 GP of materials, make doses equal to your PB. As a Bonus Action, coat a weapon or ammunition; a creature hit by it makes a CON save (DC 8 + mod + PB) or takes 2d8 Poison damage and is Poisoned until the end of your next turn."),
 F('Polearm Master', 'general', ['str', 'dex'], 'STR or DEX 13+', "Pole Strike: right after you attack with a Quarterstaff, Spear, or a Heavy weapon with Reach, you can make a Bonus Action attack with the other end (1d4 Bludgeoning).\nReactive Strike: while holding such a weapon, you can make an Opportunity Attack when a creature enters your reach."),
 F('Resilient', 'general', ALL, '', "Choose the ability you raise: you gain saving throw proficiency in it.", rep=True),
 F('Ritual Caster', 'general', MENT, 'INT, WIS or CHA 13+', "Ritual Spells: choose level 1 spells with the Ritual tag, a number equal to your PB; they're always prepared and you can cast them as Rituals. You learn another one each time your PB increases.\nQuick Ritual: once per Long Rest, cast one of these rituals in its normal casting time without a slot."),
 F('Sentinel', 'general', ['str', 'dex'], 'STR or DEX 13+', "Guardian: right after a creature within 5 ft of you takes the Disengage action or hits a target other than you, you can make an Opportunity Attack against it.\nHalt: when you hit with an Opportunity Attack, the creature's Speed becomes 0 for the rest of the turn."),
 F('Shadow Touched', 'general', MENT, '', "You always have Invisibility and one level 1 Illusion or Necromancy spell of your choice prepared. You can cast each once per Long Rest without a slot, and also with slots. The ability you raise is your spellcasting ability for them."),
 F('Sharpshooter', 'general', ['dex'], 'DEX 13+', "Your ranged weapon attacks ignore Half and Three-Quarters Cover. Being within 5 ft of an enemy doesn't give you Disadvantage on ranged weapon attacks. Attacking at long range doesn't give you Disadvantage."),
 F('Shield Master', 'general', ['str'], 'Shield training', "Shield Bash: when you hit with a melee weapon as part of the Attack action, you can bash with your Shield: the target makes a STR save or is pushed 5 ft or knocked Prone (your choice). Once per turn.\nInterpose Shield: when you make a DEX save for half damage while holding a Shield, you take none on a success."),
 F('Skill Expert', 'general', ALL, '', "Proficiency in one skill of your choice, and Expertise in one skill you're proficient in."),
 F('Skulker', 'general', ['dex'], 'DEX 13+', "Blindsight 10 ft.\nFog of War: when you take the Hide action in combat, you have Advantage on the DEX (Stealth) check.\nSniper: if you're hidden and miss with an attack roll, the attack doesn't reveal where you are."),
 F('Slasher', 'general', ['str', 'dex'], '', "Hamstring: once per turn, when you hit with Slashing damage, reduce the target's Speed by 10 ft until the start of your next turn.\nEnhanced Critical: when you score a Critical Hit with Slashing damage, the target has Disadvantage on attack rolls until the start of your next turn."),
 F('Speedy', 'general', ['dex', 'con'], 'DEX or CON 13+', "Your Speed increases by 10 ft. When you Dash, Difficult Terrain doesn't cost you extra movement this turn. Opportunity Attacks against you have Disadvantage."),
 F('Spell Sniper', 'general', MENT, 'Spellcasting or Pact Magic', "Your spell attacks ignore Half and Three-Quarters Cover. Being within 5 ft of an enemy doesn't give you Disadvantage on spell attack rolls. Spells with an attack roll and a range of 10 ft or more get +60 ft range."),
 F('Telekinetic', 'general', MENT, '', "You know Mage Hand (no components needed, can be Invisible, +30 ft range).\nTelekinetic Shove: Bonus Action, a creature within 30 ft makes a STR save (DC 8 + mod + PB) or is moved 5 ft toward or away from you."),
 F('Telepathic', 'general', MENT, '', "You can speak telepathically to any creature you can see within 60 ft (it needs to know a language to understand).\nYou always have Detect Thoughts prepared and can cast it once per Long Rest without a slot or components (and with slots)."),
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
 F('Boon of Energy Resistance', 'epic boon', ALL, '', "Resistance to two of: Acid, Cold, Fire, Lightning, Necrotic, Poison, Psychic, Radiant, Thunder (change after a Long Rest). When you take damage of one of those types, you can use your Reaction to make a creature within 60 ft make a DEX save or take 2d12 + CON mod damage of that type."),
 F('Boon of Fortitude', 'epic boon', ALL, '', "Your HP maximum increases by 40. When you regain HP, you can add your CON mod to it (once per turn)."),
 F('Boon of Recovery', 'epic boon', ALL, '', "Last Stand: when you'd drop to 0 HP, you drop to 1 HP instead and regain HP equal to half your maximum. Once per Long Rest.\nRecover Vitality: you have a pool of ten d10s; as a Bonus Action spend some of them to regain HP. Refills on a Long Rest."),
 F('Boon of Skill', 'epic boon', ALL, '', "Proficiency in all skills, and Expertise in one skill of your choice."),
 F('Boon of Speed', 'epic boon', ALL, '', "Your Speed increases by 30 ft.\nEscape Artist: as a Bonus Action, take the Disengage action, which also ends the Grappled condition on you."),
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
