# Mariana — pre-registrazione delle calibrazioni, lotto 1 (parti deterministiche)

26 dicembre 2026, prima di qualsiasi esecuzione. Riguarda le soglie del motore che si possono tarare senza modelli linguistici, con simulazioni o corpora di testo. Le soglie che richiedono batterie giudicate da revisori (attivazione deep-causal, blocco "tutti reggono", coerenza apparente, geometria del supporto) vanno nel lotto 2.

## C1 — Collegamento della calibrazione di tipo I
Stato: la calibrazione esiste (benchmarks/type1_calibration/_calibration.jsonl), ma il core la cita solo se la variabile d'ambiente è impostata; altrimenti scrive "NOT CALIBRATED".
Intervento: se la variabile manca, usare il file incluso nel pacchetto. Collaudo: un test in cui l'identità `anthropic:claude-opus-5-5` riceve la citazione della batteria general-v3 e un'identità sconosciuta riceve ancora "NOT CALIBRATED".

## C2 — Lunghezza minima di una citazione (`_MIN_QUOTE_CHARS` = 12)
Domanda: quanto spesso una frase che NON viene dalla fonte vi compare per caso, alla lunghezza L (caratteri dopo la normalizzazione del motore)?
Metodo: per coppie di documenti diversi (A fonte, B altro), si estraggono da B frammenti di lunghezza L che iniziano a un confine di parola; si conta quanti compaiono in A dopo `normalize`. L da 4 a 40. Corpora: articoli inclusi nella repository (inglese), documenti italiani di questo progetto, coppie miste. 5000 frammenti per coppia e per L.
Criterio: la soglia tarata è il minimo L per cui il limite superiore al 95% (Wilson) della frequenza di corrispondenza casuale è ≤ 1% in tutte le coppie. Se la soglia tarata è ≤ 12, il valore attuale resta; se è > 12, si alza.

## C3 — Distorsione da lunghezza nell'aggiudicazione (soglia fissa |r| ≥ 0,5)
Domanda: quanti falsi allarmi dà la soglia fissa quando la decisione non dipende dalla lunghezza?
Metodo: simulazione nulla con n ∈ {5, 8, 12, 20, 40, 100} candidati, quota di SÌ q ∈ {0,2; 0,5}, lunghezze log-normali, 4000 ripetizioni per cella. Regola alternativa: test di permutazione (2000 permutazioni) con p < 0,05. Potenza delle due regole sotto distorsione piantata (probabilità di SÌ logistica nella lunghezza standardizzata, pendenze 0,5 e 1).
Criterio: si adotta la regola di permutazione se la regola fissa ha falsi allarmi fuori da [0,02; 0,08] in almeno una cella con n ≥ 8, e la regola di permutazione li ha dentro [0,02; 0,08] in tutte le celle con n ≥ 8.

## C4 — Valori anomali (z modificato ≥ 3,5 forte, ≥ 2,0 debole)
Domanda: quanti falsi allarmi per elemento e per insieme di dati danno le due soglie su dati senza anomalie?
Metodo: n ∈ {10, 30, 100}, distribuzioni normale, t di Student con 3 gradi di libertà, log-normale; 4000 ripetizioni.
Criterio: la soglia forte 3,5 (raccomandazione di Iglewicz e Hoaglin) resta se il tasso per elemento sulla normale è ≤ 1%. La soglia debole 2,0 va dichiarata come "segnalazione da leggere", con il suo tasso misurato.

## Regole generali
Ogni soglia tarata viene registrata in `mariana/soglie.py` con valore, intervallo, metodo, data e stato. Nessuna soglia cambia senza che il criterio sopra sia soddisfatto. I test esistenti devono continuare a passare.
