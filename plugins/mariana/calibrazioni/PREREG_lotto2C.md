# Pre-registrazione — lotto 2C (porte di aderenza) — 27 dicembre 2026, prima di scrivere il codice

Problemi misurati (ESITI_lotto2B, docs/DATI_REALI.md):
P1. La base `execution` viene confrontata col testo come una citazione: 43/107 prove eseguite reali e 17/20 difetti
    veri della batteria finiscono "da leggere".
P2. La soglia di 30 caratteri scarta citazioni vere brevi (4/167 rilievi reali).

Proposte (nessuna applicata prima della valutazione):
S1. Per `execution`: la prova deve contenere (a) un valore del testo contestato presente letteralmente nella fonte e
    (b) un'espressione aritmetica `espressione = valore` che il core ricalcola in modo sicuro (solo numeri, + − × ÷,
    parentesi). Se (a) e (b) tornano: prova accettata ("eseguita_verificata"); altrimenti resta "da leggere".
S2. Citazioni brevi: accettate se 12 ≤ L < 30, contengono almeno una cifra e compaiono una sola volta nel testo.

Valutazione: S1 sui 20 casi della batteria e sulle 43 prove reali retrocesse (quota accettata) e su 200 prove alterate
(valore o espressione cambiati): falsi accettati devono essere 0. S2 sulle 4 citazioni reali brevi e con il metodo di C2
ristretto a stringhe con cifre e uniche: limite superiore 95% ≤ 1%. Si adotta solo se i criteri sono rispettati.
