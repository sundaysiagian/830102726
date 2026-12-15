#!/bin/bash
# usage: make.sh b200|b300
set -e
K=$1; cd "$(dirname "$(readlink -f "$0")")"   # the build folder; outputs go to ./out (not committed)
case $K in
 b200) NAME=B200-TA2627.01.038-002; FRONT='[["Daftar Isi","DAFTAR ISI"],["Catatan Sejarah Perbaikan Dokumen","Catatan Sejarah Perbaikan Dokumen"]]';;
 b300) NAME=B300-TA2627.01.038-001; FRONT='[["Daftar Isi","DAFTAR ISI"],["Catatan Sejarah Perbaikan Dokumen","Catatan Sejarah Perbaikan Dokumen"]]';;
esac
mkdir -p out/pdf
python3 build_$K.py out/$NAME.docx XX >/dev/null
soffice --headless --convert-to pdf --outdir out/pdf out/$NAME.docx >/dev/null 2>&1
python3 toc.py out/$NAME.docx out/pdf/$NAME.pdf out/toc_$K.json "$FRONT" > out/toc_$K.log
N=$(pdfinfo out/pdf/$NAME.pdf | awk '/Pages/{print $2}')
python3 build_$K.py out/$NAME.docx $N out/toc_$K.json >/dev/null
soffice --headless --convert-to pdf --outdir out/pdf out/$NAME.docx >/dev/null 2>&1
python3 toc.py out/$NAME.docx out/pdf/$NAME.pdf out/toc_$K.json "$FRONT" > out/toc_$K.log
N2=$(pdfinfo out/pdf/$NAME.pdf | awk '/Pages/{print $2}')
if [ "$N" != "$N2" ]; then python3 build_$K.py out/$NAME.docx $N2 out/toc_$K.json >/dev/null; soffice --headless --convert-to pdf --outdir out/pdf out/$NAME.docx >/dev/null 2>&1; fi
cat out/toc_$K.log
rm -f out/pg-*.png; pdftoppm -r 50 -png out/pdf/$NAME.pdf out/pg
python3 - <<PY
from PIL import Image
import glob
fs=sorted(glob.glob('out/pg-*.png'))
ims=[Image.open(f) for f in fs]
w,h=ims[0].size; cols=5; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save('out/sheet_$K.png')
PY
