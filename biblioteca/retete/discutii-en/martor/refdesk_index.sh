#!/bin/bash
# Citeste in flux indicii arhivei multistream enwiki-20261201 si pastreaza doar randurile paginilor
# "Wikipedia:Reference desk/Archives/..." (offset:id:titlu). Nu pastreaza indicii.
UA='biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'
OUT=${DOSAR:-/tmp/proba-b5}/refdesk_index.txt; : > $OUT
python3 -c "
import json;d=json.load(open('${DOSAR:-/tmp/proba-b5}/en-status.json'))
fs=d['jobs']['articlesmultistreamdump']['files']
for k,v in sorted(fs.items()):
  if 'index' in k: print(k, v['url'])
" | while read name url; do
  curl -s -A "$UA" "https://dumps.wikimedia.org$url" | bzcat | grep -F ':Wikipedia:Reference desk/' | sed "s|^|$name\t|" >> $OUT
  sleep 1
done
echo GATA >> ${DOSAR:-/tmp/proba-b5}/refdesk_done
