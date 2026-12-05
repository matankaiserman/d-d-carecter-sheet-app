# Builds the PHB (2024) subclass entries in subclasses.json.
# Texts are SHORT SUMMARIES IN OUR OWN WORDS of the game mechanics (not the book's text).
# Check exact wording/edge cases in your Player's Handbook.
import json, pathlib

SRC = "Player's Handbook (2024) · summary in our words"

def S(name, desc, feat):
    return {"name": name, "src": SRC, "desc": desc, "feat": {str(k): [{"name": n, "text": t} for n, t in v] for k, v in feat.items()}}

PHB = {
"barbarian": [
 S("Path of the Wild Heart", "Your rage draws on the spirits of animals.", {
  3: [("Animal Speaker", "You can cast Beast Sense and Speak with Animals, but only as Rituals (WIS is your spellcasting ability for them)."),
      ("Rage of the Wilds", "Each time you Rage, pick one option for that Rage:\n• Bear: Resistance to every damage type except Force, Necrotic, Psychic and Radiant.\n• Eagle: when you enter the Rage you can also Disengage and Dash; on later turns of the Rage you can do both with a Bonus Action.\n• Wolf: your allies have Advantage on attack rolls against any enemy within 5 ft of you.")],
  6: [("Aspect of the Wilds", "Choose one (change it on a Long Rest):\n• Owl: Darkvision 60 ft (or +60 ft if you have it).\n• Panther: Climb Speed equal to your Speed.\n• Salmon: Swim Speed equal to your Speed.")],
  10: [("Nature Speaker", "You can cast Commune with Nature, but only as a Ritual.")],
  14: [("Power of the Wilds", "Each time you Rage, pick one option for that Rage:\n• Falcon: Fly Speed equal to your Speed while you wear no armor.\n• Lion: enemies within 5 ft of you have Disadvantage on attacks against anyone except you (or another Barbarian with this option).\n• Ram: when you hit a Large or smaller creature with a melee attack, you can knock it Prone.")]}),
 S("Path of the World Tree", "You tap the cosmic tree Yggdrasil that links the planes.", {
  3: [("Vitality of the Tree", "When you start a Rage you gain Temporary HP equal to your Barbarian level. At the start of each of your turns while raging, you can give another creature within 10 ft Temporary HP: roll d6s equal to your Rage Damage bonus. Those Temp HP disappear when the Rage ends.")],
  6: [("Branches of the Tree", "While raging, when a creature you can see starts its turn within 30 ft of you, you can use your Reaction: it makes a STR save (DC 8 + STR mod + PB). On a failure it is teleported to an unoccupied space within 5 ft of you (or the nearest one) and its Speed becomes 0 until the end of that turn.")],
  10: [("Battering Roots", "Your reach is 10 ft longer with Heavy or Versatile melee weapons. When you hit with such a weapon you can apply the Push or Topple mastery property in addition to the weapon's own mastery.")],
  14: [("Travel Along the Tree", "When you start a Rage, and as a Bonus Action while raging, you can teleport up to 60 ft to a space you can see. Once per Rage, the range becomes 150 ft and you can bring up to six willing creatures within 10 ft of you.")]}),
 S("Path of the Zealot", "Your rage is a holy fury granted by a god.", {
  3: [("Divine Fury", "On each of your turns while raging, the first creature you hit with a weapon or Unarmed Strike takes extra damage of 1d6 + half your Barbarian level, Necrotic or Radiant (your choice)."),
      ("Warrior of the Gods", "You have a pool of d12s (4 at level 3; 5 at 6, 6 at 12, 7 at 17). As a Bonus Action, spend any number of them and regain that many HP rolled. The pool refills on a Long Rest.")],
  6: [("Fanatical Focus", "Once per active Rage, if you fail a saving throw you can reroll it with a bonus equal to your Rage Damage bonus, and must use the new roll.")],
  10: [("Zealous Presence", "Bonus Action: up to ten other creatures of your choice within 60 ft gain Advantage on attack rolls and saving throws until the start of your next turn. Once per Long Rest, or spend a use of Rage to use it again.")],
  14: [("Rage of the Gods", "When you start a Rage you can take a divine form for 1 minute (or until you drop to 0 HP): Fly Speed equal to your Speed (can hover); Resistance to Necrotic, Psychic and Radiant; and when a creature within 30 ft would drop to 0 HP, you can use your Reaction and spend a use of Rage to set its HP to your Barbarian level instead. Once per Long Rest.")]}),
],
"bard": [
 S("College of Dance", "You fight and inspire through movement and rhythm.", {
  3: [("Dazzling Footwork", "While you wear no armor and hold no Shield:\n• Advantage on Performance checks that involve dancing.\n• Unarmored Defense: AC = 10 + DEX mod + CHA mod.\n• Agile Strikes: when you spend Bardic Inspiration as part of an action, Bonus Action or Reaction, you can also make one Unarmed Strike as part of it.\n• Bardic Damage: your Unarmed Strikes can use DEX, and deal Bludgeoning damage equal to a roll of your Bardic Inspiration die + DEX mod (no die is spent).")],
  6: [("Inspiring Movement", "When an enemy you can see ends its turn within 5 ft of you, you can use your Reaction and spend a Bardic Inspiration to move up to half your Speed; one ally within 30 ft can also use its Reaction to move up to half its Speed. Neither movement provokes Opportunity Attacks."),
      ("Tandem Footwork", "When you roll Initiative you can spend a Bardic Inspiration, roll the die, and add the result to your Initiative and to the Initiative of each ally within 30 ft who can see or hear you.")],
  14: [("Leading Evasion", "When you make a DEX save for half damage, you take none on a success and half on a failure. Creatures within 5 ft of you making the same save get this benefit too. Doesn't work while you're Incapacitated.")]}),
 S("College of Glamour", "Your magic carries the beguiling grace of the Feywild.", {
  3: [("Beguiling Magic", "Charm Person and Mirror Image are always prepared. Right after you cast an Enchantment or Illusion spell with a slot, you can make one creature within 60 ft make a WIS save; on a failure it is Charmed or Frightened by you (your choice) for 1 minute, repeating the save at the end of its turns. Once per Long Rest, or spend a Bardic Inspiration to use it again."),
      ("Mantle of Inspiration", "Bonus Action: spend a Bardic Inspiration and roll it. Up to a number of creatures equal to your CHA mod (min 1) within 60 ft each gain Temporary HP equal to twice the roll, and each can immediately use its Reaction to move up to its Speed without provoking Opportunity Attacks.")],
  6: [("Mantle of Majesty", "Command is always prepared. Bonus Action: cast Command without a slot and take on an unearthly appearance for 1 minute (Concentration); during it you can cast Command as a Bonus Action each turn without a slot. Creatures Charmed by you automatically fail the save against this Command. Once per Long Rest, or spend a level 3+ slot.")],
  14: [("Unbreakable Majesty", "Bonus Action: for 1 minute, the first time each turn a creature hits you with an attack, it must make a CHA save or the attack misses instead. Once per Short or Long Rest.")]}),
 S("College of Valor", "Daring skalds who inspire with deeds in battle.", {
  3: [("Combat Inspiration", "A creature holding one of your Bardic Inspiration dice can also use it to: add it to a weapon's damage roll it just made; or, as a Reaction when an attack roll hits it, add the die to its AC against that attack (possibly turning it into a miss)."),
      ("Martial Training", "Proficiency with Martial weapons, Medium armor and Shields. You can use a Simple or Martial weapon as a spellcasting focus for Bard spells.")],
  6: [("Extra Attack", "You attack twice when you take the Attack action. You can replace one of those attacks with casting one of your cantrips that has a casting time of an action.")],
  14: [("Battle Magic", "After you cast a spell with a casting time of an action, you can make one weapon attack as a Bonus Action.")]}),
],
"cleric": [
 S("Light Domain", "You wield the burning light of gods of sun and truth.", {
  3: [("Light Domain Spells", "Always prepared: Burning Hands, Faerie Fire, Scorching Ray, See Invisibility (lvl 3) · Daylight, Fireball (lvl 5) · Arcane Eye, Wall of Fire (lvl 7) · Flame Strike, Scrying (lvl 9)."),
      ("Radiance of the Dawn", "Channel Divinity, Magic action: magical Darkness within 30 ft is dispelled, and each creature of your choice within 30 ft makes a CON save, taking 2d10 + your Cleric level Radiant damage (half on success)."),
      ("Warding Flare", "Reaction: when a creature you can see within 30 ft makes an attack roll, give it Disadvantage on that roll. Uses = WIS mod (min 1), regained on a Long Rest.")],
  6: [("Improved Warding Flare", "Warding Flare uses now come back on a Short or Long Rest. When you use it, the target of the attack also gains Temporary HP = 2d6 + WIS mod.")],
  17: [("Corona of Light", "Magic action: for 1 minute you shed Bright Light 60 ft (Dim 30 ft more). Enemies in the Bright Light have Disadvantage on saves against Radiance of the Dawn and against spells that deal Fire or Radiant damage. Uses = WIS mod (min 1) per Long Rest.")]}),
 S("Trickery Domain", "You serve gods of mischief, deception and secrets.", {
  3: [("Trickery Domain Spells", "Always prepared: Charm Person, Disguise Self, Invisibility, Pass without Trace (lvl 3) · Hypnotic Pattern, Nondetection (lvl 5) · Confusion, Dimension Door (lvl 7) · Dominate Person, Modify Memory (lvl 9)."),
      ("Blessing of the Trickster", "Magic action: you or a willing creature within 30 ft gets Advantage on DEX (Stealth) checks until you finish a Long Rest or use this again."),
      ("Invoke Duplicity", "Channel Divinity, Bonus Action: create an illusory copy of yourself within 30 ft for 1 minute. You can cast spells as if you were in its space; when you and the copy are both within 5 ft of a creature, you have Advantage on attacks against it; Bonus Action to move it up to 30 ft (it must stay within 120 ft).")],
  6: [("Trickster's Transposition", "Whenever you create or move your duplicate with a Bonus Action, you can teleport, swapping places with it.")],
  17: [("Improved Duplicity", "Your allies also get the Advantage against creatures within 5 ft of the duplicate. When the duplicate ends, you or a creature of your choice within 5 ft of it regains HP equal to your Cleric level.")]}),
 S("War Domain", "You champion gods of battle and martial excellence.", {
  3: [("War Domain Spells", "Always prepared: Guiding Bolt, Magic Weapon, Shield of Faith, Spiritual Weapon (lvl 3) · Crusader's Mantle, Spirit Guardians (lvl 5) · Fire Shield, Freedom of Movement (lvl 7) · Hold Monster, Steel Wind Strike (lvl 9)."),
      ("Guided Strike", "Channel Divinity: when you or a creature within 30 ft misses with an attack roll, give it +10 to that roll, possibly making it hit (for another creature, this uses your Reaction)."),
      ("War Priest", "Bonus Action: make one attack with a weapon or an Unarmed Strike. Uses = WIS mod (min 1), regained on a Short or Long Rest.")],
  6: [("War God's Blessing", "Spend a Channel Divinity use to cast Shield of Faith or Spiritual Weapon without a slot. Cast this way, the spell needs no Concentration and lasts 1 minute.")],
  17: [("Avatar of Battle", "Resistance to Bludgeoning, Piercing and Slashing damage.")]}),
],
"druid": [
 S("Circle of the Moon", "You master Wild Shape, drawing on the moon's power.", {
  3: [("Circle Forms", "In Wild Shape you can take forms with Challenge Rating up to your Druid level ÷ 3 (round down). Your AC in beast form is at least 13 + WIS mod, and Wild Shape gives you Temporary HP equal to 3 × your Druid level."),
      ("Circle of the Moon Spells", "Always prepared: Cure Wounds, Moonbeam, Starry Wisp (lvl 3) · Conjure Animals (lvl 5) · Fount of Moonlight (lvl 7) · Mass Cure Wounds (lvl 9). You can cast these while in Wild Shape.")],
  6: [("Improved Circle Forms", "In Wild Shape: your attacks can deal Radiant damage instead of their normal type, and you add your WIS mod to CON saves.")],
  10: [("Moonlight Step", "Bonus Action: teleport up to 30 ft to a space you can see, and gain Advantage on the next attack you make before the end of this turn. Uses = WIS mod (min 1) per Long Rest, or spend a level 2+ slot.")],
  14: [("Lunar Form", "Once per turn, when you hit with an attack in Wild Shape, deal an extra 2d10 Radiant damage. When you use Moonlight Step you can also teleport one willing creature within 10 ft of you to a space within 10 ft of your destination.")]}),
 S("Circle of the Sea", "You channel the tides and storms of the ocean.", {
  3: [("Circle of the Sea Spells", "Always prepared: Fog Cloud, Gust of Wind, Ray of Frost, Shatter, Thunderwave (lvl 3) · Lightning Bolt, Water Breathing (lvl 5) · Control Water, Ice Storm (lvl 7) · Conjure Elemental, Hold Monster (lvl 9)."),
      ("Wrath of the Sea", "Bonus Action, spend a Wild Shape use: a 5-ft Emanation of ocean spray surrounds you for 10 minutes. When you create it, and as a Bonus Action on later turns, choose a creature in it: CON save or take Cold damage (d6s equal to your WIS mod, min 1) and, if Large or smaller, be pushed up to 15 ft away.")],
  6: [("Aquatic Affinity", "The Emanation becomes 10 ft. You gain a Swim Speed equal to your Speed.")],
  10: [("Stormborn", "While Wrath of the Sea is active: Fly Speed equal to your Speed, and Resistance to Cold, Lightning and Thunder damage.")],
  14: [("Oceanic Gift", "You can put the Wrath of the Sea Emanation on a willing creature within 60 ft instead of yourself (it gets Aquatic Affinity/Stormborn benefits; you still choose targets). Or spend two Wild Shape uses to have it on both of you.")]}),
 S("Circle of the Stars", "You read the constellations and take on a starry form.", {
  3: [("Star Map", "You have a star chart that works as a spellcasting focus. You know Guidance and always have Guiding Bolt prepared, and can cast Guiding Bolt without a slot a number of times equal to your WIS mod (min 1) per Long Rest."),
      ("Starry Form", "Bonus Action, spend a Wild Shape use: instead of a beast, take a luminous form for 10 minutes (Bright Light 10 ft). Choose a constellation:\n• Archer: when you activate it, and as a Bonus Action on later turns, make a ranged spell attack (60 ft) for 1d8 + WIS mod Radiant.\n• Chalice: when you cast a spell with a slot that restores HP, you or another creature within 30 ft regains 1d8 + WIS mod HP.\n• Dragon: on INT/WIS checks and CON saves to keep Concentration, treat a d20 roll of 9 or lower as 10.")],
  6: [("Cosmic Omen", "After a Long Rest, roll a die: even = Weal, odd = Woe. Reaction when a creature within 30 ft makes a D20 Test: Weal adds 1d6, Woe subtracts 1d6. Uses = WIS mod (min 1) per Long Rest.")],
  10: [("Twinkling Constellations", "Archer and Chalice use 2d8 instead of 1d8. Dragon also gives a Fly Speed of 20 ft (hover). At the start of each of your turns in Starry Form you can change constellation.")],
  14: [("Full of Stars", "While in Starry Form you have Resistance to Bludgeoning, Piercing and Slashing damage.")]}),
],
"fighter": [
 S("Battle Master", "A student of war who uses special combat maneuvers.", {
  3: [("Combat Superiority", "You learn 3 maneuvers (2 more at Fighter levels 7, 10 and 15; each time, you may also swap one you know) and have 4 Superiority Dice (d8), regained on a Short or Long Rest (5 dice at level 7, 6 at level 15). Only one maneuver per attack. Each maneuver spends a die. Save DC = 8 + STR or DEX mod + PB. Maneuvers include: Ambush, Bait and Switch, Commander's Strike, Commanding Presence, Disarming Attack, Distracting Strike, Evasive Footwork, Feinting Attack, Goading Attack, Lunging Attack, Maneuvering Attack, Menacing Attack, Parry, Precision Attack, Pushing Attack, Rally, Riposte, Sweeping Attack, Tactical Assessment, Trip Attack."),
      ("Student of War", "Proficiency with one Artisan's Tools of your choice and one skill from the Fighter skill list.")],
  7: [("Know Your Enemy", "Bonus Action: learn the Immunities, Resistances and Vulnerabilities of a creature within 30 ft that you can see. Once per Long Rest, or spend a Superiority Die."),
      ("More maneuvers & dice", "You learn 2 more maneuvers and gain a 5th Superiority Die.")],
  10: [("Improved Combat Superiority", "Your Superiority Dice become d10s. You learn 2 more maneuvers.")],
  15: [("Relentless", "Once per turn, when you use a maneuver, you can roll a d8 and use it instead of spending a Superiority Die. You also learn 2 more maneuvers and gain a 6th Superiority Die.")],
  18: [("Ultimate Combat Superiority", "Your Superiority Dice become d12s.")]}),
 S("Eldritch Knight", "A warrior who blends weapons with wizard magic.", {
  3: [("Spellcasting", "You cast Wizard spells using INT. You know 2 cantrips (3 at level 10) and get spell slots on the Eldritch Knight table (third-caster progression)."),
      ("War Bond", "With a 1-hour ritual, bond with up to two weapons. You can't be disarmed of a bonded weapon unless Incapacitated, and as a Bonus Action you can summon it to your hand from anywhere on the same plane.")],
  7: [("War Magic", "When you take the Attack action, you can replace one of the attacks with casting one of your Wizard cantrips that takes an action.")],
  10: [("Eldritch Strike", "When you hit a creature with a weapon, it has Disadvantage on the next saving throw it makes against a spell you cast before the end of your next turn.")],
  15: [("Arcane Charge", "When you use Action Surge you can also teleport up to 30 ft to a space you can see.")],
  18: [("Improved War Magic", "When you take the Attack action, you can replace two of the attacks with casting one of your level 1 or 2 Wizard spells that takes an action.")]}),
 S("Psi Warrior", "You augment your strikes with psionic power.", {
  3: [("Psionic Power", "You have Psionic Energy Dice: 4×d6 at Fighter level 3, 6×d8 at 5, 8×d8 at 9, 8×d10 at 11, 10×d10 at 13, 12×d12 at 17. Regain one on a Short Rest, all on a Long Rest.\n• Protective Field: Reaction when you or a creature within 30 ft takes damage: spend a die, reduce the damage by the roll + INT mod.\n• Psionic Strike: once per turn, after you hit a creature within 30 ft with a weapon, spend a die: extra Force damage = roll + INT mod.\n• Telekinetic Movement: Magic action, move a Large-or-smaller loose object or willing creature within 30 ft up to 30 ft. Once per Short/Long Rest, or spend a die.")],
  7: [("Telekinetic Adept", "• Psi-Powered Leap: Bonus Action, gain a Fly Speed of twice your Speed until the end of the turn. Once per Short/Long Rest, or spend a die.\n• Telekinetic Thrust: when you deal Psionic Strike damage, the target makes a STR save or is knocked Prone or pushed up to 10 ft (your choice).")],
  10: [("Guarded Mind", "Resistance to Psychic damage. If you start your turn Charmed or Frightened, you can spend a die to end those conditions.")],
  15: [("Bulwark of Force", "Bonus Action: up to INT-mod (min 1) creatures within 30 ft, including you, get Half Cover for 1 minute. Once per Long Rest, or spend a die.")],
  18: [("Telekinetic Master", "Telekinesis is always prepared; you can cast it without a slot or components (INT). While concentrating on it, you can make a weapon attack as a Bonus Action each turn. Once per Long Rest, or spend a die.")]}),
],
"monk": [
 S("Warrior of Mercy", "You heal and harm with the same touch.", {
  3: [("Hand of Harm", "Once per turn, when you hit with an Unarmed Strike, spend 1 Focus Point: extra Necrotic damage = one Martial Arts die + WIS mod."),
      ("Hand of Healing", "Magic action, spend 1 Focus Point: touch a creature, it regains HP = one Martial Arts die + WIS mod. When you use Flurry of Blows, you can replace one of its strikes with this, without spending Focus for the healing."),
      ("Implements of Mercy", "Proficiency in Insight, Medicine and the Herbalism Kit.")],
  6: [("Physician's Touch", "Hand of Harm can also give the Poisoned condition until the end of your next turn. Hand of Healing can also end Blinded, Deafened, Paralyzed, Poisoned or Stunned on the target.")],
  11: [("Flurry of Healing and Harm", "When you use Flurry of Blows you can replace each strike with Hand of Healing without spending Focus. When you hit with a Flurry strike you can use Hand of Harm without Focus (still once per turn); free uses = WIS mod per Long Rest.")],
  17: [("Hand of Ultimate Mercy", "Magic action, spend 5 Focus Points: touch a creature that died within the past 24 hours; it returns to life with 4d10 + WIS mod HP and is cured of several conditions. Once per Long Rest.")]}),
 S("Warrior of Shadow", "A monk who moves through darkness and shadow.", {
  3: [("Shadow Arts", "• Darkness: spend 1 Focus Point to cast Darkness without components. You can see through it, and can move the area up to 60 ft at the start of each of your turns.\n• Darkvision 60 ft (or +60 ft).\n• You know the Minor Illusion cantrip (WIS).")],
  6: [("Shadow Step", "While in Dim Light or Darkness, Bonus Action: teleport up to 60 ft to an unoccupied space you can see that is also in Dim Light or Darkness. You then have Advantage on the next melee attack you make before the end of the turn.")],
  11: [("Improved Shadow Step", "You can spend 1 Focus Point to ignore the dim/dark requirement of Shadow Step, and you can make an Unarmed Strike immediately after you teleport.")],
  17: [("Cloak of Shadows", "Magic action while in Dim Light or Darkness, spend 3 Focus Points: for 1 minute you are Invisible, can move through creatures and objects as Difficult Terrain, and Flurry of Blows costs no Focus. Ends early if you're Incapacitated or end your turn in Bright Light.")]}),
 S("Warrior of the Elements", "You weave elemental power into your strikes.", {
  3: [("Elemental Attunement", "At the start of your turn, spend 1 Focus Point to attune for 10 minutes: your Unarmed Strikes get +10 ft reach; their damage can be Acid, Cold, Fire, Lightning or Thunder; and when you hit you can force a STR save to push or pull the target up to 10 ft."),
      ("Manipulate Elements", "You know the Elementalism cantrip (WIS).")],
  6: [("Elemental Burst", "Magic action, spend 2 Focus Points: a 20-ft-radius sphere within 120 ft. Each creature in it makes a DEX save, taking 3 Martial Arts dice of a damage type you choose (Acid, Cold, Fire, Lightning or Thunder), half on success.")],
  11: [("Stride of the Elements", "While attuned you have a Fly Speed and a Swim Speed equal to your Speed.")],
  17: [("Elemental Epitome", "While attuned:\n• Resistance to one of Acid, Cold, Fire, Lightning or Thunder (change at the start of each turn).\n• Destructive Stride: when you use Step of the Wind your Speed increases by 20 ft, and creatures you pass within 5 ft of take a Martial Arts die of damage (once per turn each).\n• Empowered Strikes: once per turn, an Unarmed Strike deals an extra Martial Arts die of your chosen type.")]}),
],
"paladin": [
 S("Oath of Glory", "You strive for heroic deeds worthy of legend.", {
  3: [("Oath of Glory Spells", "Always prepared: Guiding Bolt, Heroism (lvl 3) · Enhance Ability, Magic Weapon (lvl 5) · Haste, Protection from Energy (lvl 9) · Compulsion, Freedom of Movement (lvl 13) · Legend Lore, Yolande's Regal Presence (lvl 17)."),
      ("Inspiring Smite", "Right after you cast Divine Smite, spend a Channel Divinity: split 2d8 + your Paladin level Temporary HP among creatures of your choice within 30 ft (you included)."),
      ("Peerless Athlete", "Channel Divinity, Bonus Action: for 1 hour, Advantage on STR (Athletics) and DEX (Acrobatics) checks, and your jump distances increase by 10 ft.")],
  7: [("Aura of Alacrity", "Your Speed increases by 10 ft. Allies who start their turn in your Aura of Protection, or enter it for the first time on a turn, get +10 ft Speed until the end of their next turn.")],
  15: [("Glorious Defense", "Reaction when you or a creature you can see within 10 ft is hit: add your CHA mod to the target's AC against that attack. If it misses, you can make one weapon attack against the attacker if it's in reach. Uses = CHA mod (min 1) per Long Rest.")],
  20: [("Living Legend", "Bonus Action, 10 minutes: Advantage on CHA checks; once per turn you can turn a missed weapon attack into a hit; and you can use your Reaction to reroll a failed saving throw. Once per Long Rest, or spend a level 5 slot.")]}),
 S("Oath of the Ancients", "You protect light, life and the beauty of the natural world.", {
  3: [("Oath of the Ancients Spells", "Always prepared: Ensnaring Strike, Speak with Animals (lvl 3) · Misty Step, Moonbeam (lvl 5) · Plant Growth, Protection from Energy (lvl 9) · Ice Storm, Stoneskin (lvl 13) · Commune with Nature, Tree Stride (lvl 17)."),
      ("Nature's Wrath", "Channel Divinity, Magic action: spectral vines reach for creatures of your choice within 15 ft; each makes a STR save or is Restrained for 1 minute, repeating the save at the end of each of its turns.")],
  7: [("Aura of Warding", "You and allies in your Aura of Protection have Resistance to Necrotic, Psychic and Radiant damage.")],
  15: [("Undying Sentinel", "When you'd drop to 0 HP and not die outright, you drop to 1 HP instead and regain HP equal to 3 × your Paladin level. Once per Long Rest. You also don't suffer the drawbacks of old age.")],
  20: [("Elder Champion", "Bonus Action, 1 minute: regain 10 HP at the start of each of your turns; you can cast Paladin spells that take an action as a Bonus Action; enemies in your aura have Disadvantage on saves against your spells and Channel Divinity. Once per Long Rest, or spend a level 5 slot.")]}),
 S("Oath of Vengeance", "You swore to punish those who commit grievous sins.", {
  3: [("Oath of Vengeance Spells", "Always prepared: Bane, Hunter's Mark (lvl 3) · Hold Person, Misty Step (lvl 5) · Haste, Protection from Energy (lvl 9) · Banishment, Dimension Door (lvl 13) · Hold Monster, Scrying (lvl 17)."),
      ("Vow of Enmity", "When you take the Attack action, spend a Channel Divinity to vow against a creature within 30 ft: you have Advantage on attack rolls against it for 1 minute or until you use this again. If it drops to 0 HP first, you can move the vow to another creature.")],
  7: [("Relentless Avenger", "When you hit with an Opportunity Attack, the target's Speed becomes 0 until the end of the turn, and you can move up to half your Speed as part of the same Reaction without provoking Opportunity Attacks.")],
  15: [("Soul of Vengeance", "Right after the creature under your Vow of Enmity hits or misses with an attack, you can use your Reaction to make a melee attack against it if it's in range.")],
  20: [("Avenging Angel", "Bonus Action, 10 minutes: Fly Speed 60 ft (hover), and your aura frightens: an enemy that starts its turn in it makes a WIS save or is Frightened for 1 minute (or until it takes damage); attacks against Frightened enemies have Advantage. Once per Long Rest, or spend a level 5 slot.")]}),
],
"ranger": [
 S("Beast Master", "You fight alongside a primal beast companion.", {
  3: [("Primal Companion", "You get a Primal Beast (Beast of the Land, Sea or Sky; its stats scale with your level and PB). It acts on your turn and takes the Dodge action unless you command it: as a Bonus Action (or by giving up one of your attacks when you take the Attack action) it can take an action such as Beast's Strike. If it died within the last hour, take a Magic action, touch it and spend a spell slot: it returns after 1 minute with full HP. After a Long Rest you can summon a different beast instead.")],
  7: [("Exceptional Training", "When you command the beast with a Bonus Action, it can also take the Dash, Disengage, Dodge or Help action as its Bonus Action. Its attacks can deal Force damage instead of their normal type.")],
  11: [("Bestial Fury", "When you command Beast's Strike, the beast attacks twice. The first time each turn it hits a creature marked by your Hunter's Mark, it adds the spell's extra damage (as Force).")],
  15: [("Share Spells", "When you cast a spell that targets only yourself, you can also have it affect your beast if it's within 30 ft.")]}),
 S("Fey Wanderer", "A ranger touched by the Feywild's joy and terror.", {
  3: [("Dreadful Strikes", "When you hit a creature with a weapon, deal an extra 1d4 Psychic damage (1d6 from level 11); each creature can take this extra damage only once per turn."),
      ("Fey Wanderer Spells", "Always prepared: Charm Person (lvl 3) · Misty Step (lvl 5) · Summon Fey (lvl 9) · Dimension Door (lvl 13) · Mislead (lvl 17). You also get a minor fey gift (see your book's table)."),
      ("Otherworldly Glamour", "Add your WIS mod (min +1) to CHA checks. Gain proficiency in one of Deception, Performance or Persuasion.")],
  7: [("Beguiling Twist", "Advantage on saves against Charmed or Frightened. When you or a creature within 120 ft succeeds on a save against those, you can use your Reaction to force another creature within 120 ft to make a WIS save or be Charmed or Frightened (your choice) for 1 minute, repeating the save each turn.")],
  11: [("Fey Reinforcements", "You can cast Summon Fey without a Material component, and once per Long Rest without a slot. When you cast it, you can drop the Concentration requirement; it then lasts 1 minute.")],
  15: [("Misty Wanderer", "Cast Misty Step without a slot WIS-mod (min 1) times per Long Rest. When you cast it, you can bring along one willing creature within 5 ft (it appears within 5 ft of your destination).")]}),
 S("Gloom Stalker", "You hunt in the darkness where others fear to tread.", {
  3: [("Dread Ambusher", "• Ambusher's Leap: on your first turn of each combat, +10 ft Speed.\n• Dreadful Strike: when you hit with a weapon, deal an extra 2d6 Psychic damage; once per turn, WIS-mod (min 1) times per Long Rest.\n• Initiative Bonus: add your WIS mod to Initiative rolls."),
      ("Gloom Stalker Spells", "Always prepared: Disguise Self (lvl 3) · Rope Trick (lvl 5) · Fear (lvl 9) · Greater Invisibility (lvl 13) · Seeming (lvl 17)."),
      ("Umbral Sight", "Darkvision 60 ft (or +60 ft). While entirely in Darkness, you are Invisible to creatures that rely on Darkvision to see you.")],
  7: [("Iron Mind", "Proficiency in WIS saving throws (if you already have it, choose INT or CHA instead).")],
  11: [("Stalker's Flurry", "Dreadful Strike becomes 2d8. When you use it, add one effect:\n• Sudden Strike: make another attack with the same weapon against a different creature within 5 ft of the first.\n• Mass Fear: the target and each creature within 10 ft of it make a WIS save or are Frightened until the start of your next turn.")],
  15: [("Shadowy Dodge", "When a creature makes an attack roll against you, use your Reaction to impose Disadvantage; hit or miss, you can then teleport up to 30 ft to a space you can see.")]}),
],
"rogue": [
 S("Arcane Trickster", "A rogue who adds illusion and enchantment magic to stealth.", {
  3: [("Spellcasting", "You cast Wizard spells using INT. You know Mage Hand plus 2 other cantrips and get slots on the Arcane Trickster table (third-caster progression)."),
      ("Mage Hand Legerdemain", "You can cast Mage Hand as a Bonus Action and make the hand Invisible. You control it as a Bonus Action, and you can make DEX (Sleight of Hand) checks through it.")],
  9: [("Magical Ambush", "If you have the Invisible condition when you cast a spell on a creature, it has Disadvantage on any save it makes against that spell this turn.")],
  13: [("Versatile Trickster", "When you use the Trip option of Cunning Strike, you can also target a creature within 5 ft of your spectral Mage Hand.")],
  17: [("Spell Thief", "Reaction when a creature casts a spell that targets you or includes you in its area: it makes an INT save against your spell DC. On a failure, the spell has no effect on you, and if it's level 1+ and of a level you can cast, you steal it: you have it prepared for 8 hours and the caster can't cast it during that time. Once per Long Rest.")]}),
 S("Assassin", "A master of the quick, quiet kill and of disguise.", {
  3: [("Assassinate", "Advantage on Initiative rolls. During the first round of combat you have Advantage on attack rolls against any creature that hasn't taken a turn yet, and if your Sneak Attack hits during that round, the target takes extra damage (of the weapon's type) equal to your Rogue level."),
      ("Assassin's Tools", "Proficiency with the Disguise Kit and the Poisoner's Kit.")],
  9: [("Infiltration Expertise", "• Masterful Mimicry: after studying a creature's speech, writing or behavior for at least an hour, you can mimic it.\n• Roving Aim: using Steady Aim no longer sets your Speed to 0.")],
  13: [("Envenom Weapons", "When you use the Poison option of Cunning Strike, the target also takes 2d6 Poison damage whenever it fails the save, and this ignores Resistance to Poison.")],
  17: [("Death Strike", "When you hit with Sneak Attack in the first round of combat, the target makes a CON save (DC 8 + DEX mod + PB); on a failure, the attack's damage is doubled.")]}),
 S("Soulknife", "You strike with blades of pure psychic energy.", {
  3: [("Psionic Power", "You have Psionic Energy Dice: 4×d6 at Rogue level 3, 6×d8 at 5, 8×d8 at 9, 8×d10 at 11, 10×d10 at 13, 12×d12 at 17. Regain one on a Short Rest, all on a Long Rest.\n• Psi-Bolstered Knack: if you fail an ability check with a skill or tool you're proficient in, roll a die and add it; the die is spent only if that makes you succeed.\n• Psychic Whispers: Magic action, open telepathy with up to PB creatures you can see; lasts hours equal to a die roll, within 1 mile. First use per Long Rest is free, later ones spend a die."),
      ("Psychic Blades", "When you take the Attack action or make an Opportunity Attack, you can manifest a Psychic Blade: Simple melee, Finesse, Thrown (60/120), 1d6 Psychic + ability mod, Vex mastery. It vanishes after the attack. After attacking with one, you can make a second blade attack as a Bonus Action with a different hand (1d4 Psychic).")],
  9: [("Soul Blades", "• Homing Strikes: if a Psychic Blade attack misses, roll a die and add it to the roll; it's spent only if the attack then hits.\n• Psychic Teleportation: Bonus Action, spend a die and throw a blade to teleport up to 10 × the roll feet to a space you can see.")],
  13: [("Psychic Veil", "Magic action: become Invisible for 1 hour, ending early if you deal damage or force a creature to make a save. Once per Long Rest, or spend a die.")],
  17: [("Rend Mind", "When you deal Sneak Attack damage with a Psychic Blade, the target makes a WIS save or is Stunned for 1 minute, repeating the save at the end of each of its turns. Once per Long Rest, or spend 3 dice.")]}),
],
"sorcerer": [
 S("Aberrant Sorcery", "Your magic comes from an alien, psionic influence.", {
  3: [("Psionic Spells", "Always prepared: Arms of Hadar, Calm Emotions, Detect Thoughts, Dissonant Whispers, Mind Sliver (lvl 3) · Hunger of Hadar, Sending (lvl 5) · Evard's Black Tentacles, Summon Aberration (lvl 7) · Rary's Telepathic Bond, Telekinesis (lvl 9)."),
      ("Telepathic Speech", "Bonus Action: link telepathically with a creature you can see within 30 ft. You can talk mind-to-mind for minutes equal to your Sorcerer level, within miles equal to your CHA mod (min 1).")],
  6: [("Psionic Sorcery", "When you cast a level 1+ spell from Psionic Spells, you can spend Sorcery Points equal to its level instead of a slot; cast that way it needs no Verbal or Somatic components, and no Material components unless they're consumed or have a cost."),
      ("Psychic Defenses", "Resistance to Psychic damage, and Advantage on saves against being Charmed or Frightened.")],
  14: [("Revelation in Flesh", "Bonus Action, spend 1+ Sorcery Points: for 10 minutes gain one benefit per point spent: see Invisible creatures within 60 ft; Fly Speed equal to your Speed (hover); Swim Speed twice your Speed and water breathing; or squeeze through 1-inch spaces and spend 5 ft of movement to escape Grapples/Restraints.")],
  18: [("Warping Implosion", "Magic action: teleport up to 120 ft. Each creature within 30 ft of the space you left makes a STR save, taking 3d10 Force damage and being pulled toward that space on a failure (half damage, no pull, on success). Once per Long Rest, or spend 5 Sorcery Points.")]}),
 S("Clockwork Sorcery", "Your magic is tied to the cosmic order of Mechanus.", {
  3: [("Clockwork Spells", "Always prepared: Aid, Alarm, Lesser Restoration, Protection from Evil and Good (lvl 3) · Dispel Magic, Protection from Energy (lvl 5) · Freedom of Movement, Summon Construct (lvl 7) · Greater Restoration, Wall of Force (lvl 9). You also get a cosmetic manifestation of order."),
      ("Restore Balance", "Reaction when a creature you can see within 60 ft is about to roll a d20 with Advantage or Disadvantage: cancel the Advantage/Disadvantage for that roll. Uses = CHA mod (min 1) per Long Rest.")],
  6: [("Bastion of Law", "Magic action, spend 1–5 Sorcery Points: give yourself or a creature within 30 ft a ward of that many d8s. When the warded creature takes damage, it can spend dice from the ward to reduce the damage by the roll. Lasts until your next Long Rest or until you use this again.")],
  14: [("Trance of Order", "Bonus Action, 1 minute: attack rolls against you can't have Advantage, and on your D20 Tests you treat a roll of 9 or lower as 10. Once per Long Rest, or spend 5 Sorcery Points.")],
  18: [("Clockwork Cavalcade", "Magic action: summon spirits of order in a 30-ft cube. They restore up to 100 HP split as you choose among creatures in it, repair damaged objects, and end spells of level 6 or lower on creatures/objects of your choice there. Once per Long Rest, or spend 7 Sorcery Points.")]}),
 S("Wild Magic Sorcery", "Your magic springs from chaos and can surge unpredictably.", {
  3: [("Wild Magic Surge", "Once per turn, right after you cast a Sorcerer spell with a slot, roll a d20. On a 20, roll on the Wild Magic Surge table (in your book)."),
      ("Tides of Chaos", "Give yourself Advantage on one D20 Test before rolling. Once used, it comes back on a Long Rest — or when you cast a Sorcerer spell with a slot before then, which automatically triggers a roll on the Wild Magic Surge table and restores this.")],
  6: [("Bend Luck", "Reaction right after another creature you can see rolls a d20 for a D20 Test: spend 1 Sorcery Point, roll 1d4 and add or subtract it from their roll.")],
  14: [("Controlled Chaos", "Whenever you roll on the Wild Magic Surge table, roll twice and pick either result.")],
  18: [("Tamed Surge", "Right after you cast a Sorcerer spell with a slot, you can create a Wild Magic Surge effect of your choice from the table (not the last row) instead of rolling. Once per Long Rest.")]}),
],
"warlock": [
 S("Archfey Patron", "Your patron is a lord or lady of the fey — capricious and beguiling.", {
  3: [("Archfey Spells", "Always prepared: Calm Emotions, Faerie Fire, Misty Step, Phantasmal Force, Sleep (lvl 3) · Blink, Plant Growth (lvl 5) · Dominate Beast, Greater Invisibility (lvl 7) · Dominate Person, Seeming (lvl 9)."),
      ("Steps of the Fey", "Cast Misty Step without a slot CHA-mod (min 1) times per Long Rest. Each time you cast Misty Step you can add one effect:\n• Refreshing Step: you or a creature within 10 ft gains 1d10 Temporary HP.\n• Taunting Step: creatures within 5 ft of the space you left make a WIS save or have Disadvantage on attacks against anyone but you until the start of your next turn.")],
  6: [("Misty Escape", "You can cast Misty Step as a Reaction when you take damage. New Steps of the Fey options:\n• Disappearing Step: you are Invisible until the start of your next turn or until you attack, deal damage or cast a spell.\n• Dreadful Step: creatures within 5 ft of the space you left or arrive in (your choice) make a WIS save or take 2d10 Psychic damage.")],
  10: [("Beguiling Defenses", "Immunity to the Charmed condition. When a creature you can see hits you with an attack roll, you can use your Reaction to halve the damage, and the attacker makes a WIS save or takes Psychic damage equal to the damage you took. Once per Long Rest, or spend a Pact Magic slot.")],
  14: [("Bewitching Magic", "When you cast an Enchantment or Illusion spell using an action and a spell slot, you can also cast Misty Step as part of that action without a slot.")]}),
 S("Celestial Patron", "Your patron is a being of the Upper Planes — light and healing.", {
  3: [("Celestial Spells", "Always prepared: Light, Sacred Flame (cantrips), Aid, Cure Wounds, Guiding Bolt, Lesser Restoration (lvl 3) · Daylight, Revivify (lvl 5) · Guardian of Faith, Wall of Fire (lvl 7) · Greater Restoration, Summon Celestial (lvl 9)."),
      ("Healing Light", "You have a pool of d6s equal to 1 + your Warlock level. Bonus Action: heal yourself or a creature you can see within 60 ft by spending dice from the pool (max dice per use = your CHA mod, min 1) and adding them up. The pool refills on a Long Rest.")],
  6: [("Radiant Soul", "Resistance to Radiant damage. Once per turn, when a spell you cast deals Radiant or Fire damage, add your CHA mod to that damage against one of the targets.")],
  10: [("Celestial Resilience", "When you use Magical Cunning or finish a Short or Long Rest, you gain Temporary HP = Warlock level + CHA mod, and up to five creatures you can see gain Temporary HP = half your Warlock level + CHA mod.")],
  14: [("Searing Vengeance", "When you or an ally within 60 ft is about to make a Death Saving Throw, you can make that creature regain HP equal to half its HP maximum and stand up (end Prone); creatures of your choice within 30 ft of it take 2d8 + CHA mod Radiant damage and are Blinded until the end of the current turn. Once per Long Rest.")]}),
 S("Great Old One Patron", "Your patron is an unknowable, alien entity from beyond.", {
  3: [("Great Old One Spells", "Always prepared: Detect Thoughts, Dissonant Whispers, Phantasmal Force, Tasha's Hideous Laughter (lvl 3) · Clairvoyance, Hunger of Hadar (lvl 5) · Confusion, Summon Aberration (lvl 7) · Modify Memory, Telekinesis (lvl 9)."),
      ("Awakened Mind", "Bonus Action: form a telepathic link with a creature you can see within 30 ft. You can talk mind-to-mind with it within miles equal to your CHA mod (min 1), for minutes equal to your Warlock level."),
      ("Psychic Spells", "When a Warlock spell you cast deals damage, you can change its type to Psychic. Your Warlock Enchantment and Illusion spells need no Verbal or Somatic components.")],
  6: [("Clairvoyant Combatant", "When you form a link with Awakened Mind, you can force the creature to make a WIS save; on a failure, for the link's duration it has Disadvantage on attacks against you and you have Advantage on attacks against it. Once per Short or Long Rest, or spend a Pact Magic slot.")],
  10: [("Eldritch Hex", "Hex is always prepared. When you cast it, choose an ability: the target also has Disadvantage on saving throws of that ability for the spell's duration."),
       ("Thought Shield", "Your thoughts can't be read unless you allow it. Resistance to Psychic damage, and a creature that deals Psychic damage to you takes the same amount.")],
  14: [("Create Thrall", "When you cast Summon Aberration you can modify it: it needs no Concentration (lasts 1 minute), the aberration gains Temporary HP = Warlock level + CHA mod, and the first time each turn it hits a creature under your Hex, it deals extra Psychic damage equal to Hex's bonus damage.")]}),
],
"wizard": [
 S("Abjurer", "A specialist in protective and warding magic.", {
  3: [("Abjuration Savant", "Add two Abjuration spells (level 2 or lower) to your spellbook for free. Each time you gain a new spell-slot level, add one more Abjuration spell of that level free."),
      ("Arcane Ward", "When you cast an Abjuration spell with a slot, you can create a ward on yourself (once per Long Rest) with HP = 2 × Wizard level + INT mod. Damage to you hits the ward first. Casting Abjuration spells with slots restores it by 2 × the spell level; or as a Bonus Action spend a slot to restore 2 × its level.")],
  6: [("Projected Ward", "Reaction when a creature you can see within 30 ft takes damage: your Arcane Ward absorbs that damage instead.")],
  10: [("Spell Breaker", "Counterspell and Dispel Magic are always prepared. You can cast Dispel Magic as a Bonus Action and add your PB to its ability check. If either spell fails to stop a spell, the slot isn't spent.")],
  14: [("Spell Resistance", "Advantage on saving throws against spells, and Resistance to the damage of spells.")]}),
 S("Diviner", "A wizard who reads the threads of fate and the future.", {
  3: [("Divination Savant", "Add two Divination spells (level 2 or lower) to your spellbook for free, plus one free Divination spell each time you gain a new spell-slot level."),
      ("Portent", "After each Long Rest roll two d20s and record them. You can replace any D20 Test made by you or a creature you can see with one of these rolls (decide before the roll). Each roll can be used once; once per turn.")],
  6: [("Expert Divination", "When you cast a Divination spell of level 2+ with a slot, you regain one expended slot of a lower level (max level 5).")],
  10: [("The Third Eye", "Bonus Action: choose one benefit, lasting until you start a Short or Long Rest: Darkvision 120 ft · read any language · cast See Invisibility without a slot. Then not again until you finish a Short or Long Rest.")],
  14: [("Greater Portent", "You roll three d20s for Portent instead of two.")]}),
 S("Illusionist", "A wizard who weaves images and sounds that fool the senses.", {
  3: [("Illusion Savant", "Add two Illusion spells (level 2 or lower) to your spellbook for free, plus one free Illusion spell each time you gain a new spell-slot level."),
      ("Improved Illusions", "Illusion spells need no Verbal components, and those with a range of 10 ft+ get +60 ft range. You know Minor Illusion (if you already did, learn another Wizard cantrip; it doesn't count against your cantrips), can create a sound and an image with one casting, and can cast it as a Bonus Action.")],
  6: [("Phantasmal Creatures", "Summon Beast and Summon Fey are always prepared. You can cast them as Illusion spells without Material components, making the creature spectral. Once per Long Rest each, you can cast one without a slot, but the creature has half HP.")],
  10: [("Illusory Self", "Reaction when a creature hits you with an attack roll: an illusory duplicate takes the hit and the attack misses. Once per Short or Long Rest, or spend a level 2+ slot.")],
  14: [("Illusory Reality", "When you cast an Illusion spell with a slot, as a Bonus Action you can make one inanimate, nonmagical object in the illusion real for 1 minute. It can't deal damage or give conditions.")]}),
],
}

p = pathlib.Path(__file__).resolve().parent.parent / 'subclasses.json'
D = json.loads(p.read_text())
for k, lst in PHB.items():
    names = {s['name'] for s in lst}
    old = D['classes'].get(k, [])
    # replace name-only stubs with summaries, keep everything else (homebrew etc.)
    keep = [s for s in old if s['name'] not in names]
    # order: homebrew first (as before), then PHB, then remaining stubs
    home = [s for s in keep if not s.get('stub')]
    stubs = [s for s in keep if s.get('stub')]
    D['classes'][k] = home + lst + stubs
D['credit'] = ("SRD subclasses come from rules.json (SRD 5.2.1, CC-BY-4.0). Player's Handbook (2024) subclasses are short summaries "
               "of the game mechanics written in our own words, not the book's text: check your book for exact wording. "
               "'The Vestiges' is a homebrew patron used by our table, summarized in our own words.")
p.write_text(json.dumps(D, ensure_ascii=False, indent=1))
print('ok', {k: len(v) for k, v in D['classes'].items()})
