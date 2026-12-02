import sys,glob,subprocess,pdfplumber,pypdfium2 as p,numpy as np
fs=sys.argv[1:] or sorted(glob.glob('g6h_p*.tex'))
for t in fs:
    f=t[:-4]
    for e in ('student','key'):
        s=('\\def\\RiverKey{1}' if e=='key' else '')+'\\input{'+t+'}'
        r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory',e,'-jobname',f,s],capture_output=True,text=True)
        if r.returncode: print(f,e,'FAILED'); continue
        pdf=f'{e}/{f}.pdf'
        with pdfplumber.open(pdf) as P: mn=min(c['size'] for pg in P.pages for c in pg.chars); n=len(P.pages)
        d=p.PdfDocument(pdf); bot=[]
        for i in range(len(d)):
            a=np.array(d[i].render(scale=0.5).to_pil().convert('L')); rr=np.where((a<200).sum(1)>2)[0]; bot.append(round(rr.max()/36,2))
        flag='' if n==2 and max(bot)<=10.15 and mn>=11.95 else '  <-- CHECK'
        print(f,e,n,'pages bottom',bot,'min',round(mn,1),flag)
