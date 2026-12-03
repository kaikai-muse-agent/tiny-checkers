import json,os,http.client as C
B=[1<<i for i in range(32)]
S=[-1]*128;J=[-1]*128;K=[0]*32;P=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);K[s]=3*(min(f,7-f)+min(r,7-r))-6;P.append("abcdefgh"[f]+str(r+1))
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s*4+d]=x*4+(y>>1)
W=(0xF<<28,15)
M=[ord(c)-50 for c in "12222221377469958<<9=@@<ABBB2222"]
T={};N=[0];O=[0,8e3]
class A(Exception):pass
def G(b,w,k,t):
 u=b if t==0 else w;e=w if t==0 else b;o=u|e;c=[]
 def j(f,s,g,o,e,n,a):
  d=(0,1,2,3)if g else((0,1)if t==0 else(2,3));z=0
  for q in d:
   l=J[s*4+q]
   if l<0 or (o>>l)&1:continue
   m=S[s*4+q]
   if (e>>m)&1:
    z=1;v=n|B[m]
    if not g and (W[t]>>l)&1:a.append(f|(l<<5)|(1<<10)|(v<<11))
    else:j(f,l,g,o&~B[m],e&~B[m],v,a)
  if not z and n:a.append(f|(s<<5)|(n<<11))
 m=u
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;j(s,s,(k>>s)&1,o&~x,e,0,c)
 if c:return[*dict.fromkeys(c)]
 o=u|e;r=[]
 m=u
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;g=(k>>s)&1
  for q in((0,1,2,3)if g else((0,1)if t==0 else(2,3))):
   y=S[s*4+q]
   if y>=0 and not (o>>y)&1:r.append(s|(y<<5)|((W[t]>>y)&(1-g))<<10)
 return r
def D(b,w,k,t,m):
 f=m&31;y=(m>>5)&31;c=m>>11
 if t==0:nb=(b&~B[f])|B[y];nw=w&~c
 else:nw=(w&~B[f])|B[y];nb=b&~c
 n=k&~B[f]&~c
 if((m>>10)&1)or(k>>f)&1:n|=B[y]
 return nb,nw,n
def E(q,o,d,e):
 for x in d:
  y=S[q*4+x]
  if y<0 or(o>>y)&1:
   if e==2:return 0
  elif e==1:return 10
 return 5 if e==2 else 0
def V(b,w,k,t):
 o=b|w;s=0
 for u,g in ((b,1),(w,-1)):
  m=u
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;n=q if g>0 else 31-q
   if (k>>q)&1:s+=g*(185+K[n])
   else:
    s+=g*(100+M[n])
    s+=g*E(q,o,(0,1)if g>0 else(2,3),7-q//4 if g>0 else q>>2)
 return s if t==0 else -s
def Z(m,o,p):
 c=m>>11
 if m==o:return 1<<30
 if c:return(1<<28)+c.bit_count()*16+((m>>10)&1)*4
 return 1<<27 if(m>>10)&1 else 0
def Y(s,p):return s+(p if s>99700 else-p if s<-99700 else 0)
def X(b,w,k,t,q,g,d,a,e,p):
 N[0]+=1
 if N[0]>=O[1]:raise A
 if q>=40:return 0
 v=G(b,w,k,t)
 if not v:return -100000+p
 if g>=400:return 0
 if d<=0 and not (v[0]>>11):return V(b,w,k,t)
 y=b|(w<<32)|(k<<64)|(t<<96)|(q<<97);o=-1
 if (n:=T.get(y)) is not None:
  d0,s0,f0,m0=n;o=m0
  if d0>=d:
   s=Y(s0,-p)
   if f0==1 or (f0==2 and s>=e) or (f0==3 and s<=a):return s
 v.sort(key=lambda m:Z(m,o,p),reverse=True);a0=a;z=-100001;bm=v[0]
 for m in v:
  nb,nw,nk=D(b,w,k,t,m)
  s=-X(nb,nw,nk,1-t,0 if m>>11 else q+1,g+1,d-1,-e,-a,p+1)
  if s>z:z=s;bm=m
  if s>a:a=s
  if a>=e:break
 if len(T)>150000:T.clear()
 T[y]=(d,Y(z,p),3 if z<=a0 else 2 if z>=e else 1,bm)
 return z
def R(b,w,k,t,q,g):
 v=G(b,w,k,t)
 if not v:return 0
 if len(v)==1:return v[0]
 O[1]=12e3 if O[0]<5e6 else 4e3 if O[0]<7.5e6 else 2e3
 N[0]=0
 o=sorted(v,key=lambda m:Z(m,-1,0),reverse=True)
 z=o[0];zs=-100001
 try:
  for d in range(1,41):
   a=-100001;c=[]
   for m in o:
    nb,nw,nk=D(b,w,k,t,m)
    s=-X(nb,nw,nk,1-t,0 if m>>11 else q+1,g+1,d-1,-100001,-a,1)
    c.append((s,(m>>11).bit_count(),(m>>10)&1,m))
    if s>a:a=s
   c.sort(key=lambda x:x[:3],reverse=True)
   zs,z=c[0][0],c[0][3];o=[x[3] for x in c]
   if zs>99700:break
 except A:pass
 O[0]+=N[0]
 return z
def F(l,m):
 c=m>>11
 for s in l:
  if s[:2]!=P[m&31] or s[-2:]!=P[(m>>5)&31]:continue
  if not c:return s
  q=0
  for i in range(0,len(s)-2,2):
   q|=B[(((ord(s[i+1])+ord(s[i+3]))//2-49)*4)+(((ord(s[i])+ord(s[i+2]))//2-97)>>1)]
  if q==c:return s
 return l[0]
h,p=os.environ["MAKEFUN_ENV_URL"].split("/")[2].split(":")
c=C.HTTPConnection(h,int(p))
def Q(a,b):c.request("POST",a,json.dumps(b));r=c.getresponse();return r.status,json.load(r)
while True:
 s,g=Q("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=w=k=0
  for i,ch in enumerate(z[0]):b|=B[i]*(ch in"bB");w|=B[i]*(ch in"wW");k|=B[i]*(ch in"BW")
  t=0 if z[1]=="b" else 1
  m=R(b,w,k,t,int(z[2]),g["plies"])
  s,g=Q("/move",{"game":g["game"],"move":F(g["legal_moves"],m)})
  if s>=400:
   s,g=Q("/move",{"game":g["game"],"move":g["legal_moves"][0]})
