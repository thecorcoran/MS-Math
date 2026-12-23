"""Edits for the print-ready build. Every edit must match exactly once; each key drawing also goes into the notes."""
import re,glob
class Dec:
    def __init__(s,g,d):
        s.dir=f'/home/claude/ms-math/source/grade{g}/decad{d:02d}/'
        s.pre=sorted(glob.glob(s.dir+'*_p01.tex'))[0].split('/')[-1][:-8]
        p=s.path('notes');t=open(p).read()
        if '{riverfig}' not in t:
            t=t.replace('\\usepackage{enumitem}','\\usepackage{enumitem}\n\\usepackage{riverfig}',1)
            m=re.search(r'\\subsection\*\{What to have on hand\}',t)
            a='\\subsection*{Where the answers are}\nEvery answer is in these notes, with its drawing where the problem asks for one. Drawings here are reduced. The answer key, on full-size plates, is there if you would like to lay a drawing over your student\'s own.\n\n'
            assert m,p;t=t[:m.start()]+a+t[m.start():];open(p,'w').write(t)
    def path(s,k): return s.dir+(f'{s.pre}_p{k:02d}.tex' if isinstance(k,int) else f'{s.pre}_{k}.tex')
    def sub(s,k,a,b,n=1):
        t=open(s.path(k)).read()
        assert t.count(a)==n,(s.path(k),a[:70],t.count(a));open(s.path(k),'w').write(t.replace(a,b))
    def fig(s,k,n,code):
        """put a drawing after item n of plate k's notes"""
        t=open(s.path('notes')).read();m=list(re.finditer(r'\\plate\{(\d+)\}',t))
        i=next(j for j,x in enumerate(m) if int(x[1])==k);a=m[i].start();b=m[i+1].start() if i+1<len(m) else len(t)
        d=0;c=0
        for x in re.finditer(r'\\begin\{(?:enumerate|itemize)\}|\\end\{(?:enumerate|itemize)\}|\\item\b',t[a:b]):
            if x[0].startswith('\\begin'): d+=1
            elif x[0].startswith('\\end'):
                d-=1
                if d==0 and c==n: break
            elif d==1:
                c+=1
                if c==n+1: break
        else: raise AssertionError((k,n,'item not found'))
        p=a+x.start();open(s.path('notes'),'w').write(t[:p].rstrip()+'\n'+code.strip()+'\n'+t[p:])
    def paper(s,k,cell,col=0):
        """smaller squares in a row-0 squared box, so that the drawing asked for fits"""
        p=s.path(k);t=open(p).read();m=re.search(r'(?m)^\\gbox\{%d\}\{0\}\{(.*)\}$'%col,t);assert m,(p,'gbox')
        x=col*13.55
        open(p,'w').write(t[:m.start()]+f'\\gridin[{cell}]{{{x+.4:g}}}{{2.2}}{{12.3}}{{9.3}}\n\\panel{{{x:g}}}{{0}}{{13.1}}{{11.9}}{{{m[1]}}}'+t[m.end():])
    def key(s,k,col,row,code,n=None,scale=.48,notes=True,cell=1):
        if cell!=1:
            s.paper(k,cell,col);t=open(s.path(k)).read()
            open(s.path(k),'w').write(t.replace('\\end{backpic}',f'\\keygrid{{{col}}}{{{row}}}{{\\begin{{scope}}[{"shift={(0,-0.1)}," if cell==.4 else ""}scale={cell}]{code.strip()}\\end{{scope}}}}\n\\end{{backpic}}'))
            if notes: s.fig(k,n or 6+col+3*row,f'\\gfig{{{round(scale*cell,3)}}}{{{code.strip()}}}')
            return
        return s.key1(k,col,row,code,n,scale,notes)
    def key1(s,k,col,row,code,n=None,scale=.48,notes=True):
        """a drawing on box (col,row)'s squared paper, in the key and in the notes"""
        t=open(s.path(k)).read();tag=f'\\keygrid{{{col}}}{{{row}}}{{'
        assert t.count('\\end{backpic}')==1,(s.path(k),'no backpic');assert tag not in t,(k,tag)
        open(s.path(k),'w').write(t.replace('\\end{backpic}',tag+code.strip()+'}\n\\end{backpic}'))
        if notes: s.fig(k,n or 6+col+3*row,f'\\gfig{{{scale}}}{{{code.strip()}}}')
    def ans(s,k,old,pic,scale=None,n=None):
        """append \\kpic[..]{..} to an exact answer; same drawing in the notes"""
        t=open(s.path(k)).read();assert t.count(old)==1,(k,old[:50],t.count(old));i=t.index(old)
        if n is None: n=int([m for m in re.finditer(r'\\(?:turn|bx|prob)\{(\d+)\.?\}',t[:i])][-1][1])
        s.sub(k,old,old[:-1]+pic+'}')
        m=re.match(r'\\kpic(?:\[([\d.]+)\])?\{(.*)\}$',pic,re.S);u=float(m[1] or 1)
        s.fig(k,n,f'\\pfig{{{scale or round(.75*u,3)}}}{{{m[2]}}}')
    def code(s,k,c,figs=()):
        """raw key code before \\end{backpic}; figs = [(item, scale, code)] for the notes"""
        t=open(s.path(k)).read();assert t.count('\\end{backpic}')==1
        open(s.path(k),'w').write(t.replace('\\end{backpic}','\\ifkey '+c.strip()+'\\fi\n\\end{backpic}'))
        for n,sc,f in figs: s.fig(k,n,f'\\pfig{{{sc}}}{{{f}}}')
    def keyed(s,k):
        """the back's existing \\ifkey ... \\fi code"""
        t=open(s.path(k)).read();b=t[t.index('\\begin{backpic}'):];i=b.rindex('\n\\ifkey')+7;return b[i:b.index('\\fi',i)].strip()
    def note(s,k,text):
        t=open(s.path('notes')).read();m=list(re.finditer(r'\\plate\{(\d+)\}',t))
        i=next(j for j,x in enumerate(m) if int(x[1])==k);a=m[i].start();b=m[i+1].start() if i+1<len(m) else len(t)
        b=t.find('\\section*{The 28 practice problems}',a,b) if t.find('\\section*{The 28 practice problems}',a,b)>0 else b;seg=t[a:b];assert '{To think about.}' not in seg and '\\think' not in seg,(k,'already labeled')
        e=seg.rfind('\\end{enumerate}');assert e>0;e+=len('\\end{enumerate}')
        open(s.path('notes'),'w').write(t[:a]+seg[:e]+'\n\\textit{To think about.} '+text.strip()+('' if seg[e:].startswith('\n\n') or not seg[e:].strip() else '\n')+seg[e:]+t[b:])

    def labels(s):
        """one form for the discussion answers' label"""
        p=s.path('notes');t=open(p).read()
        t=t.replace(r'\emph{To think about} (why 12): a',r'\emph{To think about.} Why 12: a')
        t,n=re.subn(r'(?m)^(?:\\emph\{To think about[.:]\}|\\textit\{To think about:\}|\\textbf\{To think about\.\}|To think about:) ?(.)',lambda m:r'\textit{To think about.} '+m[1].upper(),t)
        open(p,'w').write(t);return n

    def hist(s,H):
        """a History paragraph after The point, in notes that had none"""
        p=s.path('notes');t=open(p).read();assert '\\newcommand{\\hist}' not in t,p
        t=t.replace(r'\newcommand{\point}',r'\newcommand{\hist}{\par\textbf{History.}\enspace}'+'\n'+r'\newcommand{\point}',1)
        for k,x in H.items():
            i=t.index(f'\\plate{{{k}}}');j=t.index('\\watch',i);assert '\\plate' not in t[i+5:j],k
            t=t[:j]+'\\hist '+x.strip()+'\n'+t[j:]
        open(p,'w').write(t)
