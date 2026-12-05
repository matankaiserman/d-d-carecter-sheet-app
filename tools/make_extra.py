"""Build spells-extra.json and add third-party subclasses to subclasses.json
from the Open5e data (https://github.com/open5e/open5e-api, data/v1 + data/v2).

Only openly licensed content is used (OGL 1.0a / CC-BY-4.0); see LICENSE-OGL.txt.
Usage:  python3 tools/make_extra.py /path/to/open5e-api
"""
import json, re, sys, pathlib

O5 = pathlib.Path(sys.argv[1]) / 'data'
ROOT = pathlib.Path(__file__).resolve().parent.parent
V2, V1 = O5 / 'v2', O5 / 'v1'

# v2 document -> (v1 folder, label shown in the app)
SPELL_DOCS = [
    ('kobold-press/deepm', 'dmag', 'Deep Magic (Kobold Press)'),
    ('kobold-press/deepmx', 'dmag-e', 'Deep Magic Extended (Kobold Press)'),
    ('kobold-press/toh', 'toh', 'Tome of Heroes (Kobold Press)'),
    ('kobold-press/kp', 'kp', 'Kobold Press Compilation'),
    ('kobold-press/wz', 'warlock', 'Warlock zine (Kobold Press)'),
    ('somanyrobots/spells-that-dont-suck', None, "Spells That Don't Suck"),
    ('open5e/open5e', 'o5e', 'Open5e Originals'),
]
SUB_DOCS = [
    ('kobold-press/toh', 'Tome of Heroes (Kobold Press)'),
    ('green-ronin/tdcs', "Tal'Dorei Campaign Setting (Green Ronin)"),
    ('open5e/open5e', 'Open5e Originals'),
    ('open5e/open5e-2024', 'Open5e Originals (2024)'),
]
CLASSES = ['barbarian', 'bard', 'cleric', 'druid', 'fighter', 'monk', 'paladin', 'ranger', 'rogue', 'sorcerer', 'warlock', 'wizard']
TIME = {'action': 'Action', 'bonus-action': 'Bonus Action', 'reaction': 'Reaction', 'round': '1 round', 'turn': '1 turn'}


def md(t):
    t = (t or '').replace('\r', '')
    t = re.sub(r'\*{1,3}([^*\n]+?)\*{1,3}', r'\1', t)
    t = re.sub(r'^\|?\s*:?-{3,}.*$', '', t, flags=re.M)      # markdown table separator rows
    t = re.sub(r'^#+\s*', '', t, flags=re.M)
    t = re.sub(r'^\|(.*?)\|?\s*$', lambda m: ' · '.join(c.strip() for c in m.group(1).split('|') if c.strip()), t, flags=re.M)
    t = re.sub(r'(?<=\S)\n\n(?=[^\n]* · )', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()


def cls_list(s):
    out = []
    for w in re.split(r'[,/;]| and ', (s or '').lower()):
        w = w.strip().replace('sorceror', 'sorcerer')
        if w in CLASSES and w not in out:
            out.append(w)
    return out


def load(p):
    return json.loads(p.read_text()) if p.exists() else []


# ---------------- spells ----------------
srd = json.loads((ROOT / 'spells.json').read_text())
seen = {s[0].lower() for s in srd}
extra = []
for v2, v1, label in SPELL_DOCS:
    v1cls = {}
    if v1:
        for s in load(V1 / v1 / 'Spell.json'):
            v1cls[s['fields']['name'].lower()] = cls_list(s['fields'].get('dnd_class'))
    for s in load(V2 / v2 / 'Spell.json'):
        f = s['fields']
        name = f['name'].strip()
        if name.lower() in seen:
            continue
        seen.add(name.lower())
        classes = [c.replace('srd_', '') for c in f.get('classes') or [] if c.replace('srd_', '') in CLASSES]
        if not classes:
            classes = v1cls.get(name.lower(), [])
        ct = f.get('casting_time') or ''
        m = re.match(r'(\d+)(minute|hour)s?', ct)
        time = TIME.get(ct) or (f"{m.group(1)} {m.group(2)}{'s' if m.group(1) != '1' else ''}" if m else ct)
        if ct == 'reaction' and f.get('reaction_condition'):
            time += ', ' + f['reaction_condition']
        comp = ', '.join([x for x, on in (('V', f.get('verbal')), ('S', f.get('somatic')), ('M', f.get('material'))) if on])
        if f.get('material') and f.get('material_specified'):
            comp += f" ({f['material_specified']})"
        text = md(f.get('desc'))
        if f.get('higher_level'):
            text += '\n  Using a Higher-Level Spell Slot. ' + md(f['higher_level'])
        dur = (f.get('duration') or '').strip()
        dur = dur[:1].upper() + dur[1:]
        extra.append([name, int(f['level']), (f.get('school') or '').capitalize(), classes, time,
                      f.get('range_text') or '', comp, dur, 1 if f.get('concentration') else 0,
                      1 if f.get('ritual') else 0, text, label])
# Deep Magic spells that share a name with an official spell of a different level get a suffix,
# so they never replace the official one (e.g. Frostbite is an official cantrip, Deep Magic's is level 5)
OFFICIAL_SAME_NAME = {'thunderclap', 'power word pain', 'frostbite', 'catapult'}
for x in extra:
    if x[0].lower() in OFFICIAL_SAME_NAME: x[0] += ' (Deep Magic)'
extra.sort(key=lambda x: (x[1], x[0].lower()))
(ROOT / 'spells-extra.json').write_text(json.dumps(extra, ensure_ascii=False, separators=(',', ':')))

# ---------------- subclasses ----------------
subs = json.loads((ROOT / 'subclasses.json').read_text())
added = {}
for d, label in SUB_DOCS:
    CC = load(V2 / d / 'CharacterClass.json')
    feats = load(V2 / d / 'ClassFeature.json')
    lvl = {}
    for it in load(V2 / d / 'ClassFeatureItem.json'):
        p = it['fields']['parent']
        lvl[p] = min(lvl.get(p, 99), it['fields']['level'])
    for c in CC:
        par = (c['fields'].get('subclass_of') or '').split('_', 1)[-1]
        if par not in CLASSES:
            continue
        lst = subs['classes'].setdefault(par, [])
        if any(x['name'].lower() == c['fields']['name'].lower() for x in lst):
            continue
        fs = sorted([f for f in feats if f['fields']['parent'] == c['pk']], key=lambda f: lvl.get(f['pk'], 99))
        desc, feat = '', {}
        for f in fs:
            L = lvl.get(f['pk'])
            if L is None:            # intro text without a level
                desc = (desc + '\n\n' + md(f['fields']['desc'])).strip()
                continue
            text = md(f['fields']['desc'])
            if L < 3:                # 2014-era subclasses start at level 1 or 2; this app picks the subclass at 3
                text = f'(Original level {L}.) ' + text
            feat.setdefault(str(max(L, 3)), []).append({'name': f['fields']['name'], 'text': text})
        if not feat:
            continue
        desc = desc or md(c['fields'].get('desc'))
        lst.append({'name': c['fields']['name'], 'src': label + ' · 2014-era 5e', 'desc': desc[:1500], 'feat': feat})
        added[par] = added.get(par, 0) + 1
(ROOT / 'subclasses.json').write_text(json.dumps(subs, ensure_ascii=False, indent=1))

print('spells added:', len(extra), {l: sum(1 for x in extra if x[11] == l) for *_, l in SPELL_DOCS})
print('  without class list:', sum(1 for x in extra if not x[3]))
print('subclasses added:', added, sum(added.values()))
