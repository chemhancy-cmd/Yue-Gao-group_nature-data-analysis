"""Verify page 17 of the revised audit. Run python check_label.py [article.pdf].
The worksheet values come from the supplied M5 copy. The printed label can be
checked against the supplied, unmarked F5b panel or the verified article PDF."""
from pathlib import Path
import sys,openpyxl,csv,hashlib
from decimal import Decimal
from tempfile import mkdtemp
base=Path(__file__).resolve().parent
book=base/'inputs'/'41586_2024_8465_MOESM5_ESM.xlsx'
w=openpyxl.load_workbook(book,read_only=True,data_only=True)
ws1=list(w['Fig. 5a'].values);ws2=list(w['Fig. 5b'].values);w.close()
assert ws2[0][6]=='3,745th cycle'
branch=[(i,r[7],r[8]) for i,r in enumerate(ws2,1) if isinstance(r[7],(float,int))]
idx,value,voltage=branch[-1]
assert (len(branch),idx)==(347,348)
print('M5 Fig. 5b G1',ws2[0][6],'points',len(branch),'H348',value,'I348',voltage)
if len(sys.argv)>1:
 import pypdfium2 as pdf
 s=Path(sys.argv[1]).read_bytes()
 assert hashlib.sha256(s).hexdigest()=='6ce63dc1cb39c37f984741f9b7c7a1a11303705aef3f1b7a6dd9aa662c1bd656'
 doc=pdf.PdfDocument(s);pg=doc[6];text=pg.get_textpage().get_text_range()
 assert '3,725th' in text and '3,745th' in text
 print('Article PDF p. 7 contains both labels. See the third legend entry in F5b.png and body text on p. 682.')
rows=[]
for n in [3725,3745]:
 row=ws1[n];assert row[0]==n
 delta=abs(Decimal(str(value))-Decimal(str(row[2])))
 print('cycle',n,'Excel row',n+1,'Fig5a mAh/g',row[2],'absolute difference',delta)
 rows.append([n,n+1,row[2],ws2[0][6],idx,value,voltage,delta])
assert rows[0][-1]==Decimal('17.2400') and rows[1][-1]==0
out=Path(mkdtemp(prefix='label_',dir=Path.cwd()))
with (out/'cycle_label.csv').open('w',newline='',encoding='utf-8-sig') as f:
 wr=csv.writer(f);wr.writerow(['candidate_cycle','Fig5a_row','Fig5a_specific_capacity','Fig5b_G1','Fig5b_end_row','Fig5b_H348','Fig5b_I348','absolute_difference_mAh_g']);wr.writerows(rows)
print('Results',out.name)

