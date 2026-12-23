import sys,pypdfium2 as P
from PIL import Image,ImageDraw
# figs.py out cols scale notes.pdf... : every drawing in the notes, cropped and tiled
o,c,sc=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);I=[]
for f in sys.argv[4:]:
    d=P.PdfDocument(f)
    for i in range(len(d)):
        pg=d[i];H=pg.get_height();B=[]
        for x in pg.get_objects(max_depth=6):
            if x.type!=2: continue
            l,b,r,t=x.get_bounds()
            if t-b>1.5 or r-l>120: B.append((H-t,H-b,l,r))
        B.sort();G=[]
        for t,b,l,r in B:
            if G and t-G[-1][1]<9: g=G[-1];g[1]=max(g[1],b);g[2]=min(g[2],l);g[3]=max(g[3],r)
            else: G.append([t,b,l,r])
        im=None
        for t,b,l,r in G:
            if b-t<22: continue
            if im is None: im=pg.render(scale=sc).to_pil().convert('RGB')
            q=im.crop((int((l-14)*sc),int((t-12)*sc),int((r+16)*sc),int((b+14)*sc)));ImageDraw.Draw(q).text((2,2),f'{f.split("/")[-1][:3]} {i+1}',fill='red');I.append(q)
w=max(i.width for i in I);rows=[I[k:k+c] for k in range(0,len(I),c)];hs=[max(i.height for i in r)+4 for r in rows]
S=Image.new('RGB',(c*(w+4),sum(hs)),'white');y=0
for r,h in zip(rows,hs):
    for k,i in enumerate(r): S.paste(i,(k*(w+4),y))
    y+=h
S.save(o);print(len(I),S.size)
