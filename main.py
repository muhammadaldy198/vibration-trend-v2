import os,json,math
# compact trend classifier
S=sorted;M=lambda a:S(a)[len(a)//2]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 t,V=json.load(open(I+'/'+f)).values();y=[math.log10(b)for b in V];q=[i for i in range(len(y))if y[i]>M(y)-.45];t=[t[i]for i in q];y=[y[i]for i in q];l,o=3,None
 if len(y)<15 or t[-1]-t[0]<14 or any(min(y[-k:])>M(y[-k-20:-k])+.18 and t[-1]-(t[-k-1]+t[-k])/2<7 and M(y[-k-20:-k-10])<M(y[:20])+.12 for k in range(2,6)):l=4
 else:
  w=(t[-1]-t[0])/40;d={}
  for a,b in zip(t,y):d.setdefault(int((a-t[0])//w),[]).append(b)
  K=list(d);Y=[S(v)[len(v)*6//7]for v in d.values()];n=len(Y);e,z,p=M(Y[:n//2]),M(Y[-5:]),max(Y);Q=lambda j,h:t[0]+(K[next((i for i in range(j,n-2)if M(Y[i:i+3])>h),j)]+1)*w
  if p>max(e,z)+.12 and z-e<.15:l,o=2,Q(max(0,Y.index(p)-6),e+.09)
  elif z-e>.07:l,o=(0,Q(2,e+.09))if z-M(Y[-10:-5])>.02 else(1,Q(2,(e+z)/2))
 json.dump({'label':'sustained_rise step_stable spike_recovery no_change insufficient_data'.split()[l],'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
