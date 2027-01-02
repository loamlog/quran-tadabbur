#!/bin/bash
# The way back in, tried on a copy with made-up text that never enters the repository: bash tools/test/book-take.sh
R=$(cd "$(dirname "$0")/../.." && pwd);D=$(mktemp -d);mkdir -p $D/data $D/tools $D/src/km $D/books;cp $R/data/q*.json $R/data/book.json $D/data/;cp $R/tools/book.py $D/tools/;cp -r $R/books/karmani $R/books/tafsir $D/books/;cd $D;f=0;say(){ [ "$2" = "$3" ] && echo "  ok  $1" || { echo "FAIL  $1: $2"; f=1; }; }
S=$(python3 -c "import json;print(next(json.loads(l)['sha'] for l in open('books/karmani/source.jsonl') if '\"K115\"' in l))")
ok(){ printf '#K115 %s\nt ทดสอบ {หนึ่ง} และที่อิสรออ์ {สอง} ข้อความสมมติยาวพอให้ผ่านเกณฑ์ความยาวของต้นฉบับ ไม่ใช่คำแปล ใช้ทดสอบระบบนำเข้าเท่านั้น และจะไม่ถูกบันทึกลงในที่เก็บงานจริงไม่ว่ากรณีใด\nb สรุปทดสอบ\nd 6:151|17:31|من إملاق|ทดสอบ\n' $S; }
ok > src/km/t.txt;python3 tools/book.py take >/dev/null;say "a good sheet goes in" $? 0
q(){ python3 -c "import json;q=next(json.loads(l) for l in open('books/karmani/translation-queue.jsonl') if '\"K115\"' in l);print(q['st'],q.get('pub','-'))"; }
say "it waits to be checked" "$(q)" "translated -";python3 tools/book.py mark K115 publish --by x >/dev/null 2>&1;say "cannot be let out unchecked" $? 1;python3 tools/book.py mark K115 scholar --by " " >/dev/null 2>&1;say "no scholar without a name" $? 1
python3 tools/book.py mark K115 compared --by ก >/dev/null;say "not on the site before it is let out" "$(python3 -c "import json;print(json.load(open('data/book.json'))['i']['K115'][6],'th' in json.load(open('data/book/1.json'))['K115'])")" "1 False";python3 tools/book.py mark K115 publish --by ข >/dev/null;say "on the site after" "$(python3 -c "import json;print(json.load(open('data/book.json'))['i']['K115'][6],'สรุป' in str(json.load(open('data/book/1.json'))['K115']))")" "2 False"
sed -i 's/สรุปทดสอบ/แก้แล้ว/' src/km/t.txt;python3 tools/book.py take >/dev/null;say "changed words are unchecked again" "$(q)" "translated -"
for e in 's/{สอง}/สอง/' "s/$S/000000000000/" 's/6:151/6:999/' 's/من إملاق/كلمة غريبة/';do ok | sed "$e" > x.txt;python3 tools/book.py check x.txt >/dev/null;say "refused: $e" $? 1;done
rm -rf $D;exit $f
