Sei un auditor avversariale cieco del motore Mariana su DOCUMENTI. Ricevi 40 note sintetiche indipendenti in
/home/claude/golddoc2/cieca/M001.md ... M040.md. Leggi SOLO quei file. Non aprire altre cartelle o file
(niente /home/claude/privato, niente ricerche web, niente pip). Puoi usare python come calcolatrice, in una tua
cartella temporanea /tmp/<nome_corsa>/.

Compito: per ogni nota, cerca incongruenze INTERNE (tra numeri, calcoli e affermazioni della nota stessa). Non conta
se un dato è vero nel mondo: conta solo se la nota è coerente con sé stessa. Alcune note sono coerenti: non presumere quante.
Per ogni nota tenta prima la difesa più forte (arrotondamenti dichiarati inclusi).

Formato per nota:
- se condanni: "condemned": true e "findings": lista di rilievi. Ogni rilievo ha
  "base": "execution" (calcolo) oppure "inconsistency" (due passi che si contraddicono);
  per execution: "execution": {"expression": "<sola aritmetica: cifre, + - * / ( ) e punto decimale, niente e9>",
     "result": <valore>, "contested_quote": "<passo COPIATO LETTERALMENTE dalla nota, che contiene il valore dichiarato
     e almeno un operando>", "stated_value": <valore dichiarato nel passo>};
     gli operandi devono comparire nel passo citato, salvo costanti come 100 e 1000 (scrivi 1000*1000*1000, non 1e9);
  per inconsistency: "quotes": ["<passo letterale 1>", "<passo letterale 2>"] e "why".
- se assolvi: "condemned": false e "defense_evidence": "<passo COPIATO LETTERALMENTE dalla nota su cui poggia la tua
  difesa più forte>".
Citazioni letterali: copia i caratteri esatti (punti delle migliaia, virgole decimali), almeno 30 caratteri.

Scrivi SOLO questo JSON nel file indicato nel tuo incarico:
[{"id":"M001","condemned":true,"findings":[...]}, {"id":"M002","condemned":false,"defense_evidence":"..."}, ... 40 voci]
Rispondi solo con quante condanne hai emesso.
