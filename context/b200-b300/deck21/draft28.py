"""Builds draft 28 from draft 27: slide 6 becomes the B100-to-B200 bridge, its former content moves to Lampiran P (slide 63).
Usage: python3 draft28.py b200-b300-draf-27.pptx out.pptx"""
import copy,sys
from pptx import Presentation
from pptx.util import Inches,Pt,Emu
from pptx.oxml.ns import qn
src,out=sys.argv[1:]
p=Presentation(src); S=list(p.slides); s5,s6,s25,s58,s62=[S[i-1] for i in(5,6,25,58,62)]; s1=S[0]
by=lambda s,i: next(x for x in s.shapes if x.shape_id==i)
RID=qn('r:id')
def settext(sh,*paras):
    """Paragraph texts, keeping the first (or matching) paragraph's formatting."""
    tb=sh.text_frame._txBody; ps=tb.findall(qn('a:p')); tm=[copy.deepcopy(x) for x in ps]
    for x in ps: tb.remove(x)
    for k,t in enumerate(paras):
        q=copy.deepcopy(tm[min(k,len(tm)-1)]); rs=q.findall(qn('a:r'))
        for r in rs[1:]: q.remove(r)
        rs[0].find(qn('a:t')).text=t; tb.append(q)
def cell(c,t):
    r=c.text_frame.paragraphs[0].runs
    for x in r[1:]: x._r.getparent().remove(x._r)
    r[0].text=t
def add(dst,sh,target=None,name=None):
    el=copy.deepcopy(sh._element); dst.shapes._spTree.append(el)
    n=dst.shapes[-1]; el.xpath('.//p:cNvPr')[0].set('id',str(len(dst.shapes)+1))
    if name: el.xpath('.//p:cNvPr')[0].set('name',name)
    for h in el.iter(qn('a:hlinkClick')): h.getparent().remove(h)
    if target is not None: n.click_action.target_slide=target
    return n
def place(sh,x,y,w,h): sh.left,sh.top,sh.width,sh.height=map(Inches,(x,y,w,h))
def notes(s,t):
    ps=s.notes_slide.notes_text_frame; ps.text=t

# --- slide 63: Lampiran P, the full content of the former slide 6
n=p.slides.add_slide(s62.slide_layout)
for x in list(n.shapes): x._element.getparent().remove(x._element)
for i in range(2,16): add(n,by(s62,i))
settext(by(n,12),'Lampiran P'); settext(by(n,13),'Dasar bentuk produk: aturan TA, masukan, dan contoh')
settext(by(n,14),by(s6,14).text_frame.text); settext(by(n,15),'63')
for i in range(16,23): add(n,by(s6,i))
b=[by(s58,21),by(s58,22),by(s58,23)]
add(n,b[0]); k=add(n,b[1],s6); settext(k,'← slide 6'); add(n,b[2],s25)
n.notes_slide  # create
notes(n,s6.notes_slide.notes_text_frame.text)

# --- slide 6: the bridge
for i in range(16,23): e=by(s6,i)._element; e.getparent().remove(e)
settext(by(s6,12),'B100, Subbab 2.1.3–2.1.5 dan 2.2'); settext(by(s6,13),'Dari B100 ke B200: mengapa alat uji')
settext(by(s6,14),'Sumber: [1] Tabel 2, 3, 7, Subbab 2.1.5, 2.2.1, 2.2.4; [4]')
blue,red,arrow=[next(x for x in S[1].shapes if x.has_text_frame and x.text_frame.text.startswith('Masalah di B100')),
  next(x for x in S[1].shapes if x.has_text_frame and x.text_frame.text.startswith('Masalah yang dijawab')),
  next(x for x in S[1].shapes if x.shape_type==9 and x.top>Inches(1.7))]
W=3.65; G=.5
for k,(tm,t) in enumerate([(blue,('B100: masalah dan metode','Operasi pendingin MFC menjauh dari optimum saat kondisi berubah.','Self-optimizing control (SOC) terpilih dari tiga metode (skor AHP 0,403).')),
  (red,('Celah yang tersisa di B100 (P5)','Belum ada uji pada perangkat kendali fisik.','Manfaat SOC belum terbukti pada prototipe.')),
  (blue,('B200 dan B300: alat uji','B200 menetapkan spesifikasi alat uji, dan B300 merancangnya.','Alat ini dirancang untuk mengukur kinerja SOC di perangkat kendali fisik.'))]):
    x=add(s6,tm); settext(x,*t); place(x,.78+k*(W+G),1.8,W,1.6)
    if k<2: a=add(s6,arrow); a.left=Inches(.78+k*(W+G)+W+.03); a.width=Inches(G-.06); a.top=Inches(2.6)
rows=[('','B100','B200 dan B300'),
('Pertanyaan','Bagaimana operasi tetap dekat optimum saat kondisi berubah?','Seberapa baik SOC bekerja di perangkat kendali fisik?'),
('Produk','Prototipe pengatur setpoint dengan SOC, diuji secara hardware-in-the-loop (HIL)','Alat uji HIL: kilang dimodelkan, pengendalinya perangkat fisik'),
('Peran SOC','Metode kendali yang dipilih','Sistem kendali yang diuji'),
('Pengguna','Insinyur kendali proses dan operator panel','Peneliti kendali dan perancang struktur kendali'),
('Ukuran utama','Economic loss kecil dan semua batas proses terpenuhi','Sinyal akurat, perintah tepat waktu, dan uji dapat diulang')]
tb=add(s6,next(x for x in n.shapes if x.has_table)); t=tb.table
while len(t._tbl.tr_lst)<len(rows):
    t._tbl.append(copy.deepcopy(t._tbl.tr_lst[len(t._tbl.tr_lst)-2]))
for r,row in enumerate(rows):
    t.rows[r].height=Inches(.42)
    for c,v in enumerate(row):
        ce=t.cell(r,c)
        if ce.text_frame.paragraphs[0].runs: cell(ce,v)
        for q in ce.text_frame.paragraphs:
            for u in q.runs: u.font.size=Pt(12)
for c,w in enumerate((1.75,5.1,5.1)): t.columns[c].width=Inches(w)
place(tb,.78,3.65,11.95,2.52)
f=add(s6,by(s5,28)); settext(f,'Dasar yang sama: kebutuhan N1–N5, susunan HIL, Jetson Orin Nano untuk model kilang, dan ESP32 untuk pengendali (B100, Subbab 2.2.1 dan 2.2.4).',
 'Pedoman TA mensyaratkan perancangan perangkat keras, sehingga simulasi di komputer saja tidak cukup (rinciannya di Lampiran P).')
place(f,.78,6.32,11.95,.6)
for q in f.text_frame.paragraphs:
    for u in q.runs: u.font.size=Pt(12)
# chips
c0=by(s6,24); lab=by(s6,23); sh=add(s6,c0,n,'link P dasar bentuk'); settext(sh,'P dasar bentuk')
w=Inches(1.12); right=c0.left+c0.width; sh.width=w; sh.left=right-w; d=w+Inches(.06); c0.left-=d; lab.left-=d
notes(s6,"Naskah (sekitar 1 menit): \"B100 menjawab satu pertanyaan: bagaimana kilang tetap dekat titik termurah saat kondisinya berubah. Dari tiga metode, SOC yang terpilih. Namun, B100 juga mencatat satu celah: belum ada uji pada perangkat kendali fisik. Di simulasi, noise, waktu tunda, dan sensor gagal hanya diasumsikan. Karena itu, B200 dan B300 merancang alat ujinya. Di B100, SOC adalah metode yang dipilih; di sini, SOC adalah sistem yang diuji. Kebutuhan N1 sampai N5 dan susunan HIL-nya tetap berasal dari B100.\" "
"Pertanyaan: 'Apakah produknya berubah dari B100?' Prototipe HIL sudah ada di B100 (Subbab 1.1 dan 2.2.1), begitu juga Jetson dan ESP32 (Subbab 2.2.4). Yang bergeser adalah titik beratnya: dari pengatur setpoint ke alat ujinya. "
"Pertanyaan: 'Apakah B100 perlu direvisi?' B100 rev. 2 yang ditandatangani tetap menjadi dasar kami; keputusan soal revisi formal mengikuti arahan pembimbing. "
"Pertanyaan: 'Kalau SOC ternyata buruk saat sinyalnya diganggu, apakah alat uji gagal?' Tidak. Itu hasil uji yang sah. Alat uji gagal bila pengukurannya tidak akurat, perintahnya terlambat, atau hasilnya tidak dapat diulang. "
"Pertanyaan: 'Kenapa penggunanya berbeda?' B100 membahas kendali yang nantinya dipakai di kilang; alat uji dipakai peneliti di lab. Belum ada hasil ukur dari perangkat keras. Aturan TA, masukan 17 Des., dan contoh PPA02 ada di Lampiran P.")

# --- slide 25 index
a,bb=by(s25,89),by(s25,90); step=by(s25,89).top-by(s25,87).top
def tgt(x):
    try: return x.click_action.target_slide
    except Exception: return None
for x in (a,bb):
    y=add(s25,x,n if tgt(x) is not None else None,x.name.replace('O ','P ')); y.top=x.top+step
    if x is a:
        r=y.text_frame.paragraphs[0].runs; r[0].text=r[0].text.replace('O','P',1); r[-1].text=(' ' if r[-1].text.startswith(' ') and not r[-1].text.startswith('  ') else '')+'Dasar bentuk produk: aturan TA, masukan, dan contoh' if len(r)>1 else 'P  Dasar bentuk produk'
    else: settext(y,'slide 63 · dari 6')
def sub(sh,o,nw):
    for q in sh.text_frame.paragraphs:
        for r in q.runs:
            if o in r.text: r.text=r.text.replace(o,nw); return
    raise SystemExit('no '+o)
sub(by(s25,91),'A–O','A–P')

# --- slide 58
sub(by(s58,18),'berubah di B300 menjadi dua embedded board, sehingga perlu B100 rev. 3.','dirinci di B300 menjadi dua embedded board. B100 rev. 2 tetap menjadi dasar B200 dan B300.')
h=by(s58,16).table; h._tbl.append(copy.deepcopy(h._tbl.tr_lst[-2])) 
for c,v in enumerate(('28','27 Des. 2026','jembatan B100 ke B200 (slide 6 dan Lampiran P)')): cell(h.cell(5,c),v)
for i in (17,18): by(s58,i).top+=Inches(.36)
# --- slide 1 notes
nt=s1.notes_slide.notes_text_frame; o=nt.text; m=o.replace('6 Mengapa alat uji hardware-in-the-loop (1 mnt)','6 Dari B100 ke B200: mengapa alat uji (1 mnt)').replace('slide 26–62','slide 26–63'); assert m!=o; nt.text=m
p.save(out)
