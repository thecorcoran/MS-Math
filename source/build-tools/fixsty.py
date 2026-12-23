"""Apply the shared print-ready layout to one decad's river.sty and riverx.sty. Safe to run twice."""
import sys,re
MARK='% ---- print-ready layout (Dec 2026)'
ADD=MARK+r'''
% fractions: more room between a tall line and its neighbours; small fractions set like the tall ones, clear of their bar
\setlength{\normallineskip}{3.5pt}\setlength{\normallineskiplimit}{2.5pt}\setlength{\lineskip}{3.5pt}\setlength{\lineskiplimit}{2.5pt}
\renewcommand{\tfrac}[2]{\dfrac{#1}{#2}}
% key drawings on the squared paper of a \gbox: column, row, code; origin at the grid's lower left, one unit a square, y up
\tikzset{kd/.style={river,very thick},kh/.style={river,thick,dashed},kl/.style={river,font=\itshape,fill=white,inner sep=1.5pt}}
\newcommand{\keygrid}[3]{\ifkey\pgfmathsetmacro{\kgx}{#1*13.55+0.55}\pgfmathsetmacro{\kgy}{#2>0 ? -22.75 : -11.35}\begin{scope}[shift={(\kgx,\kgy)}]#3\end{scope}\fi}
'''
for f in ('river.sty','riverx.sty'):
    p=f'{sys.argv[1]}/{f}';s=open(p).read()
    if MARK in s: continue
    s,n1=re.subn(r'(\\newcommand\{\\masthead\}\[4\]\{)',r'\1\\gdef\\riverdecad{#2}',s)
    a=r'Grade #1 \enspace$\cdot$\enspace Plate #2 \enspace$\cdot$\enspace Working side'
    n2=s.count(a);s=s.replace(a,r'Grade #1 \enspace$\cdot$\enspace Decad \riverdecad \enspace$\cdot$\enspace Plate #2 \enspace$\cdot$\enspace Working side')
    n3=len(re.findall(r'soft!(?:25|30)\]',s));s=re.sub(r'soft!(?:25|30)\]','soft!45]',s)
    assert n1==1 and n2==1,(p,n1,n2)
    open(p,'w').write(s.rstrip()+'\n'+ADD);print(p,'grid colours',n3)
Q=r'''\providecommand{\qlabforce}{0}
% planes: number every second line when the squares are small, so the numbers never crowd; point names sit beside their dots
\renewcommand{\qplane}[4]{\begin{scope}[shift={({#1+#3*#4},{-#2-#3*#4})}]
 \foreach \k in {-#4,...,#4}{\draw[soft!45] ({#3*\k},{-#3*#4})--({#3*\k},{#3*#4}); \draw[soft!45] ({-#3*#4},{#3*\k})--({#3*#4},{#3*\k});}
 \draw[thick,<->] ({-#3*#4-0.3},0)--({#3*#4+0.3},0); \draw[thick,<->] (0,{-#3*#4-0.3})--(0,{#3*#4+0.3});
 \foreach \k in {-#4,...,#4}{\pgfmathtruncatemacro{\qsk}{\k==0 || ((#3<0.7 || \qlabforce==1) && mod(abs(\k),2)==1)}\ifnum\qsk=0\node[below,font=\normalsize] at ({#3*\k},0) {$\k$}; \node[left,font=\normalsize] at (0,{#3*\k}) {$\k$};\fi}
 \end{scope}}
\providecommand{\qpt}{}\renewcommand{\qpt}[7]{\node[above right=0.5pt,river,fill=white,inner sep=1pt,xshift=2pt] at ({#1+#3*#4+#3*#5},{-#2-#3*#4+#3*#6}) {#7};\fill[river] ({#1+#3*#4+#3*#5},{-#2-#3*#4+#3*#6}) circle (3pt);}
'''
for f in ('river.sty','riverx.sty'):
    p=f'{sys.argv[1]}/{f}';s=open(p).read()
    if r'\newcommand{\qplane}' in s and 'planes: number every second' not in s: open(p,'w').write(s+Q)
GB=r'''% squared-paper box: the paper goes down first, so a long answer in the key covers it instead of running through it
\renewcommand{\gbox}[3]{\pgfmathsetmacro{\gbx}{#1*13.55+0.4}\pgfmathsetmacro{\gby}{#2*12.35+2.2}\pgfmathsetmacro{\gbh}{min(9.3,\backfloor-0.3-\gby)}\gridin{\gbx}{\gby}{12.3}{\gbh}
 \pgfmathsetmacro{\gbx}{#1*13.55}\pgfmathsetmacro{\gby}{#2*12.35}\pgfmathsetmacro{\pbot}{min(\gby+11.9,\backfloor)}\draw[soft!60,rounded corners=3pt] (\gbx,-\gby) rectangle ({\gbx+13.1},-\pbot);
 \ifkey\node[anchor=north west,text width=12.4cm,fill=white,inner ysep=1pt] at ({\gbx+0.3},{-\gby-0.2}) {\vspace*{2pt}#3};\else\node[anchor=north west,text width=12.4cm] at ({\gbx+0.3},{-\gby-0.2}) {#3};\fi}
'''
for f in ('river.sty','riverx.sty'):
    p=f'{sys.argv[1]}/{f}';s=open(p).read()
    if r'\newcommand{\gbox}' in s and 'squared-paper box: the paper' not in s: open(p,'w').write(s+GB)
KP=r'''% a key drawing set inside an answer: optional cm per unit, code
\providecommand{\kpic}[2][1]{\par\vspace{7pt}{\upshape\begin{tikzpicture}[x=#1cm,y=#1cm,anchor=center,text width={},align=center,inner sep=.3333em,step=1]#2\end{tikzpicture}}}
'''
for f in ('river.sty','riverx.sty'):
    p=f'{sys.argv[1]}/{f}';s=open(p).read()
    if 'providecommand{\\kpic}' not in s: open(p,'w').write(s+KP)

AX=r'''% number lines: a tick for every one, or for every five when ones would run together
\providecommand{\axmin}{0.18}
\renewcommand{\axisline}[6]{\draw[thick] (#1,-#2) -- ({#1+(#4-#3)*#5},-#2);
 \pgfmathtruncatemacro{\axs}{#5>=\axmin ? 1 : (mod(#6,5)==0 ? 5 : #6)}\pgfmathtruncatemacro{\dpa}{#3+\axs}
 \foreach \k in {#3,\dpa,...,#4}{\draw ({#1+(\k-#3)*#5},{-#2-0.1}) -- ({#1+(\k-#3)*#5},{-#2+0.1});}
 \pgfmathtruncatemacro{\dpa}{#3+#6}\foreach \k in {#3,\dpa,...,#4}{\node[below] at ({#1+(\k-#3)*#5},{-#2-0.1}) {$\k$};}}
'''
for f in ('river.sty','riverx.sty'):
    p=f'{sys.argv[1]}/{f}';s=open(p).read()
    if r'\newcommand{\axisline}' in s and 'axmin' not in s: open(p,'w').write(s+AX)

# riverfig.sty: the drawing macros alone, for the letter-size notes
s=open(f'{sys.argv[1]}/riverx.sty').read()
i=s.index(r'% a fraction bar:');body=s[i:]
drop=[r'\newcommand{\turn}',r'\newcommand{\backhead}',r'\newcommand{\openmast}',r'\newcommand{\drillmast}',r'\newcommand{\backplain}']
body=re.sub(r'\\setlength\{\\normallineskip\}.*\n','',body);body=re.sub(r'\\renewcommand\{\\tfrac\}.*\n','',body)
head=r"""\NeedsTeXFormat{LaTeX2e}\ProvidesPackage{riverfig}
% drawing macros for the teacher's notes, made from riverx.sty by the print-ready build; do not edit by hand
\RequirePackage{tikz}\RequirePackage{xcolor}
\definecolor{river}{HTML}{2F4F5F}\definecolor{soft}{HTML}{6B6B6B}\definecolor{groupfill}{HTML}{DCE6EA}
\newif\ifkey\keytrue\def\backfloor{23.25}\def\qlabforce{1}\def\axmin{0.34}\usetikzlibrary{backgrounds}
"""
tail=r"""
% drawing on squared paper, cut to size: scale, code (one unit a square)
\newcommand{\gfig}[2]{\par\nobreak\vspace{3pt}\nobreak{\upshape\small\begin{tikzpicture}[x=#1cm,y=#1cm,step=1]#2
 \begin{scope}[on background layer]\draw[soft!40,step=1] (current bounding box.south west) grid (current bounding box.north east);\end{scope}\end{tikzpicture}}\par\smallskip}
% drawing on plain paper
\newcommand{\pfig}[2]{\par\nobreak\vspace{3pt}\nobreak{\upshape\small\begin{tikzpicture}[x=#1cm,y=#1cm,step=1]#2\end{tikzpicture}}\par\smallskip}
"""
open(f'{sys.argv[1]}/riverfig.sty','w').write(head+body+tail)
