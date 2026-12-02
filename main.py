import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
NB=[[-1]*4 for _ in range(32)];JP=[[None]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for d in range(4):
  dr=-1 if d<2 else 1;df=-1 if d%2==0 else 1;a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:NB[i][d]=a*4+(b-(a&1))//2
for i in range(32):
 for d in range(4):
  j=NB[i][d]
  if j>=0 and NB[j][d]>=0:JP[i][d]=(j,NB[j][d])
PM=[0]*32;PK=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);PM[i]=r*6+(4 if 2<=f<=5 else 0)+(2 if r==0 else 0);PK[i]=8-abs(f-3)-abs(r-3)
Z=[(i*0x9E3779B97F4A7C15+9)&((1<<64)-1)for i in range(160)]
H=[0];N=[0];TT={};BUD=12000
class X(Exception):pass
def ds(p):return (2,3) if p==1 else (0,1) if p==-1 else range(4)
def s2(x):
 f=ord(x[0])-97;r=int(x[1])-1;return r*4+(f-(r&1))//2
def cp(b,s,q,pa,tk,ou):
 p=b[q];f=0
 for d in ds(p):
  j=JP[q][d]
  if j:
   o,l=j
   if b[o]*s<0 and not b[l]:
    f=1;v=b[o];b[o]=0;b[q]=0;c=(p==1 and l>27) or (p==-1 and l<4);b[l]=2*s if c else p
    if c:ou.append((pa+(l,),tk+((o,v),)))
    else:cp(b,s,l,pa+(l,),tk+((o,v),),ou)
    b[l]=0;b[o]=v;b[q]=p
 if not f and tk:ou.append((pa,tk))
def gn(b,s):
 o=[]
 for i in range(32):
  if b[i]*s>0:cp(b,s,i,(i,),(),o)
 if o:return o
 m=[]
 for i in range(32):
  p=b[i]
  if p*s>0:
   for d in ds(p):
    j=NB[i][d]
    if j>=0 and not b[j]:m.append(((i,j),()))
 return m
def do(b,m):
 p=b[m[0][0]];b[m[0][0]]=0;H[0]^=Z[m[0][0]*5+p+2]
 for c,v in m[1]:b[c]=0;H[0]^=Z[c*5+v+2]
 t=m[0][-1];w=(2 if p>0 else -2) if (p==1 and t>27) or (p==-1 and t<4) else p;b[t]=w;H[0]^=Z[t*5+w+2];return p,w
def un(b,m,p,w):
 t=m[0][-1];b[t]=0;H[0]^=Z[t*5+w+2]
 for c,v in m[1]:b[c]=v;H[0]^=Z[c*5+v+2]
 b[m[0][0]]=p;H[0]^=Z[m[0][0]*5+p+2]
def ev(b,s):
 t=0
 for i,v in enumerate(b):
  if v:
   if v>0:t+=(100 if v==1 else 175)+(PM[i] if v==1 else PK[i])
   else:t-=(100 if v==-1 else 175)+(PM[31-i] if v==-1 else PK[31-i])
 return t*s
def sr(b,s,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise X
 if nc>=40:return 0
 ms=gn(b,s)
 if not ms:return -99999+pl
 if d<=0:
  if not ms[0][1]:return ev(b,s)
  for m in ms:
   p,w=do(b,m);v=-sr(b,-s,0,-be,-a,pl+1,0);un(b,m,p,w)
   if v>=be:return be
   if v>a:a=v
  return a
 k=(H[0],s);y=TT.get(k);tm=None
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1 and y[1]<=a:return y[1]
  if y[2]==2 and y[1]>=be:return y[1]
  tm=y[3]
 def ky(m):
  q=0
  if m[0]==tm:q+=1000
  for _,v in m[1]:q+=30 if abs(v)==2 else 10
  if (m[0][-1]>27 and b[m[0][0]]==1) or (m[0][-1]<4 and b[m[0][0]]==-1):q+=5
  return -q
 ms.sort(key=ky);o=a;best=-10**9;bm=None
 for m in ms:
  p,w=do(b,m);v=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1);un(b,m,p,w)
  if v>best:best=v;bm=m[0]
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,best,0 if best>o and best<be else 1 if best<=o else 2,bm)
 return best
def rt(b,s,lg,nc):
 if len(lg)==1:return lg[0]
 H[0]=0
 for i,v in enumerate(b):
  if v:H[0]^=Z[i*5+v+2]
 ms=[]
 for x in lg:
  pa=tuple(s2(x[i:i+2]) for i in range(0,len(x),2));tk=[]
  for a,c in zip(pa,pa[1:]):
   if abs(c//4-a//4)==2:j=(a+c)//2;tk.append((j,b[j]))
  ms.append((x,(pa,tuple(tk))))
 ms.sort(key=lambda t:-len(t[1][1]));N[0]=0;d=1;best=lg[0]
 while d<=16:
  try:
   a=-10**9;sc=[]
   for x,m in ms:
    p,w=do(b,m);v=-sr(b,-s,d-1,-10**9,-a,1,0 if m[1] else nc+1);un(b,m,p,w);sc.append((v,x,m))
    if v>a:a=v
   sc.sort(key=lambda t:-t[0]);ms=[(x,m) for _,x,m in sc];best=ms[0][0]
  except X:break
  d+=1
 return best
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except u.HTTPError:sys.exit(p)
def parse(pos):
 t=pos.split();bd=[0]*32
 for i,ch in enumerate(t[0]):bd[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return bd,int(t[2])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,nc=parse(g["position"]);g=post("/move",{"game":g["game"],"move":rt(b,1 if g["colour"]=="black" else -1,g["legal_moves"],nc)})
