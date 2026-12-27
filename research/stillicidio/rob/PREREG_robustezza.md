# Pre-registrazione — robustezza dell'effetto di posizione (concrezione contro pesi rimescolati) al variare di H e k*

25 dicembre 2026, prima dell'esecuzione. Origine: verifica esplorativa (F − X = +0,019 [0,015; 0,024]) e richiesta di verifica puntuale.

## Ipotesi candidata
A parità di attività e di distribuzione dei pesi, i pesi depositati dalla concrezione sui canali usati (F) producono più eventi sovradeterminati degli stessi pesi rimescolati a caso tra i canali (X).

## Condizioni (6): H ∈ {2, 3, 5} × k* ∈ {2, 3}
- k* = 2: w0 = 0,55, κ = 0,6, w_max = 0,95, h0 = 0,04 (regime della prima replica).
- k* = 3: w0 = 0,36, κ = 1,6, w_max = 0,49 (sotto θ/2, così k* resta 3), h0 = 0,08.
- λ = 0, monotono, 60 nodi, 8 genitori; codice o8.c (o4.c con H e w_max impostabili).

## Procedura per grafo (40 grafi nuovi per condizione, semi da 21000)
1. Bersaglio di tasso dal controllo η = 0 a h0.
2. Concrezione additiva η = 0,1, calibrata, T = 40.000: pesi finali w.
3. F: pesi w congelati; X e X2: due rimescolamenti indipendenti di w, congelati. Ciascuno calibrato al bersaglio; 600 eventi.

## Statistiche
- Principale per condizione: F − X stratificata (strati di |C_H|, pesi dagli strati di X), intervallo bootstrap al 95% sui grafi (2000).
- Controllo placebo per condizione: X2 − X con lo stesso intervallo. Se l'intervallo placebo esclude 0, la condizione è dichiarata non valida.
- Scostamento dalla regola dei 500 nulli: qui F e X sono appaiati sullo stesso grafo, e il placebo fa da nullo interno; lo dichiaro.

## Decisione
- ROBUSTO se in almeno 5 condizioni valide su 6 l'intervallo di F − X sta sopra 0 e in nessuna sta sotto 0.
- FRAGILE se in 2–4 condizioni sta sopra 0 e in nessuna sotto.
- NON ROBUSTO altrimenti (o se in qualche condizione sta sotto 0).
Si riportano tassi, errori di calibrazione, dispersione dei pesi, quota di eventi esclusi (|C_H| > 14).
