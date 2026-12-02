import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def q(s):return chr(97+(s&3)*2+((s>>2)&1))+str((s>>2)+1)
ST=[[-1]*4 for _ in range(32)]
JU=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d&1==0 else 1
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:ST[s][d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:JU[s][d]=x*4+(y>>1)
MV=[0]*32;KV=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MV[s]=100+v;KV[s]=175+3*(min(f,7-f)+min(r,7-r))-6
Z=100000
D=30000
N=0
TT={}
KL=[[0,0]for _ in range(64)]
CR=[15,0xF0000000]
class A(Exception):pass
def R(k,s):return(0,3)if k else(0,1)if s==0 else(2,3)
def J(f0,s,kg,d0,d1,occ,th,cap,cr,out):
 y=0
 for d in range(d0,d1+1):
  l=JU[s][d]
  if l<0 or occ>>l&1:continue
  m=ST[s][d]
  if not th>>m&1:continue
  y=1;c=cap|(1<<m)
  if not kg and cr>>l&1:out.append((f0,l,c,1))
  else:J(f0,l,kg,d0,d1,occ^(1<<m),th^(1<<m),c,cr,out)
 if not y and cap:out.append((f0,s,cap,0))
def G(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;occ=B|W;cr=CR[s];cp=[];mv=[]
 m=us
 while m:
  b=m&-m;p=b.bit_length()-1;m^=b
  kg=K>>p&1;d0,d1=R(kg,s)
  J(p,p,kg,d0,d1,occ^(1<<p),th,0,cr,cp)
  if not cp:
   for d in range(d0,d1+1):
    t=ST[p][d]
    if t>=0 and not occ>>t&1:mv.append((p,t,0,1 if not kg and cr>>t&1 else 0))
 return (cp,1)if cp else(mv,0)
def E(B,W,K):
 v=0;p=0;m=B
 while m:
  b=m&-m;x=b.bit_length()-1;m^=b
  if K>>x&1:v+=KV[x];p+=175
  else:v+=MV[x];p+=100
 m=W
 while m:
  b=m&-m;x=b.bit_length()-1;m^=b;x=31-x
  if K>>(31-x)&1:v-=KV[x];p-=175
  else:v-=MV[x];p-=100
 return v+p*(24-(B.bit_count()+W.bit_count()))//96
def S(B,W,K,s,d,a,b,ply):
 global N;N+=1
 if N>D:raise A
 k=B|(W<<32)|(K<<64)|(s<<96)
 e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 mv,cp=G(B,W,K,s)
 if not mv:return ply-Z
 if d<=0 and not cp:return E(B,W,K) if s==0 else-E(B,W,K)
 bt=None;bv=-Z;fl=2
 mv.sort(key=lambda m:-(m[2].bit_count()*4+m[3]))
 for j in KL[ply]:
  if j and j in mv:mv.remove(j);mv.insert(0,j)
 if e and e[3]in mv:mv.remove(e[3]);mv.insert(0,e[3])
 for f,t,cp,cr in mv:
  if s==0:nB=B^(1<<f)|(1<<t);nW=W&~cp
  else:nW=W^(1<<f)|(1<<t);nB=B&~cp
  nK=K&~(1<<f)
  if K>>f&1 or cr:nK|=1<<t
  nK&=~cp
  v=-S(nB,nW,nK,1-s,d-1,-b,-a,ply+1)
  if v>bv:bv=v;bt=(f,t,cp,cr)
  if bv>a:a=bv
  if a>=b:
   fl=1
   if not cp:KL[ply][1]=KL[ply][0];KL[ply][0]=(f,t,cp,cr)
   break
 TT[k]=(d,fl,bv,bt)
 return bv
def P(f,t,cp,kg,d0,d1,occ,cr,pa):
 if not cp:return pa if pa[-1]==t else None
 for d in range(d0,d1+1):
  l=JU[f][d]
  if l<0 or occ>>l&1:continue
  m=ST[f][d]
  if not cp>>m&1:continue
  if not kg and cr>>l&1:
   if l==t:return pa+[l]
  else:
   r=P(l,t,cp^(1<<m),kg,d0,d1,occ^(1<<m),cr,pa+[l])
   if r:return r
def root(B,W,K,s):
 mv,cp=G(B,W,K,s)
 if len(mv)==1:return mv[0]
 global N;N=0;bt=mv[0];k=B|(W<<32)|(K<<64)|(s<<96)
 try:
  for d in range(1,11):
   S(B,W,K,s,d,-Z,Z,0)
   e=TT.get(k)
   if e and e[3]:bt=e[3]
 except A:pass
 return bt
def parse(p):
 B=W=K=0
 for i,c in enumerate(p.split()[0]):
  if c in'bB':B|=1<<i
  if c in'wW':W|=1<<i
  if c in'BW':K|=1<<i
 return B,W,K
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  B,W,K=parse(g["position"]);s=0 if g["position"].split()[1]=="b" else 1
  f,t,cp,cr=root(B,W,K,s)
  if cp:
   kg=K>>f&1;d0,d1=R(kg,s)
   pa=P(f,t,cp,kg,d0,d1,(B|W)^(1<<f),CR[s],[f])
  else:pa=[f,t]
  mv="".join(q(x) for x in pa)
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
