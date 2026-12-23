# the eleven cube nets, each proved by folding
def folds(cells):
    cells=set(cells);st=next(iter(cells));seen={st:((0,0,1),(1,0,0),(0,1,0))}
    q=[st];neg=lambda v:tuple(-a for a in v)
    while q:
        c=q.pop();n,r,u=seen[c]
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            e=(c[0]+dx,c[1]+dy)
            if e in cells and e not in seen:
                if dx==1:o=(r,neg(n),u)
                elif dx==-1:o=(neg(r),n,u)
                elif dy==1:o=(u,r,neg(n))
                else:o=(neg(u),r,n)
                seen[e]=o;q.append(e)
    return len(seen)==6 and len({v[0] for v in seen.values()})==6
def canon(c):
    b=[]
    for f in(0,1):
        for r in range(4):
            c=[(y,-x) for x,y in c];mx=min(x for x,_ in c);my=min(y for _,y in c);b.append(tuple(sorted((x-mx,y-my) for x,y in c)))
        c=[(-x,y) for x,y in c]
    return min(b)
S={((0,0),)}
for _ in range(5):S={canon(list(s)+[(x+a,y+b)]) for s in S for x,y in s for a,b in((1,0),(-1,0),(0,1),(0,-1)) if (x+a,y+b) not in s}
N=sorted(s for s in S if folds(s))
if __name__=='__main__':
    print(len(S),len(N))
    out=[]
    for i,n in enumerate(N):
        w=max(x for x,_ in n)+1;h=max(y for _,y in n)+1
        if h>w:n=[(y,x) for x,y in n];w,h=h,w
        ox=[0,3,6,9][i%4]+(3-w/2)/2;oy=[5.5,3,0.5][i//4]
        out.append(' '.join(f'\\draw[kd,thick] ({ox+x/2:g},{oy+y/2:g}) rectangle +(0.5,0.5);' for x,y in n))
    open('/home/claude/pr/nets.tex','w').write('\n'.join(out))
