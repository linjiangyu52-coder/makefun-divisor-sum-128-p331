import os
from math import gcd,isqrt
S=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
B=(2,325,9375,28178,450775,9780504,1795265022)
def prime(n):
 for p in S:
  if n%p==0:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 if n%2==0:return 2
 c=1
 while 1:
  y=x=2;r=q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:
    z=(z*z+c)%n;g=gcd(abs(x-z),n)
  if g<n:return g
  c+=1
def fac(n,o):
 if n<2:return
 if prime(n):o.append(n);return
 r=isqrt(n)
 if r*r==n:fac(r,o);fac(r,o);return
 d=rho(n);fac(d,o);fac(n//d,o)
cache={}
def sigma(n):
 if n in cache:return cache[n]
 m=n;f=[]
 for p in S:
  while m%p==0:f.append(p);m//=p
  if m<2:break
 if m>1:fac(m,f)
 f.sort();a=1;i=0
 while i<len(f):
  p=f[i];t=w=1
  while i<len(f) and f[i]==p:w*=p;t+=w;i+=1
  a*=t
 cache[n]=a;return a
def main():
 i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
 name=[x for x in os.listdir(i) if x.endswith(".in")][0]
 d=open(os.path.join(i,name),"rb").read().split()
 v=map(int,d[1:1+int(d[0])])
 os.makedirs(o,exist_ok=True)
 open(os.path.join(o,name[:-3]+".out"),"w").write("\n".join(map(str,map(sigma,v)))+"\n")
main()
