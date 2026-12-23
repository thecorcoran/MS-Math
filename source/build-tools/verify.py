"""Build one decad and compare it with the Dec 14 build. usage: verify.py GRADE DECAD [sheet ...]"""
import sys,glob,os,re,subprocess,difflib
from multiprocessing import Pool
import pdfplumber,pypdfium2 as P,numpy as np
G,D=sys.argv[1],int(sys.argv[2]);only=sys.argv[3:]
S=f'/home/claude/ms-math/source/grade{G}/decad{D:02d}';O=f'/home/claude/audit/build/grade{G}/decad{D:02d}';B=f'/home/claude/pr/build/g{G}d{D:02d}'
def ink(c):
    s=c['size'];y=c['matrix'][5];t=c['text']
    up=.73 if t in 'bdfhkl' else .69 if t.isdigit() or t.isupper() else .6 if t=='t' else .47
    return y-(.27*s if t in 'gjpqy' else 0),y+up*s
def job(a):
    f,e=a;n=os.path.basename(f)[:-4];d=f'{B}/{e}';os.makedirs(d,exist_ok=True);m=[]
    for _ in range(2 if 'notes' in n else 1):
        r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory',d,'-jobname',n,('\\def\\RiverKey{1}' if e=='key' else '')+f'\\input{{{n}.tex}}'],cwd=S,capture_output=True,text=True,errors='replace')
    if r.returncode: return [f'{n} {e} FAILED '+' '.join(re.findall(r'^!.*|^l\.\d+.*',r.stdout,re.M))[:300]]
    for w in re.findall(r'Overfull .hbox \(([\d.]+)pt',r.stdout):
        if float(w)>8.5: m.append(f'overfull {w}')
    pdf=f'{d}/{n}.pdf';old=f'{O}/{e}/{n}.pdf'
    with pdfplumber.open(pdf) as A,pdfplumber.open(old) as Q:
        if 'notes' not in n and len(A.pages)!=2: m.append(f'PAGES {len(A.pages)}')
        tx=lambda q:' '.join(q.extract_text() or '' for q in q.pages).replace(' ','')
        w=lambda q:sorted(''.join(c['text'] for c in q.chars if c['text'].strip()))
        if 'notes' not in n:
            for i,(pg,qg) in enumerate(zip(A.pages,Q.pages)):
                H=float(pg.height);a=np.array(P.PdfDocument(pdf)[i].render(scale=1).to_pil().convert('L'))<200
                r_=np.where(a.sum(1)>1)[0];bot=r_.max()/72
                if bot>10.17: m.append(f'p{i+1} ink to {bot:.2f}in')
                mn=min(c['size'] for c in pg.chars)
                if mn<11.9: m.append(f'p{i+1} type {mn:.1f}')
                import collections
                d1=collections.Counter(w(pg))-collections.Counter(w(qg));d2=collections.Counter(w(qg))-collections.Counter(w(pg))
                add=''.join(sorted(d1.elements()));gone=''.join(sorted(d2.elements()))
                exp=''.join(sorted('Decad·'+re.search(r'Decad\s*([IVX]+)',Q.pages[0].extract_text())[1]))
                if not(i==1 and add==exp and not gone) and (add or gone): m.append(f'p{i+1} text +[{add[:60]}] -[{gone[:60]}]')
                C=[(c,)+ink(c) for c in pg.chars if len(c['text'])==1 and c['text'].isalnum() and ord(c['text'])<128 and abs(c['matrix'][1])<.01]
                C.sort(key=lambda t:t[0]['x0']);hits=[]
                for x in range(len(C)):
                    c,lo,hi=C[x]
                    for y in range(x+1,len(C)):
                        z,l2,h2=C[y]
                        if z['x0']>c['x1']-.6: break
                        if abs(c['matrix'][5]-z['matrix'][5])<1: continue
                        cl=max(lo,l2)-min(hi,h2)
                        if cl<1.3: hits.append((c['text']+z['text'],round(c['x0']),round(H-c['matrix'][5]),round(cl,1)))
                bars=[(l['x0'],l['x1'],H-l['top']) for l in pg.lines+pg.rects if 3<l['x1']-l['x0']<90 and abs(l['bottom']-l['top'])<1]
                for b in bars:
                    for c,lo,hi in C:
                        if c['x0']>b[1]: break
                        if c['x1']-1>b[0] and c['x0']+1<b[1] and (-.7<lo-b[2]<.7 or -.7<b[2]-hi<.7): hits.append(('bar:'+c['text'],round(c['x0']),round(H-c['matrix'][5])))
                if hits: m.append(f'p{i+1} CLOSE {len(hits)} {hits[:4]}')
    return [f'{n} {e}: '+x for x in m]
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob(S+'/*.tex')) if not only or any(o in f for o in only)]
    J=[(f,e) for f in fs for e in (['student'] if 'notes' in f else ['student','key'])]
    with Pool(4) as p: R=[x for r in p.map(job,J,chunksize=1) for x in r]
    print(len(J),'builds;',len(R),'flags');[print(' ',x) for x in R]
