import os,json,math
M=lambda x:sorted(x)[len(x)>>1]
def Z(t,v):
 a,b=zip(*filter(lambda p:p[1]>-.8,zip(t,map(math.log10,v))))
 m=len(a)
 if m<15 or a[-1]<14+a[0]:return"insufficient_data",None
 k=max(range(6,m),key=lambda j:abs(sum(b[:j])*m-sum(b)*j))
 q=M(b[:k])
 jj=k-1
 while jj and b[jj]>q+.04:jj-=1
 if max(b)>q+.25 and b[-1]<q+.1:
  e=jj+1
  while e<m-1 and b[e+1]>q+.1:e+=1
  if e-jj>3:return"spike_recovery",a[jj+1]
 if b[-1]>q+.06:
  return("sustained_rise"if b[-1]>M(b[k:8+k])+.08 else"step_stable"),a[jj]
 return"no_change",None
G=os.getenv
i=G("MAKEFUN_INPUT_DIR","/input")
o=G("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(i):
 a,b=Z(*json.load(open(i+"/"+f)).values())
 json.dump({"label":a,"onset_time":b},open(o+"/"+f[:-2]+"out","w"))
