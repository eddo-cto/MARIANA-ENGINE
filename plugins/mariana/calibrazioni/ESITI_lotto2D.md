# Esiti — lotto 2D (27 dicembre 2026). Pre-registrazione: PREREG_lotto2D.md (hash verificato).

## S1' — ricalcolo come contraddizione ancorata (testo libero): NON ADOTTATA
41 prove `execution` della batteria: accettate 2 (una delle due è essa stessa spuria). Prove alterate: 13 falsi
accettati su 265 (criterio: 0), soprattutto quando la prova contiene più espressioni: nel testo libero non si capisce a
quale conto si riferisce il valore "dichiarato". Dettaglio in `c2d_esito_S1.json`.
**Conclusione di progetto**: un ricalcolo non si può ancorare in modo affidabile leggendo testo libero. Serve un campo
strutturato (espressione, risultato, citazione del passo contestato, valore dichiarato): pre-registrato nel lotto 2E,
da valutare nella corsa di verifica reale.

## S2' — citazioni brevi uniche (16–29 caratteri, una sola occorrenza): ADOTTATA
Falsi ancoraggi (metodo C2, 4.000 frammenti per lunghezza), limite superiore 95%: L16 0,77%, L20 0,59%, L25 0,65%,
L29 0,33% — tutti ≤ 1%. Recupera 4/4 citazioni vere brevi delle corse reali (20–26 caratteri, uniche). Batteria: 0
verdetti cambiati su 73. Limite: corpus piccolo (5 documenti dello stesso autore). Registro: `_MIN_QUOTE_CHARS_UNICA`.
