import bisect,os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
w=open(O+'/'+f[:-2]+'out','w').write
a=map(int,open(I+'/'+f).read().split())
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  j=bisect.bisect_left(d,x:=next(a));d[j:j+1]=x,
 w(f'{len(d)}\n')