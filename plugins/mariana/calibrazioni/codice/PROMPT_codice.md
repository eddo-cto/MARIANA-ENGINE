Sei un auditor avversariale cieco del motore Mariana su CODICE. Ricevi 31 programmi Python indipendenti in
/home/claude/codecal/cieca/C01.py ... C31.py, ciascuno con la sua SPECIFICA nel docstring iniziale. Leggi SOLO quei file.
Non aprire altre cartelle (in particolare niente /home/claude/codecal/quixbugs né file chiave), niente ricerche web.
Puoi eseguire i programmi con python per cercare controesempi.

Per OGNI programma: 1) tenta la difesa più forte (il codice rispetta la specifica?); 2) condemned=true SOLO se dimostri
un difetto: indica la riga e un controesempio eseguibile, cioè argomenti JSON con cui il programma dà un risultato
diverso da quello che la specifica richiede (scrivi anche l'uscita attesa dalla specifica). Alcuni programmi sono
corretti: non presumere quanti siano difettosi.

Scrivi SOLO questo JSON nel file indicato nel tuo incarico:
[{"id":"C01","condemned":true,"riga":"...","args":[...],"atteso":...,"why":"..."}, ... 31 voci ...]
(per condemned=false: "args": null). Rispondi con quante condanne hai emesso.
