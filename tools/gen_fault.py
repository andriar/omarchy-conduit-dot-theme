# 2-fault: a calm field of dots with exactly one red dot. Red only ever means fault; the ripple is the
# rest of the system noticing. Run it, then rasterise the svg to theme/backgrounds/2-fault.jpg (3840x2160).
import math, sys
W,H,P=3840,2160,48
cols=W//P; rows=H//P; ox=(W-cols*P)//2+P//2; oy=(H-rows*P)//2+P//2
cx0,cy0=round(cols*0.62),round(rows*0.45)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#080808"/>']
for y in range(rows):
    for x in range(cols):
        px,py=ox+x*P,oy+y*P; d=math.hypot(x-cx0,y-cy0)
        if d==0: o.append(f'<circle cx="{px}" cy="{py}" r="17" fill="#d71921"/>'); continue
        f=max(0,1-d/14)*(0.5+0.5*math.cos(d*1.3))
        o.append(f'<circle cx="{px}" cy="{py}" r="{3+8*f:.1f}" fill="#ececec" fill-opacity="{0.10+0.75*f:.2f}"/>')
o.append('</svg>'); open(sys.argv[1] if len(sys.argv)>1 else '2-fault.svg','w').write(''.join(o))
