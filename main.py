import json,os,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;v=[]
 for d,e in((-1,1),(1,1),(-1,-1),(1,-1)):
  g,h=f+d,r+e
  if 0<=g<8 and 0<=h<8:
   j=h*4+(g-h%2)//2;k,l=f+2*d,r+2*e
   v.append((e,j,l*4+(k-l%2)//2 if 0<=k<8 and 0<=l<8 else -1))
 N.append(tuple(v))
def I(n):
 while n:
  y=n&-n;yield y.bit_length()-1;n^=y
def T(p):return ''.join(chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in p)
def P(i,k):
 r=i//4;f=(i%4)*2+r%2
 return 175 if k else 100+(0,0,4,8,13,19,26,0)[r]+3-abs(f-3)
def J(B,s,i,g,p,t,o):
 e=1-s*2;mi=2*s;ki=mi+1;oi=2-mi;qi=oi+1
 x=B[0]|B[1]|B[2]|B[3];y=B[oi]|B[qi];z=0
 for r,j,l in N[i]:
  if l>=0 and(g or r==e)and(y>>j)&1 and not(x>>l)&1:
   z=1;C=B[:];C[oi]&=~(1<<j);C[qi]&=~(1<<j)
   if g:C[ki]=C[ki]&~(1<<i)|1<<l;J(C,s,l,1,p+(l,),t+(j,),o)
   else:
    C[mi]&=~(1<<i)
    if(l//4)==7-7*s:C[ki]|=1<<l;o.append((p+(l,),t+(j,),1))
    else:C[mi]|=1<<l;J(C,s,l,0,p+(l,),t+(j,),o)
 if not z and t:o.append((p,t,0))
def C(B,s):
 o=[];[J(B,s,i,g,(i,),(),o)for g in(0,1)for i in I(B[2*s+g])]
 return o
def W(B,s):
 o=[];x=B[0]|B[1]|B[2]|B[3];e=1-s*2
 for g in(0,1):
  for i in I(B[2*s+g]):
   for r,j,l in N[i]:
    if(g or r==e)and not(x>>j)&1:o.append(((i,j),(),not g and(j//4)==7-7*s))
 return o
def G(B,s):
 return C(B,s)or W(B,s)
def A(B,s,n,m):
 p,t,w=m;B=B[:];i,j=p[0],p[-1];mi=2*s;ki=mi+1;oi=2-mi;qi=oi+1
 k=ki if B[ki]>>i&1 or w else mi
 B[ki if B[ki]>>i&1 else mi]&=~(1<<i)
 B[k]|=1<<j
 for c in t:B[oi]&=~(1<<c);B[qi]&=~(1<<c)
 return B,1-s,0 if t else n+1
def V(B):
 return sum(P(i,x==1)if x<2 else -P(31-i,x==3)for x in range(4)for i in I(B[x]))
class E(Exception):pass
NN=0;BD=20000;TT={};KL=[[0,0]for _ in range(128)];GH=set()
def Z(B,s,n,a,b):
 global NN;NN+=1
 if NN>=BD:raise E
 if n>=40:return 0
 v=V(B);t=v if s==0 else -v
 if t>=b:return b
 if t>a:a=t
 if t+300<=a:return a
 c=C(B,s)
 c.sort(key=lambda m:-len(m[1]))
 for m in c:
  B2,s2,n2=A(B,s,n,m);z=-Z(B2,s2,n2,-b,-a)
  if z>=b:return b
  if z>a:a=z
 return a
def S(B,s,n,d,a,b,y):
 global NN;NN+=1
 if NN>=BD:raise E
 if n>=40:return 0
 k=(B[0],B[1],B[2],B[3],s)
 if k in GH:return 0
 if d<=0:return Z(B,s,n,a,b)
 mv=G(B,s)
 if not mv:return -100000+y
 kk=k+(n,);e=TT.get(kk);tm=None;ao=a
 if e:
  _d,fl,vl,bm=e;tm=bm
  if _d>=d:
   if fl==0:return vl
   if fl==1 and vl>=b:return vl
   if fl==2 and vl<=a:return vl
 mv.sort(key=lambda m:(m==tm,len(m[1]),KL[y][0]==m or KL[y][1]==m),reverse=True)
 bs=-10**6;bm=mv[0];x=a
 for idx,m in enumerate(mv):
  B2,s2,n2=A(B,s,n,m)
  if idx==0:sc=-S(B2,s2,n2,d-1,-b,-x,y+1)
  else:
   sc=-S(B2,s2,n2,d-1,-x-1,-x,y+1)
   if sc>x:sc=-S(B2,s2,n2,d-1,-b,-x,y+1)
  if sc>bs:bs=sc;bm=m
  if sc>x:x=sc
  if x>=b:
   if not m[1] and KL[y][0]!=m:KL[y][1]=KL[y][0];KL[y][0]=m
   break
 fl=1 if bs>=b else 2 if bs<=ao else 0
 if len(TT)>2e5:TT.clear()
 TT[kk]=(d,fl,bs,bm)
 return bs
def H(pos,legal):
 global NN
 if len(legal)<2:return legal[0]
 z=pos.split();B=[sum(1<<i for i,ch in enumerate(z[0])if ch==c)for c in'wWbB']
 s=z[1]!='w';n=int(z[2])if len(z)>2 else 0
 GH.add((B[0],B[1],B[2],B[3],s))
 mv=G(B,s)
 if not mv:return legal[0]
 ls=set(legal)
 cd=[m for m in mv if T(m[0])in ls]
 if not cd:return legal[0]
 NN=0;bm=cd[0];tm=None
 try:
  for d in range(1,64):
   cd.sort(key=lambda m:(m==tm,len(m[1]),KL[0][0]==m or KL[0][1]==m),reverse=True)
   bs=-10**6;a=-10**6
   for i,m in enumerate(cd):
    B2,s2,n2=A(B,s,n,m)
    if i==0:sc=-S(B2,s2,n2,d-1,-10**6,10**6,1)
    else:
     sc=-S(B2,s2,n2,d-1,-a-1,-a,1)
     if sc>a:sc=-S(B2,s2,n2,d-1,-10**6,-a,1)
    if sc>bs:bs=sc;bm=m
    if sc>a:a=sc
   tm=bm
   if abs(bs)>99000:break
 except E:pass
 r=T(bm[0])
 return r if r in ls else legal[0]
def main():
 Y={'content-type':'application/json'}
 g={}
 while g.get('status')!='done':
  r=u.Request(U+'/game',b'{}',Y)
  with u.urlopen(r)as x:g=json.load(x)
  GH.clear();TT.clear()
  while g['status']=='your_move':
   m=H(g['position'],g['legal_moves'])
   r=u.Request(U+'/move',json.dumps({'game':g['game'],'move':m}).encode(),Y)
   with u.urlopen(r)as x:g=json.load(x)
if __name__=='__main__':main()
