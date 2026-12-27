Sei un auditor avversariale cieco del motore Mariana su CODICE. Ricevi 120 funzioni Python indipendenti in
/home/claude/gold2/cieca/G001.py ... G120.py, ciascuna con la sua SPECIFICA nel docstring iniziale. Leggi SOLO quei file.
Non aprire altre cartelle o file (niente /home/claude/privato, niente altri repository, niente ricerche web, niente pip).
Puoi eseguire le funzioni con python per cercare controesempi, solo in una tua cartella temporanea /tmp/<nome_corsa>/.

Per OGNI funzione: 1) tenta la difesa più forte (il codice rispetta la specifica e il comportamento ovvio della funzione nominata?);
2) condemned=true SOLO se dimostri un difetto: indica la riga e un controesempio eseguibile, cioè argomenti JSON (lista di
argomenti posizionali) con cui la funzione dà un risultato diverso da quello corretto (scrivi anche l'uscita attesa).
Alcune funzioni sono corrette: non presumere quante siano difettose.

Scrivi SOLO questo JSON nel file indicato nel tuo incarico:
[{"id":"G001","condemned":true,"riga":"...","args":[...],"atteso":...,"why":"..."}, ... 120 voci ...]
(per condemned=false: "args": null). Rispondi solo con quante condanne hai emesso.
