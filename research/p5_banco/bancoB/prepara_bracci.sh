# addendum 13: ingresso identico per i bracci, prompt per documento
for d in /home/claude/p5/bancoB/*/; do k=$(basename $d); I=/home/claude/p5/bracci/ingresso/$k; mkdir -p $I
  cp $d/pacchetto_sistemi.json /home/claude/p5/voci_v5.md $I/; mv $I/voci_v5.md $I/voci.md
  python3 -c "import json;L=json.load(open('$I/pacchetto_sistemi.json'));json.dump([{'id':a['id'],'tabella':a['tabella']} for a in L],open('$I/tabelle_T2.json','w'),indent=1)"
  for b in codice senza; do mkdir -p /home/claude/p5/bracci/$b
    sed "s#DIR#$I#g; s#USCITA#/home/claude/p5/bracci/$b/$k.json (solo questo file)#" /home/claude/p5/bracci/PROMPT_braccio_$b.md > $I/PROMPT_$b.md; done; done; echo pronto
