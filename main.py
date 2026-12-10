import os,bisect
I,O=[os.getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f=os.listdir(I)[0]
a=map(int,open(I+'/'+f).read().split())
o=''
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 o+='%d\n'%len(d)
open(O+'/'+f[:-3]+'.out','w').write(o)
