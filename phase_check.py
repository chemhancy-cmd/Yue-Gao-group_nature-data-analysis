"""Second, constrained model on report p. 23. Print matches and residual checks."""
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
p=Path(__file__).resolve().parent
book=load_workbook(p/'inputs'/'41586_2024_8465_MOESM4_ESM.xlsx',read_only=True,data_only=True)
E,Q=np.asarray([[np.nan,np.nan]]+list(book['Fig. 4d'].iter_rows(min_row=2,max_row=509,min_col=2,max_col=3,values_only=True)),float).T
book.close()
def mx(l,h,q):
 # candidate low endpoints
 z=np.mod(l,q);width=(h-l)
 k=((z[:,None]-z[None,:])%q)<=width[None,:]+1e-13
 return k.sum(1).max(),np.where(~k[k.sum(1).argmax()])[0]
def check(h=.00005):
 both=fixed=0
 misses=[]
 for (lo,hi,q,c) in [(1,5,1,-.000204643),(6,330,1,-.000204643),(331,462,1.1,-.000204643),(463,508,1/1.1,-.000519669)]:
  q*=.001302520;i=np.arange(lo,hi+1);e=E[i];v=Q[i];t=c*(i-lo)
  m,k=mx((e-h)/(v+h)-t,(e+h)/(v-h)-t,q)
  n,_=mx((e-h)/v-t,(e+h)/v-t,q)
  both+=m;fixed+=n;misses.extend(list(map(int,k+lo)))
  if h==.00005:print(lo,hi,'both rounded',m,'fixed capacity',n)
 return int(both),int(fixed),misses
if __name__=='__main__':
 result=check()
 print('both, fixed, indices missed with the chosen maximum-coverage phases',result)
 assert result[:2]==(503,64)
 left,right=0.00005,0.00010
 for _ in range(32):
  mid=(left+right)/2
  if check(mid)[0]==508:right=mid
  else:left=mid
 print('Common tolerance needed for all 508, rounding both columns',right,'increase percent',100*(right/0.00005-1))
 for row in [56,61,67]:
  v=Q[row-1]
  print('Excel row, Ah, offsets in microampere hours',row,v,[(round(v/s)*s-v)*1e6 for s in [.0011647541,.001164754]])
 for start,end,step in [(2,49,.0011647541),(50,165,.001164754),(166,258,.0032243477),(260,305,.0011647802)]:
  v=Q[start-1:end]
  print('Excel rows, step, compatible, total',start,end,step,np.sum(np.abs(v-np.rint(v/step)*step)<=.000050000001),len(v))

