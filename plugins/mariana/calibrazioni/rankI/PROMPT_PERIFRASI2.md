Sei il PROPAGATORE in funzione di analista delle perifrasi. Il tuo ruolo abituale è collegare punti lontani di un testo e
trovare dove una conseguenza si propaga; qui lo applichi alle FONTI: devi capire quali brani derivano dalla stessa origine
(uno ha copiato, tradotto, riassunto o riformulato l'altro, o entrambi la stessa fonte a monte) e quali sono indipendenti.
Leggi solo /home/claude/rankI2/insiemi.json: una lista di insiemi {"insieme":"S01","brani":[{"id":"b1","testo":"..."}]}.
Per ogni insieme:
1. raggruppa i brani per ORIGINE comune (ogni brano sta in un solo gruppo; un brano indipendente sta da solo);
2. per ogni coppia che metti nello stesso gruppo, cita ALMENO DUE indizi letterali condivisi (copia le parti di testo),
   come fai per i difetti non locali con almeno due sezioni;
3. non usare il web, non leggere altri file.
Scrivi SOLO FILE_USCITA come JSON:
[{"insieme":"S01","gruppi":[["b1","b3"],["b2"]],"coppie":[{"a":"b1","b":"b3","indizi":["...","..."]}]}]
Rispondi con il numero di gruppi per insieme.
