import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
B=15000;K=185;M=100000
F=[i%4*2+(i//4&1)for i in range(32)]
R=[i//4 for i in range(32)]
N=[];J=[]
for s in range(32):
 r,f=R[s],F[s]
 N.append([((r+d)*4+(f+e)//2,d)for d in(-1,1)for e in(-1,1)if 0<=r+d<8 and 0<=f+e<8])
 J.append([((r+d)*4+(f+e)//2,(r+2*d)*4+(f+2*e)//2,d)for d in(-1,1)for e in(-1,1)if 0<=r+2*d<8 and 0<=f+2*e<8])
A=[0,1,3,6,10,15,26,0]
P=[A[R[s]]+min(F[s],7-F[s],2)*2+6*(R[s]==0 and F[s]%7==0)for s in range(32)]
G=[12-abs(2*F[s]-7)-abs(2*R[s]-7)for s in range(32)]
T={};L=[[0,0]for _ in range(16)];H=[0]*2048;D=[0]
X=Exception
def bits(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def jp(s,k,om,ok,em,ek,oc,pa,ou,bl):
 f=False
 for m,l,d in J[s]:
  if(k or(d>0)==bl)and(em|ek)>>m&1 and not oc>>l&1:
   f=True;a=om^(1<<s)*(not k);z=ok^(1<<s)*k
   v=em&~(1<<m);w=ek&~(1<<m)
   if not k and R[l]==7*bl:ou.append(tuple(pa+[l]))
   else:
    if k:z|=1<<l
    else:a|=1<<l
    jp(l,k,a,z,v,w,a|z|v|w,pa+[l],ou,bl)
 if not f and len(pa)>1:ou.append(tuple(pa))
def gn(bm,bk,wm,wk,bl):
 om,ok,em,ek=((wm,wk,bm,bk),(bm,bk,wm,wk))[bl];oc=bm|bk|wm|wk;cp=[]
 for s in bits(om|ok):jp(s,(ok>>s)&1,om,ok,em,ek,oc,[s],cp,bl)
 if cp:return cp
 return[(s,t)for s in bits(om|ok)for t,d in N[s]if((ok>>s)&1 or(d>0)==bl)and not oc>>t&1]
def ap(bm,bk,wm,wk,mv,bl):
 s,e=mv[0],mv[-1]
 om,ok,em,ek=((wm,wk,bm,bk),(bm,bk,wm,wk))[bl]
 if(ok>>s)&1:ok^=1<<s|1<<e
 else:
  om^=1<<s
  if R[e]==7*bl:ok|=1<<e
  else:om|=1<<e
 for a,b in zip(mv,mv[1:]):
  if R[b]-R[a]in(-2,2):
   m=(R[a]+R[b])//2*4+(F[a]+F[b])//4;em&=~(1<<m);ek&=~(1<<m)
 return(om,ok,em,ek)if bl else(em,ek,om,ok)
def ev(bm,bk,wm,wk,bl,nm):
 s=(bm.bit_count()-wm.bit_count())*100+(bk.bit_count()-wk.bit_count())*K
 for x in bits(bm):s+=P[x]
 for x in bits(wm):s-=P[31-x]
 for x in bits(bk):s+=G[x]
 for x in bits(wk):s-=G[x]
 n=(bm|bk|wm|wk).bit_count();s+=s*(24-n)//80;s+=nm if bl else-nm
 return s if bl else-s
def od(mv,tt,pl,bl):
 v=sum(R[b]-R[a]in(-2,2)for a,b in zip(mv,mv[1:]))*1000+len(mv)*200
 if mv==tt:v+=100000
 elif mv in L[pl]:v+=1500
 return-(v+H[1024*bl+mv[0]*32+mv[-1]])
def qs(bm,bk,wm,wk,bl,al,be,pl,mv):
 st=ev(bm,bk,wm,wk,bl,len(mv))
 if st>=be:return be
 al=max(al,st)
 for m in sorted([x for x in mv if R[x[1]]-R[x[0]]in(-2,2)],key=len,reverse=True):
  D[0]+=1
  if D[0]>B:raise X
  nb=ap(bm,bk,wm,wk,m,bl);sc=-qs(*nb,not bl,-be,-al,pl+1,gn(*nb,not bl))
  if sc>=be:return be
  al=max(al,sc)
 return al
def sr(bm,bk,wm,wk,bl,d,al,be,pl):
 D[0]+=1
 if D[0]>B:raise X
 mv=gn(bm,bk,wm,wk,bl)
 if not mv:return-M+pl
 if d<=0:return qs(bm,bk,wm,wk,bl,al,be,pl,mv)
 ky=(bm,bk,wm,wk,bl);en=T.get(ky);tt=en[1]if en and en[0]>=d else 0
 if en and en[0]>=d and(en[2]==0 or en[2]==1 and en[3]>=be or en[2]==2 and en[3]<=al):return en[3]
 bs=-M;bmv=0;a=al
 for m in sorted(mv,key=lambda x:od(x,tt,pl,bl)):
  sc=-sr(*ap(bm,bk,wm,wk,m,bl),not bl,d-1,-be,-a,pl+1)
  if sc>bs:bs=sc;bmv=m
  a=max(a,sc)
  if a>=be:
   if len(m)==2 and R[m[1]]-R[m[0]]in(-1,1):
    if L[pl][0]!=m:L[pl][1]=L[pl][0];L[pl][0]=m
    H[1024*bl+m[0]*32+m[-1]]+=d*d
   break
 T[ky]=(d,bmv,(bs>=be)+2*(bs<=al),bs)
 if len(T)>262144:T.clear()
 return bs
def ps(p):
 s=p.split();a=[0]*5
 for i,z in enumerate(s[0]):a['bBwW'.find(z)]|=1<<i
 return*a[:4],s[1]=='b'
def ch(bm,bk,wm,wk,bl,lg):
 mv=gn(bm,bk,wm,wk,bl)
 if len(mv)==1:z=mv[0]
 else:
  D[0]=0;z=mv[0];e=T.get((bm,bk,wm,wk,bl));t=e[1]if e else 0
  try:
   for d in range(1,16):
    a=-M;bb=-M;cb=z
    for m in sorted(mv,key=lambda x:od(x,t,0,bl)):
     s=-sr(*ap(bm,bk,wm,wk,m,bl),not bl,d-1,-M,-a,1)
     if s>bb:bb=s;cb=m
     a=max(a,s)
    z=cb
  except X:pass
 w=''.join(chr(97+F[i])+str(R[i]+1)for i in z)
 if w in lg:return w
 for x in lg:
  if x[:2]==w[:2]and x[-2:]==w[-2:]:return x
 return lg[0]
def pt(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as r:return json.load(r)
while 1:
 g=pt("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=pt("/move",{"game":g["game"],"move":ch(*ps(g["position"]),g["legal_moves"])})
