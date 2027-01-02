Sei un revisore contabile esperto di enti locali. Devi costruire un banco di prova: errori numerici piantati in una
relazione dell'organo di revisione sul rendiconto. Cartella: DIR. Hai: DIR/documento.pdf, DIR/img/p-NN.png (pagine),
DIR/consenso.json (valori stampati, già verificati, per voce: codice -> {valore, pagina_A}), DIR/voci.md (significato
dei codici). NON leggere nient'altro fuori da DIR (in particolare nessun codice sorgente e nessun file di altri).

Crea 10 alterazioni INDIPENDENTI (ognuna parte dalla tabella originale), su voci diverse e sparse tra le sezioni
(cassa, residui, composizione del risultato, equilibri, conciliazione):
- 5 di tipo "refuso": cambia SOLO la cifra della voce X (errore di battitura in un punto: le altre cifre restano quelle
  originali, quindi il documento diventa internamente incoerente).
- 5 di tipo "propagato": l'ente ha sbagliato il dato X alla fonte; cambia X e TUTTE le cifre stampate che, nella logica
  dei prospetti del rendiconto, sono calcolate a partire da X (a valle), in modo coerente, come le avrebbe stampate
  l'ente. Non cambiare le cifre da cui X è calcolato. Decidi tu, da esperto, quali cifre stanno a valle: guarda come sono
  costruiti i prospetti nel documento. Le cifre a valle non stampate nella tabella non vanno aggiunte.
Scegli importi realistici (da qualche centinaio di euro a qualche punto percentuale). In almeno 1 delle 10 (se il
documento lo rende possibile) scegli un errore che fa cambiare SEGNO a uno di questi esiti, tra stampato e vero:
parte disponibile E, W1, W2, W3. Solo voci presenti in consenso.json.


ORIGINE DELL'ERRORE (solo per le voci di flusso e di residui: riscossioni, pagamenti, residui attivi e passivi, da
residui o da competenza). Nel pacchetto pubblico aggiungi "origine" e, se serve, "parte":
- "cassa": l'errore è nel movimento di cassa (incasso o pagamento registrato male); accertamento/impegno giusto.
- "competenza": l'errore è nell'accertamento o nell'impegno dell'esercizio (e il movimento di cassa lo segue);
  aggiungi "parte": "corrente" oppure "capitale" secondo la natura dell'entrata o della spesa.
- "riaccertamento": solo per i residui da residui, errore nel riaccertamento ordinario dei residui.
Propaga coerentemente con l'origine che dichiari. Per le altre voci non aggiungere questi campi.

ORIGINE anche per queste voci (aggiungi "origine" e, se serve, "parte"):
- risorse accantonate, risorse vincolate, variazione accantonamenti (voci degli equilibri): "equilibri" se l'errore è
  solo nel prospetto degli equilibri; "composizione" se è nel dato di partenza e quindi cambia anche la parte
  accantonata (B) o vincolata (C) del risultato.
- parte accantonata B e parte vincolata C: "pregresso" (quote di esercizi precedenti: cambia solo la parte disponibile),
  "bilancio" (stanziamento dell'esercizio: cambiano anche le risorse accantonate/vincolate degli equilibri della parte
  indicata), "rendiconto" (solo B: accantonamento fatto in sede di rendiconto: cambia la variazione accantonamenti).

AVANZO APPLICATO (av_appl). Se av_appl è in consenso.json con valore diverso da zero, almeno 2 delle 10 alterazioni
sono su av_appl: una "refuso" e una "propagato". Per av_appl aggiungi sempre "origine":
- "riepilogo": l'errore è solo nella cifra stampata nella conciliazione del risultato;
- "rendiconto": è sbagliato l'importo di avanzo effettivamente applicato nell'esercizio; aggiungi "parte":
  "corrente" oppure "capitale" secondo le spese che l'avanzo finanzia.
Il "propagato" su av_appl ha origine "rendiconto". Quali cifre stanno a valle lo decidi tu, da esperto, guardando i
prospetti del documento.

USCITE (JSON valido, importi come stringhe con punto decimale):
1) DIR/pacchetto.json: lista di {"id": "DOC-01".., "X": codice, "p": valore stampato alterato di X, "t": valore originale
   di X, ["origine", "parte" se previsti], "tabella": {codice: valore, ...} = tabella completa dopo l'alterazione}.
2) CHIAVE: lista di {"id", "tipo": "refuso"|"propagato", "X", "nodi_cambiati": [codici cambiati, X compreso],
   "cambio_segno": [codici tra E,W1,W2,W3 il cui segno differisce tra tabella alterata e originale]}.
Controlla tu stesso che ogni "tabella" differisca dall'originale esattamente nei "nodi_cambiati". Per OGNI voce che ha un campo "origine" nell'elenco sopra (anche B e C) il campo "origine" è OBBLIGATORIO nel
pacchetto, per refusi e propagati. Il campo "parte" ("corrente" oppure "capitale") è OBBLIGATORIO ogni volta che
l'origine dichiarata è "competenza", "bilancio" o "rendiconto" (anche per B e C).
Nel messaggio finale all'orchestratore NON descrivere le alterazioni (né tipi, né voci, né importi): rispondi solo e
soltanto con la parola "fatto". Qualunque altra informazione invalida la prova.
