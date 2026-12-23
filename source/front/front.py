"""Front matter and full-year books. usage: front.py OUTDIR [grade ...]
Per grade: a 17x11 cover sheet (cover; copyright and printing guide on its back), and the parent's book:
the ten decads' notes in one letter-size file with a cover, contents, and one run of page numbers.
The cover is a file of its own, so a change to it never means saving the large plate files again."""
import sys,os,re,glob,subprocess,shutil
from math import sin,pi
import pypdf
ROOT=os.path.abspath(os.path.dirname(__file__)+'/../..');OUT=os.path.abspath(sys.argv[1]);G=sys.argv[2:] or list('6789')+['10']
COPY=r'Copyright \copyright\ 2026 Jonathan M.\ Corcoran'   # settled with Jon, December 22, 2026
TERMS=r'''. All rights reserved.\par\medskip
You may print and copy these pages for the children of your own family. Please do not give away, share, post or sell copies, on paper or as files.'''
R='I II III IV V VI VII VIII IX X'.split()
def titles(g):
    T=[]
    for d in range(1,11):
        t=open(glob.glob(f'{ROOT}/source/grade{g}/decad{d:02d}/*_open.tex')[0]).read()
        m=re.search(r'\\openmast\{\d+\}\{[IVX]+\}\{Opening\}\{(.*)\}',t);T.append(m[1])
    return T
SQ={'6':'Decad IX, plate 1','7':'Decad III, plate 6','8':'Decad I, plate 3','9':'Decad I, plate 2','10':'Decad I, plate 1'}
PRE=r'''\usepackage[T1]{fontenc}\usepackage{amsmath,amssymb}\usepackage{mathpazo}\usepackage{textcomp}\usepackage{tikz}\usepackage{xcolor}\usepackage{enumitem}\linespread{1.08}\hyphenpenalty=10000\exhyphenpenalty=10000
\definecolor{river}{HTML}{2F4F5F}\definecolor{soft}{HTML}{6B6B6B}\pagestyle{empty}\setlength{\parindent}{0pt}
\newcommand{\hd}[1]{{\Large\scshape\color{river}#1}\par\vspace{-4pt}{\color{river}\rule{\linewidth}{0.4pt}}\par\vspace{5pt}}
'''
def curve(xs,f): return ' '.join(f'({x:.2f},{f(x):.3f})' for x in xs)
def tex(name,s):
    os.makedirs(OUT,exist_ok=True);open(f'{OUT}/{name}.tex','w').write(s)
    for _ in range(2):
        r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',name+'.tex'],cwd=OUT,capture_output=True,text=True,errors='replace')
        assert r.returncode==0,re.findall(r'(?m)^!.*|^l\.\d+.*',r.stdout)
    for w in re.findall(r'Overfull.*',r.stdout): print(name,w)
def rights(g,book): return rf'''\hd{{The River, Grade {g}}}
{book}\par\medskip {COPY}{TERMS}\par\medskip
Print edition, December 2026\par\medskip
Older authors are quoted from translations in the public domain. Each quotation is cited on its plate.\par'''
def cover(g,key=False):
    T=titles(g);k='Answer key' if key else 'Plates'
    f=lambda x:-.75*sin(2*pi*(x-1.2)/3.0-pi/2)   # bends at the ten marks
    s=r'\begin{tikzpicture}[x=1in,y=1in]\path[use as bounding box] (0,-2.6) rectangle (15.8,2.6);'
    xs=[.15+i*15.5/300 for i in range(301)]
    s+=r'\draw[river,line width=3pt] plot[smooth] coordinates {'+curve(xs,f)+'};'
    for i,t in enumerate(T):
        x=1.2+i*1.5;y=f(x);up=y>0
        s+=rf'\fill[white] ({x},{y:.3f}) circle (0.11);\draw[river,line width=1.6pt] ({x},{y:.3f}) circle (0.11);'
        s+=rf'\node[anchor={"south" if up else "north"},text width=2.3in,align=center] at ({x},{y+(.2 if up else -.2):.3f}) {{{{\color{{river}}\large\scshape {R[i].lower()}}}\\[1pt]\large {t}}};'
    s+=r'\end{tikzpicture}'
    n=pages(g)
    guide=rf'''\hd{{How to print this book}}
\begin{{enumerate}}[leftmargin=1.6em,itemsep=7pt]
\item \textbf{{Paper.}} 11 by 17 inches (tabloid, also called ledger), printed on both sides. A sturdy white paper, 24 to 32 lb, stands up to erasing and does not let the back show through.
\item \textbf{{Sides.}} Choose \emph{{flip on short edge}}, so that a sheet turns like the page of a book.
\item \textbf{{Size.}} Choose \emph{{actual size}} or 100\%, never \emph{{fit to page}}. The squares on the plates are meant to be true centimetres.
\item \textbf{{Color.}} Black and white is fine.
\item \textbf{{Try one sheet.}} Print {SQ[g]}. Turn it over and lay a ruler on the squared paper: ten squares should measure 10 cm. See that the pale lines show and that nothing is cut off at the edges.
\item \textbf{{Print a decad at a time.}} One decad is 12 sheets: the opening sheet, ten plates, and a practice sheet. The year is 120 sheets, and this cover.
\end{{enumerate}}
A home printer that takes only letter paper will not do for the plates: shrunk to fit, the type is too small and the squares are no longer centimetres. A print shop can print them from the file.'''
    books=rf'''\hd{{What goes with it}}
\textbf{{The teacher's notes}} are the one book a parent needs: every answer, with its drawing beside it, the history, and what to talk over. They are letter size, {n} pages, printed on both sides, \emph{{flip on long edge}}.\par\medskip
\textbf{{The answer key}} is an extra. It shows the same plates with the answers in place. Keep it on a screen, or print a sheet now and then to lay a true-size drawing over a child's work.'''
    tex(f'River_G{g}_Cover_{"AnswerKey" if key else "Plates"}',r'\documentclass[12pt]{article}\usepackage[paperwidth=17in,paperheight=11in,hmargin=0.6in,top=0.6in,bottom=0.9in]{geometry}'+PRE+r'\begin{document}'+rf'''
\begin{{center}}\vspace*{{.7in}}{{\color{{soft}}\large\scshape the curriculum of the river}}\par\vspace{{14pt}}
{{\fontsize{{64}}{{70}}\selectfont\color{{river}} Grade {g}}}\par\vspace{{10pt}}{{\LARGE {k}}}\par\vspace{{.1in}}
{s}\par\vspace{{.05in}}{{\large ten decads, one hundred plates}}\par\vspace{{.3in}}{{\Large Jonathan M.\ Corcoran}}\end{{center}}
\newpage\large
\begin{{minipage}}[t]{{9.1in}}{guide}\end{{minipage}}\hfill\begin{{minipage}}[t]{{5.6in}}{books}\par\vspace{{.45in}}
{rights(g,'Plates for ten decads'+(', with answers' if key else ', with opening and practice sheets'))}\end{{minipage}}
\end{{document}}''')
def notes(g): return sorted(glob.glob(f'{ROOT}/plates/grade{g}/River_G{g}_Decad*_TeacherNotes.pdf'))
def pages(g): return 2+sum(len(pypdf.PdfReader(f).pages) for f in notes(g))
def book(g):
    T=titles(g);p=3;rows='';inc=''
    for i,f in enumerate(notes(g)):
        n=len(pypdf.PdfReader(f).pages);c=f'n{i+1}.pdf';shutil.copy(f,f'{OUT}/{c}')
        rows+=rf'\leavevmode{{\color{{river}}{R[i]}}} & {T[i]} & {p}\\[7pt]'
        inc+=rf'\includepdf[pages=-,trim=0 58 0 0,clip,noautoscale,offset=0 29,pagecommand={{\thispagestyle{{nb}}\gdef\dd{{{R[i]}}}}}]{{{c}}}'+'\n';p+=n
    f=lambda y:.35*sin(2*pi*y/1.3);ys=[i*4.6/150 for i in range(151)]
    riv=r'\begin{tikzpicture}[x=1in,y=1in]\draw[river,line width=2.5pt] plot[smooth] coordinates {'+' '.join(f'({y*1.3:.2f},{.32*sin(2*pi*y/1.15):.3f})' for y in ys)+r'};\end{tikzpicture}'
    tex(f'River_G{g}_FullYear_TeacherNotes',r'\documentclass[12pt]{article}\usepackage[letterpaper,margin=1in,footskip=30pt]{geometry}'+PRE+r'\usepackage{pdfpages}\usepackage{fancyhdr}'+
     rf'\fancypagestyle{{nb}}{{\fancyhf{{}}\renewcommand{{\headrulewidth}}{{0pt}}\fancyfoot[C]{{\small\color{{soft}}Grade {g} \enspace$\cdot$\enspace Decad \dd\enspace$\cdot$\enspace \color{{black}}\thepage}}}}'+r'\begin{document}'+rf'''
\begin{{center}}\vspace*{{1.4in}}{{\color{{soft}}\large\scshape the curriculum of the river}}\par\vspace{{18pt}}
{{\fontsize{{54}}{{60}}\selectfont\color{{river}} Grade {g}}}\par\vspace{{14pt}}{{\LARGE Teacher's notes}}\par\vspace{{.6in}}{riv}\par\vspace{{.6in}}
{{\large The one book a parent needs:\\every answer, with its drawing beside it}}\par\vspace{{1.3in}}{{\Large Jonathan M.\ Corcoran}}\end{{center}}
\newpage \hd{{The ten decads}}\begin{{tabular}}{{@{{}}p{{.5in}}p{{5.2in}}r@{{}}}}{rows}\end{{tabular}}\par\vspace{{.25in}}
\hd{{How to print this book}} Letter paper, both sides, \emph{{flip on long edge}}, \emph{{actual size}}. Black and white is fine. The plates are a separate file, and their printing guide is on the back of their cover.\par\vfill
{rights(g,"Teacher's notes for ten decads")}
\newpage {inc}\end{{document}}''')
    pdf=f'{OUT}/River_G{g}_FullYear_TeacherNotes.pdf'
    r=pypdf.PdfReader(pdf);w=pypdf.PdfWriter(clone_from=r);w.add_outline_item('Contents',1);q=2
    for i,x in enumerate(notes(g)): w.add_outline_item(f'Decad {R[i]}',q);q+=len(pypdf.PdfReader(x).pages)
    assert q==len(r.pages);w.write(pdf);print(g,'notes',q)
for g in G:
    for key in(0,1): cover(g,key)
    book(g)
