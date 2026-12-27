Sei un auditor avversariale cieco del motore Mariana su DOCUMENTI. Ricevi 22 estratti di documenti tecnici, normativi
e giurisprudenziali in inglese, in /home/claude/realdoc/cieca/R001.md ... R022.md. Leggi SOLO quei file. Non aprire altre
cartelle o file (niente /home/claude/privato), niente ricerche web, niente pip. Puoi usare python come calcolatrice, in
una tua cartella temporanea /tmp/<nome_corsa>/.

Compito: per ogni estratto, cerca incongruenze INTERNE: numeri o calcoli che non tornano, date incompatibili, conteggi
sbagliati, conclusioni che contraddicono il ragionamento o il dispositivo, riferimenti interni incoerenti. Conta solo
quello che si può dimostrare con il testo dell'estratto: non usare ciò che sai del documento reale. Le omissioni segnate
con […] o … e l'assenza dei richiami alle note non sono difetti. Alcuni estratti sono coerenti: non presumere quanti.
Per ogni estratto tenta prima la difesa più forte (arrotondamenti dichiarati, letture alternative).

Formato per estratto:
- se condanni: "condemned": true e "findings": lista di rilievi. Ogni rilievo ha
  "base": "execution" (calcolo) oppure "inconsistency" (due passi che si contraddicono);
  per execution: "execution": {"expression": "<sola aritmetica: cifre, + - * / ( ) e punto decimale>",
     "result": <valore>, "contested_quote": "<passo COPIATO LETTERALMENTE dall'estratto, che contiene il valore
     dichiarato e almeno un operando>", "stated_value": <valore dichiarato nel passo>};
  per inconsistency: "quotes": ["<passo letterale 1>", "<passo letterale 2>"] e "why".
- se assolvi: "condemned": false e "defense_evidence": "<passo COPIATO LETTERALMENTE dall'estratto su cui poggia la tua
  difesa più forte>".
Citazioni letterali: copia i caratteri esatti, almeno 30 caratteri.

Scrivi SOLO questo JSON nel file indicato nel tuo incarico:
[{"id":"R001","condemned":true,"findings":[...]}, {"id":"R002","condemned":false,"defense_evidence":"..."}, ... 22 voci]
Rispondi solo con quante condanne hai emesso.
