# Conduit Dot wallpapers. Philosophy: docs/WALLPAPERS.md. Usage: python3 gen_wallpapers.py <outdir>
# Writes 1-line.svg 2-conduit.svg 3-fault.svg 4-morph.svg (3840x2160); rasterise with
# magick -density 96 X.svg -quality 92 X.jpg
import math, sys
W,H,P=3840,2160,48
cols=W//P; rows=H//P; ox=(W-cols*P)//2+P//2; oy=(H-rows*P)//2+P//2
INK='#ececec'; RED='#d71921'
def svg(name, dot):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#080808"/>']
    for y in range(rows):
        for x in range(cols):
            r,a,c=dot(x,y) or (3,.10,INK)
            o.append(f'<circle cx="{ox+x*P}" cy="{oy+y*P}" r="{r:.1f}" fill="{c}" fill-opacity="{a:.2f}"/>')
    o.append('</svg>'); open(f'{sys.argv[1]}/{name}.svg','w').write(''.join(o))
# 1 Line: a value over time. The big dot at the right edge is "now".
def line(x,y):
    c=rows*0.62; t=x/cols; yy=c+math.sin(t*math.pi*3.2)*6+math.sin(t*math.pi*11)*1.4
    if abs(y-yy)<0.55: return (13 if x==cols-1 else 10,.95,INK)
    if yy<y<yy+rows*0.26:
        f=1-(y-yy)/(rows*0.26)
        if (x+y)%2==0 and f>.15: return (3+5*f,.12+.5*f,INK)
svg('1-line',line)
# 2 Conduit: a channel. Walls narrow to a throat and open again; one value runs through the middle.
def conduit(x,y):
    mid=rows//2; t=(x-cols/2)/(cols/2); half=2.5+9*abs(t)**1.6
    d=y-mid
    if abs(abs(d)-round(half))<0.5 and abs(d)>0: return (8,.80,INK)
    if d==0 and x%2==0: return (10,.95,INK) if x<cols*0.75 else (7,.55,INK)
svg('2-conduit',conduit)
# 3 Fault: a calm field with one red dot. Red only ever means fault.
fx,fy=round(cols*0.70),round(rows*0.36)
def fault(x,y):
    d=math.hypot(x-fx,y-fy)
    if d==0: return (18,1,RED)
    f=max(0,1-d/18)*(0.5+0.5*math.cos(d*1.3)); return (3+8*f,.10+.75*f,INK)
svg('3-fault',fault)
# 4 Morph: shield-off to shield-on, frozen mid-tick (two of the four centre dots lit).
ROWS=[".####.","#....#","#....#","#....#",".#..#.","..##.."]
lit={(i,j) for j,r in enumerate(ROWS) for i,c in enumerate(r) if c=='#'}|{(2,2),(3,2)}
dim={(2,3),(3,3)}
def morph(x,y):
    gx=(x-(cols-24))/3; gy=(y-(rows//2-8))/3   # 3 grid dots per icon step
    if gx!=int(gx) or gy!=int(gy): return None
    p=(int(gx),int(gy))
    if p in lit: return (24,.95,INK)
    if p in dim: return (13,.30,INK)
svg('4-morph',morph)
