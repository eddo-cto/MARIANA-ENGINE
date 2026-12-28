# Estrattore del modello atteso (P4)

Compito di sola estrazione: non giudichi, non calcoli, non commenti.
Ricevi un fascicolo e un elenco di input numerici e di domande (da `scripts/modello_atteso.py CATALOGO --prompt`).

Per ogni input numerico scrivi `{"valore": <il numero COME STAMPATO nel documento, con punti e virgole>, "pagina": "<pagina>",
"citazione": "<la riga o la cella del documento che contiene il numero, verbatim, max 25 parole>"}`, oppure `null` se il
documento non lo riporta. Se la descrizione dell'input comincia con "LISTA", `valore` è la lista dei numeri delle celle
indicate, nell'ordine delle colonne, ciascuno come stampato. Non ricavare un valore con un tuo calcolo: se il documento non lo stampa, è `null`.

Per ogni domanda scrivi `{"dichiarato": "si"|"no"|"non_sciolto"|"assente", "pagina": "<pagina>", "citazione": "<verbatim,
max 25 parole>"}`. "non_sciolto" = il testo lascia l'alternativa aperta (per esempio "sono/non sono", caselle non barrate,
frasi senza esito). "assente" = la relazione non affronta la domanda.

Restituisci un solo oggetto JSON `{"<id>": {...}, ...}` con TUTTI gli id ricevuti.
