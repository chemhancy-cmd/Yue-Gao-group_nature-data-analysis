"""Additional checks of the commercial cell and common first charge."""
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
D=Path(__file__).resolve().parent/'inputs'
def read(i,tab,rows,cols):
 book=load_workbook(D/('41586_2024_8465_MOESM%d_ESM.xlsx'%i),read_only=True,data_only=True)
 out=np.asarray([[a if isinstance(a,(int,float)) else np.nan for a in row] for row in book[tab].iter_rows(min_row=2,max_row=rows+1,min_col=2,max_col=cols+1,values_only=True)],float)
 book.close()
 return out.T
b,c,d=read(5,'Fig. 5a',12005,3)
z=np.random.RandomState(42).standard_normal(len(d))
a=d-.005-.0625*z
u=np.where(d<100.10,d+.005-.0625*z,np.inf)
print('Centre interval and bounding cycles',a.max(),u.min(),a.argmax()+1,u.argmin()+1)
assert a.max()<99.943192<u.min()
print('CE count and values at upper limit',len(d),np.sum(d==100.10))
assert np.array_equal(d,np.minimum(100.10,np.round(99.943192+.0625*z,2)))
valid=np.isfinite(b)&np.isfinite(c); k=np.rint(100*7.93096*c[valid])
print('Mass intersection in grams',np.max(k/(100*(c[valid]+.00005))),np.min(k/(100*(c[valid]-.00005))))
print('Within Ah rounding tolerance',np.sum(np.abs(b[valid]-k/1e5)<=.000050000001))
r=np.rint(b*1e4)
longest={}
for lag in range(20,3000):
 v=r[lag:]-r[:-lag]
 # Every non-finite difference interrupts any run.
 bounds=np.r_[0,np.flatnonzero(v[1:]!=v[:-1])+1,len(v)]
 longest[lag]=int(np.diff(bounds).max())
print('Top lags and median of longest run',sorted(longest.items(),key=lambda x:-x[1])[:5],np.median(list(longest.values())))
x,v=read(2,'Fig. 2d',834,2)
y,w=read(4,'Fig. 4b',834,2)
assert (v==w).all()
s=x@y/(x@x);e=y-s*x
print('Shared voltages, distinct levels and decreasing Excel rows',len(v),len(np.unique(v)),np.where(np.diff(v)<0)[0]+3)
print('Capacity scale, max residual, Excel row, RMS',s,abs(e).max(),abs(e).argmax()+2,np.sqrt(np.mean(e**2)))
t=np.rint(23173*y/475.2)
print('Index increments',np.unique(np.diff(t),return_counts=True))
print('Reported precisions reproduced',np.sum(x==np.round(.0081860186*t,2)),np.sum(y==np.round(475.2*t/23173,4)))

