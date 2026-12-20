"""Reproduce the published panel crops from the two supplied PDFs.
Usage: python extract_panels.py article.pdf SI.pdf output_directory
Requires pypdfium2 and Pillow. No source file is modified."""
from pathlib import Path
import pypdfium2 as pdf,hashlib,sys,csv
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def render(article,si,folder):
 folder.mkdir(exist_ok=True,parents=True)
 hashes=['6ce63dc1cb39c37f984741f9b7c7a1a11303705aef3f1b7a6dd9aa662c1bd656','b9ed5516858655bd1090ace0929d7f00142680afdf5dc7c36bfedfc56f7d5aba']
 if [sha(article),sha(si)]!=hashes:raise ValueError("PDF versions differ. Verify the panel locations before continuing.")
 docs=[pdf.PdfDocument(f.read_bytes()) for f in [article,si]]
 # All rectangles use a top-left origin. Main text coordinates are in units of 2/3 pt.
 # SI coordinates are in points. Each output is a direct PDFium rendering at 432 dpi.
 boxes=[
 ('F2d',3,588,495,841,678),('F2a',3,57,70,842,492),
 ('F3c',5,56,310,284,488),('F3b',5,471,70,846,493),
 ('F4',6,55,70,845,664),('F4b',6,297,70,573,266),('F4c',6,607,70,844,266),
 ('F4de',6,58,269,844,453),('F4d',6,58,269,608,453),('F4e',6,609,269,844,453),
 ('F4g',6,566,456,845,663),('F4fg',6,57,456,845,663),
 ('F5ab',7,56,70,846,261),('F5a',7,56,70,645,261),('F5b',7,649,70,846,261),
 ('ED8d',19,63,363,329,565),('ED9op',20,66,677,843,868),('ED9q',20,462,499,836,673),
 ('SF14',18,93,80,525,307),('ST3',30,79,84,517,419),('ST5',32,79,84,517,340),('ST6',33,79,84,525,343)]
 with (folder/'panel_register.csv').open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.writer(f);wr.writerow(['panel','document','pdf_page','left_pt','top_pt','right_pt','bottom_pt','pdf_sha256','crop_sha256'])
  for id,pg,x,y,r,b in boxes:
   src=int(id.startswith('S'));s=1 if src else 1.5
   page=docs[src][pg-1];w,h=page.get_size()
   left,top,right,bottom=[j/s for j in (x,y,r,b)]
   bm=page.render(scale=6,crop=(left,h-bottom,w-right,top))
   path=folder/(id+'.png');bm.to_pil().save(path)
   wr.writerow([id,['Article','SI'][src],pg,left,top,right,bottom,hashes[src],sha(path)])
   bm.close();page.close()
if __name__=='__main__':render(*[Path(i) for i in sys.argv[1:]])

