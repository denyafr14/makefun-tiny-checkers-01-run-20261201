import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
M=100000
TT={};H=[0]*2048;D=[0]*256;N=0;L=0;Ab=0
def q(r,f):return r*4+(f>>1)if 0<=r<8 and 0<=f<8 else -1
S=[];J=[];Na=[];Mp=[];Kp=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);Na.append('abcdefgh'[f]+str(r+1));Mp.append([0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+((f in(2,6))*8+(f==4)*4)*(r==0));Kp.append(3*(min(f,7-f)+min(r,7-r))-6)
 for d in range(4):
  a=1-d//2*2;b=d%2*2-1;S.append(q(r+a,f+b));J.append(q(r+2*a,f+2*b))
def j(s,q,p,t,o,h,k,a,b,O,z):
 y=0
 for d in range(a,b+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not h>>m&1:continue
  y=1;v=t|1<<m;w=p|l<<5*(t.bit_count()+1)
  if not k and(l>=28 if z==0 else l<4):O.append(v|1<<32|w<<33)
  else:j(s,l,w,v,o&~(1<<m),h&~(1<<m),k,a,b,O,z)
 if not y and t:O.append(t|p<<33)
def G(B,W,K,s):
 u=(B,W)[s];h=(W,B)[s];o=B|W;O=[];P=[]
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;P.append(q);k=K>>q&1;a=2*(not k and s);b=1+2*(k or s);j(q,q,q,0,o^l,h,k,a,b,O,s)
 if O:return O
 for q in P:
  k=K>>q&1;a=2*(not k and s);b=1+2*(k or s)
  for d in range(a,b+1):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:
    c=not k and(t>=28 if s==0 else t<4)
    O.append(c<<32|(q|t<<5)<<33)
 return O
def A(B,W,K,s,q,m):
 t=m&4294967295;c=m>>32&1;p=m>>33;f=p&31;n=t.bit_count() or 1;o=p>>5*n&31;F=1<<f;V=1<<o;w=K>>f&1
 if s==0:B=B^F|V;W&=~t
 else:W=W^F|V;B&=~t
 K=K&~t&~F|(V if w or c else 0)
 return B,W,K,1-s,0 if t else q+1
def E(B,W,K,s):
 m=p=n=0
 for X,Y in((B,1),(W,-1)):
  while X:
   l=X&-X;q=l.bit_length()-1;X^=l;n+=1;z=31-q if Y<0 else q
   if K>>q&1:m+=Y*130;p+=Y*Kp[z]
   else:m+=Y*100;p+=Y*Mp[z]
 v=m+p+int(m*(24-n)/96)
 return v if s==0 else -v
def n(B,W,K,s,q,g,d,a,b,y):
 global N,Ab
 N+=1
 if N>=L>0:Ab=1;return 0
 if q>=40:return 0
 v=G(B,W,K,s)
 if not v:return -M+y
 if g>=400:return 0
 c=v[0]&4294967295!=0
 if d<=0 and not c:return E(B,W,K,s)
 k=B|W<<32|K<<64|s<<96|q<<97;z=TT.get(k);e=-1
 if z:
  e=z[3]
  if z[0]>=d:
   w=z[1]
   if w>M-128:w-=y
   elif w<-M+128:w+=y
   if z[2]==1 or z[2]==2 and w>=b or z[2]==3 and w<=a:return w
 O=[]
 for i,m in enumerate(v):
  t=m&4294967295;c=m>>32&1
  if m==e:x=6e6
  elif t:x=5e6+(t.bit_count()+(t&K).bit_count())*40+c*10
  elif c:x=4e6
  elif m==D[y*2]:x=3e6+1
  elif m==D[y*2+1]:x=3e6
  else:
   x=H[s*1024+(m>>33)%1024]
   if x>2999999:x=2999999
  O.append((-x,i,m))
 O.sort();a0=a;z=-M-1;w=v[0]
 for _,_,m in O:
  B2,W2,K2,s2,q2=A(B,W,K,s,q,m)
  x=-n(B2,W2,K2,s2,q2,g+1,d-1,-b,-a,y+1)
  if Ab:return 0
  if x>z:z=x;w=m
  if x>a:a=x
  if a>=b:
   t=m&4294967295
   if not t and not m>>32&1:
    if D[y*2]!=m:D[y*2+1]=D[y*2];D[y*2]=m
    H[s*1024+(m>>33)%1024]+=d*d+1
   break
 u=z
 if u>M-128:u+=y
 elif u<-M+128:u-=y
 if len(TT)>400000:TT.clear()
 TT[k]=(d,u,3 if z<=a0 else 2 if z>=b else 1,w)
 return z
def R(B,W,K,s,q,g,b):
 global N,L,Ab
 v=G(B,W,K,s)
 if len(v)==1:return v[0]
 o=list(v);z=v[0];Z=0;N=0
 for d in range(1,33):
  L=b*(d>1);Ab=0;a=-M-1;O=[]
  for i,m in enumerate(o):
   B2,W2,K2,s2,q2=A(B,W,K,s,q,m)
   x=-n(B2,W2,K2,s2,q2,g+1,d-1,-M-1,-a,1)
   if Ab:break
   O.append((-x,i,m))
   if x>a:a=x
  if Ab:break
  O.sort();o=[m for _,_,m in O];z=o[0];Z=-O[0][0]
  if Z>=M-128:break
 return z
def p(X):
 u,s,v=X.split();s=s!='b';v=int(v);B=W=K=0
 for i,c in enumerate(u):
  j='bBwW'.find(c)
  if j+1:
   if j<2:B|=1<<i
   else:W|=1<<i
   if j&1:K|=1<<i
 return B,W,K,s,v
def t(m):
 k=m&4294967295;p=m>>33;n=k.bit_count()+1+(k==0)
 return ''.join(Na[p>>5*i&31]for i in range(n))
def P(a,b):
 r=u.Request(U+a,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r)as s:return json.load(s)
def c(X,V,g):
 B,W,K,s,q=p(X);m=R(B,W,K,s,q,g,12000);w=t(m)
 if w in V:return w
 f=w[:2]
 for v in V:
  if v[:2]==f and v[2:4]==w[2:4]:return v
 h='8'if s==0 else'1'
 return min(V,key=lambda v:(-(len(v)//2-1),v[-1]!=h))
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':c(g['position'],g['legal_moves'],g['plies'])})
