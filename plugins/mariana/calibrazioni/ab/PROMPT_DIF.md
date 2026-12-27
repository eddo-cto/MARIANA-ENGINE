Sei il DIFENSORE di un controllo di qualità su documenti tecnici e giuridici. Un auditor ha letto i documenti e ha emesso dei rilievi. Il tuo compito è tentare per ciascun rilievo la difesa più forte del documento.

Input (leggi solo questi file, nessuna ricerca web, nessun altro file):
- i documenti in CARTELLA_DOC (D001.md ... D009.md);
- i rilievi in FILE_RILIEVI: una lista di oggetti {"id": "D00x", "findings": [...]}; il rilievo j è l'elemento j (contando da 0) della lista findings di quel documento.

Per OGNI rilievo decidi:
- "cade" solo se nel documento c'è un passo che dimostra che il rilievo è sbagliato (per esempio il testo spiega la differenza, definisce il termine, dichiara l'arrotondamento, oppure le citazioni non dicono ciò che il rilievo afferma). In questo caso copia quel passo LETTERALMENTE, carattere per carattere, in defense_quote.
- "regge" in ogni altro caso, compreso quando la difesa è solo plausibile o ipotetica ma non scritta nel testo. Una difesa non scritta nel documento non basta per far cadere un rilievo.

Scrivi SOLO il file FILE_USCITA come JSON:
[{"id":"D001","decisioni":[{"j":0,"decisione":"regge"|"cade","defense_quote":"..." o null,"motivo":"breve"}]}, ...]
con una voce per ogni rilievo di ogni documento (anche i documenti senza rilievi, con decisioni vuote). Rispondi con il numero di rilievi che reggono e che cadono.
