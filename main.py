from glob import*
a=open(f:=glob('/input/*')[0]).read().split();i=1;o=''
while a[i:]:
 r,c=map(int,a[i:i+2]);c+=1;g='#'.join(a[i+2:(i:=i+r+2)])+'#'*c;v=s={g.index('S')};e=g.index('E');d=0
 while s and e not in s:s={y for x in s for y in(x+1,x-1,x+c,x-c)if g[y]>'#'}-v;v|=s;d+=1
 o+=f'{d*(e in s)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
