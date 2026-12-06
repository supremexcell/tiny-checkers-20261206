import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
NM=[F[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)]
T=[]
for i in range(32):
 r=i//4;c=(i%4)*2+r%2;w=[]
 for dr,dc in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a=r+dr;u=c+dc;e=r+2*dr;o=c+2*dc
  w.append(((a*4+(u-a%2)//2) if 0<=a<8 and 0<=u<8 else -1,(e*4+(o-e%2)//2) if 0<=e<8 and 0<=o<8 else -1))
 T.append(w)
P=[];Q=[]
for i in range(32):
 r=i//4;c=(i%4)*2+r%2
 P.append((0,6,12,18,28,42,64,0)[r]+(3 if c in(3,4) else 0)+(4 if r==0 else 0))
 Q.append(6 if 2<=r<=5 and 2<=c<=5 else 0)
K=175
C=[0]
L=16000
class X(Exception):pass
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+P[i]
  elif p==2:t+=K+Q[i]
  elif p==3:t-=100+P[31-i]
  elif p==4:t-=K+Q[31-i]
 return t
def jps(b,i,p,s,d,pa,ca,cp):
 st,ld=T[i][d]
 q=b[st];b[st]=0;b[i]=0;b[ld]=p
 pa=pa+(ld,);ca=ca+((st,q),)
 if (p==1 and ld//4==7) or (p==3 and ld//4==0):cp.append((pa,ca))
 else:
  f=0;k=p%2==0
  for e in (range(4) if k else (2,3) if s>0 else (0,1)):
   a,c=T[ld][e]
   if a>=0 and b[a] and (b[a]<3)!=(s>0) and c>=0 and not b[c]:
    f=1;jps(b,ld,p,s,e,pa,ca,cp)
  if not f:cp.append((pa,ca))
 b[ld]=0;b[i]=p;b[st]=q
def gen(b,s):
 cp=[];qu=[]
 for i in range(32):
  p=b[i]
  if not p or (p<3)!=(s>0):continue
  ds=range(4) if p%2==0 else (2,3) if s>0 else (0,1)
  for d in ds:
   st,ld=T[i][d]
   if st>=0 and b[st] and (b[st]<3)!=(s>0) and ld>=0 and not b[ld]:
    jps(b,i,p,s,d,(i,),(),cp)
   elif st>=0 and not b[st]:qu.append(((i,st),()))
 if cp:return sorted(cp,key=lambda x:-len(x[1]))
 return sorted(qu,key=lambda x:-(x[0][-1]//4) if s>0 else x[0][-1]//4)
def sr(b,s,d,a,be,y):
 C[0]+=1
 if C[0]>L:raise X
 g=gen(b,s)
 if not g:return -9999+y
 if d<=0:
  v=ev(b)*s
  if v>=be:return be
  if v>a:a=v
  g=[x for x in g if x[1]]
  if not g:return a
 for p,cp in g:
  pc=b[p[0]];b[p[0]]=0
  for x,q in cp:b[x]=0
  z=p[-1];b[z]=pc+1 if (pc==1 and z//4==7) or (pc==3 and z//4==0) else pc
  e=d-1 if len(g)>1 or y>24 else d
  v=-sr(b,-s,e,-be,-a,y+1)
  b[z]=0;b[p[0]]=pc
  for x,q in cp:b[x]=q
  if v>a:a=v
  if a>=be:break
 return a
def best(b,s):
 g=gen(b,s)
 if len(g)==1:return g[0][0]
 C[0]=0;bm=g[0][0]
 try:
  for d in range(1,11):
   a=-99999;cur=None
   for p,cp in g:
    pc=b[p[0]];b[p[0]]=0
    for x,q in cp:b[x]=0
    z=p[-1];b[z]=pc+1 if (pc==1 and z//4==7) or (pc==3 and z//4==0) else pc
    v=-sr(b,-s,d-1,-99999,-a,1)
    b[z]=0;b[p[0]]=pc
    for x,q in cp:b[x]=q
    if v>a:a=v;cur=p
   if cur:bm=cur
 except X:pass
 return bm
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
def bd(p):
 s=p.split();b=bytearray(32)
 m={'.':0,'b':1,'B':2,'w':3,'W':4}
 for i,ch in enumerate(s[0]):b[i]=m[ch]
 return b,1 if s[1]=='b' else -1
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,s=bd(g["position"])
  ms="".join(NM[i] for i in best(b,s))
  try:g=post("/move",{"game":g["game"],"move":ms})
  except Exception:
   try:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   except Exception:g=post("/resign",{"game":g["game"]})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
