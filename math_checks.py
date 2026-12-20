"""Additional calculations for voltage pairs, capacity increments and ratio checks. Requires numpy and openpyxl.
Run from the extracted archive with python math_checks.py. Inputs are never changed."""
from pathlib import Path
import numpy as np,openpyxl,csv,tempfile
base=Path(__file__).resolve().parent
out=Path(tempfile.mkdtemp(dir=Path.cwd(),prefix='math_check_'))
def read(i,tab):
 w=openpyxl.load_workbook(base/'inputs'/f'41586_2024_8465_MOESM{i}_ESM.xlsx',read_only=True,data_only=True)
 y=np.array([[z if isinstance(z,(float,int)) else np.nan for z in row] for row in w['Fig. '+tab].values]);w.close()
 return y
def save(n,h,data):
 with (out/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h.split(','));w.writerows(data)
a,b,c,span=read(2,'2d'),read(4,'4b'),read(4,'4c'),read(4,'4d')
X,A=a[1:835,1:3].T;Y,B=b[1:835,1:3].T
assert np.isnan(b[835,2]) and a[835,2]==4.3
assert np.array_equal(A,B) and len(A)==834
T=np.rint(23173*Y/475.2).astype(int);s=X@Y/(X@X)
assert np.all(np.round(T*.0081860186,2)==X) and np.all(np.round(T*475.2/23173,4)==Y)
e=Y-s*X
print('Common rows, unique V, rises, ties, dips',len(A),len(np.unique(A)),*(int(z.sum()) for z in [np.diff(A)>0,np.diff(A)==0,np.diff(A)<0]))
print('Dip end Excel rows',np.where(np.diff(A)<0)[0]+3)
print('Axis scale, max absolute error, row, rms',s,max(abs(e)),np.argmax(abs(e))+2,np.sqrt(np.mean(e**2)))
print('Index increments and counts',np.unique(np.diff(T),return_counts=True))
rows=[[i+2,X[i],Y[i],A[i],B[i],1000*(B[i]-A[i]),'' if not i else round((A[i]-A[i-1])*1000,6),e[i],T[i],'' if not i else T[i]-T[i-1],round(.0081860186*T[i],2),round(475.2*T[i]/23173,4)] for i in range(len(X))]
rows.append([836,*[a[835,1],'',a[835,2]],*['']*8])
save('voltage_pairs','excel_row,Q2d,Q4b,V2d,V4b,delta_mV,step2d_mV,Q4b_minus_sQ2d,T,delta_T,X_fit,Y_fit',rows)
tests=[]
for j in [0,1,2,10]:
 d=(B[j:]-A[:834-j])*1000
 tests.append([j,len(d),int((d==0).sum()),float(np.mean(d**2)**.5)])
print('Offset checks',tests)
save('voltage_offsets','4b_offset,overlap,equal,rms_mV',tests)
# All three-column differences are formed as integers in 1e-4 mAh/g units.
z=np.rint(c[1:51,1]*1e4).astype('int64');assert len(z)==50
w=np.diff(z,2)/1e4
q=.038945452
early=w[2:24];later=w[24:];j0=np.rint(early/min(abs(early[abs(early)>.0002])))
qe=(j0@early)/(j0@j0)
print('Early least squares',j0@early,j0@j0,qe)
controls=[]
for factor in [.5,.99,1.,1.01,2.]:
 qt=qe*factor;err=abs(later-np.rint(later/qt)*qt)
 controls.append([factor,qt,len(err),int(sum(err<=.0002)),max(err)])
print('Sensitivity',controls)
assert [z1[3] for z1 in controls]==[24,5,24,5,11]
save('step_controls','factor,step,triplets_27_50,within_4h,worst_abs_error',controls)
y=z[2:]/1e4;t=np.arange(48);c0=-.5;h=.00005
K=np.rint((y-291.10542-c0*t)/q).astype(int)
F=291.10542+c0*t+K*q
inter=y-c0*t-K*q
print('Intercept interval',max(inter)-h,min(inter)+h)
low,high=-np.inf,np.inf
for i in range(len(K)):
 for k in range(i):
  numer=y[i]-y[k]-c0*(i-k);den=K[i]-K[k]
  if not den:
   assert abs(numer)<=2*h+1e-12
   continue
  lo,hi=sorted([(numer-2*h)/den,(numer+2*h)/den])
  low=max(low,lo);high=min(high,hi)
print('Step interval',low,high)
assert low<q<high and max(abs(y-F))<=h
J=np.rint(w/q).astype(int);ew=w-J*q
assert np.array_equal(J[2:],np.diff(K,2)) and np.all(abs(ew[2:])<=.0002) and np.all(abs(ew[:2])>.0002)
print('J range, distinct, nonzero',min(J[2:]),max(J[2:]),len(set(J[2:])),sum(J[2:]!=0))
print('Worst absolute errors, levels, first and second differences',max(abs(y-F)),max(abs(np.diff(y-F))),max(abs(ew[2:])))
rows=[]
for n in range(1,51):
 i=n-3
 rec=[n,n+1,z[n-1]/1e4, (z[n-1]-z[n-2])/1e4 if n>1 else '']
 rec+= [K[i],round(F[i],9),round(y[i]-F[i],9)] if n>=3 else ['']*3
 rec+=[K[i]-K[i-1],round((y[i]-F[i])-(y[i-1]-F[i-1]),9)] if n>=4 else ['']*2
 rec+=[w[i],J[i],round(J[i]*q,9),round(ew[i],9),abs(ew[i])<=.0002] if n>=3 else ['']*5
 rec+=[('outside' if n<5 else 'estimate' if n<=26 else 'check'), w[i]-qe*round(w[i]/qe) if n>=5 else '']
 rows.append(rec)
save('cr_ledger','cycle,excel_row,Q,dQ,K,F,Q_minus_F,k,eta,w,J,Jq,epsilon,pass_4h,split,early_step_error',rows)
# Index i is Excel row i+1. Ignore the header placeholder.
_,E,Q,_=span[:509].T
L=(E-h)/(Q+h);H=(E+h)/(Q-h);r=E/Q
rows=[]
for start,end,q1 in [(6,330,.001302510),(331,462,.001432763),(463,508,.001183696)]:
 counts=[0,0]
 for i in range(start+2,end+1):
  lo=L[i]-2*H[i-1]+L[i-2];hi=H[i]-2*L[i-1]+H[i-2]
  j=int(round((lo+hi)/(2*q1)))
  for k,qq in enumerate([q1,1.1*q1]):
   counts[k]+=int(np.ceil(lo/qq)<=np.floor(hi/qq))
  rows.append([start,end,i,i+1,lo,hi,q1,j,j*q1,lo<=j*q1<=hi,np.ceil(lo/(1.1*q1))<=np.floor(hi/(1.1*q1))])
 print('Window count and 1.10 control',start,end,counts)
 assert counts[0]==end-start-1
assert len(rows)==497 and sum(x[-1] for x in rows)==73
save('ratio_windows','start,end,index,excel_row,low,high,q,integer,multiple,passes,passes_1p10q',rows)
K=np.rint((r-12.59108627+.00020465*(np.arange(len(r))-6))/.001302510)
rows=[]
for i,j in [(17,60),(83,255)]:
 assert (K[j]-K[i])*43==-36*(j-i)
 rows.append([i,j,int(K[i]),int(K[j]),E[i],Q[i],E[j],Q[j],L[i],H[i],L[j],H[j],(L[j]-H[i])/(j-i),(H[j]-L[i])/(j-i)])
gap=rows[0][-2]-rows[1][-1]
print('First lower, second upper, excess',rows[0][-2],rows[1][-1],gap)
assert gap>0
save('slope_bounds','i,j,K_i,K_j,E_i,Q_i,E_j,Q_j,L_i,H_i,L_j,H_j,lower_slope,upper_slope',rows)
# Each cell tracks the current exact common suffix of the two sequences.
supply=read(4,'4g')[1:774,2]
controls=[]
for name,other in [('2d',a[1:836,2]),('4b',b[1:835,2])]:
 suffix=np.zeros(len(other)+1,dtype=int)
 longest=0
 for value in supply:
  suffix[1:]=(suffix[:-1]+1)*(other==value)
  longest=max(longest,int(suffix.max()))
 aligned=int((other[:len(supply)]==supply).sum())
 assert longest==1 and aligned==0
 controls.append([name,len(other),len(supply),aligned,longest])
print('4g negative control',controls)
save('supply_control','comparison_fig,other_points,supply_points,same_row_equal,longest_run_any_shift',controls)
print('Checks completed. Tables are in',out.name)

