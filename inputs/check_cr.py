"""Run in the unzipped folder with Python 3, numpy, Pillow and openpyxl.
Prints every comparison. The script does not change any files.
"""
from pathlib import Path
import numpy as np
from PIL import Image
import openpyxl,hashlib
root=Path(__file__).resolve().parent
def read(n,key):
 p=root/f'41586_2024_8465_MOESM{n}_ESM.xlsx'
 wb=openpyxl.load_workbook(p,data_only=True,read_only=True)
 data=list(wb[key].values)
 wb.close()
 return data
for p in sorted(root.glob('*.xlsx'))+[root/'ED8d.png']:
 print('SHA256',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
d=read(2,'Fig. 2d')
b=read(4,'Fig. 4b')
a=np.array([r[1] for r in read(4,'Fig. 4c')[1:]])
print('Fig. 2d vs Fig. 4b | Voltage, V. Specific capacity, mAh/g')
x=np.array([r[1] for r in d[1:835]])
y=np.array([r[1] for r in b[1:835]])
equal=sum(d[j][2]==b[j][2] for j in range(1,835))
k=x@y/(x@x)
print('Equal voltages',equal,'of 834. Capacity factor %.9f. Max residual %.8f'%(k,np.max(abs(k*x-y))))
print('At row 836 the 2d series continues and the 4b charge branch has ended.',d[835][1:3],b[835][1:3])
print('4b end of first discharge',b[1042][1:3])
img=np.array(Image.open(root/'ED8d.png').convert('RGB'),int)
R,G,B=img.transpose(2,0,1)
assert img.shape[:2]==(1123,1513)

def fit(u=28,v=22,r=9.7):
 rows=[]
 for sel in [(B-G>u)&(B-R>58),(G-B>v)&(G-R>40)]:
  y,x=np.where(sel[:517,:])
  t=[]
  for j in range(1,51):
   k=(abs(x-(215.5+22.9*j))<=11)
   t.append(y[k].min()+r if not rows else (y[k].min()+y[k].max())*.5)
  rows.append((928-np.array(t))/1.77)
 return np.array(rows)

print('Fig. 4c vs Extended Data Fig. 8d, mAh/g. Pixel estimates only; no cycle shift.')
for bu,gv,radius in [(28,22,10),(28,22,9),(28,22,11),(20,14,9.5),(38,30,10)]:
 f=fit(bu,gv,radius)
 e=abs(f-a)
 print('Blue threshold %d, green threshold %d, blue radius %.1f px. Closer to blue %d/50. MAE cycles 2-50 blue %.4f, green %.4f'%(bu,gv,radius,sum(e[0]<e[1]),*e[:,1:].mean(axis=1)))
f=fit(28,22,10)
print('\nCycle     4c      8d blue    8d green    abs(4c-blue)   abs(4c-green)')
for i,v in enumerate(a):
 print('%3d  %10.4f  %8.2f    %8.2f      %8.2f       %8.2f'%(i+1,v,*f[:,i],*abs(v-f[:,i])))
print('\nSecondary check. Descriptive only. Fitted indexed series, cycles 3 to 50.')
t=np.arange(48)
q=.038945452
N=np.rint((a[2:]-291.10542+.5*t)/q)
pred=291.10542+q*N-.5*t
print('Rounded matches',sum(np.round(pred,4)==a[2:]),'of 48; maximum residual %.9f'%np.max(abs(pred-a[2:])))
print('The offset is not uniquely determined. No p-value is implied.')
print('\nFig. 2d vs Fig. 4b full first-charge alignment, no interpolation or smoothing')
print('Excel row     Q2d        Q4b        V2d       V4b     V2d-V4b')
for i in range(1,835):
 print('%6d    %8.2f   %9.4f     %7.4f   %7.4f     %.4f'%(i+1,d[i][1],b[i][1],d[i][2],b[i][2],d[i][2]-b[i][2]))

