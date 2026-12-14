"""Adds machine-readable combat effects ("fx") to subclass choices that change what you can do in a fight,
so the app can keep the matching attack, speed and reminders up to date. Texts are short summaries in our own
words. Idempotent: run after the other build scripts (make_artificer.py etc.)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SJ = json.loads((ROOT / 'subclasses.json').read_text())
# lv: changes from that Artificer level on (9 = Improved Armorer +1, 15 = Perfected Armor)
ARMOR = {
 "Dreadnaught": {"atk": {"name": "Force Demolisher", "abil": "int", "dice": "1d10", "type": "force", "range": "Reach (10 ft)",
                  "notes": "Armor weapon (simple melee, Reach). On a hit against a smaller creature you can push it up to 10 ft away or pull it up to 10 ft toward you.",
                  "lv": {"9": {"bonus": 1}, "15": {"dice": "2d6"}}},
                 "tags": {"3": ["Giant Stature: Bonus Action — you become Large and gain +5 ft reach for 1 minute (uses = INT mod per Long Rest)."],
                          "15": ["Giant Stature now: +10 ft reach, Large or Huge, Advantage on STR checks and saves."]}},
 "Guardian": {"atk": {"name": "Thunder Pulse", "abil": "int", "dice": "1d8", "type": "thunder", "range": "5 ft",
                  "notes": "Armor weapon (simple melee). A creature you hit has Disadvantage on attack rolls against anyone but you until the start of your next turn.",
                  "lv": {"9": {"bonus": 1}, "15": {"dice": "1d10"}}},
                 "tags": {"3": ["Defensive Field: while Bloodied, Bonus Action — gain Temporary HP equal to your Artificer level ({lvl})."],
                          "15": ["Reaction (INT-mod uses per Long Rest): pull a creature that ends its turn within 30 ft up to 25 ft toward you (STR save), then attack it."]}},
 "Infiltrator": {"atk": {"name": "Lightning Launcher", "abil": "int", "dice": "1d6", "type": "lightning", "range": "90/300 ft",
                  "notes": "Armor weapon (simple ranged). Once per turn when you hit, the target takes an extra 1d6 Lightning.",
                  "lv": {"9": {"bonus": 1}, "15": {"dice": "2d6", "notes": "Armor weapon (simple ranged). Once per turn when you hit, an extra 1d6 Lightning. A target you hit glows and has Disadvantage on attacks against you until your next turn."}}},
                 "speed": 5,
                 "tags": {"3": ["Powered Steps: +5 ft Speed (already added to your Speed).", "Dampening Field: Advantage on Stealth checks."],
                          "15": ["Bonus Action (INT-mod uses per Long Rest): fly up to twice your Speed this turn."]}},
}
n = 0
for S in SJ['classes'].get('artificer', []):
    for P in S.get('picks', []):
        if P['id'] == 'armor_model':
            P['change'] = 'short'
            P['combat'] = True
            for o in P['opts']:
                if o['name'] in ARMOR: o['fx'] = ARMOR[o['name']]; n += 1
(ROOT / 'subclasses.json').write_text(json.dumps(SJ, ensure_ascii=False, indent=1))
print('fx added to', n, 'options')
