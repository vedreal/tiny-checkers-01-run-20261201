import json,os,urllib.request as U
N=20000;W=100000
S=[-1]*128;J=[-1]*128
A=[0,0,2,4,7,11,16,0];P=[0]*32;Q=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 P[q]=m;Q[q]=3*(min(f,7-f)+min(r,7-r))-6
for q in range(128):
 if S[q]>=0:J[q]=S[S[q]*4+q%4]
F='abcdefgh'
def E(b,s):
 t=p=n=0
 for i,v in enumerate(b):
  if v:
   n+=1
   if v<3:t+=100 if v==1 else 130;p+=P[i] if v==1 else Q[i]
   else:t-=100 if v==3 else 130;p-=P[31-i] if v==3 else Q[31-i]
 return s*(t+p+int(t*(24-n)/96))
def R(w,a,q,k,d,o,e,v,c,p):
 f=0
 for x in d:
  m=S[q*4+x];l=J[q*4+x]
  if l<0 or w[l]:continue
  y=w[m]
  if not y or(y<3)==(v<3):continue
  f=1;z=not k and((v==1 and l>=28)or(v==3 and l<4));k=c|1<<m
  if z:
   if(a,l,k)not in e:e.add((a,l,k));o.append((p+(l,),k))
  else:
   w[m]=0;w[q]=0;w[l]=v;R(w,a,l,k,d,o,e,v,k,p+(l,));w[l]=0;w[q]=v;w[m]=y
 if not f and c and(a,q,c)not in e:e.add((a,q,c));o.append((p,c))
def G(b,s):
 w=bytearray(b);c=[];e=set()
 for i,v in enumerate(b):
  if v and(v<3)==(s>0):
   k=v in(2,4);R(w,i,i,k,(0,1,2,3)if k else((0,1)if s>0 else(2,3)),c,e,v,0,(i,))
 if c:return c,1
 for i,v in enumerate(b):
  if v and(v<3)==(s>0):
   k=v in(2,4)
   for x in((0,1,2,3)if k else((0,1)if s>0 else(2,3))):
    t=S[i*4+x]
    if t>=0 and not w[t]:c.append(((i,t),0))
 return c,0
def Y(b,m):
 p,c=m;w=bytearray(b);v=w[p[0]];w[p[0]]=0
 while c:
  l=c&-c;w[l.bit_length()-1]=0;c^=l
 w[p[-1]]=2 if v==1 and p[-1]>=28 else 4 if v==3 and p[-1]<4 else v
 return bytes(w)
def C(b,m):
 v=0;c=m[1]
 while c:
  l=c&-c;v+=130 if b[l.bit_length()-1]in(2,4)else 100;c^=l
 return v
class X(Exception):pass
n=0;T={};L=[[0,0]for _ in range(128)];H={}
def O(b,s,v,c,t,p):
 def k(m):
  z=1000000 if m==t else 0
  if c:z+=10000+C(b,m)
  x=b[m[0][0]]
  if(x==1 and m[0][-1]>=28)or(x==3 and m[0][-1]<4):z+=5000
  if p<128:
   if L[p][0]==m:z+=4000
   elif L[p][1]==m:z+=3000
  return-(z+H.get((s,m[0][0],m[0][-1]),0))
 return sorted(v,key=k)
def D(b,s,d,a,B,p):
 global n;n+=1
 if n>N:raise X
 m,c=G(b,s)
 if not m:return-W+p
 if d<=0:
  if not c:return E(b,s)
  t=E(b,s)
  if t>=B:return B
  if t>a:a=t
  if p>80:return a
  for mv in O(b,s,m,1,0,p):
   z=-D(Y(b,mv),-s,d-1,-B,-a,p+1)
   if z>a:
    a=z
    if a>=B:break
  return a
 e=T.get((b,s));t=0;o=a
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=B:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
  t=e[3]
 elif e:t=e[3]
 g=-W-1;f=0
 for mv in O(b,s,m,c,t,p):
  z=-D(Y(b,mv),-s,d-1,-B,-a,p+1)
  if z>g:g=z;f=mv
  if z>a:
   a=z
   if a>=B:
    if not c and p<128:
     if L[p][0]!=mv:L[p][1]=L[p][0];L[p][0]=mv
     H[(s,mv[0][0],mv[0][-1])]=H.get((s,mv[0][0],mv[0][-1]),0)+d*d
    break
 if len(T)<300000:T[(b,s)]=(d,2 if g<=o else 1 if g>=B else 0,g,f)
 return g
def B(b,s):
 global n
 m,c=G(b,s)
 if len(m)==1:return m[0]
 n=0;r=O(b,s,m,c,0,0);f=r[0];d=1
 while 1:
  try:
   a=-W-1;z=f
   for mv in r:
    v=-D(Y(b,mv),-s,d-1,-W-1,-a,1)
    if v>a:a=v;z=mv
   f=z;r.remove(f);r.insert(0,f)
  except X:break
  d+=1
  if n>N:break
 return f
u=os.environ["MAKEFUN_ENV_URL"]
def t(x,y):
 r=U.Request(u+x,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(r)as z:return json.load(z)
 except Exception as e:raise SystemExit(f"{x}:{e}")
def d(p):
 x=p.split();b=bytearray(32)
 for i,c in enumerate(x[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return bytes(b),1 if x[1]=="b" else -1
def w(q):return F[(q&3)*2+(q>>2&1)]+str((q>>2)+1)
V=0
while 1:
 g=t("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  N=24000 if V+g["plies"]<1200 else 14000 if V+g["plies"]<2400 else 9000
  b,s=d(g["position"]);v=B(b,s);m="".join(w(q)for q in v[0])
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=t("/move",{"game":g["game"],"move":m})
 V+=g["plies"]
