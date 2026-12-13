import os
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(i)[0]
a=open(i+'/'+f).read().split()[1:]
o=''
while a:
 R=int(a[0]);r=a[2:R+2];a=a[R+2:];w=len(r[0])+2;h='#'*w;m=h+'##'.join(r)+h;j=m.index;s=v={j('S')};e=j('E');d=0
 while s and e not in s:
  d+=1;s={y for x in s for q in(1,-1,w,-w)if m[y:=x+q]!='#'}-v;v|=s
 o+=f'{d*(e in s)or-1}\n'
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
