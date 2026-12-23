"""trim the open space under the two front problems just enough to bring the page back above the bottom margin"""
import sys,re,subprocess
sys.path.insert(0,'/home/claude/pr');from ed import Dec
g,d=int(sys.argv[1]),int(sys.argv[2]);D=Dec(g,d)
o=subprocess.run(['python3','/home/claude/pr/verify.py',str(g),str(d)],capture_output=True,text=True).stdout
over={}
for k,v in re.findall(r'_p(\d\d) \w+: p1 ink to ([\d.]+)in',o): over[int(k)]=max(over.get(int(k),0),float(v))
for k,v in over.items():
    t=open(D.path(k)).read();cut=(v-10.12)/2;n=[0]
    def r(m): n[0]+=1;return f'{{{float(m[1])-cut:.2f}in}}'
    a=t.index('Your turn');b=t.index('\\sep',a);seg=re.sub(r'\{((?:2|3)\.\d+)in\}',r,t[a:b]);assert n[0]==2,(k,n)
    open(D.path(k),'w').write(t[:a]+seg+t[b:]);print(k,'trimmed',round(cut,2),'in each')
