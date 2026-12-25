#!/bin/sh
# e25-sim-d, SIM-RSF-0: aduce fișierele publice în afara hub-ului (implicit /home/claude/rsf/date) și le verifică după MANIFEST.json.
#   sh aduce_rsf0.sh [dosar]   apoi   python3 numara_ud.py <dosar>/ud ; python3 numara_rsf0.py <dosar>
set -e
D=${1:-/home/claude/rsf/date}; mkdir -p "$D/ud"; cd "$D"
HF=https://huggingface.co/datasets
curl -sL -o wiki-ro-0000.parquet "$HF/wikimedia/wikipedia/resolve/refs%2Fconvert%2Fparquet/20231101.ro/train/0000.parquet"
curl -sL "$HF/loretoparisi/tatoeba-sentences/resolve/af87ac826a01c8ce7aaed0015c8710cee48007bc/sentences.csv" | grep -P '^ron\t' > tatoeba_ron.tsv
curl -sL -o reddit.csv "$HF/roship-profiling/reddit_authorship_profiling_romanian/resolve/3381ccaf5b7e8c3faf202706234859be59dbaace/reddit_authorship-profiling_dataset.csv"
for f in ro_RO.dic ro_RO.aff; do curl -s -o $f "https://raw.githubusercontent.com/LibreOffice/dictionaries/master/ro/$f"; done
[ -d ron ] || git clone -q https://github.com/unimorph/ron.git ron
git -C ron checkout -q 0910e7850baef37f67817060fa8aae7c42cbe269
for s in train dev test; do
  curl -s -o ud/ro_rrt-ud-$s.conllu "https://raw.githubusercontent.com/UniversalDependencies/UD_Romanian-RRT/806266ab15439eee0c195779adc315f0cf6fc93a/ro_rrt-ud-$s.conllu"
done
sha256sum wiki-ro-0000.parquet tatoeba_ron.tsv reddit.csv ro_RO.dic ro_RO.aff ron/ron ud/*.conllu
echo "compară cu MANIFEST.json"
