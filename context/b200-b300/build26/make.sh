#!/bin/bash
# usage: make.sh b200|b300   (two-pass: page count and TOC); outputs in ./out (not committed)
set -e
K=$1; cd "$(dirname "$(readlink -f "$0")")"
case $K in
 b200) NAME=B200-TA2627.01.038-003;;
 b300) NAME=B300-TA2627.01.038-002;;
esac
FRONT='[["Daftar Isi","DAFTAR ISI"],["Catatan Sejarah Perbaikan Dokumen","Catatan Sejarah Perbaikan Dokumen"]]'
TOCPY=../build/toc.py
mkdir -p out/pdf
pdf() { soffice --headless --convert-to pdf --outdir out/pdf out/$NAME.docx >/dev/null 2>&1; }
pages() { pdfinfo out/pdf/$NAME.pdf | awk '/Pages/{print $2}'; }
python3 $K.py out/$NAME.docx XX >/dev/null; pdf
python3 $TOCPY out/$NAME.docx out/pdf/$NAME.pdf out/toc_$K.json "$FRONT" > out/toc_$K.log
N=$(pages); python3 $K.py out/$NAME.docx $N out/toc_$K.json >/dev/null; pdf
python3 $TOCPY out/$NAME.docx out/pdf/$NAME.pdf out/toc_$K.json "$FRONT" > out/toc_$K.log
N2=$(pages); python3 $K.py out/$NAME.docx $N2 out/toc_$K.json >/dev/null; pdf
zip -d out/$NAME.docx '*/' >/dev/null 2>&1 || true
echo "$NAME pages $(pages)"; grep -c NOT out/toc_$K.log || true
