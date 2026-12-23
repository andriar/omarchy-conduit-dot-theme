import json, os, re, sys
# App icons for the "Conduit Dot" set: one monogram per app, a pictogram only for system roles.
#   python3 tools/gen_apps.py icons          regenerate every icon already in icons/
#   python3 tools/gen_apps.py icons names.txt   make icons for the names in that file
HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = json.load(open(os.path.join(HERE, 'pictograms.json')))['icons']
L = {
'A':'01110,10001,10001,11111,10001,10001,10001','B':'11110,10001,10001,11110,10001,10001,11110','C':'01110,10001,10000,10000,10000,10001,01110',
'D':'11110,10001,10001,10001,10001,10001,11110','E':'11111,10000,10000,11110,10000,10000,11111','F':'11111,10000,10000,11110,10000,10000,10000',
'G':'01110,10001,10000,10111,10001,10001,01111','H':'10001,10001,10001,11111,10001,10001,10001','I':'01110,00100,00100,00100,00100,00100,01110',
'J':'00111,00010,00010,00010,00010,10010,01100','K':'10001,10010,10100,11000,10100,10010,10001','L':'10000,10000,10000,10000,10000,10000,11111',
'M':'10001,11011,10101,10101,10001,10001,10001','N':'10001,11001,10101,10011,10001,10001,10001','O':'01110,10001,10001,10001,10001,10001,01110',
'P':'11110,10001,10001,11110,10000,10000,10000','Q':'01110,10001,10001,10001,10101,10010,01101','R':'11110,10001,10001,11110,10100,10010,10001',
'S':'01111,10000,10000,01110,00001,00001,11110','T':'11111,00100,00100,00100,00100,00100,00100','U':'10001,10001,10001,10001,10001,10001,01110',
'V':'10001,10001,10001,10001,10001,01010,00100','W':'10001,10001,10001,10101,10101,10101,01010','X':'10001,10001,01010,00100,01010,10001,10001',
'Y':'10001,10001,01010,00100,00100,00100,00100','Z':'11111,00001,00010,00100,01000,10000,11111',
'0':'01110,10001,10011,10101,11001,10001,01110','1':'00100,01100,00100,00100,00100,00100,01110','2':'01110,10001,00001,00110,01000,10000,11111',
'3':'11110,00001,00001,01110,00001,00001,11110','4':'00010,00110,01010,10010,11111,00010,00010','5':'11111,10000,11110,00001,00001,10001,01110',
'6':'00110,01000,10000,11110,10001,10001,01110','7':'11111,00001,00010,00100,01000,01000,01000','8':'01110,10001,10001,01110,10001,10001,01110','9':'01110,10001,10001,01111,00001,00010,01100'}
# Only things that stand for a role, not for a brand.
ROLES = {'omarchy-terminal':'terminal', 'omarchy-terminal-logo':'terminal', 'omarchy-browser':'globe',
         'org.gnome.Nautilus':'folder', 'nautilus':'folder', 'applications-system':'gear'}
# These get first pick of the natural letters.
FIRST = ['omarchy','chromium','google chrome','firefox','brave','zen','alacritty','kitty','foot','ghostty','code','cursor','nvim',
         'slack','discord','spotify','steam','signal','obsidian','1password','docker','mpv','claude','codex','typora']
VENDOR = {'omarchy','agent','microsoft','google','libreoffice','gnome','org','kde'}

def key(name):
    """The app behind an icon name: the same app under several names shares one monogram."""
    n = name
    if re.match(r'(com|org|io|ai|co|net|app|dev)\.', n): n = n.split('.')[-1]
    n = re.sub(r'(-(logo|desktop|client|bin|launcher|origin|app|browser))+$', '', n)
    n = re.sub(r'([a-z])([A-Z])', r'\1 \2', n)
    words = [w.lower() for w in re.split(r'[^A-Za-z0-9]+', n) if w]
    if words[:2] == ['google','chrome']: return 'google chrome'
    rest = [w for w in words if w not in VENDOR]
    return ' '.join(rest or words or ['?'])

def candidates(k):
    words = k.split(); joined = ''.join(words)
    if len(words) > 1: yield words[0][0] + words[1][0]
    yield joined[:2]
    for c in joined[2:]: yield joined[0] + c
    for c in 'abcdefghijklmnopqrstuvwxyz0123456789': yield joined[0] + c

def monograms(names):
    keys = sorted({key(n) for n in names if n not in ROLES},
                  key=lambda k: (FIRST.index(k) if k in FIRST else len(FIRST), k))
    used, out = set(), {}
    for k in keys:
        out[k] = next(c.upper() for c in candidates(k) if len(c) == 2 and c.upper() not in used)
        used.add(out[k])
    return out

def lit_from_rows(rows):
    return {(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
def pattern(name, mono):
    if name in ROLES: return lit_from_rows(ICONS[ROLES[name]]), 'icon'
    lit = set()
    for i, ch in enumerate(mono[key(name)]):
        rows = L[ch].split(',')
        lit |= {(x+i*6, y+2) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='1'}
    return lit, 'mono'
def svg(name,lit):
    P=30; off=(512-11*P)//2
    d=[]
    for y in range(11):
        for x in range(11):
            on=(x,y) in lit
            d.append(f'<circle cx="{off+x*P+P//2}" cy="{off+y*P+P//2}" r="{10 if on else 4}" fill="{{{{ foreground }}}}"'+('' if on else ' fill-opacity=".16"')+'/>')
    t=re.sub(r'[<>&"]','',name)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">\n  <title>{t}</title>\n'
            f'  <rect width="512" height="512" rx="116" fill="{{{{ lighter_background }}}}"/>\n  '+'\n  '.join(d)+'\n</svg>\n')
SKIP=re.compile(r'-symbolic$|^(document|drive|edit|go|list|view|window|media|format|folder|text|image|audio|video|application-x|inode|user|network|dialog|emblem|weather|input|mail-)-')
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
if len(sys.argv) > 2: names=open(sys.argv[2]).read().split()
else: names=sorted(f[:-len('.svg.tpl')] for f in os.listdir(out) if f.endswith('.svg.tpl'))
names=[n for n in names if not SKIP.search(n)]
mono=monograms(names); kinds={'icon':0,'mono':0}
for name in names:
    lit,k=pattern(name,mono); kinds[k]+=1
    open(os.path.join(out,name+'.svg.tpl'),'w').write(svg(name,lit))
print(len(names), 'icons,', len(mono), 'monograms,', kinds)
