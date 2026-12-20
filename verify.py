"""Run with Python 3.11+, NumPy 2 and openpyxl. Optional pypdf for article, Pillow for ED8d.
python verify.py path_to_workbooks [article.pdf] 
Writes CSVs to a new directory in the current folder. No network. Inputs remain unchanged."""
from pathlib import Path
import numpy as np, openpyxl,sys,hashlib,csv,re,tempfile
root=Path(sys.argv[1])
out=Path(tempfile.mkdtemp(prefix="chen_check_",dir=Path.cwd()))
print("Results",out)
def save(name,labels,rows):
 with open(out/(name+'.csv'),'w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(labels.split(','));w.writerows(rows)
x={}
for i in [2,3,4,5]:
 f=root/f'41586_2024_8465_MOESM{i}_ESM.xlsx'
 print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
 W=openpyxl.load_workbook(f,read_only=True,data_only=True)
 for ws in W:
  x[ws.title]=np.array([[v if isinstance(v,(int,float)) else np.nan for v in row] for row in ws.values])
 W.close()
a,b,c,e,g,u,v,m=[x['Fig. '+i] for i in ['2d','4b','4c','4e','4g','5a','5b','3c']]
n,E,Q,D=x['Fig. 4d'][:509].T;r=E/Q
ce=u[1:,3]
for seed in [0,1,41,43,42]:
 raw=99.943192+.0625*np.random.RandomState(seed).standard_normal(len(ce))
 gen=np.minimum(np.round(raw,2),100.1)
 print('Seed',seed,'matches',sum(ce==gen))
save('efficiency','cycle,printed_pct,formula_before_rounding,formula_pct,identical',zip(u[1:,0],ce,raw,gen,ce==gen))
if len(sys.argv)>2:
 from pypdf import PdfReader
 f=Path(sys.argv[2]);print('Article',hashlib.sha256(f.read_bytes()).hexdigest())
 pg=PdfReader(f).pages[6];objects=pg['/Resources']['/XObject'];xy=[]
 for name in re.findall(rb'/((?:Fm|XO)\d+) Do',pg.get_contents().get_data()):
  data=objects['/'+name.decode()].get_data()
  if b'.578 .587 .597 SCN' not in data:continue
  mat=re.search(rb'1 0 0 1 ([.0-9]+) ([.0-9]+) cm\n0 0 m\n-1\.19\d? -2\.1',data)
  if mat:xy.append(list(map(float,mat.groups())))
 print("PDF marker count",len(xy))
 if len(xy)==len(ce):
  xx,yy=np.asarray(xy).T
  print("Order, aligned, shift +/-1",np.all(np.diff(xx)>=0),np.corrcoef(ce,yy)[0,1],np.corrcoef(ce[1:],yy[:-1])[0,1],np.corrcoef(ce[:-1],yy[1:])[0,1])
  print('cap',sum(ce==100.1),np.ptp(yy[ce==100.1]))
  save('pdf_markers','cycle,workbook_pct,vector_x,vector_y',zip(u[1:,0],ce,xx,yy))
print('5b duplicates',sum(v[1:346,11]==v[1:346,17]),sum(v[1:344,14]==v[1:344,20]))
pred=np.round(1.02*v[1:346,11]-.07,5)
print('5b transform',sum(pred==v[1:346,14]))
save('curve_pairs','Excel_row,L,R,O,U,predicted_O',zip(range(2,347),*v[1:346,[11,17,14,20]].T,pred))
for start,end in [(1,1823),(1824,3744),(3745,5577),(5578,7176),(7177,10006),(10007,11817),(11818,12005)]:
 for off in [1,2]:
  j=np.arange(start+off,end,2);z=np.rint(u[:,1]*1e4)
  err=abs(2*z[j]-z[j-1]-z[j+1])
  print("midpoint",start,end,off,sum(err<=1),sum(np.isfinite(err)))
print('shift',sum(z[3294:3730]-z[2858:3294]==-327),sum(z[3455:3580]-z[3019:3144]==-327))
p=np.array([1824,3745,5578,7177,10007,11818])
pre=np.array([.8501,.8500,.85,.8493,.7348,.8496]);post=np.array([.9961,.9880,.9809,.9742,.9658,.9601])
dose=np.array([.7843,.7629,.7206,.6872,1.2501,.6068])
save('supplementation','cycle_after,SI_pre_Ah,SI_post_Ah,M5_pre_Ah,M5_post_Ah,SI_mass_g,rolling_SI_g,rolling_M5_g,initial_SI_g',zip(p,pre,post,u[p-1,1],u[p,1],dose,(np.r_[1.0003,post[:-1]]-pre)/.1915,(np.r_[1.0003,u[p[:-1],1]]-u[p-1,1])/.1915,(1.0003-pre)/.1915))
z=u[np.isfinite(u[:,2]),2];K=np.rint(z*7.93096*100)
print('C11',len(z),np.max(K/(z+.00005)/100),np.min(K/(z-.00005)/100))
T=np.rint(b[1:835,1]*23173/475.2)
print("shared voltage, 2d ticks, 4b ticks",sum(a[1:835,2]==b[1:835,2]),sum(np.round(T*.0081860186,2)==a[1:835,1]),sum(np.round(T*475.2/23173,4)==b[1:835,1]))
save('charge','Excel_row,Q2d,Q4b,V2d,V4b,T',zip(range(2,836),a[1:835,1],b[1:835,1],a[1:835,2],b[1:835,2],T))
diff=np.diff(c[3:,1]);ks=np.rint((diff+.5)/.038945452)
save('Cr_steps','cycle,delta_Q,integer,residual',zip(range(4,51),diff,ks,diff+.5-.038945452*ks))
print("Cr max residual",max(abs(diff+.5-.038945452*ks)))
cla=[(1,5,12.71729913,-.00019303,.001298618),(6,330,12.59108627,-.00020465,.001302510),(331,462,12.18162242,-.00020466,.001432763),(463,508,12.05862602,-.00052027,.001183696)]
lo=(E-5e-5)/(Q+5e-5);hi=(E+5e-5)/(Q-5e-5);rows=[]
for l,h,v0,dr,q in cla:
 j=np.arange(l,h+1);b0=v0+dr*(j-l);k=np.rint((r[j]-b0)/q);y=b0+k*q
 ok=(lo[j]<=y)&(y<=hi[j]);direct=abs(E[j]-Q[j]*y)<.00005
 print("ratio",l,h,sum(ok),sum(direct),'exceptions',j[~ok])
 rows.extend(zip(j,n[j],E[j],Q[j],r[j],k,y,lo[j],hi[j],ok,direct,144.38*r[j]))
 if l==1:continue
 a0=r[l:h+1];m0=len(a0)//2
 freqs=np.arange(500,1251,.05);s=np.exp(2j*np.pi*np.outer(freqs,np.diff(a0[:m0]))).mean(1)
 idx=abs(s).argmax();step=1/freqs[idx];drift=np.angle(s[idx])*step/(2*np.pi)
 t=np.arange(len(a0));kk=np.r_[0,np.cumsum(np.rint((np.diff(a0[:m0])-drift)/step))]
 A=np.column_stack([np.ones(m0),t[:m0],kk]);v1,c1,q1=np.linalg.lstsq(A,a0[:m0],rcond=None)[0]
 dist=(a0-v1-c1*t)/q1;err=abs(dist-dist.round())
 print('split',l+m0,h,v1,c1,q1,max(err[m0:]),sum(err[m0:]<=.03))
save('ratio','index,cycle_label,E_Wh_kg,Q_Ah,ratio,K,model,lower,upper,in_box,direct_E,mean_mV',rows)
Z=Q[165:258];gap=Z-26.252632-.0128973*np.rint((Z-26.252632)/.0128973)
print('grid exceptions',np.where(abs(gap)>.00005)[0]+165)
save('capacity_grid','index,Q_Ah,residual_Ah',zip(range(165,258),Z,gap))
for j,t in enumerate([6,100,200,400]):
 a1=e[:,1+3*j:3+3*j];a1=a1[np.isfinite(a1).all(1)]
 A,B=np.split(a1,np.where(np.diff(a1[:,0])<0)[0]+1)
 print("CE",t,A[-1,0],B[-1,0],100*A[-1,0]/B[-1,0],D[t],Q[t]*1000/A[-1,0])
print('440',Q[440]/Q[[1,6]],Q[440]/.801)
mact=71.5*46*.0163*.92;mass=.14438;ends=[]
for i in range(4):
 P=g[:,1+3*i:3+3*i];P=P[np.isfinite(P).all(1)]
 avg=np.trapezoid(P[:,1],P[:,0])/P[-1,0];ends.append(P[-1,0]*mact/1000)
 print('4g',len(P),P[-1],ends[-1],avg,avg*ends[-1]/mass)
 if i==0:print('over 4V',sum(P[:,1]>4),np.interp(4,P[747:749,1],P[747:749,0]))
reserve=np.dot(ends,[1,-1,1,-1]);loss=np.cumsum(Q[1:]*(100/D[1:]-1));approx=np.cumsum(Q[1:]*(1-D[1:]/100))
print('model',reserve,np.where(loss>=reserve)[0][0]+1,np.where(approx>=reserve)[0][0]+1)
save('inventory','index,Q_Ah,CE_pct,cumulative_gap_Ah,approx_gap_Ah',zip(range(1,509),Q[1:],D[1:],loss,approx))
print('3c',sum(m[1:,1]==m[1:,2]),[(np.nanargmax(m[:,i])+1,m[np.nanargmax(m[:,i]),1]) for i in [4,5]])


# Additional checks on the arrays read in verify.py
save("shift436","earlier,later,early_Ah,late_Ah,delta_Ah,early_CE,late_CE",((i,i+436,u[i,1],u[i+436,1],round(u[i+436,1]-u[i,1],4),u[i,3],u[i+436,3]) for i in range(2858,3294)))
save('retention','recovery,reported_pct,SI_pct,workbook_pct,CE_before_mean,CE_after_mean',zip(p,[99.6,98.8,98.1,97.4,96.6,96.0],post/1.0003*100,u[p,1]/u[1,1]*100,[np.mean(u[i-15:i,3]) for i in p],[np.mean(u[i:i+15,3]) for i in p]))
gaps=[]
for start,end in [(1,1823),(1824,3744),(3745,5577),(5578,7176),(7177,10006),(10007,11817),(11818,12005)]:
 for i in range(start+1,end):
  triple=u[i-1:i+2,1]
  if not np.isfinite(triple).all():continue
  L,C,R=np.rint(triple*10000);gaps.append((start,end,i,1+(i-start-1)%2,*triple,abs(2*C-L-R)<=1))
save('midpoints','start,end,cycle,set,previous,observed,next,in_tolerance',gaps)
print('Numeric capacity check',np.sum(abs(np.rint(u[:,2]*7.930962556*100)-u[:,1]*1e5)<=5.00001))
print('Raman',sum(x['Fig. 3b'][1:-1,1]==x['Fig. 3b'][2:,43]))
print('NMR baseline',np.mean(m[m[:,1]<-90,5]),np.std(m[m[:,1]<-90,5],ddof=1))
print('First below 80%',[(i,np.where(Q[1:]/Q[i]<.8)[0][0]+1) for i in [1,6]])
for i in [1,4,7,10]:
 aa=e[np.isfinite(e[:,i]),i]
 for branch in np.split(aa,np.where(np.diff(aa)<0)[0]+1):
  T=np.rint(branch*32/branch[1])
  print('4e samples, last tick, 33-unit gaps',len(branch),T[-1],np.where(np.diff(T)==33)[0])
for j in [1,2,3,4,5,6]:
 print('Salt wt% if added to 2.27 g',j,100*dose[j-1]/(2.27+dose[j-1]))
mol=61*3600/96485
print('61 Ah. Salt g, ideal SO2 L, total L endpoints',61/.1915, mol*8.3144626*298.15/101.325,np.array([1.5,2])*mol*8.3144626*298.15/101.325)
