"""Builds items.json from the 5etools data (2024 books only: XPHB, XDMG, EFA).
Run:  python3 tools/make_items5e.py /path/to/5etools-src/data
Keeps names, game numbers and mechanical fields. Full text is kept only for items in the free SRD 5.2.1
(CC-BY-4.0, flag `srd52`); every other item gets a short summary built from its numbers, plus the page to read.
Output keys (short, the file is downloaded to phones):
 n name · s source · p page · r rarity · ty type label · k kind (weapon/armor/shield/ammo/other) · at attunement (true or "by a …")
 w weight lb · v value gp · mg +N magic (weapon hit&dmg / armor-shield AC) · bon {ac,save,check,spell,spellatk,spelldc,speed}
 setAb/setVal ability becomes · res/imm/cim resistances, immunities, condition immunities · ch charges · rc recharge · ra recharge amount
 sp spells it lets you cast · wpn {d dmg, d2 versatile, t type, pr props, rg range, m mastery, c category} · ac base AC · dex max DEX · stl stealth dis.
 tx SRD text / su summary · var {pre,suf,req} = a variant you apply to a weapon/armor you choose · srd 1 if SRD."""
import json, re, sys, pathlib
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp')
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEEP = {'XPHB', 'XDMG', 'EFA'}
load = lambda f: json.loads((SRC / f).read_text())
items = load('items.json')['item']; _B = load('items-base.json'); base = _B['baseitem']; mv = load('magicvariants.json')['magicvariant']
TEMPL = {e['name'].lower(): e.get('entriesTemplate', []) for e in _B.get('itemEntry', [])}
def resolve(entries, src):
    out = []
    for e in (entries or []):
        if isinstance(e, str) and e.startswith('{#itemEntry'):
            nm = e[len('{#itemEntry '):].split('|')[0].strip('} ').lower()
            for t in TEMPL.get(nm, []):
                if isinstance(t, str):
                    t = t.replace('{{getFullImmRes item.resist}}', ', '.join(x if isinstance(x, str) else '' for x in src.get('resist', [])).title())
                    t = re.sub(r'\{\{item\.(\w+)\}\}', lambda m: str(src.get(m.group(1), '')), t)
                    t = re.sub(r'\{\{[^}]*\}\}', '', t)
                out.append(t)
        else: out.append(e)
    return out

TYPES = {'M': 'Melee weapon', 'R': 'Ranged weapon', 'A': 'Ammunition', 'AF': 'Ammunition', 'LA': 'Light armor', 'MA': 'Medium armor',
         'HA': 'Heavy armor', 'S': 'Shield', 'RG': 'Ring', 'RD': 'Rod', 'ST': 'Staff', 'WD': 'Wand', 'P': 'Potion', 'SC': 'Scroll',
         'G': 'Adventuring gear', 'AT': "Artisan's tools", 'T': 'Tools', 'INS': 'Instrument', 'GS': 'Gaming set', 'SCF': 'Spellcasting focus',
         'FD': 'Food & drink', 'TAH': 'Tack & harness', 'MNT': 'Mount', 'EXP': 'Explosive', 'TG': 'Trade good', 'OTH': 'Other',
         '$C': 'Coins', '$G': 'Gemstone', '$A': 'Art object', 'IDG': 'Illegal drug'}
SKIPT = {'VEH', 'SHP', 'AIR', 'SPC', 'MNT', 'TAH'}
DT = {'S': 'slashing', 'P': 'piercing', 'B': 'bludgeoning', 'F': 'fire', 'C': 'cold', 'L': 'lightning', 'T': 'thunder', 'A': 'acid',
      'N': 'necrotic', 'R': 'radiant', 'O': 'force', 'Y': 'psychic', 'I': 'poison'}
PROP = {'F': 'Finesse', 'L': 'Light', 'T': 'Thrown', 'V': 'Versatile', '2H': 'Two-Handed', 'R': 'Reach', 'A': 'Ammunition',
        'LD': 'Loading', 'H': 'Heavy', 'S': 'Special', 'AF': 'Ammunition', 'RLD': 'Reload', 'BF': 'Burst Fire'}
code = lambda t: (t or '').split('|')[0]
def strip(s):
    s = str(s)
    for _ in range(3):
        s = re.sub(r'\{@(dc) ([^}|]+)[^}]*\}', r'DC \2', s)
        s = re.sub(r'\{@(hit) ([^}|]+)[^}]*\}', r'+\2', s)
        s = re.sub(r'\{@recharge ?([^}]*)\}', lambda m: '(Recharge %s–6)' % (m.group(1) or '6'), s)
        s = re.sub(r'\{@\w+ ([^}|]+)(\|[^}]*)?\}', r'\1', s)
    return s.replace('{@', '').strip()
def text(e, depth=0):
    if isinstance(e, str): return [strip(e)]
    if isinstance(e, list): return [l for x in e for l in text(x, depth)]
    if not isinstance(e, dict): return []
    t = e.get('type')
    if t in ('entries', 'section', 'inset', 'insetReadaloud', 'item'):
        body = text(e.get('entries', e.get('entry', [])), depth + 1)
        if e.get('name') and body: body[0] = strip(e['name']) + '. ' + body[0]
        return body
    if t == 'list': return ['• ' + l for x in e.get('items', []) for l in text(x, depth + 1)[:1]] + [l for x in e.get('items', []) for l in text(x, depth + 1)[1:]]
    if t == 'table':
        rows = [' | '.join(strip(c) if isinstance(c, str) else ' '.join(text(c)) for c in r) for r in e.get('rows', [])[:14]]
        return ([strip(e['caption'])] if e.get('caption') else []) + rows
    if 'entries' in e: return text(e['entries'], depth + 1)
    return []
def num(s):
    m = re.match(r'^[+-]?\d+$', str(s or '').strip()); return int(s) if m else 0
def spells(a):
    out = []
    def walk(x):
        if isinstance(x, str): out.append(re.sub(r'\b(Of|The|And|To|From|On|In)\b', lambda m: m.group(1).lower(), (x.split('|')[0].split('#')[0] if '{' not in x else strip(x)).title()))
        elif isinstance(x, list): [walk(y) for y in x]
        elif isinstance(x, dict): [walk(y) for y in x.values()]
    walk(a); return sorted(set(o for o in out if o and len(o) < 40))
RAR = {'none': '', 'unknown': '', 'unknown (magic)': '', 'varies': 'Varies'}
def common(src, d):
    t = code(src.get('type')); o = {}
    if src.get('rarity'): o['r'] = RAR.get(src['rarity'], src['rarity'].title())
    ty = TYPES.get(t, 'Wondrous item' if src.get('wondrous') else ('Other' if t else ('Wondrous item' if src.get('wondrous') else '')))
    if src.get('wondrous') and t not in TYPES: ty = 'Wondrous item'
    if ty: o['ty'] = ty
    k = 'weapon' if t in ('M', 'R') else 'armor' if t in ('LA', 'MA', 'HA') else 'shield' if t == 'S' else 'ammo' if t in ('A', 'AF') else 'other'
    o['k'] = k
    at = src.get('reqAttune')
    if at: o['at'] = True if at is True else strip(at)
    if src.get('weight'): o['w'] = src['weight']
    if src.get('value'): o['v'] = round(src['value'] / 100, 2)
    bon = {}
    bw = num(src.get('bonusWeapon')); ba = num(src.get('bonusAc'))
    if bw and k == 'weapon': o['mg'] = bw
    elif bw: bon['atk_ammo'] = bw
    if ba and k in ('armor', 'shield'): o['mg'] = ba
    elif ba: bon['ac'] = ba
    if num(src.get('bonusSavingThrow')): bon['save'] = num(src['bonusSavingThrow'])
    if num(src.get('bonusAbilityCheck')): bon['check'] = num(src['bonusAbilityCheck'])
    sa, sd = num(src.get('bonusSpellAttack')), num(src.get('bonusSpellSaveDc'))
    if sa and sa == sd: bon['spell'] = sa
    else:
        if sa: bon['spellatk'] = sa
        if sd: bon['spelldc'] = sd
    ms = src.get('modifySpeed') or {}
    if isinstance(ms.get('bonus'), dict) and num(ms['bonus'].get('*') or ms['bonus'].get('walk')): bon['speed'] = num(ms['bonus'].get('*') or ms['bonus'].get('walk'))
    bon.pop('atk_ammo', None)
    if bon: o['bon'] = bon
    ab = src.get('ability') or {}
    if isinstance(ab.get('static'), dict) and ab['static']:
        a, v = next(iter(ab['static'].items())); o['setAb'], o['setVal'] = a, v
    for key, short in (('resist', 'res'), ('immune', 'imm'), ('conditionImmune', 'cim')):
        if src.get(key): o[short] = sorted({strip(x if isinstance(x, str) else ', '.join(x.get(key, x.get('resist', [])) if isinstance(x, dict) else [])).title() for x in src[key]} - {''})
    if src.get('charges'): o['ch'] = src['charges'] if isinstance(src['charges'], int) else strip(src['charges'])
    if src.get('recharge'): o['rc'] = src['recharge']
    if src.get('rechargeAmount'): o['ra'] = strip(src['rechargeAmount'])
    if src.get('attachedSpells'):
        sp = spells(src['attachedSpells'])
        if sp: o['sp'] = sp
    if k == 'weapon' and src.get('dmg1'):
        w = {'d': src['dmg1'], 't': DT.get(src.get('dmgType'), '')}
        if src.get('dmg2'): w['d2'] = src['dmg2']
        pr = [PROP.get(code(p), code(p)) for p in src.get('property', []) if isinstance(p, str)]
        if pr: w['pr'] = pr
        if src.get('range'): w['rg'] = src['range']
        if src.get('mastery'): w['m'] = code(src['mastery'][0] if isinstance(src['mastery'][0], str) else src['mastery'][0].get('uid', ''))
        if src.get('weaponCategory'): w['c'] = src['weaponCategory']
        w['ranged'] = t == 'R'
        o['wpn'] = w
    if k in ('armor', 'shield') and src.get('ac'):
        o['ac'] = src['ac']
        if t == 'MA': o['dex'] = 2
        if t == 'HA': o['dex'] = 0
        if src.get('stealth'): o['stl'] = 1
        if src.get('strength'): o['str'] = int(src['strength'])
    return o
def summary(o, src):
    bits = []
    if o.get('mg'): bits.append(f"+{o['mg']} to " + ('attack and damage rolls' if o['k'] == 'weapon' else 'AC'))
    for k, l in (('ac', 'AC'), ('save', 'saving throws'), ('check', 'ability checks'), ('spell', 'spell attacks and save DC'), ('spellatk', 'spell attack rolls'), ('spelldc', 'spell save DC'), ('speed', 'ft Speed')):
        if o.get('bon', {}).get(k): bits.append(f"+{o['bon'][k]} {l}")
    if o.get('setAb'): bits.append(f"{o['setAb'].upper()} becomes {o['setVal']}")
    if o.get('res'): bits.append('Resistance: ' + ', '.join(o['res']))
    if o.get('imm'): bits.append('Immunity: ' + ', '.join(o['imm']))
    if o.get('cim'): bits.append("Can't be " + ', '.join(o['cim']))
    if o.get('ch'): bits.append(f"{o['ch']} charges" + (f", regains {o.get('ra', 'all')} at {o['rc']}" if o.get('rc') else ''))
    if o.get('sp'): bits.append('Spells: ' + ', '.join(o['sp']))
    s = '; '.join(bits)
    return (s + '. ' if s else '') + f"Full rules: {'Player’s Handbook' if src['source']=='XPHB' else 'Dungeon Master’s Guide' if src['source']=='XDMG' else 'Forge of the Artificer'} (2024) p.{src.get('page','?')}."
out = {}
def put(src, o):
    o['n'] = src['name']; o['s'] = src['source']
    if src.get('srd52'):
        o['srd'] = 1; tx = '\n'.join(text(resolve(src.get('entries', []), src)))
        tx = re.sub(r'\{=bonus\w*\}', lambda m: '+%d' % (o.get('mg') or next(iter(o.get('bon', {}).values()), 0)), tx)
        tx = re.sub(r'\{=\w+\}', '', tx)
        if tx: o['tx'] = tx[:1600] + ('…' if len(tx) > 1600 else '')
    if not o.get('tx'):
        o['su'] = summary(o, src)
    out[(o['n'].lower())] = o
for b in base:
    if b['source'] in KEEP and code(b.get('type')) not in SKIPT and not b.get('age') and not b.get('packContents'):
        put(b, common(b, {}))
for i in items:
    if i['source'] in KEEP and code(i.get('type')) not in SKIPT and not i.get('age'):
        put(i, common(i, {}))
for v in mv:
    inh = v.get('inherits', {})
    if inh.get('source') not in KEEP: continue
    req = v.get('requires', [])
    kind = 'weapon' if any(code(r.get('type', '')) in ('M', 'R') or r.get('weapon') or r.get('sword') or r.get('axe') for r in req) else \
           'armor' if any(code(r.get('type', '')) in ('LA', 'MA', 'HA') or r.get('armor') for r in req) else \
           'shield' if any(code(r.get('type', '')) == 'S' for r in req) else 'ammo' if any(code(r.get('type', '')) in ('A', 'AF') for r in req) else 'weapon'
    hint = 'sword' if any(r.get('sword') for r in req) else 'axe' if any(r.get('axe') for r in req) else ''
    src = dict(inh); src['name'] = re.sub(r'\s*\(\*\)$', '', v['name']); src['type'] = {'weapon': 'M', 'armor': 'MA', 'shield': 'S', 'ammo': 'A'}[kind] + '|XPHB'
    src['entries'] = inh.get('entries', v.get('entries', []))
    o = common(src, {}); o.pop('wpn', None); o.pop('ac', None); o.pop('dex', None); o['k'] = kind
    o['ty'] = {'weapon': 'Weapon', 'armor': 'Armor', 'shield': 'Shield', 'ammo': 'Ammunition'}[kind] + (f' ({hint})' if hint else ' (any)')
    o['var'] = {'pre': inh.get('namePrefix', ''), 'suf': inh.get('nameSuffix', ''), 'req': kind, 'hint': hint}
    put(src, o)
L = sorted(out.values(), key=lambda x: x['n'].lower())
(ROOT / 'items.json').write_text(json.dumps(L, ensure_ascii=False, separators=(',', ':')))
print(len(L), 'items', round((ROOT / 'items.json').stat().st_size / 1024), 'KB')
