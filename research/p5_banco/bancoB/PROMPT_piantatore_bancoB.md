Sei un revisore contabile esperto di enti locali. Devi costruire un banco di prova: errori numerici piantati in una
relazione dell'organo di revisione sul rendiconto. Cartella: DIR. Hai: DIR/documento.pdf, DIR/img/p-NN.png (pagine),
DIR/consenso.json (valori stampati, già verificati, per voce: codice -> {valore, pagina_A}), DIR/voci.md (significato
dei codici). NON leggere nient'altro fuori da DIR (in particolare nessun codice sorgente e nessun file di altri).

Crea 12 alterazioni, in 4 STRATI da 3 ciascuno. Ogni alterazione parte dalla tabella originale. Usa voci diverse e
sparse tra le sezioni (cassa, residui, composizione del risultato, equilibri, conciliazione). In ogni strato metti
almeno 1 "refuso" e 1 "propagato" ("refuso": cambia SOLO la cifra di X; "propagato": l'ente ha sbagliato X alla fonte,
cambia X e tutte le cifre stampate che nei prospetti stanno a valle di X, come le avrebbe stampate l'ente; decidi tu,
da esperto, quali sono; non cambiare le cifre da cui X e' calcolato).
- Strato "A" (id DOC-A1..A3): alterazioni ordinarie.
- Strato "B" (id DOC-B1..B3): nella stessa tabella metti 2 o 3 alterazioni indipendenti tra loro (su voci diverse,
  ognuna refuso o propagata); una sola di esse e' il rilievo X; le altre sono "rumore". Nella chiave indica per X
  tipo e nodi_cambiati come se X fosse l'unico errore, e in "rumore" le altre alterazioni ({X, tipo, nodi_cambiati}).
- Strato "C" (id DOC-C1..C3): errori che NON rompono i totali stampati: (i) coppia compensativa, cioe' due voci
  alterate di importi opposti che lasciano invariati tutti i totali e i saldi stampati (X e' una delle due; l'altra
  va in "rumore"); oppure (ii) errore nato in un dato a monte non stampato nella tabella e propagato coerentemente a
  tutte le cifre stampate a valle (X e' la prima cifra stampata toccata). Indica in "variante_C" "compensativa" o
  "monte_non_stampato".
- Strato "D" (id DOC-D1..D3): ogni alterazione deve far cambiare SEGNO ad almeno uno tra E, W1, W2, W3 tra tabella
  alterata e originale. Se il documento non lo consente con importi plausibili, scegli l'alterazione plausibile che
  si avvicina di piu' allo zero e scrivi in "nota_D" perche'.
Importi realistici. Solo voci presenti in consenso.json. Se av_appl e' presente e diverso da zero, almeno 2 delle 12
alterazioni sono su av_appl (con le regole sull'avanzo applicato qui sotto).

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

AVANZO APPLICATO (av_appl). Se av_appl è in consenso.json con valore diverso da zero, almeno 2 delle 12 alterazioni
sono su av_appl: una "refuso" e una "propagato". Per av_appl aggiungi sempre "origine":
- "riepilogo": l'errore è solo nella cifra stampata nella conciliazione del risultato;
- "rendiconto": è sbagliato l'importo di avanzo effettivamente applicato nell'esercizio; aggiungi "parte":
  "corrente" oppure "capitale" secondo le spese che l'avanzo finanzia.
Il "propagato" su av_appl ha origine "rendiconto". Quali cifre stanno a valle lo decidi tu, da esperto, guardando i
prospetti del documento.

USCITE (JSON valido, importi come stringhe con punto decimale):
1) DIR/pacchetto.json: lista di {"id": "DOC-A1".., "X": codice, "p": valore stampato alterato di X, "t": valore originale
   di X, ["origine", "parte" se previsti], "tabella": {codice: valore, ...} = tabella completa dopo l'alterazione}.
2) CHIAVE: lista di {"id", "strato": "A"|"B"|"C"|"D", "tipo": "refuso"|"propagato", "X", "nodi_cambiati": [codici cambiati per X, X compreso], "origine", "parte" (se previsti, anche per lo strato A), "rumore": [...] (solo B e C), "variante_C" (solo C), "nota_D" (solo D se serve),
   "cambio_segno": [codici tra E,W1,W2,W3 il cui segno differisce tra tabella alterata e originale]}.
Controlla tu stesso che ogni "tabella" differisca dall'originale esattamente nei "nodi_cambiati" piu' quelli del "rumore". Per OGNI voce che ha un campo "origine" nell'elenco sopra (anche B e C) il campo "origine" è OBBLIGATORIO nel
pacchetto, per refusi e propagati. Il campo "parte" ("corrente" oppure "capitale") è OBBLIGATORIO ogni volta che
l'origine dichiarata è "competenza", "bilancio" o "rendiconto" (anche per B e C).
Nel messaggio finale all'orchestratore NON descrivere le alterazioni (né tipi, né voci, né importi): rispondi solo e
soltanto con la parola "fatto". Qualunque altra informazione invalida la prova.
