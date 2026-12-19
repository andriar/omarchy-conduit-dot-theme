# Conduit Dot paintings: pictures painted with dots only. The size of a dot is how much light is there
# (area ~ brightness, the way a newspaper halftone works). One ink, one ground, no red.
# Usage: python3 gen_paintings.py <outdir>   -> 1-moon.svg 2-tide.svg 3-ridges.svg 5-city.svg (3840x2160)
import math, sys
W,H=3840,2160; P=24                                  # pitch 24 = half of the 48 px grid
cols,rows=W//P,H//P; ox=(W-cols*P)//2+P//2; oy=(H-rows*P)//2+P//2
RMAX=P*0.47
def h(i,j,s=0):                                      # deterministic hash noise in 0..1
    n=math.sin(i*127.1+j*311.7+s*74.7)*43758.5453; return n-math.floor(n)
def vnoise(x,y,s=0):                                 # smooth value noise
    i,j=math.floor(x),math.floor(y); fx,fy=x-i,y-j; fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy)
    a,b,c,d=h(i,j,s),h(i+1,j,s),h(i,j+1,s),h(i+1,j+1,s)
    return a+(b-a)*fx+(c-a)*fy+(a-b-c+d)*fx*fy
def fbm(x,y,s=0,o=4):
    v=a=0; amp=.5; f=1
    for k in range(o): v+=amp*vnoise(x*f,y*f,s+k); amp*=.5; f*=2
    return v
def smooth(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def render(name,lum):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#080808"/>']
    for j in range(rows):
        for i in range(cols):
            l=max(0,min(1,lum(i/cols,j/rows,i,j)))
            r=1.2+(RMAX-1.2)*math.sqrt(l)
            o.append(f'<circle cx="{ox+i*P}" cy="{oy+j*P}" r="{r:.1f}" fill="#ececec" fill-opacity="{0.10+0.88*min(1,l*1.6):.2f}"/>')
    o.append('</svg>'); open(f'{sys.argv[1]}/{name}.svg','w').write(''.join(o))
AR=W/H
# 1 Moon over hills: a full moon, a glowing horizon, three hills that go darker as they come closer, stars.
def moon(u,v,i,j):
    mx,my,R=0.70,0.30,0.115
    d=math.hypot((u-mx)*AR,v-my)
    l=0.03+0.17*smooth(0.15,0.64,v)                   # sky: dark above, a glow at the horizon
    if h(i,j,3)>0.983 and v<0.45: l=0.55              # stars
    if d>R: l+=0.30*math.exp(-(d-R)/(R*0.7))
    else:
        l=0.80+0.20*smooth(.35,.7,fbm(u*14,v*14,9))-0.20*smooth(.55,.95,fbm(u*5+3,v*5,2))   # the face of the moon
    for k,(base,amp,fr,dark) in enumerate([(0.60,0.10,2.0,0.085),(0.72,0.10,2.8,0.04),(0.85,0.08,3.8,0.0)]):
        peak=1-abs(2*fbm(u*fr*2.2+k*7,k,k)-1)
        y=base+amp*(0.55-peak)
        if v>y: l=dark
        elif y-v<0.07: l=max(l,dark+0.15*(1-(y-v)/0.07)**1.5)      # mist lying on the hill
    return l
render('1-moon',moon)
# 2 Tide: a night sea. The moon low over the horizon, its reflection broken into dashes, waves that crowd together towards the horizon.
def tide(u,v,i,j):
    hz=0.50; mx=0.5
    if v<hz:
        d=math.hypot((u-mx)*AR,v-0.32); l=0.03+0.17*smooth(0.15,hz,v)
        if d<0.07: l=0.92
        else: l+=0.30*math.exp(-(d-0.07)/0.08)
        if h(i,j,5)>0.99 and d>0.14 and v<0.42: l=0.5
        return l
    t=(v-hz)/(1-hz)                                   # 0 at the horizon, 1 at the viewer
    ph=46*math.sqrt(t)+2.5*fbm(u*7,t*4,4)
    stripe=smooth(0.2,0.95,0.5+0.5*math.sin(ph))
    wd=0.02+0.07*t                                    # the reflection widens towards the viewer
    refl=math.exp(-((u-mx+0.012*math.sin(ph*1.7))/wd)**2)
    return 0.05+0.07*stripe*(0.4+t)+refl*(0.20+0.75*stripe)*(1-0.45*t)
render('2-tide',tide)
# 3 Ridges: six ridges in mist. The far ones are pale, the near ones fall into the dark, mist lies in each valley.
def ridges(u,v,i,j):
    n=6; l=0.04+0.24*smooth(0.02,0.40,v)              # sky, glowing low
    for k in range(n):
        base=0.33+k*0.105; fr=1.3+k*0.7
        peak=1-abs(2*fbm(u*fr*2.2+k*11,k,k)-1)        # ridged noise: sharp tops, soft valleys
        y=base+0.13*(0.55-peak)
        body=0.025+0.36*(1-k/(n-1))**1.3              # how pale this ridge is
        if v>y: l=body
        elif y-v<0.11: l=max(l,body+0.20*(1-(y-v)/0.11)**1.4)   # mist lying above the ridge
    return l
render('3-ridges',ridges)

# 5 City in haze: a dark sky, a pale far row of towers fading into haze, a black near row in front.
# Buildings are whole numbers of dots wide and high, so every edge sits on the grid. A window is one dot.
def towers(seed,x0,x1,wmin,wmax,hmin,hmax,gap=0.75):
    out=[]; x=x0; k=0
    while x<x1:
        w=wmin+int(h(k,seed,1)*(wmax-wmin+1)); ht=hmin+int(h(k,seed,2)*(hmax-hmin+1))
        out.append((x,x+w,ht,int(h(k,seed,3)*3))); x+=w+(1 if h(k,seed,4)>gap else 0); k+=1
    return out
FAR=towers(5,-2,cols+2,6,11,26,52); NEAR=towers(9,-2,cols+2,7,14,10,28,gap=2)   # gap=2: no gaps, the near row is one unbroken black mass
GROUND=rows-10                                         # the near towers stand on this row
def city(u,v,i,j):
    l=0.035+0.06*smooth(0.1,0.7,v)                     # sky: very dark, a little lighter low down
    if h(i,j,3)>0.985 and v<0.30: l=0.50               # a few stars, high up only
    for (a,b,ht,kind) in FAR:
        top=GROUND-ht
        if a<=i<b and j>=top:
            l=0.34-0.20*smooth(top,GROUND,j)           # pale at the top, lost in haze at the foot
            if (i-a)%2==1 and (j-top)%3==1 and i<b-1 and j>top and h(i//2,j//3,a)>0.84: l=0.90   # about one window in five is lit
        if kind==1 and i==(a+b)//2 and top-7<=j<top: l=0.34   # an antenna
    for (a,b,ht,kind) in NEAR:
        top=GROUND-ht
        if a<=i<b and j>=top:
            l=0.008
        if kind==0 and i==(a+b)//2 and top-4<=j<top: l=0.010   # a mast
    if j>=GROUND: l=0.010                              # the street
    return l
render('5-city',city)
