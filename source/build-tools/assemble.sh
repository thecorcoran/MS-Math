#!/bin/bash
# assemble.sh GRADE DECAD(2 digits): put a verified decad's three PDFs into plates/ and commit
set -e
g=$1;d=$2;B=/home/claude/pr/build/g${g}d$d;cd /home/claude/ms-math/plates/grade$g
f(){ echo $B/$1/*_open.pdf $B/$1/*_p??.pdf $B/$1/*_drill.pdf; }  # echo keeps this order; ls would sort drill first
n=$(ls River_G${g}_Decad${d}_*_Plates.pdf|sed 's/_Plates.pdf//')
pdfunite $(f student) ${n}_Plates.pdf;pdfunite $(f key) ${n}_AnswerKey.pdf;cp $B/student/*_notes.pdf ${n}_TeacherNotes.pdf
for k in Plates AnswerKey TeacherNotes;do echo "$k $(pdfinfo ${n}_$k.pdf|awk '/Pages/{print $2}')";done
