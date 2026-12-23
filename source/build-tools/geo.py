from math import *
f=lambda v:f'{v:.3f}'.rstrip('0').rstrip('.') if abs(v)>5e-4 else '0'
P=lambda p:f'({f(p[0])},{f(p[1])})'
def pol(c,r,a): return (c[0]+r*cos(radians(a)),c[1]+r*sin(radians(a)))
def ang(a,b): return degrees(atan2(b[1]-a[1],b[0]-a[0]))
def dist(a,b): return hypot(a[0]-b[0],a[1]-b[1])
def mid(a,b): return ((a[0]+b[0])/2,(a[1]+b[1])/2)
def line(*p,st='kd'): return f'\\draw[{st}] '+'--'.join(P(x) for x in p)+';'
def poly(*p,st='kd'): return f'\\draw[{st}] '+'--'.join(P(x) for x in p)+'--cycle;'
def fill(*p): return '\\fill[groupfill] '+'--'.join(P(x) for x in p)+'--cycle;'
def rect(x,y,w,h,st='kd'): return f'\\draw[{st}] {P((x,y))} rectangle {P((x+w,y+h))};'
def frect(x,y,w,h): return f'\\fill[groupfill] {P((x,y))} rectangle {P((x+w,y+h))};'
def circ(c,r,st='river,thick'): return f'\\draw[{st}] {P(c)} circle ({f(r)});'
def arc(c,r,a,b,st='river,thin'): return f'\\draw[{st}] {P(pol(c,r,a))} arc ({f(a)}:{f(b)}:{f(r)});'
def ap(c,p,d=9,st='river,thin'): a=ang(c,p);return arc(c,dist(c,p),a-d,a+d,st)
def dot(*p): return ''.join(f'\\fill[river] {P(x)} circle (2.5pt);' for x in p)
def lab(p,t,a='center'): return f'\\node[kl,anchor={a}] at {P(p)} {{{t}}};'
def nm(p,t,a): # letter beside a point: a = direction in degrees; the gap is the same on the key and in the notes
    return f'\\node[river,inner sep=1pt] at ([shift={{({f(a)}:0.4cm)}}]{P(p)[1:-1]}) {{${t}$}};'
def sq(p,a,s=.35,st='river,thin'): # right-angle mark at p, one arm at direction a, other at a+90
    u=pol(p,s,a);w=pol(p,s,a+90);v=(u[0]+w[0]-p[0],u[1]+w[1]-p[1]);return line(u,v,w,st=st)
def axes(o,x0,x1,y0,y1): return f'\\draw[river,thick,->] {P((x0,o[1]))}--{P((x1,o[1]))};\\draw[river,thick,->] {P((o[0],y0))}--{P((o[0],y1))};'
def nx(o,v,sx=1,g=None): return ''.join(f'\\node[river,below,inner sep=2pt] at {P((o[0]+x*sx,o[1]))} {{${x}$}};' for x in v)
def ny(o,v,sy=1): return ''.join(f'\\node[river,left,inner sep=2pt] at {P((o[0],o[1]+y*sy))} {{${y}$}};' for y in v)
def curve(o,fn,a,b,n=60): return '\\draw[kd] plot[smooth] coordinates {'+' '.join(P((o[0]+x,o[1]+fn(x))) for x in [a+(b-a)*i/n for i in range(n+1)])+'};'
def inter(p,q,r,s):
    d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0]);t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d
    return (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
def circum(a,b,c):
    m,n=mid(a,b),mid(b,c);return inter(m,pol(m,1,ang(a,b)+90),n,pol(n,1,ang(b,c)+90))
def ext(a,b,d): u=ang(a,b);return pol(b,d,u)
D='\\textdegree'
