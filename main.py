import os,json,math,statistics as S
M=S.median
def C(t,V):
 v=[math.log10(x) for x in V];s=sorted(v);p=list(zip(t,v))
 g=max(((s[i+1]-s[i],i) for i in range(len(s)-1)),default=(0,0))
 if g[0]>.45:
  h=(s[g[1]]+s[g[1]+1])/2;q=[a for a in p if a[1]>h]
  if len(q)>3:p=q
 if len(p)<15 or p[-1][0]-p[0][0]<14:return'insufficient_data',None
 for k in(2,3,4,5):
  a,b=p[-k:],p[:-k]
  if len(b)>9 and all(y>M([z for _,z in b[-20:]])+.18 for _,y in a) and p[-1][0]-(b[-1][0]+a[0][0])/2<7 and sorted(y for _,y in b)[int(.9*len(b))]<M([y for _,y in a])-.08:return'insufficient_data',None
 sp=p[-1][0]-p[0][0];w=max(2,sp/45);d={}
 for a,b in p:d.setdefault(int((a-p[0][0])//w),[]).append((a,b))
 B=[]
 for x in d.values():
  y=sorted(b for _,b in x);B.append((S.mean(a for a,_ in x),y[min(len(y)-1,int(.85*len(y)))],min(len(x),4)))
 B.sort()
 def F(q):return sum(c*min((y-z)**2,.02) for(_,y,c),z in zip(B,q))
 m=M([y for _,y,_ in B]);best=(F([m]*len(B)),'no_change',None)
 for i in range(2,len(B)-1):
  o=B[i][0]-w/2
  if o-B[0][0]<8 or B[-1][0]-o<10:continue
  a=M([y for _,y,_ in B[:i]]);b=M([y for _,y,_ in B[i:]])
  if b-a>.05:
   c=F([a]*i+[b]*(len(B)-i))+.02+(.06 if M([y for _,y,_ in B[-5:]])-M([y for _,y,_ in B[i:i+5]])>.12 else 0)
   if c<best[0]:best=c,'step_stable',o
  for e in(.7,1,1.5):
   n=sum(c*((x-o)/sp)**e*(y-a) for x,y,c in B[i:]);z=sum(c*((x-o)/sp)**(2*e) for x,y,c in B[i:]);A=n/z if z else 0
   if A*((B[-1][0]-o)/sp)**e>.12:
    c=F([a]*i+[a+A*((x-o)/sp)**e for x,_,_ in B[i:]])+.03
    if c<best[0]:best=c,'sustained_rise',o+4
 for i in range(2,len(B)-1):
  for j in range(i+1,min(len(B),i+14)):
   if B[i][0]-B[0][0]<8:continue
   a=[y for _,y,_ in B[:i]];b=[y for _,y,_ in B[j:]];n=[y for _,y,_ in B[i:j]]
   if len(a)<3 or len(b)<2:continue
   u=M(a+b)
   if M(n)>max(M(a),M(b))+.12 and abs(M(a)-M(b))<.15:
    c=F([u if k<i or k>=j else M(n) for k in range(len(B))])+.08
    if c<best[0]:best=c,'spike_recovery',B[i][0]-w/2
 if best[1]=='sustained_rise':
  a=M([y for x,y,_ in B if x<best[2]]);cand=[]
  for k in range(31):
   o=best[2]-4+k*.5;n=sum(c*((x-o)/sp)**.7*(y-a) for x,y,c in B if x>o);z=sum(c*((x-o)/sp)**1.4 for x,y,c in B if x>o);A=n/z if z else 0
   cand.append((F([a if x<=o else a+A*((x-o)/sp)**.7 for x,_,_ in B]),o))
  best=best[0],best[1],min(cand)[1]
 return best[1],best[2]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(os.path.join(I,f)));l,o=C(d['timestamps'],d['values'])
  json.dump({'label':l,'onset_time':o},open(os.path.join(O,f[:-3]+'.out'),'w'))
