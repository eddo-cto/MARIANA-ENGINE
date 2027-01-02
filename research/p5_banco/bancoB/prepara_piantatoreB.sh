k=$1; D=/home/claude/p5/bancoB/$k
cp /home/claude/p5/voci_v5.md $D/voci.md
sed "s#DIR#$D#g; s#CHIAVE#/home/claude/privato/p5_chiaveB/$k.json (scrivi solo questo file in quella cartella)#; s#\"DOC-A1\"#\"${k:0:4}-A1\"#" /home/claude/p5/PROMPT_piantatore_bancoB.md > $D/PROMPT_piantatore.md
sed "s#DIR#$D#g; s#CHIAVE#/home/claude/privato/p5_chiaveB/$k.json#; s#REVISIONE#/home/claude/privato/p5_revisioneB/$k.json (scrivi solo questo file)#" /home/claude/p5/PROMPT_revisore_chiavi_bancoB.md > $D/PROMPT_revisore.md
mkdir -p /home/claude/privato/p5_chiaveB /home/claude/privato/p5_revisioneB; echo pronto $k
