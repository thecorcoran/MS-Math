"""Last check on the saved PDFs: every page of every plate, key and notes file. usage: final_check.py"""
import glob,os,re,sys,pypdf,pypdfium2 as P,numpy as np
from multiprocessing import Pool
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
def job(f):
    n=os.path.basename(f);b=[];d=P.PdfDocument(f);notes='Notes' in n;W,H=(612,792) if notes else (1224,792)
    want=None if notes else 2 if 'Cover' in n else 240 if 'FullYear' in n else 24
    if want and len(d)!=want: b.append(f'{len(d)} pages')
    for i,pg in enumerate(d):
        if (round(pg.get_width()),round(pg.get_height()))!=(W,H): b.append(f'p{i+1} size')
        a=np.array(pg.render(scale=1).to_pil().convert('L'))<200;y=np.where(a.sum(1)>1)[0];x=np.where(a.sum(0)>1)[0]
        if len(y)==0: b.append(f'p{i+1} blank');continue
        if x.min()<30 or W-x.max()<30: b.append(f'p{i+1} side {x.min()} {W-x.max()}')
        if y.min()<30 or y.max()>(760 if notes else 732.5): b.append(f'p{i+1} top/bottom {y.min()} {y.max()}')
    if want in(24,240):   # opening sheet, plates 1 to 10, practice sheet, in that order
        for b0 in range(0,len(d),24):
            for i in(0,2,4,20,22):
                h=d[b0+i].get_textpage().get_text_range()[:400].split('\n');h=' '.join(h[:4])
                if not re.search('Opening' if i==0 else 'Practice' if i==22 else rf'Plate\s+{i//2}\b',h): b.append(f'p{b0+i+1} out of order')
    fonts=set()
    for pg in pypdf.PdfReader(f).pages:
        for k,v in (pg['/Resources'].get('/Font') or {}).items():
            v=v.get_object();fd=v.get('/FontDescriptor')
            if v['/Subtype']!='/Type3' and not(fd and any(q in fd.get_object() for q in('/FontFile','/FontFile2','/FontFile3'))): fonts.add(str(v.get('/BaseFont')))
    if fonts: b.append(f'not embedded {fonts}')
    return n,len(d),b
if __name__=='__main__':
    F=sorted(glob.glob(R+'/plates/*/*.pdf'));t=0
    with Pool(2) as p:
        for n,k,b in p.imap(job,F):
            t+=k
            if b: print(n,len(b),b[:4])
    print(len(F),'files',t,'pages')
