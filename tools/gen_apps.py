import json, os, re, sys
ICONS = json.load(open('/tmp/claude-1000/s/579245593789/scratchpad/icons/out/project/assets/Icons/icons.json'))['icons']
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
SEM = [(r'terminal|alacritty|kitty|foot|ghostty|wezterm|xterm|konsole','terminal'),(r'^(b|h)top|btop-|system-monitor|resources','cpu'),
 (r'folio|folder|file-?manager|nautilus|thunar|dolphin|nemo|files','folder'),(r'settings|preferences|applications-system|control','gear'),
 (r'chromium|chrome|brave|firefox|vivaldi|zen|browser|epiphany|librewolf','globe'),(r'mail|thunderbird|geary|evolution','mail'),
 (r'docker|podman|portainer','server'),(r'discord|slack|telegram|signal|whatsapp|element|matrix|chat|dingtalk|wechat','chat'),
 (r'vscode|code|cursor|zed|nvim|neovim|vim|emacs|editor|sublime|helix','edit'),(r'spotify|music|vlc|mpv|rhythmbox|player|obsproject|video|netflix|youtube','play'),
 (r'1password|bitwarden|keepass|password|keyring|polkit','lock'),(r'cups|print','file'),(r'calendar','calendar'),(r'search|find','search')]
def lit_from_rows(rows):
    return {(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
def pattern(name):
    base=name.split('.')[-1] if name.count('.')>=2 and not name.endswith('.desktop') else name
    if name.endswith('.desktop'): base=name.split('.')[-2]
    low=name.lower()
    for rx,ic in SEM:
        if re.search(rx,low): return lit_from_rows(ICONS[ic]),'icon'
    letters=[c.upper() for c in re.sub(r'[^A-Za-z0-9]','',base)][:2]
    if not letters: letters=['?']
    lit=set()
    if len(letters)==1:
        rows=L.get(letters[0],L['O']).split(','); ox=3
        lit|={(x+ox,y+2) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='1'}
    else:
        for i,ch in enumerate(letters):
            rows=L.get(ch,L['O']).split(','); ox=i*6
            lit|={(x+ox,y+2) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='1'}
    return lit,'mono'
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
n=0;kinds={'icon':0,'mono':0}
for name in open('names.txt').read().split():
    if SKIP.search(name): continue
    lit,k=pattern(name); kinds[k]+=1; n+=1
    open(os.path.join(out,name+'.svg.tpl'),'w').write(svg(name,lit))
print(n,kinds)
