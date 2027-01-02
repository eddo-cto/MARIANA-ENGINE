k=$1; D=/home/claude/p5/lotto7/$k
cp /home/claude/p5/voci_v5.md $D/voci.md
sed "s#DIR#$D#g; s#CHIAVE#/home/claude/privato/p5_chiave7/$k.json (scrivi solo questo file in quella cartella)#; s#\"DOC-01\"#\"${k:0:4}-01\"#" /home/claude/p5/PROMPT_piantatore_v6.md > $D/PROMPT_piantatore.md
sed "s#DIR#$D#g; s#CHIAVE#/home/claude/privato/p5_chiave7/$k.json#; s#REVISIONE#/home/claude/privato/p5_revisione7/$k.json (scrivi solo questo file)#" /home/claude/p5/PROMPT_revisore_chiavi.md > $D/PROMPT_revisore.md
mkdir -p /home/claude/privato/p5_chiave7 /home/claude/privato/p5_revisione7; echo pronto $k
