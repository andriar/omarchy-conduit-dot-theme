import json, math, sys
W,H=3840,2160; P=48                      # dot pitch
I=json.load(open('/tmp/claude-1000/s/579245593789/scratchpad/icons/out/project/assets/Icons/icons.json'))['icons']
NUM={'0':'01110,10001,10011,10101,11001,10001,01110','1':'00100,01100,00100,00100,00100,00100,01110','2':'01110,10001,00001,00110,01000,10000,11111','3':'11110,00001,00001,01110,00001,00001,11110','4':'00010,00110,01010,10010,11111,00010,00010','5':'11111,10000,11110,00001,00001,10001,01110','6':'00110,01000,10000,11110,10001,10001,01110','7':'11111,00001,00010,00100,01000,01000,01000','8':'01110,10001,10001,01110,10001,10001,01110','9':'01110,10001,10001,01111,00001,00010,01100',':':'0,0,1,0,1,0,0'}
cols=W//P; rows=H//P; ox=(W-cols*P)//2+P//2; oy=(H-rows*P)//2+P//2
def svg(lit, name, extra=''):
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#080808"/>']
    for y in range(rows):
        for x in range(cols):
            a=lit(x,y)
            cx,cy=ox+x*P,oy+y*P
            if a is None: out.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#ececec" fill-opacity=".10"/>')
            else:
                r,o=a; out.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#ececec" fill-opacity="{o:.2f}"/>')
    out.append(extra); out.append('</svg>')
    open(name,'w').write(''.join(out))
# 1: a latency line as a dot wave with fade-out grid, one red dot at the head
def wave(x,y):
    c=rows*0.58; t=x/cols
    yy=c+math.sin(t*math.pi*3.2)*7+math.sin(t*math.pi*11)*1.6
    d=abs(y-yy)
    if d<0.55: return (11, 0.95 if t<0.9 else 0.95)
    if y>yy and y<yy+rows*0.28:               # dotted fill under the line, fading down
        f=1-(y-yy)/(rows*0.28)
        if (x+y)%2==0 and f>0.15: return (3+5*f, 0.12+0.5*f)
    return None

def big(rows_, Q, cx, cy, rr, extra_red=None):
    """rows_: list of bitmap strings; Q: pitch px; centred at (cx,cy)."""
    h=len(rows_); w=len(rows_[0]); x0=cx-(w-1)*Q/2; y0=cy-(h-1)*Q/2; o=[]
    for y,r in enumerate(rows_):
        for x,c in enumerate(r):
            o.append(f'<circle cx="{x0+x*Q:.1f}" cy="{y0+y*Q:.1f}" r="{rr if c=="#" else rr*0.22:.1f}" fill="#ececec" fill-opacity="{0.96 if c=="#" else 0.12}"/>')
    return ''.join(o)
def numeral(text, Q, cx, cy, rr):
    glyphs=[NUM[c].split(',') for c in text]
    rows_=[]
    for gy in range(7):
        line=''
        for gi,g in enumerate(glyphs):
            row=g[gy]; line+=''.join('#' if c=='1' else '.' for c in row)+('.' if gi<len(glyphs)-1 else '')
        rows_.append(line)
    return big(rows_,Q,cx,cy,rr)
none=lambda x,y: None
hy=[y for y in range(rows) if (wave(cols-1,y) or (0,0))[0]==11][0]
svg(wave,'1-wave.svg', f'<circle cx="{ox+(cols-1)*P}" cy="{oy+hy*P}" r="16" fill="#d71921"/>')
svg(none,'2-clock.svg', numeral('12:48',110,W/2,H/2,42))
shield=[r.replace('.','.') for r in I['shield']]
svg(none,'3-shield.svg', big(shield,150,W/2,H/2,58))
